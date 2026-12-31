# REPORT_T057 - RAT-202 on Windows: infrastructure apart from research, from today's release to the new one and back

RESULT: PASS

- Task file: inbox/TASK_T057.md (r0) at main-repository commit 61000c25f0f3192a8d3a80d4fd9e00328fc835da
- Run by: Claude Code (local runner), 31 December 2026; the task's folder made at 16:22, the tests ended by 16:38 (+10:30)
- Owner options used: defaults; started by the project owner with the words "Do CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T057.md"
- Machine: Windows 11 Pro 10.0.26300; Python 3.15.3 at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe (as an interpreter only, -I -B)

## Steps

| Step | What | Exit code | Result line |
|---|---|---|---|
| 1 | The rulebook, the repository's state, the programs as committed | no EXIT line (by the task) | all six as expected |
| 2 | The scratch folder | 0 | SCRATCH CHECK PASS |
| 3 | The Python borrowed; the whole copy; the two softwares | 0, 0, 0 | Python 3.15.3; COPY PASS; SOFTWARE PASS |
| 4 | The scratch DEV's settings file | 0 | SETTINGS PASS |
| 5 | The scratch DEV's own Python | 0 | DB CHECK PASS: 1 cases, every one as expected |
| 6 | Cases O1 to O3 | 0 | DB CHECK PASS: 3 cases, every one as expected |
| 7 | The QA's and the PROD's settings files and Pythons | 0, 0, 0, 0 | SETTINGS PASS twice; DB CHECK PASS: 1 cases, every one as expected, twice |
| 8 | Cases O4_QA and O4_PROD | 0 | DB CHECK PASS: 2 cases, every one as expected |
| 9 | Cases A1 to A5 | 0 | DB CHECK PASS: 5 cases, every one as expected |
| 10 | Cases R1 to R10 | 0 | DB CHECK PASS: 10 cases, every one as expected |
| 11 | Cases L0 to L13 | 0 | DB CHECK PASS: 14 cases, every one as expected |
| 12 | The project's own tests | 0 | TESTS PASS: 12 of 12 test files passed |
| 13 | This report | - | - |

## Outputs

### Step 1

```text
grep -c "^\*\*Version:\*\* v0.14, " CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
1
git status --short --untracked-files=no -- a_p_r_i_r_DEV ':!a_p_r_i_r_DEV/DB/DB_INSTALL_OWNER.ini' CLAUDE_CODE_WORKING_FOLDER_TREE/inbox exchange/OWNER_SCRIPTS
(no output)
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
0d7d1e3460b19a306462c13744e37ffd6542b1f9
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T053_db_check.py
a87fe9fb8224cfd0bda317b866ece94e5c57f594
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T056_layout_check.py
1278ef75febcdd8d402ed92e940fe1bbebe2455f
git log --format=%H -1 -- a_p_r_i_r_DEV
908a3f99d4711492c30a10e1182656e9a90bb25b
```

### Step 2

```text
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T057"; echo "EXIT $?"
```

```text
real path of the scratch folder: D:\DELETE_ME
folders on the way that are links or junctions: []
task folder: D:\DELETE_ME\a_p_r_i_r\T057 (not there yet)
SCRATCH CHECK PASS
EXIT 0
```

### Step 3

```text
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T057/tmp" "D:/DELETE_ME/a_p_r_i_r/T057/pip_cache" && cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B -c "import sys; print('Python', sys.version.split()[0])"; echo "EXIT $?"
```

```text
Python 3.15.3
EXIT 0
```

```text
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV ':!a_p_r_i_r_DEV/DB/DB_INSTALL_OWNER.ini' > "D:/DELETE_ME/a_p_r_i_r/T057/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T057\files.txt" "D:\DELETE_ME\a_p_r_i_r\T057\s_DEV"; echo "EXIT $?"
```

```text
files listed: 853; copied and read back: 853; families kept: all
COPY PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" software "D:\DELETE_ME\a_p_r_i_r\T057" "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality"; echo "EXIT $?"
```

```text
old software: 327 files of db9820c4
files listed: 853; copied and read back: 331; families kept: ['E_001', 'E_002']
COPY PASS
DB/DB_INSTALL_OWNER.ini: as committed, in both copies
the old one has the old layout: True; the new one the new: True
SOFTWARE PASS
EXIT 0
```

### Step 4

```text
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" settings "D:\DELETE_ME\a_p_r_i_r\T057" DEV; echo "EXIT $?"
```

```text
; Written by TASK_T053 for a scratch tree. The scratch trees and their backup folders:
; [DEV] tree_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
; [DEV] backup_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\DEV
; [QA] tree_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
; [QA] backup_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA
; [PROD] tree_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD
; [PROD] backup_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD
[environment]
role = DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\DEV
pc = 3900X
workers = 2
every path above lies under D:\DELETE_ME
SETTINGS PASS
EXIT 0
```

### Step 5

```text
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T057\pip_cache' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" environment "D:\DELETE_ME\a_p_r_i_r\T057" DEV > "D:/DELETE_ME/a_p_r_i_r/T057/env_DEV.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/env_DEV.txt"
```

```text
EXIT 0
  CASE E_DEV PASS
DB CHECK PASS: 1 cases, every one as expected
```

### Step 6

```text
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" before "D:\DELETE_ME\a_p_r_i_r\T057" > "D:/DELETE_ME/a_p_r_i_r/T057/before.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/before.txt"
```

```text
EXIT 0
  CASE O1 PASS
  CASE O2 PASS
  CASE O3 PASS
DB CHECK PASS: 3 cases, every one as expected
```

### Step 7

```text
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" settings "D:\DELETE_ME\a_p_r_i_r\T057" QA; echo "EXIT $?"
```

```text
; Written by TASK_T053 for a scratch tree. The scratch trees and their backup folders:
; [DEV] tree_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
; [DEV] backup_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\DEV
; [QA] tree_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
; [QA] backup_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA
; [PROD] tree_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD
; [PROD] backup_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD
[environment]
role = QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA
pc = 3900X
workers = 2
every path above lies under D:\DELETE_ME
SETTINGS PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" settings "D:\DELETE_ME\a_p_r_i_r\T057" PROD; echo "EXIT $?"
```

```text
; Written by TASK_T053 for a scratch tree. The scratch trees and their backup folders:
; [DEV] tree_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
; [DEV] backup_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\DEV
; [QA] tree_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
; [QA] backup_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA
; [PROD] tree_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD
; [PROD] backup_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD
[environment]
role = PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD
pc = 3900X
workers = 2
every path above lies under D:\DELETE_ME
SETTINGS PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T057\pip_cache' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" environment "D:\DELETE_ME\a_p_r_i_r\T057" QA > "D:/DELETE_ME/a_p_r_i_r/T057/env_QA.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/env_QA.txt"
```

```text
EXIT 0
  CASE E_QA PASS
DB CHECK PASS: 1 cases, every one as expected
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T057\pip_cache' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" environment "D:\DELETE_ME\a_p_r_i_r\T057" PROD > "D:/DELETE_ME/a_p_r_i_r/T057/env_PROD.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/env_PROD.txt"
```

```text
EXIT 0
  CASE E_PROD PASS
DB CHECK PASS: 1 cases, every one as expected
```

### Step 8

```text
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" today "D:\DELETE_ME\a_p_r_i_r\T057" > "D:/DELETE_ME/a_p_r_i_r/T057/today.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/today.txt"
```

```text
EXIT 0
  CASE O4_QA PASS
  CASE O4_PROD PASS
DB CHECK PASS: 2 cases, every one as expected
```

### Step 9

```text
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" pull "D:\DELETE_ME\a_p_r_i_r\T057" > "D:/DELETE_ME/a_p_r_i_r/T057/pull.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/pull.txt"
```

```text
EXIT 0
  SEEN: of the old folders these are left (with files that Git does not know): []
  CASE A1 PASS
  CASE A2 PASS
  CASE A3 PASS
  CASE A4 PASS
  CASE A5 PASS
DB CHECK PASS: 5 cases, every one as expected
```

### Step 10

```text
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" receive "D:\DELETE_ME\a_p_r_i_r\T057" "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" > "D:/DELETE_ME/a_p_r_i_r/T057/receive.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/receive.txt"
```

```text
EXIT 0
  CASE R1 PASS
  CASE R2 PASS
  CASE R3 PASS
  CASE R4 PASS
  CASE R5 PASS
  CASE R6 PASS
  CASE R7 PASS
  CASE R8 PASS
  CASE R9 PASS
  CASE R10 PASS
DB CHECK PASS: 10 cases, every one as expected
```

### Step 11

```text
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" links "D:\DELETE_ME\a_p_r_i_r\T057" > "D:/DELETE_ME/a_p_r_i_r/T057/links.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/links.txt"
```

```text
EXIT 0
  CASE L0 PASS
  CASE L1 PASS
  CASE L2 PASS
  CASE L3 PASS
  CASE L4 PASS
  CASE L5 PASS
  CASE L6 PASS
  CASE L7 PASS
  CASE L8 PASS
  CASE L9 PASS
  CASE L10 PASS
  CASE L11 PASS
  SEEN: the backup holds the file that lies behind the junction
  CASE L12 PASS
  CASE L13 PASS
DB CHECK PASS: 14 cases, every one as expected
```

### Step 12

```text
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" tests "D:\DELETE_ME\a_p_r_i_r\T057" > "D:/DELETE_ME/a_p_r_i_r/T057/tests.txt" 2>&1; echo "EXIT $?"; grep -E "^(####|Ran |TESTS|SKIPPED|FAIL:|ERROR:|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/tests.txt"
```

```text
EXIT 0
#### test_research_infrastructure_folders.py
Ran 26 tests in 36.740s
TESTS RUN 26; FAILURES 0; ERRORS 0; SKIPPED 0
#### test_research_installed_record.py
Ran 5 tests in 0.196s
TESTS RUN 5; FAILURES 0; ERRORS 0; SKIPPED 0
#### test_research_identity.py
Ran 25 tests in 0.338s
TESTS RUN 25; FAILURES 0; ERRORS 0; SKIPPED 0
#### test_research_release.py
Ran 69 tests in 63.595s
TESTS RUN 69; FAILURES 0; ERRORS 0; SKIPPED 0
#### test_research_db_delivery.py
Ran 44 tests in 64.133s
TESTS RUN 44; FAILURES 0; ERRORS 0; SKIPPED 0
#### test_research_tree_commands.py
Ran 24 tests in 4.315s
TESTS RUN 24; FAILURES 0; ERRORS 0; SKIPPED 0
#### test_research_command_start.py
Ran 5 tests in 0.171s
TESTS RUN 5; FAILURES 0; ERRORS 0; SKIPPED 0
#### test_research_job_under_lock.py
Ran 5 tests in 1.982s
TESTS RUN 5; FAILURES 0; ERRORS 0; SKIPPED 0
#### test_research_look_first.py
Ran 10 tests in 12.012s
TESTS RUN 10; FAILURES 0; ERRORS 0; SKIPPED 0
#### test_research_backup_exclude.py
Ran 29 tests in 23.150s
TESTS RUN 29; FAILURES 0; ERRORS 0; SKIPPED 0
#### test_research_compare_science.py
Ran 63 tests in 53.669s
TESTS RUN 63; FAILURES 0; ERRORS 0; SKIPPED 0
#### test_research_file_form.py
Ran 13 tests in 4.238s
TESTS RUN 13; FAILURES 0; ERRORS 0; SKIPPED 0
TESTS PASS: 12 of 12 test files passed
```

## Clean-up

Nothing was cleaned up, as the task file says. This task created one folder under `D:\DELETE_ME\`, `D:\DELETE_ME\a_p_r_i_r\T057`, and it was not removed. In it:

- `new software`, `old software`, `pip_cache`, `s_DEV`, `tmp`, `tmp_tests`
- `with spaces`, and in that: `backups`, `elsewhere`, `fresh_QA`, `helpers`, `transfer`, `unpacked by the helpers`, `w_DEV`, `w_PROD`, `w_QA`

## Deviations

None in steps 1 to 12: each command was run once, as written, in order.

In step 13, the runner first tried to write this report with a shell script of its own. It was refused twice before it ran (once by the shell tool's check of the script, once by the permission settings), and wrote nothing. The report was then written with the editor's file-writing tool. No command of the task file was refused.

## Observations

- Step 9's `SEEN` line: of the old folders none is left. Step 11's `SEEN` line (case L12): the backup holds the file that lies behind the junction.
- Step 12: 318 tests in the twelve files; none skipped.

## Copied from D:\DELETE_ME\a_p_r_i_r\T057\env_DEV.txt

```text
CASE E_DEV: the DEV's own two environment scripts make its Python
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\create_venv.bat"
  | [VENV] Making .venv with this Python:
  | Python 3.15.3
  | [VENV] SUCCESS: .venv made beside this file. Next: install_upgrade_dependencies_into_venv.bat
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\install_upgrade_dependencies_into_venv.bat"
  | [DEPS] Mode UPGRADE. This .venv runs:
  | Python 3.15.3
  | [DEPS] The required packages, written to requirements.txt: numpy scipy selenium threadpoolctl xlsxwriter
  | [DEPS] Upgrading pip in this .venv ...
  | Requirement already satisfied: pip in .\w_DEV\.venv\Lib\site-packages (26.3)
  | Collecting pip
  |   Downloading pip-26.3.1-py3-none-any.whl.metadata (4.6 kB)
  | Downloading pip-26.3.1-py3-none-any.whl (2.0 MB)
  |    ---------------------------------------- 2.0/2.0 MB 55.6 MB/s  0:00:00
  | Installing collected packages: pip
  |   Attempting uninstall: pip
  |     Found existing installation: pip 26.3
  |     Uninstalling pip-26.3:
  |       Successfully uninstalled pip-26.3
  | Successfully installed pip-26.3.1
  | [DEPS] Installing and upgrading the required packages and everything they use ...
  | Collecting numpy
  |   Downloading numpy-2.6.0-cp315-cp315-win_amd64.whl.metadata (6.8 kB)
  | Collecting scipy
  |   Downloading scipy-1.18.1-cp315-cp315-win_amd64.whl.metadata (61 kB)
  | Collecting selenium
  |   Downloading selenium-4.55.0-py3-none-any.whl.metadata (7.5 kB)
  | Collecting threadpoolctl
  |   Downloading threadpoolctl-3.8.0-py3-none-any.whl.metadata (29 kB)
  | Collecting xlsxwriter
  |   Downloading xlsxwriter-3.3.7-py3-none-any.whl.metadata (3.2 kB)
  | Collecting certifi>=2026.10.23 (from selenium)
  |   Downloading certifi-2026.11.20-py3-none-any.whl.metadata (2.5 kB)
  | Collecting trio<1.0,>=0.31.0 (from selenium)
  |   Downloading trio-0.35.0-py3-none-any.whl.metadata (8.5 kB)
  | Collecting trio-websocket<1.0,>=0.12.2 (from selenium)
  |   Downloading trio_websocket-0.12.2-py3-none-any.whl.metadata (5.1 kB)
  | Collecting typing_extensions<5.0,>=4.15.0 (from selenium)
  |   Downloading typing_extensions-4.16.0-py3-none-any.whl.metadata (3.3 kB)
  | Collecting urllib3<3.0,>=2.6.3 (from urllib3[socks]<3.0,>=2.6.3->selenium)
  |   Downloading urllib3-2.8.1-py3-none-any.whl.metadata (6.9 kB)
  | Collecting websocket-client<2.0,>=1.8.0 (from selenium)
  |   Downloading websocket_client-1.9.2-py3-none-any.whl.metadata (8.3 kB)
  | Collecting attrs>=23.2.0 (from trio<1.0,>=0.31.0->selenium)
  |   Downloading attrs-26.1.0-py3-none-any.whl.metadata (8.8 kB)
  | Collecting sortedcontainers (from trio<1.0,>=0.31.0->selenium)
  |   Downloading sortedcontainers-2.4.0-py2.py3-none-any.whl.metadata (10 kB)
  | Collecting idna (from trio<1.0,>=0.31.0->selenium)
  |   Downloading idna-3.22-py3-none-any.whl.metadata (7.2 kB)
  | Collecting outcome (from trio<1.0,>=0.31.0->selenium)
  |   Downloading outcome-1.3.0.post0-py2.py3-none-any.whl.metadata (2.6 kB)
  | Collecting sniffio>=1.3.0 (from trio<1.0,>=0.31.0->selenium)
  |   Downloading sniffio-1.3.1-py3-none-any.whl.metadata (3.9 kB)
  | Collecting cffi>=1.14 (from trio<1.0,>=0.31.0->selenium)
  |   Downloading cffi-2.1.1-cp315-cp315-win_amd64.whl.metadata (2.6 kB)
  | Collecting wsproto>=0.14 (from trio-websocket<1.0,>=0.12.2->selenium)
  |   Downloading wsproto-1.3.2-py3-none-any.whl.metadata (5.2 kB)
  | Collecting pysocks!=1.5.7,<2.0,>=1.5.6 (from urllib3[socks]<3.0,>=2.6.3->selenium)
  |   Downloading PySocks-1.7.1-py3-none-any.whl.metadata (13 kB)
  | Collecting pycparser (from cffi>=1.14->trio<1.0,>=0.31.0->selenium)
  |   Downloading pycparser-3.12-py3-none-any.whl.metadata (9.7 kB)
  | Collecting h11<1,>=0.16.0 (from wsproto>=0.14->trio-websocket<1.0,>=0.12.2->selenium)
  |   Downloading h11-0.16.0-py3-none-any.whl.metadata (8.3 kB)
  | Downloading numpy-2.6.0-cp315-cp315-win_amd64.whl (14.3 MB)
  |    ---------------------------------------- 14.3/14.3 MB 60.2 MB/s  0:00:00
  | Downloading scipy-1.18.1-cp315-cp315-win_amd64.whl (37.4 MB)
  |    ---------------------------------------- 37.4/37.4 MB 57.0 MB/s  0:00:00
  | Downloading selenium-4.55.0-py3-none-any.whl (12.3 MB)
  |    ---------------------------------------- 12.3/12.3 MB 59.5 MB/s  0:00:00
  | Downloading trio-0.35.0-py3-none-any.whl (513 kB)
  | Downloading trio_websocket-0.12.2-py3-none-any.whl (21 kB)
  | Downloading typing_extensions-4.16.0-py3-none-any.whl (45 kB)
  | Downloading urllib3-2.8.1-py3-none-any.whl (137 kB)
  | Downloading PySocks-1.7.1-py3-none-any.whl (16 kB)
  | Downloading websocket_client-1.9.2-py3-none-any.whl (95 kB)
  | Downloading threadpoolctl-3.8.0-py3-none-any.whl (32 kB)
  | Downloading xlsxwriter-3.3.7-py3-none-any.whl (194 kB)
  | Downloading attrs-26.1.0-py3-none-any.whl (67 kB)
  | Downloading certifi-2026.11.20-py3-none-any.whl (127 kB)
  | Downloading cffi-2.1.1-cp315-cp315-win_amd64.whl (187 kB)
  | Downloading outcome-1.3.0.post0-py2.py3-none-any.whl (10 kB)
  | Downloading sniffio-1.3.1-py3-none-any.whl (10 kB)
  | Downloading wsproto-1.3.2-py3-none-any.whl (24 kB)
  | Downloading h11-0.16.0-py3-none-any.whl (37 kB)
  | Downloading idna-3.22-py3-none-any.whl (70 kB)
  | Downloading pycparser-3.12-py3-none-any.whl (62 kB)
  | Downloading sortedcontainers-2.4.0-py2.py3-none-any.whl (29 kB)
  | Installing collected packages: sortedcontainers, xlsxwriter, websocket-client, urllib3, typing_extensions, threadpoolctl, sniffio, pysocks, pycparser, numpy, idna, h11, certifi, attrs, wsproto, scipy, outcome, cffi, trio, trio-websocket, selenium
  | 
  | Successfully installed attrs-26.1.0 certifi-2026.11.20 cffi-2.1.1 h11-0.16.0 idna-3.22 numpy-2.6.0 outcome-1.3.0.post0 pycparser-3.12 pysocks-1.7.1 scipy-1.18.1 selenium-4.55.0 sniffio-1.3.1 sortedcontainers-2.4.0 threadpoolctl-3.8.0 trio-0.35.0 trio-websocket-0.12.2 typing_extensions-4.16.0 urllib3-2.8.1 websocket-client-1.9.2 wsproto-1.3.2 xlsxwriter-3.3.7
  | [DEPS] Checking ...
  | No broken requirements found.
  | [DEPS] Record of what is installed: transitory_data\dependency_snapshots\installed_packages.txt
  | [DEPS] SUCCESS: this .venv has every required package, and they are consistent.
  exit code: 0
  CASE E_DEV PASS
DB CHECK PASS: 1 cases, every one as expected
```

## Copied from D:\DELETE_ME\a_p_r_i_r\T057\before.txt

```text
CASE O1: DEV with the old software: invented results, its job, its backup
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" invented "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV" 110
  | POWERBALL: invented results through draw 1254
  | OZLOTTO: invented results through draw 1584
  | INVENTED RESULTS WRITTEN
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\Run_Research.bat" --no-update
  | Run_Research - START
  | Started 2026-12-31 16:24:08.588.
  | When the games are finished this job makes a backup of the whole tree. Nothing is shown while it is made: with large databases in DB that takes minutes. It is not stuck.
  | RESEARCH JOB - START - 2026-12-31 16:24 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 15748
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 8332 6504)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.01 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1251).
  | POWERBALL: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: the ordinary LAST reports are being made. If earlier reports were deleted: Run_Reports.bat ALL --game POWERBALL makes every ranking report again; Run_Reports.bat ALL --workbooks --game POWERBALL makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game POWERBALL makes one draw's.
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 2.6 s (longest 1.2 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: processed target draw 1499 (results on file through 1584); so far 25 forecasts and 25 scores written
  | OZLOTTO: processed target draw 1524 (results on file through 1584); so far 50 forecasts and 50 scores written
  | OZLOTTO: processed target draw 1549 (results on file through 1584); so far 75 forecasts and 75 scores written
  | OZLOTTO: processed target draw 1574 (results on file through 1584); so far 100 forecasts and 100 scores written
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.2 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1581).
  | OZLOTTO: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: the ordinary LAST reports are being made. If earlier reports were deleted: Run_Reports.bat ALL --game OZLOTTO makes every ranking report again; Run_Reports.bat ALL --workbooks --game OZLOTTO makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game OZLOTTO makes one draw's.
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.3 s (longest 0.5 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1709; no line yet
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\DEV\DEV_3900X_20261231_162418_after_job.zip
  | RESEARCH JOB - END - 2026-12-31 16:24 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1709; no line yet
  | The job finished.
  | Run_Studies - START
  | Started 2026-12-31 16:24:23.704.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the DEV tree D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068.
  | POWERBALL: walking forward (both routes at every target; this takes about a minute).
  | POWERBALL: DONE (to draw 1254)
  | OZLOTTO: walking forward (both routes at every target; this takes about a minute).
  | OZLOTTO: DONE (to draw 1584)
  | E_68 POWERBALL through 1254. Forward test: EMPTY (no draw of it is on file yet).
  | E_68 POWERBALL through 1254. Past reading (exploratory), 7 draws: now -0.450 bits, peak 0.722 bits: the 10-bit threshold has not been reached.
  | E_68 OZLOTTO through 1584. Forward test: EMPTY (no draw of it is on file yet).
  | E_68 OZLOTTO through 1584. Past reading (exploratory), 7 draws: now -1.281 bits, peak 0.000 bits: the 10-bit threshold has not been reached.
  | E_68 study finished: every game done or left as it was.
  | STUDIES - END - every study switched on ended cleanly.
  | Started 2026-12-31 16:24:23.704; ended 2026-12-31 16:24:24.716; elapsed 000 00:00:01.012.
  | Run_Studies - END
  | Next, the results databases, where anything they are made from has changed: some minutes. Then the study AV, if it is needed.
  | DB_BUILD - START - in the DEV tree D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV: a new database of POWERBALL and of OZLOTTO, each a new file in D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\DB. No earlier database is touched. In December 2026, on the PC 3900X with 106 variants, POWERBALL took about 5 minutes and OZLOTTO about 2; both grow with the draws and the variants, and another PC may take longer.
  | Started 2026-12-31 16:24:24.869.
  | POWERBALL: 1 of 8, the stored science looked at: started 2026-12-31 16:24:25.101
  | POWERBALL: accepted through draw 1254, with 4 variants. Building DB_POWERBALL_d1254_20261231_162425122.sqlite.
  |     ended 2026-12-31 16:24:25.122; elapsed 000 00:00:00.021
  | POWERBALL: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 16:24:25.122
  |     ended 2026-12-31 16:24:25.627; elapsed 000 00:00:00.505
  | POWERBALL: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 16:24:25.627
  |     ended 2026-12-31 16:24:25.704; elapsed 000 00:00:00.078
  | POWERBALL: 4 of 8, the state of the ranking reports: started 2026-12-31 16:24:25.704
  |     ended 2026-12-31 16:24:25.712; elapsed 000 00:00:00.008
  | POWERBALL: 5 of 8, the ranking reports: started 2026-12-31 16:24:25.712
  |     ended 2026-12-31 16:24:25.742; elapsed 000 00:00:00.030
  | POWERBALL: 6 of 8, the field dictionary and the build's record: started 2026-12-31 16:24:25.742
  |     ended 2026-12-31 16:24:25.782; elapsed 000 00:00:00.040
  | POWERBALL: 7 of 8, the checks on the complete database: started 2026-12-31 16:24:25.782
  |     ended 2026-12-31 16:24:25.875; elapsed 000 00:00:00.093
  | POWERBALL: 8 of 8, the file closed, checked again and named: started 2026-12-31 16:24:25.875
  |     ended 2026-12-31 16:24:25.907; elapsed 000 00:00:00.032
  | 
  | DB_BUILD - POWERBALL - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_162425122. The tree: DEV, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV, on the PC 3900X.
  | The game: POWERBALL, through draw 1254, the last accepted draw (results version 1).
  | The database: DB_POWERBALL_d1254_20261231_162425122.sqlite, 2,572,288 bytes, in D:\DELETE_ME\a_p_r_i_r\T057\with
  |     spaces\w_DEV\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 16:24:25.101  2026-12-31 16:24:25.122  000 00:00:00.021
  |   the results, the forecasts and the scores    2026-12-31 16:24:25.122  2026-12-31 16:24:25.627  000 00:00:00.505
  |   the method figures and both OV-1 series      2026-12-31 16:24:25.627  2026-12-31 16:24:25.704  000 00:00:00.078
  |   the state of the ranking reports             2026-12-31 16:24:25.704  2026-12-31 16:24:25.712  000 00:00:00.008
  |   the ranking reports                          2026-12-31 16:24:25.712  2026-12-31 16:24:25.742  000 00:00:00.030
  |   the field dictionary and the build's record  2026-12-31 16:24:25.742  2026-12-31 16:24:25.782  000 00:00:00.040
  |   the checks on the complete database          2026-12-31 16:24:25.782  2026-12-31 16:24:25.875  000 00:00:00.093
  |   the file closed, checked again and named     2026-12-31 16:24:25.875  2026-12-31 16:24:25.907  000 00:00:00.032
  |   the whole                                    2026-12-31 16:24:25.101  2026-12-31 16:24:25.907  000 00:00:00.806
  | 
  | RANKING REPORTS LOADED: 3 files of 1 draws. Each is current by this tree's report inventory and settings (held, not
  |     pending, not stale, CSV switched on now) and agrees with the science on the counts checked. That is not proof of
  |     where a file came from: the inventory cannot show a report left behind by a reporting run that ended while a
  |     format was switched off. If that may have happened: close any open report file, complete Run_Reports.bat ALL with
  |     CSV on, then DB_BUILD.bat again.
  | RANKING REPORTS NOT LOADED: 327 files of 109 draws, of the 110 draws a report can run to. Everything else is loaded;
  |     the science is whole.
  |   POWERBALL draws 1145 to 1253 (109 draws): tracks, methods, hit rates
  |     where:  results\research\POWERBALL\reports\rankings\d<draw>\
  |     why:    none was kept: the reports were not asked for this draw
  |     so:     this database has no reported measures or rankings of that kind through those draws
  |     to fix: Run_Reports.bat ALL --game POWERBALL makes every ranking report, then DB_BUILD.bat POWERBALL
  | 
  | THE FIVE CONDITIONS OF ACCEPTANCE
  |   1. the accepted results agree with the last line of their ledger, and every draw is valid: passed.
  |   2. the science identity agrees with the files and the software and records no block, and the roster is sound:
  |       passed.
  |   3. the latest research job that covered this game finished it clearly at the accepted last draw: passed. The job log
  |       says: POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series
  |       files, 39 report files. prevailing OV-1: starts at draw 1592; no line yet
  |   4. that job records no failure that bears on this game: passed.
  |   5. the checks during and after loading: passed. (31 check queries, and SQLite's own two, on the complete database.
  |       On the closed file, opened again: SQLite's own two once more, and the file's mark, version and build row.)
  | 
  | INCLUDED: 4 variants (each has its software in this tree, supports this game and has no valid retirement file)
  |   E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   E_002/RECUR_MEAN_ALL_V1
  |   E_002/RECUR_MEAN_LAST8_V1
  |   E_002/RECUR_MEDIAN_ALL_V1
  | 
  | LEFT OUT, AND WHY: 0 (named in this report only, never in the database)
  |   none
  | 
  | SET ASIDE OR ONLY SHOWN
  |   nothing
  | 
  | WHERE E (THE DRAW A VARIANT WAS ESTABLISHED IN THIS TREE) IS NOT KNOWN
  |   nowhere: it is known for every variant
  | 
  | THE DATABASE SOFTWARE THAT BUILT IT
  |   fingerprint a2b1832987e7373f358b1d163a843e7e5ada1b704a52a4d5b7964915734f19e5 over 73 files; DEV's working files as
  |       they stand, approved or not.
  |   It fits this tree's reporting part: the reports' columns are the definition's, and each reviewed function tried gave
  |       its known answer.
  | 
  | THE SETTINGS IN FORCE
  |   while loading: foreign_keys 1, recursive_triggers 1, journal_mode off, synchronous 0; double-quoted strings refused.
  |   the closed file, opened again read-only: foreign_keys 0, recursive_triggers 0, journal_mode delete, synchronous 2.
  |       (Foreign keys and recursive triggers are settings of a connection, never of a file: the supplied tools and the
  |       shell's start-up file switch them on at every opening.)
  | 
  | THE ROWS OF EACH TABLE
  |   build                          1
  |   game                           1
  |   barrel                         2
  |   main_hit_chance                8
  |   division                       9
  |   measure                       40
  |   sort                          55
  |   event                         14
  |   results_version                1
  |   draw                         112
  |   drawn_number                 888
  |   variant                        4
  |   variant_game                   8
  |   forecast                     135
  |   forecast_number            7,425
  |   ticket_number              2,160
  |   scoring                      131
  |   ticket_result                262
  |   method_draw_figure           262
  |   report_inventory               1
  |   report_setting                58
  |   report_endpoint              112
  |   report_coverage              336
  |   track_ranking                  1
  |   track_result                   8
  |   method_ranking                 1
  |   method_result                  4
  |   hit_rate                     112
  |   ov1_series                     2
  |   ov1_lambda                    12
  |   ov1_line                     110
  |   ov1_log                      660
  |   ov1_weight                 3,850
  |   ov1_member                   131
  |   ov1_computed_in              110
  |   source_file                   14
  |   supplied_object               55
  |   dictionary                 1,231
  | 
  | Your research in an earlier database is still there, in that file. To carry it over: DB_SAVE.bat <the old database>
  |     MINE my_work.sql, then DB_QUERY.bat <this one> my_work.sql.
  | 
  | OZLOTTO: 1 of 8, the stored science looked at: started 2026-12-31 16:24:25.909
  | OZLOTTO: accepted through draw 1584, with 4 variants. Building DB_OZLOTTO_d1584_20261231_162425930.sqlite.
  |     ended 2026-12-31 16:24:25.930; elapsed 000 00:00:00.021
  | OZLOTTO: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 16:24:25.930
  |     ended 2026-12-31 16:24:26.030; elapsed 000 00:00:00.100
  | OZLOTTO: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 16:24:26.030
  |     ended 2026-12-31 16:24:26.099; elapsed 000 00:00:00.069
  | OZLOTTO: 4 of 8, the state of the ranking reports: started 2026-12-31 16:24:26.099
  |     ended 2026-12-31 16:24:26.105; elapsed 000 00:00:00.006
  | OZLOTTO: 5 of 8, the ranking reports: started 2026-12-31 16:24:26.105
  |     ended 2026-12-31 16:24:26.126; elapsed 000 00:00:00.021
  | OZLOTTO: 6 of 8, the field dictionary and the build's record: started 2026-12-31 16:24:26.126
  |     ended 2026-12-31 16:24:26.158; elapsed 000 00:00:00.032
  | OZLOTTO: 7 of 8, the checks on the complete database: started 2026-12-31 16:24:26.158
  |     ended 2026-12-31 16:24:26.242; elapsed 000 00:00:00.084
  | OZLOTTO: 8 of 8, the file closed, checked again and named: started 2026-12-31 16:24:26.242
  |     ended 2026-12-31 16:24:26.262; elapsed 000 00:00:00.020
  | 
  | DB_BUILD - OZLOTTO - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_162425930. The tree: DEV, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV, on the PC 3900X.
  | The game: OZLOTTO, through draw 1584, the last accepted draw (results version 1).
  | The database: DB_OZLOTTO_d1584_20261231_162425930.sqlite, 2,211,840 bytes, in D:\DELETE_ME\a_p_r_i_r\T057\with
  |     spaces\w_DEV\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 16:24:25.909  2026-12-31 16:24:25.930  000 00:00:00.021
  |   the results, the forecasts and the scores    2026-12-31 16:24:25.930  2026-12-31 16:24:26.030  000 00:00:00.100
  |   the method figures and both OV-1 series      2026-12-31 16:24:26.030  2026-12-31 16:24:26.099  000 00:00:00.069
  |   the state of the ranking reports             2026-12-31 16:24:26.099  2026-12-31 16:24:26.105  000 00:00:00.006
  |   the ranking reports                          2026-12-31 16:24:26.105  2026-12-31 16:24:26.126  000 00:00:00.021
  |   the field dictionary and the build's record  2026-12-31 16:24:26.126  2026-12-31 16:24:26.158  000 00:00:00.032
  |   the checks on the complete database          2026-12-31 16:24:26.158  2026-12-31 16:24:26.242  000 00:00:00.084
  |   the file closed, checked again and named     2026-12-31 16:24:26.242  2026-12-31 16:24:26.262  000 00:00:00.020
  |   the whole                                    2026-12-31 16:24:25.909  2026-12-31 16:24:26.262  000 00:00:00.353
  | 
  | RANKING REPORTS LOADED: 3 files of 1 draws. Each is current by this tree's report inventory and settings (held, not
  |     pending, not stale, CSV switched on now) and agrees with the science on the counts checked. That is not proof of
  |     where a file came from: the inventory cannot show a report left behind by a reporting run that ended while a
  |     format was switched off. If that may have happened: close any open report file, complete Run_Reports.bat ALL with
  |     CSV on, then DB_BUILD.bat again.
  | RANKING REPORTS NOT LOADED: 327 files of 109 draws, of the 110 draws a report can run to. Everything else is loaded;
  |     the science is whole.
  |   OZLOTTO draws 1475 to 1583 (109 draws): tracks, methods, hit rates
  |     where:  results\research\OZLOTTO\reports\rankings\d<draw>\
  |     why:    none was kept: the reports were not asked for this draw
  |     so:     this database has no reported measures or rankings of that kind through those draws
  |     to fix: Run_Reports.bat ALL --game OZLOTTO makes every ranking report, then DB_BUILD.bat OZLOTTO
  | 
  | THE FIVE CONDITIONS OF ACCEPTANCE
  |   1. the accepted results agree with the last line of their ledger, and every draw is valid: passed.
  |   2. the science identity agrees with the files and the software and records no block, and the roster is sound:
  |       passed.
  |   3. the latest research job that covered this game finished it clearly at the accepted last draw: passed. The job log
  |       says: OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files,
  |       32 report files. prevailing OV-1: starts at draw 1709; no line yet
  |   4. that job records no failure that bears on this game: passed.
  |   5. the checks during and after loading: passed. (31 check queries, and SQLite's own two, on the complete database.
  |       On the closed file, opened again: SQLite's own two once more, and the file's mark, version and build row.)
  | 
  | INCLUDED: 4 variants (each has its software in this tree, supports this game and has no valid retirement file)
  |   E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   E_002/RECUR_MEAN_ALL_V1
  |   E_002/RECUR_MEAN_LAST8_V1
  |   E_002/RECUR_MEDIAN_ALL_V1
  | 
  | LEFT OUT, AND WHY: 0 (named in this report only, never in the database)
  |   none
  | 
  | SET ASIDE OR ONLY SHOWN
  |   nothing
  | 
  | WHERE E (THE DRAW A VARIANT WAS ESTABLISHED IN THIS TREE) IS NOT KNOWN
  |   nowhere: it is known for every variant
  | 
  | THE DATABASE SOFTWARE THAT BUILT IT
  |   fingerprint a2b1832987e7373f358b1d163a843e7e5ada1b704a52a4d5b7964915734f19e5 over 73 files; DEV's working files as
  |       they stand, approved or not.
  |   It fits this tree's reporting part: the reports' columns are the definition's, and each reviewed function tried gave
  |       its known answer.
  | 
  | THE SETTINGS IN FORCE
  |   while loading: foreign_keys 1, recursive_triggers 1, journal_mode off, synchronous 0; double-quoted strings refused.
  |   the closed file, opened again read-only: foreign_keys 0, recursive_triggers 0, journal_mode delete, synchronous 2.
  |       (Foreign keys and recursive triggers are settings of a connection, never of a file: the supplied tools and the
  |       shell's start-up file switch them on at every opening.)
  | 
  | THE ROWS OF EACH TABLE
  |   build                          1
  |   game                           1
  |   barrel                         1
  |   main_hit_chance                8
  |   division                       7
  |   measure                       28
  |   sort                          36
  |   event                         11
  |   results_version                1
  |   draw                         112
  |   drawn_number               1,110
  |   variant                        4
  |   variant_game                   8
  |   forecast                     135
  |   forecast_number            6,345
  |   ticket_number              1,890
  |   scoring                      131
  |   ticket_result                262
  |   method_draw_figure           131
  |   report_inventory               1
  |   report_setting                39
  |   report_endpoint              112
  |   report_coverage              336
  |   track_ranking                  1
  |   track_result                   8
  |   method_ranking                 1
  |   method_result                  4
  |   hit_rate                      88
  |   ov1_series                     2
  |   ov1_lambda                    12
  |   ov1_line                     110
  |   ov1_log                      660
  |   ov1_weight                 5,170
  |   ov1_member                   131
  |   ov1_computed_in              110
  |   source_file                   14
  |   supplied_object               55
  |   dictionary                   990
  | 
  | Your research in an earlier database is still there, in that file. To carry it over: DB_SAVE.bat <the old database>
  |     MINE my_work.sql, then DB_QUERY.bat <this one> my_work.sql.
  | 
  | POWERBALL: built: DB_POWERBALL_d1254_20261231_162425122.sqlite; its report: DB_POWERBALL_d1254_20261231_162425122.build_report.txt
  | OZLOTTO: built: DB_OZLOTTO_d1584_20261231_162425930.sqlite; its report: DB_OZLOTTO_d1584_20261231_162425930.build_report.txt
  | 
  | *********************************************************************************************************************
  | *                                                                                                                   *
  | *  POWERBALL: RANKING REPORTS ARE MISSING OR INCOMPLETE IN THIS DATABASE FOR 109 OF THE 110 DRAWS THAT CAN HAVE     *
  | *      THEM.                                                                                                        *
  | *  The science is whole. Missing are only the reported measures and rankings through those draws.                   *
  | *                                                                                                                   *
  | *  WHAT TO DO:                                                                                                      *
  | *    draws 1145 to 1253 (109 draws): Run_Reports.bat ALL --game POWERBALL makes every ranking report, then          *
  | *        DB_BUILD.bat POWERBALL                                                                                     *
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV; DB_BUILD.bat is in  *
  | *      its DB folder.)                                                                                              *
  | *                                                                                                                   *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.               *
  | *                                                                                                                   *
  | *********************************************************************************************************************
  | 
  | 
  | **********************************************************************************************************************
  | *                                                                                                                    *
  | *  OZLOTTO: RANKING REPORTS ARE MISSING OR INCOMPLETE IN THIS DATABASE FOR 109 OF THE 110 DRAWS THAT CAN HAVE THEM.  *
  | *  The science is whole. Missing are only the reported measures and rankings through those draws.                    *
  | *                                                                                                                    *
  | *  WHAT TO DO:                                                                                                       *
  | *    draws 1475 to 1583 (109 draws): Run_Reports.bat ALL --game OZLOTTO makes every ranking report, then             *
  | *        DB_BUILD.bat OZLOTTO                                                                                        *
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV; DB_BUILD.bat is in   *
  | *      its DB folder.)                                                                                               *
  | *                                                                                                                    *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.                *
  | *                                                                                                                    *
  | **********************************************************************************************************************
  | 
  | Started 2026-12-31 16:24:24.869; ended 2026-12-31 16:24:26.269; elapsed 000 00:00:01.400.
  | DB_BUILD - END - every database asked for was built.
  | DB_MOVIE - START - the page that plays the draws as movies. Started 2026-12-31 16:24:26.490.
  |   POWERBALL: draws 1144 to 1254, from DB_POWERBALL_d1254_20261231_162425122.sqlite
  |   OZLOTTO: draws 1474 to 1584, from DB_OZLOTTO_d1584_20261231_162425930.sqlite
  |   Made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\DB\DB_MOVIE.html. Open it in your browser.
  | Started 2026-12-31 16:24:26.490; ended 2026-12-31 16:24:27.094; elapsed 000 00:00:00.604.
  | DB_MOVIE - END
  | AV_RUN - START - average vectors, REAL draws. Started 2026-12-31 16:24:28.895.
  | NOT DONE: DB_POWERBALL_d1254_20261231_162425122.sqlite: its last draw is 1254. What luck gives has been worked out for
  |     runs that end at any draw from 1597 to 1701; past that, Claude must first make the file
  |     chance_POWERBALL_by_length.csv longer.
  | Started 2026-12-31 16:24:28.895; ended 2026-12-31 16:24:28.912; elapsed 000 00:00:00.017.
  | AV_RUN - END - NOT DONE: see above.
  | WARNING: the databases are whole, but the study AV was not done: the lines above say why. When it is put right, run
  | AV_RUN.bat REAL in the DB\AV folder.
  | Started 2026-12-31 16:24:08.588; ended 2026-12-31 16:24:29.010; elapsed 000 00:00:20.422.
  | Run_Research - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\Backup.bat"
  | Backup - START
  | Started 2026-12-31 16:24:29.099.
  | Making a backup of this tree. Nothing is shown until it is made: with large databases in DB that takes minutes. It is not stuck.
  | Backup made of the DEV tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\DEV\DEV_3900X_20261231_162429_on_demand.zip
  | Started 2026-12-31 16:24:29.099; ended 2026-12-31 16:24:32.532; elapsed 000 00:00:03.433.
  | Backup - END
  exit code: 0
  CASE O1 PASS
CASE O2: the old software's three approvals and its release
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\Make_Installable.bat" ALL INFRA DB
  | Make_Installable - START
  | Started 2026-12-31 16:24:32.619.
  | already flagged, unchanged: E_001/FULL_HISTORY_RAW_COUNTS_V1 (fingerprint b86315c8ce9e...)
  | already flagged, unchanged: E_002/RECUR_MEAN_ALL_V1 (fingerprint 6214b45fbcab...)
  | already flagged, unchanged: E_002/RECUR_MEAN_LAST8_V1 (fingerprint 4a9cec6cb75c...)
  | already flagged, unchanged: E_002/RECUR_MEDIAN_ALL_V1 (fingerprint 6be9053a6c02...)
  | already flagged, unchanged: the infrastructure (engine 821891e4459b..., updater 643fb965d5b3..., reporting 570792214c17..., root files 79dec36b6921..., installer f091bc185ed6...)
  | already flagged, unchanged: the database software (73 files, fingerprint a2b1832987e7...)
  |   For information, nothing of it approved: the owner's own list would send now: none.
  | Done.
  | Started 2026-12-31 16:24:32.619; ended 2026-12-31 16:24:32.912; elapsed 000 00:00:00.293.
  | Make_Installable - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\Make_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer"
  | Make_Release - START
  | Started 2026-12-31 16:24:34.096.
  | MAKE RELEASE - START - 2026-12-31 16:24 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
  | Release made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\RELEASE_3900X_20261231_162434.zip
  |   parts: engine 821891e4459b..., updater 643fb965d5b3..., reporting 570792214c17..., root 79dec36b6921..., installer f091bc185ed6...
  |   methods: 4 named, 4 with their software, 0 retired in DEV
  |   DB, the project's software: 74 files, fingerprint a2b1832987e7...
  |   DB, the owner's files: none selected
  | Next: unpack it whole into a new short folder outside every tree (in that folder: tar -xf "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\RELEASE_3900X_20261231_162434.zip"), then run Install_Release.bat from the unpacked folder.
  | MAKE RELEASE - END - 2026-12-31 16:24
  | Started 2026-12-31 16:24:34.096; ended 2026-12-31 16:24:34.853; elapsed 000 00:00:00.757.
  | Make_Release - END
  exit code: 0
  CASE O2 PASS
CASE O3: the old release into two empty folders: each pauses for its settings and Python
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162434\RELEASE_3900X_20261231_162434\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 16:24:35.261.
  | The release RELEASE_3900X_20261231_162434 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:24 - the release RELEASE_3900X_20261231_162434 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | THE PRELIMINARY PLAN (the environment is not ready):
  |   source: the release RELEASE_3900X_20261231_162434 (made on 3900X at 2026-12-31 16:24:34)
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: an empty folder
  |   environment: the operation pauses after putting in only the five environment files and the two example settings files, because there is no settings file (ENVIRONMENT.ini); there is no .venv (or no .venv\Scripts\python.exe in it)
  |   The full plan cannot be shown until the environment is ready: rebuild it as the instructions will say, then run the same command again.
  | Put in: create_venv.bat, install_upgrade_dependencies_into_venv.bat, activate_venv.bat, deactivate_venv.bat, requirements.txt, ENVIRONMENT.example.ini, REPORT_SETTINGS.example.ini.
  | NOT FINISHED: paused for the environment. Do this, then run the same command again:
  |   1. Keep this tree's Scheduled Tasks off, and see that no job of it is running.
  |   2. Install Python on this PC if it is not there.
  |   3. Write D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\ENVIRONMENT.ini from ENVIRONMENT.example.ini beside it: role = QA, backup_root, pc (this PC), workers and spread for this PC (the manual, section 5).
  |   4. Delete any old D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv (nothing in it is kept).
  |   5. In D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: create_venv.bat, then install_upgrade_dependencies_into_venv.bat (the scripts just put in; no program makes, fills or deletes a .venv by itself).
  |   6. Run the same Install_Release.bat command again.
  | Started 2026-12-31 16:24:35.261; ended 2026-12-31 16:24:36.227; elapsed 000 00:00:00.966.
  | Install_Release - END
  exit code: 6
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162434\RELEASE_3900X_20261231_162434\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD"
  | Install_Release - START
  | Started 2026-12-31 16:24:36.448.
  | The release RELEASE_3900X_20261231_162434 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:24 - the release RELEASE_3900X_20261231_162434 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD (stage 1, this PC's own Python)
  | THE PRELIMINARY PLAN (the environment is not ready):
  |   source: the release RELEASE_3900X_20261231_162434 (made on 3900X at 2026-12-31 16:24:34)
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD: an empty folder
  |   environment: the operation pauses after putting in only the five environment files and the two example settings files, because there is no settings file (ENVIRONMENT.ini); there is no .venv (or no .venv\Scripts\python.exe in it)
  |   The full plan cannot be shown until the environment is ready: rebuild it as the instructions will say, then run the same command again.
  | Put in: create_venv.bat, install_upgrade_dependencies_into_venv.bat, activate_venv.bat, deactivate_venv.bat, requirements.txt, ENVIRONMENT.example.ini, REPORT_SETTINGS.example.ini.
  | NOT FINISHED: paused for the environment. Do this, then run the same command again:
  |   1. Keep this tree's Scheduled Tasks off, and see that no job of it is running.
  |   2. Install Python on this PC if it is not there.
  |   3. Write D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\ENVIRONMENT.ini from ENVIRONMENT.example.ini beside it: role = PROD, backup_root, pc (this PC), workers and spread for this PC (the manual, section 5).
  |   4. Delete any old D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\.venv (nothing in it is kept).
  |   5. In D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD: create_venv.bat, then install_upgrade_dependencies_into_venv.bat (the scripts just put in; no program makes, fills or deletes a .venv by itself).
  |   6. Run the same Install_Release.bat command again.
  | Started 2026-12-31 16:24:36.448; ended 2026-12-31 16:24:36.602; elapsed 000 00:00:00.154.
  | Install_Release - END
  exit code: 6
  CASE O3 PASS
DB CHECK PASS: 3 cases, every one as expected
```

## Copied from D:\DELETE_ME\a_p_r_i_r\T057\env_QA.txt

```text
CASE E_QA: the QA's own two environment scripts make its Python
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\create_venv.bat"
  | [VENV] Making .venv with this Python:
  | Python 3.15.3
  | [VENV] SUCCESS: .venv made beside this file. Next: install_upgrade_dependencies_into_venv.bat
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\install_upgrade_dependencies_into_venv.bat"
  | [DEPS] Mode UPGRADE. This .venv runs:
  | Python 3.15.3
  | [DEPS] The required packages, written to requirements.txt: numpy scipy selenium threadpoolctl xlsxwriter
  | [DEPS] Upgrading pip in this .venv ...
  | Requirement already satisfied: pip in .\w_QA\.venv\Lib\site-packages (26.3)
  | Collecting pip
  |   Downloading pip-26.3.1-py3-none-any.whl.metadata (4.6 kB)
  | Downloading pip-26.3.1-py3-none-any.whl (2.0 MB)
  |    ---------------------------------------- 2.0/2.0 MB 65.4 MB/s  0:00:00
  | Installing collected packages: pip
  |   Attempting uninstall: pip
  |     Found existing installation: pip 26.3
  |     Uninstalling pip-26.3:
  |       Successfully uninstalled pip-26.3
  | Successfully installed pip-26.3.1
  | [DEPS] Installing and upgrading the required packages and everything they use ...
  | Collecting numpy
  |   Downloading numpy-2.6.0-cp315-cp315-win_amd64.whl.metadata (6.8 kB)
  | Collecting scipy
  |   Downloading scipy-1.18.1-cp315-cp315-win_amd64.whl.metadata (61 kB)
  | Collecting selenium
  |   Downloading selenium-4.55.0-py3-none-any.whl.metadata (7.5 kB)
  | Collecting threadpoolctl
  |   Downloading threadpoolctl-3.8.0-py3-none-any.whl.metadata (29 kB)
  | Collecting xlsxwriter
  |   Downloading xlsxwriter-3.3.7-py3-none-any.whl.metadata (3.2 kB)
  | Collecting certifi>=2026.10.23 (from selenium)
  |   Downloading certifi-2026.11.20-py3-none-any.whl.metadata (2.5 kB)
  | Collecting trio<1.0,>=0.31.0 (from selenium)
  |   Downloading trio-0.35.0-py3-none-any.whl.metadata (8.5 kB)
  | Collecting trio-websocket<1.0,>=0.12.2 (from selenium)
  |   Downloading trio_websocket-0.12.2-py3-none-any.whl.metadata (5.1 kB)
  | Collecting typing_extensions<5.0,>=4.15.0 (from selenium)
  |   Downloading typing_extensions-4.16.0-py3-none-any.whl.metadata (3.3 kB)
  | Collecting urllib3<3.0,>=2.6.3 (from urllib3[socks]<3.0,>=2.6.3->selenium)
  |   Downloading urllib3-2.8.1-py3-none-any.whl.metadata (6.9 kB)
  | Collecting websocket-client<2.0,>=1.8.0 (from selenium)
  |   Downloading websocket_client-1.9.2-py3-none-any.whl.metadata (8.3 kB)
  | Collecting attrs>=23.2.0 (from trio<1.0,>=0.31.0->selenium)
  |   Downloading attrs-26.1.0-py3-none-any.whl.metadata (8.8 kB)
  | Collecting sortedcontainers (from trio<1.0,>=0.31.0->selenium)
  |   Downloading sortedcontainers-2.4.0-py2.py3-none-any.whl.metadata (10 kB)
  | Collecting idna (from trio<1.0,>=0.31.0->selenium)
  |   Downloading idna-3.22-py3-none-any.whl.metadata (7.2 kB)
  | Collecting outcome (from trio<1.0,>=0.31.0->selenium)
  |   Downloading outcome-1.3.0.post0-py2.py3-none-any.whl.metadata (2.6 kB)
  | Collecting sniffio>=1.3.0 (from trio<1.0,>=0.31.0->selenium)
  |   Downloading sniffio-1.3.1-py3-none-any.whl.metadata (3.9 kB)
  | Collecting cffi>=1.14 (from trio<1.0,>=0.31.0->selenium)
  |   Downloading cffi-2.1.1-cp315-cp315-win_amd64.whl.metadata (2.6 kB)
  | Collecting wsproto>=0.14 (from trio-websocket<1.0,>=0.12.2->selenium)
  |   Downloading wsproto-1.3.2-py3-none-any.whl.metadata (5.2 kB)
  | Collecting pysocks!=1.5.7,<2.0,>=1.5.6 (from urllib3[socks]<3.0,>=2.6.3->selenium)
  |   Downloading PySocks-1.7.1-py3-none-any.whl.metadata (13 kB)
  | Collecting pycparser (from cffi>=1.14->trio<1.0,>=0.31.0->selenium)
  |   Downloading pycparser-3.12-py3-none-any.whl.metadata (9.7 kB)
  | Collecting h11<1,>=0.16.0 (from wsproto>=0.14->trio-websocket<1.0,>=0.12.2->selenium)
  |   Downloading h11-0.16.0-py3-none-any.whl.metadata (8.3 kB)
  | Downloading numpy-2.6.0-cp315-cp315-win_amd64.whl (14.3 MB)
  |    ---------------------------------------- 14.3/14.3 MB 64.3 MB/s  0:00:00
  | Downloading scipy-1.18.1-cp315-cp315-win_amd64.whl (37.4 MB)
  |    ---------------------------------------- 37.4/37.4 MB 57.5 MB/s  0:00:00
  | Downloading selenium-4.55.0-py3-none-any.whl (12.3 MB)
  |    ---------------------------------------- 12.3/12.3 MB 56.8 MB/s  0:00:00
  | Downloading trio-0.35.0-py3-none-any.whl (513 kB)
  | Downloading trio_websocket-0.12.2-py3-none-any.whl (21 kB)
  | Downloading typing_extensions-4.16.0-py3-none-any.whl (45 kB)
  | Downloading urllib3-2.8.1-py3-none-any.whl (137 kB)
  | Downloading PySocks-1.7.1-py3-none-any.whl (16 kB)
  | Downloading websocket_client-1.9.2-py3-none-any.whl (95 kB)
  | Downloading threadpoolctl-3.8.0-py3-none-any.whl (32 kB)
  | Downloading xlsxwriter-3.3.7-py3-none-any.whl (194 kB)
  | Downloading attrs-26.1.0-py3-none-any.whl (67 kB)
  | Downloading certifi-2026.11.20-py3-none-any.whl (127 kB)
  | Downloading cffi-2.1.1-cp315-cp315-win_amd64.whl (187 kB)
  | Downloading outcome-1.3.0.post0-py2.py3-none-any.whl (10 kB)
  | Downloading sniffio-1.3.1-py3-none-any.whl (10 kB)
  | Downloading wsproto-1.3.2-py3-none-any.whl (24 kB)
  | Downloading h11-0.16.0-py3-none-any.whl (37 kB)
  | Downloading idna-3.22-py3-none-any.whl (70 kB)
  | Downloading pycparser-3.12-py3-none-any.whl (62 kB)
  | Downloading sortedcontainers-2.4.0-py2.py3-none-any.whl (29 kB)
  | Installing collected packages: sortedcontainers, xlsxwriter, websocket-client, urllib3, typing_extensions, threadpoolctl, sniffio, pysocks, pycparser, numpy, idna, h11, certifi, attrs, wsproto, scipy, outcome, cffi, trio, trio-websocket, selenium
  | 
  | Successfully installed attrs-26.1.0 certifi-2026.11.20 cffi-2.1.1 h11-0.16.0 idna-3.22 numpy-2.6.0 outcome-1.3.0.post0 pycparser-3.12 pysocks-1.7.1 scipy-1.18.1 selenium-4.55.0 sniffio-1.3.1 sortedcontainers-2.4.0 threadpoolctl-3.8.0 trio-0.35.0 trio-websocket-0.12.2 typing_extensions-4.16.0 urllib3-2.8.1 websocket-client-1.9.2 wsproto-1.3.2 xlsxwriter-3.3.7
  | [DEPS] Checking ...
  | No broken requirements found.
  | [DEPS] Record of what is installed: transitory_data\dependency_snapshots\installed_packages.txt
  | [DEPS] SUCCESS: this .venv has every required package, and they are consistent.
  exit code: 0
  CASE E_QA PASS
DB CHECK PASS: 1 cases, every one as expected
```

## Copied from D:\DELETE_ME\a_p_r_i_r\T057\env_PROD.txt

```text
CASE E_PROD: the PROD's own two environment scripts make its Python
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\create_venv.bat"
  | [VENV] Making .venv with this Python:
  | Python 3.15.3
  | [VENV] SUCCESS: .venv made beside this file. Next: install_upgrade_dependencies_into_venv.bat
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\install_upgrade_dependencies_into_venv.bat"
  | [DEPS] Mode UPGRADE. This .venv runs:
  | Python 3.15.3
  | [DEPS] The required packages, written to requirements.txt: numpy scipy selenium threadpoolctl xlsxwriter
  | [DEPS] Upgrading pip in this .venv ...
  | Requirement already satisfied: pip in .\w_PROD\.venv\Lib\site-packages (26.3)
  | Collecting pip
  |   Downloading pip-26.3.1-py3-none-any.whl.metadata (4.6 kB)
  | Downloading pip-26.3.1-py3-none-any.whl (2.0 MB)
  |    ---------------------------------------- 2.0/2.0 MB 71.2 MB/s  0:00:00
  | Installing collected packages: pip
  |   Attempting uninstall: pip
  |     Found existing installation: pip 26.3
  |     Uninstalling pip-26.3:
  |       Successfully uninstalled pip-26.3
  | Successfully installed pip-26.3.1
  | [DEPS] Installing and upgrading the required packages and everything they use ...
  | Collecting numpy
  |   Downloading numpy-2.6.0-cp315-cp315-win_amd64.whl.metadata (6.8 kB)
  | Collecting scipy
  |   Downloading scipy-1.18.1-cp315-cp315-win_amd64.whl.metadata (61 kB)
  | Collecting selenium
  |   Downloading selenium-4.55.0-py3-none-any.whl.metadata (7.5 kB)
  | Collecting threadpoolctl
  |   Downloading threadpoolctl-3.8.0-py3-none-any.whl.metadata (29 kB)
  | Collecting xlsxwriter
  |   Downloading xlsxwriter-3.3.7-py3-none-any.whl.metadata (3.2 kB)
  | Collecting certifi>=2026.10.23 (from selenium)
  |   Downloading certifi-2026.11.20-py3-none-any.whl.metadata (2.5 kB)
  | Collecting trio<1.0,>=0.31.0 (from selenium)
  |   Downloading trio-0.35.0-py3-none-any.whl.metadata (8.5 kB)
  | Collecting trio-websocket<1.0,>=0.12.2 (from selenium)
  |   Downloading trio_websocket-0.12.2-py3-none-any.whl.metadata (5.1 kB)
  | Collecting typing_extensions<5.0,>=4.15.0 (from selenium)
  |   Downloading typing_extensions-4.16.0-py3-none-any.whl.metadata (3.3 kB)
  | Collecting urllib3<3.0,>=2.6.3 (from urllib3[socks]<3.0,>=2.6.3->selenium)
  |   Downloading urllib3-2.8.1-py3-none-any.whl.metadata (6.9 kB)
  | Collecting websocket-client<2.0,>=1.8.0 (from selenium)
  |   Downloading websocket_client-1.9.2-py3-none-any.whl.metadata (8.3 kB)
  | Collecting attrs>=23.2.0 (from trio<1.0,>=0.31.0->selenium)
  |   Downloading attrs-26.1.0-py3-none-any.whl.metadata (8.8 kB)
  | Collecting sortedcontainers (from trio<1.0,>=0.31.0->selenium)
  |   Downloading sortedcontainers-2.4.0-py2.py3-none-any.whl.metadata (10 kB)
  | Collecting idna (from trio<1.0,>=0.31.0->selenium)
  |   Downloading idna-3.22-py3-none-any.whl.metadata (7.2 kB)
  | Collecting outcome (from trio<1.0,>=0.31.0->selenium)
  |   Downloading outcome-1.3.0.post0-py2.py3-none-any.whl.metadata (2.6 kB)
  | Collecting sniffio>=1.3.0 (from trio<1.0,>=0.31.0->selenium)
  |   Downloading sniffio-1.3.1-py3-none-any.whl.metadata (3.9 kB)
  | Collecting cffi>=1.14 (from trio<1.0,>=0.31.0->selenium)
  |   Downloading cffi-2.1.1-cp315-cp315-win_amd64.whl.metadata (2.6 kB)
  | Collecting wsproto>=0.14 (from trio-websocket<1.0,>=0.12.2->selenium)
  |   Downloading wsproto-1.3.2-py3-none-any.whl.metadata (5.2 kB)
  | Collecting pysocks!=1.5.7,<2.0,>=1.5.6 (from urllib3[socks]<3.0,>=2.6.3->selenium)
  |   Downloading PySocks-1.7.1-py3-none-any.whl.metadata (13 kB)
  | Collecting pycparser (from cffi>=1.14->trio<1.0,>=0.31.0->selenium)
  |   Downloading pycparser-3.12-py3-none-any.whl.metadata (9.7 kB)
  | Collecting h11<1,>=0.16.0 (from wsproto>=0.14->trio-websocket<1.0,>=0.12.2->selenium)
  |   Downloading h11-0.16.0-py3-none-any.whl.metadata (8.3 kB)
  | Downloading numpy-2.6.0-cp315-cp315-win_amd64.whl (14.3 MB)
  |    ---------------------------------------- 14.3/14.3 MB 59.4 MB/s  0:00:00
  | Downloading scipy-1.18.1-cp315-cp315-win_amd64.whl (37.4 MB)
  |    ---------------------------------------- 37.4/37.4 MB 56.3 MB/s  0:00:00
  | Downloading selenium-4.55.0-py3-none-any.whl (12.3 MB)
  |    ---------------------------------------- 12.3/12.3 MB 52.2 MB/s  0:00:00
  | Downloading trio-0.35.0-py3-none-any.whl (513 kB)
  | Downloading trio_websocket-0.12.2-py3-none-any.whl (21 kB)
  | Downloading typing_extensions-4.16.0-py3-none-any.whl (45 kB)
  | Downloading urllib3-2.8.1-py3-none-any.whl (137 kB)
  | Downloading PySocks-1.7.1-py3-none-any.whl (16 kB)
  | Downloading websocket_client-1.9.2-py3-none-any.whl (95 kB)
  | Downloading threadpoolctl-3.8.0-py3-none-any.whl (32 kB)
  | Downloading xlsxwriter-3.3.7-py3-none-any.whl (194 kB)
  | Downloading attrs-26.1.0-py3-none-any.whl (67 kB)
  | Downloading certifi-2026.11.20-py3-none-any.whl (127 kB)
  | Downloading cffi-2.1.1-cp315-cp315-win_amd64.whl (187 kB)
  | Downloading outcome-1.3.0.post0-py2.py3-none-any.whl (10 kB)
  | Downloading sniffio-1.3.1-py3-none-any.whl (10 kB)
  | Downloading wsproto-1.3.2-py3-none-any.whl (24 kB)
  | Downloading h11-0.16.0-py3-none-any.whl (37 kB)
  | Downloading idna-3.22-py3-none-any.whl (70 kB)
  | Downloading pycparser-3.12-py3-none-any.whl (62 kB)
  | Downloading sortedcontainers-2.4.0-py2.py3-none-any.whl (29 kB)
  | Installing collected packages: sortedcontainers, xlsxwriter, websocket-client, urllib3, typing_extensions, threadpoolctl, sniffio, pysocks, pycparser, numpy, idna, h11, certifi, attrs, wsproto, scipy, outcome, cffi, trio, trio-websocket, selenium
  | 
  | Successfully installed attrs-26.1.0 certifi-2026.11.20 cffi-2.1.1 h11-0.16.0 idna-3.22 numpy-2.6.0 outcome-1.3.0.post0 pycparser-3.12 pysocks-1.7.1 scipy-1.18.1 selenium-4.55.0 sniffio-1.3.1 sortedcontainers-2.4.0 threadpoolctl-3.8.0 trio-0.35.0 trio-websocket-0.12.2 typing_extensions-4.16.0 urllib3-2.8.1 websocket-client-1.9.2 wsproto-1.3.2 xlsxwriter-3.3.7
  | [DEPS] Checking ...
  | No broken requirements found.
  | [DEPS] Record of what is installed: transitory_data\dependency_snapshots\installed_packages.txt
  | [DEPS] SUCCESS: this .venv has every required package, and they are consistent.
  exit code: 0
  CASE E_PROD PASS
DB CHECK PASS: 1 cases, every one as expected
```

## Copied from D:\DELETE_ME\a_p_r_i_r\T057\today.txt

```text
CASE O4_QA: the QA of today: installed, invented results, its job, its backup
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162434\RELEASE_3900X_20261231_162434\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 16:26:34.017.
  | The release RELEASE_3900X_20261231_162434 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:26 - the release RELEASE_3900X_20261231_162434 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_162434 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:26 - the release RELEASE_3900X_20261231_162434 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_162434 (made on 3900X at 2026-12-31 16:24:34)
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: a fresh folder paused for its environment
  |   infrastructure: 67 files added or replaced, 0 removed. The engine differs: the tree's job makes everything again, in both games.
  |   add: E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   add: E_002/RECUR_MEAN_ALL_V1
  |   add: E_002/RECUR_MEAN_LAST8_V1
  |   add: E_002/RECUR_MEDIAN_ALL_V1
  |   DB, the project's files: 74 files from RELEASE_3900X_20261231_162434: 74 new, 0 replaced, 0 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     this tree's record of DB files does not exist yet: it is written afresh, and nothing could be told to be removed
  |   then: no job (a fresh tree): your first ordinary Run_Research.bat fetches each game's whole history.
  |   infrastructure: 67 files added or replaced, 0 removed. The engine differs: the tree's job makes everything again, in both games.
  |   add: E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   add: E_002/RECUR_MEAN_ALL_V1
  |   add: E_002/RECUR_MEAN_LAST8_V1
  |   add: E_002/RECUR_MEDIAN_ALL_V1
  |   DB, the project's files: 74 files from RELEASE_3900X_20261231_162434: 74 new, 0 replaced, 0 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     this tree's record of DB files does not exist yet: it is written afresh, and nothing could be told to be removed
  | The installed record names RELEASE_3900X_20261231_162434 and 4 method(s) the tree is authorised to hold.
  | INSTALL COMPLETED. No job: a fresh tree. Next: switch its Scheduled Tasks on when you wish, and run your first ordinary Run_Research.bat (it fetches each game's whole history; its first reports are LAST).
  | Started 2026-12-31 16:26:34.017; ended 2026-12-31 16:26:36.255; elapsed 000 00:00:02.239.
  | Install_Release - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\Run_Research.bat" --no-update
  | Run_Research - START
  | Started 2026-12-31 16:26:36.349.
  | When the games are finished this job makes a backup of the whole tree. Nothing is shown while it is made: with large databases in DB that takes minutes. It is not stuck.
  | RESEARCH JOB - START - 2026-12-31 16:26 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 23568
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 14580 24080)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: the ordinary LAST reports are being made. If earlier reports were deleted: Run_Reports.bat ALL --game POWERBALL makes every ranking report again; Run_Reports.bat ALL --workbooks --game POWERBALL makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game POWERBALL makes one draw's.
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.9 s (longest 0.9 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: processed target draw 1499 (results on file through 1584); so far 25 forecasts and 25 scores written
  | OZLOTTO: processed target draw 1524 (results on file through 1584); so far 50 forecasts and 50 scores written
  | OZLOTTO: processed target draw 1549 (results on file through 1584); so far 75 forecasts and 75 scores written
  | OZLOTTO: processed target draw 1574 (results on file through 1584); so far 100 forecasts and 100 scores written
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.2 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.7 s (longest 0.07 s, draw 1584).
  | OZLOTTO: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: the ordinary LAST reports are being made. If earlier reports were deleted: Run_Reports.bat ALL --game OZLOTTO makes every ranking report again; Run_Reports.bat ALL --workbooks --game OZLOTTO makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game OZLOTTO makes one draw's.
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.0 s (longest 0.4 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA\QA_3900X_20261231_162645_after_job.zip
  | RESEARCH JOB - END - 2026-12-31 16:26 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1585; no line yet
  | The job finished.
  | Run_Studies - START
  | Started 2026-12-31 16:26:46.812.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the QA tree D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\results\studies\E_068.
  | POWERBALL: walking forward (both routes at every target; this takes about a minute).
  | POWERBALL: DONE (to draw 1254)
  | OZLOTTO: walking forward (both routes at every target; this takes about a minute).
  | OZLOTTO: DONE (to draw 1584)
  | E_68 POWERBALL through 1254. Forward test: EMPTY (no draw of it is on file yet).
  | E_68 POWERBALL through 1254. Past reading (exploratory), 7 draws: now -0.450 bits, peak 0.722 bits: the 10-bit threshold has not been reached.
  | E_68 OZLOTTO through 1584. Forward test: EMPTY (no draw of it is on file yet).
  | E_68 OZLOTTO through 1584. Past reading (exploratory), 7 draws: now -1.281 bits, peak 0.000 bits: the 10-bit threshold has not been reached.
  | E_68 study finished: every game done or left as it was.
  | STUDIES - END - every study switched on ended cleanly.
  | Started 2026-12-31 16:26:46.812; ended 2026-12-31 16:26:47.838; elapsed 000 00:00:01.026.
  | Run_Studies - END
  | Next, the results databases, where anything they are made from has changed: some minutes. Then the study AV, if it is needed.
  | DB_BUILD - START - in the QA tree D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: a new database of POWERBALL and of OZLOTTO, each a new file in D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\DB. No earlier database is touched. In December 2026, on the PC 3900X with 106 variants, POWERBALL took about 5 minutes and OZLOTTO about 2; both grow with the draws and the variants, and another PC may take longer.
  | Started 2026-12-31 16:26:47.988.
  | POWERBALL: 1 of 8, the stored science looked at: started 2026-12-31 16:26:48.220
  | POWERBALL: accepted through draw 1254, with 4 variants. Building DB_POWERBALL_d1254_20261231_162648252.sqlite.
  |     ended 2026-12-31 16:26:48.252; elapsed 000 00:00:00.032
  | POWERBALL: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 16:26:48.252
  |     ended 2026-12-31 16:26:48.757; elapsed 000 00:00:00.505
  | POWERBALL: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 16:26:48.757
  |     ended 2026-12-31 16:26:48.836; elapsed 000 00:00:00.079
  | POWERBALL: 4 of 8, the state of the ranking reports: started 2026-12-31 16:26:48.836
  |     ended 2026-12-31 16:26:48.842; elapsed 000 00:00:00.006
  | POWERBALL: 5 of 8, the ranking reports: started 2026-12-31 16:26:48.842
  |     ended 2026-12-31 16:26:48.872; elapsed 000 00:00:00.029
  | POWERBALL: 6 of 8, the field dictionary and the build's record: started 2026-12-31 16:26:48.872
  |     ended 2026-12-31 16:26:48.911; elapsed 000 00:00:00.039
  | POWERBALL: 7 of 8, the checks on the complete database: started 2026-12-31 16:26:48.911
  |     ended 2026-12-31 16:26:49.004; elapsed 000 00:00:00.093
  | POWERBALL: 8 of 8, the file closed, checked again and named: started 2026-12-31 16:26:49.004
  |     ended 2026-12-31 16:26:49.037; elapsed 000 00:00:00.032
  | 
  | DB_BUILD - POWERBALL - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_162648252. The tree: QA, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA, on the PC 3900X.
  | The game: POWERBALL, through draw 1254, the last accepted draw (results version 1).
  | The database: DB_POWERBALL_d1254_20261231_162648252.sqlite, 2,572,288 bytes, in D:\DELETE_ME\a_p_r_i_r\T057\with
  |     spaces\w_QA\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 16:26:48.220  2026-12-31 16:26:48.252  000 00:00:00.032
  |   the results, the forecasts and the scores    2026-12-31 16:26:48.252  2026-12-31 16:26:48.757  000 00:00:00.505
  |   the method figures and both OV-1 series      2026-12-31 16:26:48.757  2026-12-31 16:26:48.836  000 00:00:00.079
  |   the state of the ranking reports             2026-12-31 16:26:48.836  2026-12-31 16:26:48.842  000 00:00:00.006
  |   the ranking reports                          2026-12-31 16:26:48.842  2026-12-31 16:26:48.872  000 00:00:00.029
  |   the field dictionary and the build's record  2026-12-31 16:26:48.872  2026-12-31 16:26:48.911  000 00:00:00.039
  |   the checks on the complete database          2026-12-31 16:26:48.911  2026-12-31 16:26:49.004  000 00:00:00.093
  |   the file closed, checked again and named     2026-12-31 16:26:49.004  2026-12-31 16:26:49.037  000 00:00:00.032
  |   the whole                                    2026-12-31 16:26:48.220  2026-12-31 16:26:49.037  000 00:00:00.817
  | 
  | RANKING REPORTS LOADED: 3 files of 1 draws. Each is current by this tree's report inventory and settings (held, not
  |     pending, not stale, CSV switched on now) and agrees with the science on the counts checked. That is not proof of
  |     where a file came from: the inventory cannot show a report left behind by a reporting run that ended while a
  |     format was switched off. If that may have happened: close any open report file, complete Run_Reports.bat ALL with
  |     CSV on, then DB_BUILD.bat again.
  | RANKING REPORTS NOT LOADED: 327 files of 109 draws, of the 110 draws a report can run to. Everything else is loaded;
  |     the science is whole.
  |   POWERBALL draws 1145 to 1253 (109 draws): tracks, methods, hit rates
  |     where:  results\research\POWERBALL\reports\rankings\d<draw>\
  |     why:    none was kept: the reports were not asked for this draw
  |     so:     this database has no reported measures or rankings of that kind through those draws
  |     to fix: Run_Reports.bat ALL --game POWERBALL makes every ranking report, then DB_BUILD.bat POWERBALL
  | 
  | THE FIVE CONDITIONS OF ACCEPTANCE
  |   1. the accepted results agree with the last line of their ledger, and every draw is valid: passed.
  |   2. the science identity agrees with the files and the software and records no block, and the roster is sound:
  |       passed.
  |   3. the latest research job that covered this game finished it clearly at the accepted last draw: passed. The job log
  |       says: POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series
  |       files, 39 report files. prevailing OV-1: starts at draw 1255; no line yet
  |   4. that job records no failure that bears on this game: passed.
  |   5. the checks during and after loading: passed. (31 check queries, and SQLite's own two, on the complete database.
  |       On the closed file, opened again: SQLite's own two once more, and the file's mark, version and build row.)
  | 
  | INCLUDED: 4 variants (each has its software in this tree, supports this game and has no valid retirement file)
  |   E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   E_002/RECUR_MEAN_ALL_V1
  |   E_002/RECUR_MEAN_LAST8_V1
  |   E_002/RECUR_MEDIAN_ALL_V1
  | 
  | LEFT OUT, AND WHY: 0 (named in this report only, never in the database)
  |   none
  | 
  | SET ASIDE OR ONLY SHOWN
  |   nothing
  | 
  | WHERE E (THE DRAW A VARIANT WAS ESTABLISHED IN THIS TREE) IS NOT KNOWN
  |   nowhere: it is known for every variant
  | 
  | THE DATABASE SOFTWARE THAT BUILT IT
  |   fingerprint a2b1832987e7373f358b1d163a843e7e5ada1b704a52a4d5b7964915734f19e5 over 73 files; installed from the
  |       release RELEASE_3900X_20261231_162434, and checked against its record.
  |   It fits this tree's reporting part: the reports' columns are the definition's, and each reviewed function tried gave
  |       its known answer.
  | 
  | THE SETTINGS IN FORCE
  |   while loading: foreign_keys 1, recursive_triggers 1, journal_mode off, synchronous 0; double-quoted strings refused.
  |   the closed file, opened again read-only: foreign_keys 0, recursive_triggers 0, journal_mode delete, synchronous 2.
  |       (Foreign keys and recursive triggers are settings of a connection, never of a file: the supplied tools and the
  |       shell's start-up file switch them on at every opening.)
  | 
  | THE ROWS OF EACH TABLE
  |   build                          1
  |   game                           1
  |   barrel                         2
  |   main_hit_chance                8
  |   division                       9
  |   measure                       40
  |   sort                          55
  |   event                         14
  |   results_version                1
  |   draw                         112
  |   drawn_number                 888
  |   variant                        4
  |   variant_game                   8
  |   forecast                     135
  |   forecast_number            7,425
  |   ticket_number              2,160
  |   scoring                      131
  |   ticket_result                262
  |   method_draw_figure           262
  |   report_inventory               1
  |   report_setting                58
  |   report_endpoint              112
  |   report_coverage              336
  |   track_ranking                  1
  |   track_result                   8
  |   method_ranking                 1
  |   method_result                  4
  |   hit_rate                     112
  |   ov1_series                     2
  |   ov1_lambda                    12
  |   ov1_line                     110
  |   ov1_log                      660
  |   ov1_weight                 3,850
  |   ov1_member                   131
  |   ov1_computed_in              110
  |   source_file                   14
  |   supplied_object               55
  |   dictionary                 1,231
  | 
  | Your research in an earlier database is still there, in that file. To carry it over: DB_SAVE.bat <the old database>
  |     MINE my_work.sql, then DB_QUERY.bat <this one> my_work.sql.
  | 
  | OZLOTTO: 1 of 8, the stored science looked at: started 2026-12-31 16:26:49.039
  | OZLOTTO: accepted through draw 1584, with 4 variants. Building DB_OZLOTTO_d1584_20261231_162649071.sqlite.
  |     ended 2026-12-31 16:26:49.071; elapsed 000 00:00:00.032
  | OZLOTTO: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 16:26:49.071
  |     ended 2026-12-31 16:26:49.172; elapsed 000 00:00:00.101
  | OZLOTTO: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 16:26:49.172
  |     ended 2026-12-31 16:26:49.241; elapsed 000 00:00:00.069
  | OZLOTTO: 4 of 8, the state of the ranking reports: started 2026-12-31 16:26:49.241
  |     ended 2026-12-31 16:26:49.247; elapsed 000 00:00:00.006
  | OZLOTTO: 5 of 8, the ranking reports: started 2026-12-31 16:26:49.247
  |     ended 2026-12-31 16:26:49.268; elapsed 000 00:00:00.022
  | OZLOTTO: 6 of 8, the field dictionary and the build's record: started 2026-12-31 16:26:49.268
  |     ended 2026-12-31 16:26:49.301; elapsed 000 00:00:00.032
  | OZLOTTO: 7 of 8, the checks on the complete database: started 2026-12-31 16:26:49.301
  |     ended 2026-12-31 16:26:49.385; elapsed 000 00:00:00.084
  | OZLOTTO: 8 of 8, the file closed, checked again and named: started 2026-12-31 16:26:49.385
  |     ended 2026-12-31 16:26:49.408; elapsed 000 00:00:00.024
  | 
  | DB_BUILD - OZLOTTO - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_162649071. The tree: QA, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA, on the PC 3900X.
  | The game: OZLOTTO, through draw 1584, the last accepted draw (results version 1).
  | The database: DB_OZLOTTO_d1584_20261231_162649071.sqlite, 2,211,840 bytes, in D:\DELETE_ME\a_p_r_i_r\T057\with
  |     spaces\w_QA\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 16:26:49.039  2026-12-31 16:26:49.071  000 00:00:00.032
  |   the results, the forecasts and the scores    2026-12-31 16:26:49.071  2026-12-31 16:26:49.172  000 00:00:00.101
  |   the method figures and both OV-1 series      2026-12-31 16:26:49.172  2026-12-31 16:26:49.241  000 00:00:00.069
  |   the state of the ranking reports             2026-12-31 16:26:49.241  2026-12-31 16:26:49.247  000 00:00:00.006
  |   the ranking reports                          2026-12-31 16:26:49.247  2026-12-31 16:26:49.268  000 00:00:00.022
  |   the field dictionary and the build's record  2026-12-31 16:26:49.268  2026-12-31 16:26:49.301  000 00:00:00.032
  |   the checks on the complete database          2026-12-31 16:26:49.301  2026-12-31 16:26:49.385  000 00:00:00.084
  |   the file closed, checked again and named     2026-12-31 16:26:49.385  2026-12-31 16:26:49.408  000 00:00:00.024
  |   the whole                                    2026-12-31 16:26:49.039  2026-12-31 16:26:49.408  000 00:00:00.370
  | 
  | RANKING REPORTS LOADED: 3 files of 1 draws. Each is current by this tree's report inventory and settings (held, not
  |     pending, not stale, CSV switched on now) and agrees with the science on the counts checked. That is not proof of
  |     where a file came from: the inventory cannot show a report left behind by a reporting run that ended while a
  |     format was switched off. If that may have happened: close any open report file, complete Run_Reports.bat ALL with
  |     CSV on, then DB_BUILD.bat again.
  | RANKING REPORTS NOT LOADED: 327 files of 109 draws, of the 110 draws a report can run to. Everything else is loaded;
  |     the science is whole.
  |   OZLOTTO draws 1475 to 1583 (109 draws): tracks, methods, hit rates
  |     where:  results\research\OZLOTTO\reports\rankings\d<draw>\
  |     why:    none was kept: the reports were not asked for this draw
  |     so:     this database has no reported measures or rankings of that kind through those draws
  |     to fix: Run_Reports.bat ALL --game OZLOTTO makes every ranking report, then DB_BUILD.bat OZLOTTO
  | 
  | THE FIVE CONDITIONS OF ACCEPTANCE
  |   1. the accepted results agree with the last line of their ledger, and every draw is valid: passed.
  |   2. the science identity agrees with the files and the software and records no block, and the roster is sound:
  |       passed.
  |   3. the latest research job that covered this game finished it clearly at the accepted last draw: passed. The job log
  |       says: OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files,
  |       32 report files. prevailing OV-1: starts at draw 1585; no line yet
  |   4. that job records no failure that bears on this game: passed.
  |   5. the checks during and after loading: passed. (31 check queries, and SQLite's own two, on the complete database.
  |       On the closed file, opened again: SQLite's own two once more, and the file's mark, version and build row.)
  | 
  | INCLUDED: 4 variants (each has its software in this tree, supports this game and has no valid retirement file)
  |   E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   E_002/RECUR_MEAN_ALL_V1
  |   E_002/RECUR_MEAN_LAST8_V1
  |   E_002/RECUR_MEDIAN_ALL_V1
  | 
  | LEFT OUT, AND WHY: 0 (named in this report only, never in the database)
  |   none
  | 
  | SET ASIDE OR ONLY SHOWN
  |   nothing
  | 
  | WHERE E (THE DRAW A VARIANT WAS ESTABLISHED IN THIS TREE) IS NOT KNOWN
  |   nowhere: it is known for every variant
  | 
  | THE DATABASE SOFTWARE THAT BUILT IT
  |   fingerprint a2b1832987e7373f358b1d163a843e7e5ada1b704a52a4d5b7964915734f19e5 over 73 files; installed from the
  |       release RELEASE_3900X_20261231_162434, and checked against its record.
  |   It fits this tree's reporting part: the reports' columns are the definition's, and each reviewed function tried gave
  |       its known answer.
  | 
  | THE SETTINGS IN FORCE
  |   while loading: foreign_keys 1, recursive_triggers 1, journal_mode off, synchronous 0; double-quoted strings refused.
  |   the closed file, opened again read-only: foreign_keys 0, recursive_triggers 0, journal_mode delete, synchronous 2.
  |       (Foreign keys and recursive triggers are settings of a connection, never of a file: the supplied tools and the
  |       shell's start-up file switch them on at every opening.)
  | 
  | THE ROWS OF EACH TABLE
  |   build                          1
  |   game                           1
  |   barrel                         1
  |   main_hit_chance                8
  |   division                       7
  |   measure                       28
  |   sort                          36
  |   event                         11
  |   results_version                1
  |   draw                         112
  |   drawn_number               1,110
  |   variant                        4
  |   variant_game                   8
  |   forecast                     135
  |   forecast_number            6,345
  |   ticket_number              1,890
  |   scoring                      131
  |   ticket_result                262
  |   method_draw_figure           131
  |   report_inventory               1
  |   report_setting                39
  |   report_endpoint              112
  |   report_coverage              336
  |   track_ranking                  1
  |   track_result                   8
  |   method_ranking                 1
  |   method_result                  4
  |   hit_rate                      88
  |   ov1_series                     2
  |   ov1_lambda                    12
  |   ov1_line                     110
  |   ov1_log                      660
  |   ov1_weight                 5,170
  |   ov1_member                   131
  |   ov1_computed_in              110
  |   source_file                   14
  |   supplied_object               55
  |   dictionary                   990
  | 
  | Your research in an earlier database is still there, in that file. To carry it over: DB_SAVE.bat <the old database>
  |     MINE my_work.sql, then DB_QUERY.bat <this one> my_work.sql.
  | 
  | POWERBALL: built: DB_POWERBALL_d1254_20261231_162648252.sqlite; its report: DB_POWERBALL_d1254_20261231_162648252.build_report.txt
  | OZLOTTO: built: DB_OZLOTTO_d1584_20261231_162649071.sqlite; its report: DB_OZLOTTO_d1584_20261231_162649071.build_report.txt
  | 
  | ********************************************************************************************************************
  | *                                                                                                                  *
  | *  POWERBALL: RANKING REPORTS ARE MISSING OR INCOMPLETE IN THIS DATABASE FOR 109 OF THE 110 DRAWS THAT CAN HAVE    *
  | *      THEM.                                                                                                       *
  | *  The science is whole. Missing are only the reported measures and rankings through those draws.                  *
  | *                                                                                                                  *
  | *  WHAT TO DO:                                                                                                     *
  | *    draws 1145 to 1253 (109 draws): Run_Reports.bat ALL --game POWERBALL makes every ranking report, then         *
  | *        DB_BUILD.bat POWERBALL                                                                                    *
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA; DB_BUILD.bat is in  *
  | *      its DB folder.)                                                                                             *
  | *                                                                                                                  *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.              *
  | *                                                                                                                  *
  | ********************************************************************************************************************
  | 
  | 
  | **********************************************************************************************************************
  | *                                                                                                                    *
  | *  OZLOTTO: RANKING REPORTS ARE MISSING OR INCOMPLETE IN THIS DATABASE FOR 109 OF THE 110 DRAWS THAT CAN HAVE THEM.  *
  | *  The science is whole. Missing are only the reported measures and rankings through those draws.                    *
  | *                                                                                                                    *
  | *  WHAT TO DO:                                                                                                       *
  | *    draws 1475 to 1583 (109 draws): Run_Reports.bat ALL --game OZLOTTO makes every ranking report, then             *
  | *        DB_BUILD.bat OZLOTTO                                                                                        *
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA; DB_BUILD.bat is in    *
  | *      its DB folder.)                                                                                               *
  | *                                                                                                                    *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.                *
  | *                                                                                                                    *
  | **********************************************************************************************************************
  | 
  | Started 2026-12-31 16:26:47.988; ended 2026-12-31 16:26:49.417; elapsed 000 00:00:01.429.
  | DB_BUILD - END - every database asked for was built.
  | DB_MOVIE - START - the page that plays the draws as movies. Started 2026-12-31 16:26:49.657.
  |   POWERBALL: draws 1144 to 1254, from DB_POWERBALL_d1254_20261231_162648252.sqlite
  |   OZLOTTO: draws 1474 to 1584, from DB_OZLOTTO_d1584_20261231_162649071.sqlite
  |   Made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\DB\DB_MOVIE.html. Open it in your browser.
  | Started 2026-12-31 16:26:49.657; ended 2026-12-31 16:26:50.255; elapsed 000 00:00:00.598.
  | DB_MOVIE - END
  | AV_RUN - START - average vectors, REAL draws. Started 2026-12-31 16:26:52.118.
  | NOT DONE: DB_POWERBALL_d1254_20261231_162648252.sqlite: its last draw is 1254. What luck gives has been worked out for
  |     runs that end at any draw from 1597 to 1701; past that, Claude must first make the file
  |     chance_POWERBALL_by_length.csv longer.
  | Started 2026-12-31 16:26:52.118; ended 2026-12-31 16:26:52.134; elapsed 000 00:00:00.016.
  | AV_RUN - END - NOT DONE: see above.
  | WARNING: the databases are whole, but the study AV was not done: the lines above say why. When it is put right, run
  | AV_RUN.bat REAL in the DB\AV folder.
  | Started 2026-12-31 16:26:36.349; ended 2026-12-31 16:26:52.235; elapsed 000 00:00:15.886.
  | Run_Research - END
  exit code: 0
  CASE O4_QA PASS
CASE O4_PROD: the PROD of today: installed, invented results, its job, its backup
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162434\RELEASE_3900X_20261231_162434\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD"
  | Install_Release - START
  | Started 2026-12-31 16:26:52.481.
  | The release RELEASE_3900X_20261231_162434 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:26 - the release RELEASE_3900X_20261231_162434 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD (stage 1, this PC's own Python)
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_162434 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:26 - the release RELEASE_3900X_20261231_162434 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_162434 (made on 3900X at 2026-12-31 16:24:34)
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD: a fresh folder paused for its environment
  |   infrastructure: 67 files added or replaced, 0 removed. The engine differs: the tree's job makes everything again, in both games.
  |   add: E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   add: E_002/RECUR_MEAN_ALL_V1
  |   add: E_002/RECUR_MEAN_LAST8_V1
  |   add: E_002/RECUR_MEDIAN_ALL_V1
  |   DB, the project's files: 74 files from RELEASE_3900X_20261231_162434: 74 new, 0 replaced, 0 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     this tree's record of DB files does not exist yet: it is written afresh, and nothing could be told to be removed
  |   then: no job (a fresh tree): your first ordinary Run_Research.bat fetches each game's whole history.
  |   infrastructure: 67 files added or replaced, 0 removed. The engine differs: the tree's job makes everything again, in both games.
  |   add: E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   add: E_002/RECUR_MEAN_ALL_V1
  |   add: E_002/RECUR_MEAN_LAST8_V1
  |   add: E_002/RECUR_MEDIAN_ALL_V1
  |   DB, the project's files: 74 files from RELEASE_3900X_20261231_162434: 74 new, 0 replaced, 0 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     this tree's record of DB files does not exist yet: it is written afresh, and nothing could be told to be removed
  | The installed record names RELEASE_3900X_20261231_162434 and 4 method(s) the tree is authorised to hold.
  | INSTALL COMPLETED. No job: a fresh tree. Next: switch its Scheduled Tasks on when you wish, and run your first ordinary Run_Research.bat (it fetches each game's whole history; its first reports are LAST).
  | Started 2026-12-31 16:26:52.481; ended 2026-12-31 16:26:54.589; elapsed 000 00:00:02.108.
  | Install_Release - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\Run_Research.bat" --no-update
  | Run_Research - START
  | Started 2026-12-31 16:26:54.683.
  | When the games are finished this job makes a backup of the whole tree. Nothing is shown while it is made: with large databases in DB that takes minutes. It is not stuck.
  | RESEARCH JOB - START - 2026-12-31 16:26 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 25400
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 6140 16188)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.01 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.005 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: the ordinary LAST reports are being made. If earlier reports were deleted: Run_Reports.bat ALL --game POWERBALL makes every ranking report again; Run_Reports.bat ALL --workbooks --game POWERBALL makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game POWERBALL makes one draw's.
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.4 s (longest 0.6 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.4 s (longest 0.4 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: processed target draw 1499 (results on file through 1584); so far 25 forecasts and 25 scores written
  | OZLOTTO: processed target draw 1524 (results on file through 1584); so far 50 forecasts and 50 scores written
  | OZLOTTO: processed target draw 1549 (results on file through 1584); so far 75 forecasts and 75 scores written
  | OZLOTTO: processed target draw 1574 (results on file through 1584); so far 100 forecasts and 100 scores written
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.2 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1584).
  | OZLOTTO: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: the ordinary LAST reports are being made. If earlier reports were deleted: Run_Reports.bat ALL --game OZLOTTO makes every ranking report again; Run_Reports.bat ALL --workbooks --game OZLOTTO makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game OZLOTTO makes one draw's.
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 0.9 s (longest 0.3 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162703_after_job.zip
  | RESEARCH JOB - END - 2026-12-31 16:27 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1585; no line yet
  | The job finished.
  | Run_Studies - START
  | Started 2026-12-31 16:27:04.722.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the PROD tree D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\results\studies\E_068.
  | POWERBALL: walking forward (both routes at every target; this takes about a minute).
  | POWERBALL: DONE (to draw 1254)
  | OZLOTTO: walking forward (both routes at every target; this takes about a minute).
  | OZLOTTO: DONE (to draw 1584)
  | E_68 POWERBALL through 1254. Forward test: EMPTY (no draw of it is on file yet).
  | E_68 POWERBALL through 1254. Past reading (exploratory), 7 draws: now -0.450 bits, peak 0.722 bits: the 10-bit threshold has not been reached.
  | E_68 OZLOTTO through 1584. Forward test: EMPTY (no draw of it is on file yet).
  | E_68 OZLOTTO through 1584. Past reading (exploratory), 7 draws: now -1.281 bits, peak 0.000 bits: the 10-bit threshold has not been reached.
  | E_68 study finished: every game done or left as it was.
  | STUDIES - END - every study switched on ended cleanly.
  | Started 2026-12-31 16:27:04.722; ended 2026-12-31 16:27:05.749; elapsed 000 00:00:01.027.
  | Run_Studies - END
  | Next, the results databases, where anything they are made from has changed: some minutes. Then the study AV, if it is needed.
  | DB_BUILD - START - in the PROD tree D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD: a new database of POWERBALL and of OZLOTTO, each a new file in D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\DB. No earlier database is touched. In December 2026, on the PC 3900X with 106 variants, POWERBALL took about 5 minutes and OZLOTTO about 2; both grow with the draws and the variants, and another PC may take longer.
  | Started 2026-12-31 16:27:05.908.
  | POWERBALL: 1 of 8, the stored science looked at: started 2026-12-31 16:27:06.162
  | POWERBALL: accepted through draw 1254, with 4 variants. Building DB_POWERBALL_d1254_20261231_162706198.sqlite.
  |     ended 2026-12-31 16:27:06.198; elapsed 000 00:00:00.036
  | POWERBALL: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 16:27:06.198
  |     ended 2026-12-31 16:27:06.718; elapsed 000 00:00:00.520
  | POWERBALL: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 16:27:06.719
  |     ended 2026-12-31 16:27:06.795; elapsed 000 00:00:00.076
  | POWERBALL: 4 of 8, the state of the ranking reports: started 2026-12-31 16:27:06.795
  |     ended 2026-12-31 16:27:06.801; elapsed 000 00:00:00.006
  | POWERBALL: 5 of 8, the ranking reports: started 2026-12-31 16:27:06.801
  |     ended 2026-12-31 16:27:06.831; elapsed 000 00:00:00.030
  | POWERBALL: 6 of 8, the field dictionary and the build's record: started 2026-12-31 16:27:06.831
  |     ended 2026-12-31 16:27:06.870; elapsed 000 00:00:00.039
  | POWERBALL: 7 of 8, the checks on the complete database: started 2026-12-31 16:27:06.870
  |     ended 2026-12-31 16:27:06.965; elapsed 000 00:00:00.095
  | POWERBALL: 8 of 8, the file closed, checked again and named: started 2026-12-31 16:27:06.965
  |     ended 2026-12-31 16:27:06.999; elapsed 000 00:00:00.034
  | 
  | DB_BUILD - POWERBALL - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_162706198. The tree: PROD, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD, on the PC
  |     3900X.
  | The game: POWERBALL, through draw 1254, the last accepted draw (results version 1).
  | The database: DB_POWERBALL_d1254_20261231_162706198.sqlite, 2,576,384 bytes, in D:\DELETE_ME\a_p_r_i_r\T057\with
  |     spaces\w_PROD\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 16:27:06.162  2026-12-31 16:27:06.198  000 00:00:00.036
  |   the results, the forecasts and the scores    2026-12-31 16:27:06.198  2026-12-31 16:27:06.718  000 00:00:00.520
  |   the method figures and both OV-1 series      2026-12-31 16:27:06.719  2026-12-31 16:27:06.795  000 00:00:00.076
  |   the state of the ranking reports             2026-12-31 16:27:06.795  2026-12-31 16:27:06.801  000 00:00:00.006
  |   the ranking reports                          2026-12-31 16:27:06.801  2026-12-31 16:27:06.831  000 00:00:00.030
  |   the field dictionary and the build's record  2026-12-31 16:27:06.831  2026-12-31 16:27:06.870  000 00:00:00.039
  |   the checks on the complete database          2026-12-31 16:27:06.870  2026-12-31 16:27:06.965  000 00:00:00.095
  |   the file closed, checked again and named     2026-12-31 16:27:06.965  2026-12-31 16:27:06.999  000 00:00:00.034
  |   the whole                                    2026-12-31 16:27:06.162  2026-12-31 16:27:06.999  000 00:00:00.837
  | 
  | RANKING REPORTS LOADED: 3 files of 1 draws. Each is current by this tree's report inventory and settings (held, not
  |     pending, not stale, CSV switched on now) and agrees with the science on the counts checked. That is not proof of
  |     where a file came from: the inventory cannot show a report left behind by a reporting run that ended while a
  |     format was switched off. If that may have happened: close any open report file, complete Run_Reports.bat ALL with
  |     CSV on, then DB_BUILD.bat again.
  | RANKING REPORTS NOT LOADED: 327 files of 109 draws, of the 110 draws a report can run to. Everything else is loaded;
  |     the science is whole.
  |   POWERBALL draws 1145 to 1253 (109 draws): tracks, methods, hit rates
  |     where:  results\research\POWERBALL\reports\rankings\d<draw>\
  |     why:    none was kept: the reports were not asked for this draw
  |     so:     this database has no reported measures or rankings of that kind through those draws
  |     to fix: Run_Reports.bat ALL --game POWERBALL makes every ranking report, then DB_BUILD.bat POWERBALL
  | 
  | THE FIVE CONDITIONS OF ACCEPTANCE
  |   1. the accepted results agree with the last line of their ledger, and every draw is valid: passed.
  |   2. the science identity agrees with the files and the software and records no block, and the roster is sound:
  |       passed.
  |   3. the latest research job that covered this game finished it clearly at the accepted last draw: passed. The job log
  |       says: POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series
  |       files, 39 report files. prevailing OV-1: starts at draw 1255; no line yet
  |   4. that job records no failure that bears on this game: passed.
  |   5. the checks during and after loading: passed. (31 check queries, and SQLite's own two, on the complete database.
  |       On the closed file, opened again: SQLite's own two once more, and the file's mark, version and build row.)
  | 
  | INCLUDED: 4 variants (each has its software in this tree, supports this game and has no valid retirement file)
  |   E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   E_002/RECUR_MEAN_ALL_V1
  |   E_002/RECUR_MEAN_LAST8_V1
  |   E_002/RECUR_MEDIAN_ALL_V1
  | 
  | LEFT OUT, AND WHY: 0 (named in this report only, never in the database)
  |   none
  | 
  | SET ASIDE OR ONLY SHOWN
  |   nothing
  | 
  | WHERE E (THE DRAW A VARIANT WAS ESTABLISHED IN THIS TREE) IS NOT KNOWN
  |   nowhere: it is known for every variant
  | 
  | THE DATABASE SOFTWARE THAT BUILT IT
  |   fingerprint a2b1832987e7373f358b1d163a843e7e5ada1b704a52a4d5b7964915734f19e5 over 73 files; installed from the
  |       release RELEASE_3900X_20261231_162434, and checked against its record.
  |   It fits this tree's reporting part: the reports' columns are the definition's, and each reviewed function tried gave
  |       its known answer.
  | 
  | THE SETTINGS IN FORCE
  |   while loading: foreign_keys 1, recursive_triggers 1, journal_mode off, synchronous 0; double-quoted strings refused.
  |   the closed file, opened again read-only: foreign_keys 0, recursive_triggers 0, journal_mode delete, synchronous 2.
  |       (Foreign keys and recursive triggers are settings of a connection, never of a file: the supplied tools and the
  |       shell's start-up file switch them on at every opening.)
  | 
  | THE ROWS OF EACH TABLE
  |   build                          1
  |   game                           1
  |   barrel                         2
  |   main_hit_chance                8
  |   division                       9
  |   measure                       40
  |   sort                          55
  |   event                         14
  |   results_version                1
  |   draw                         112
  |   drawn_number                 888
  |   variant                        4
  |   variant_game                   8
  |   forecast                     135
  |   forecast_number            7,425
  |   ticket_number              2,160
  |   scoring                      131
  |   ticket_result                262
  |   method_draw_figure           262
  |   report_inventory               1
  |   report_setting                58
  |   report_endpoint              112
  |   report_coverage              336
  |   track_ranking                  1
  |   track_result                   8
  |   method_ranking                 1
  |   method_result                  4
  |   hit_rate                     112
  |   ov1_series                     2
  |   ov1_lambda                    12
  |   ov1_line                     110
  |   ov1_log                      660
  |   ov1_weight                 3,850
  |   ov1_member                   131
  |   ov1_computed_in              110
  |   source_file                   14
  |   supplied_object               55
  |   dictionary                 1,231
  | 
  | Your research in an earlier database is still there, in that file. To carry it over: DB_SAVE.bat <the old database>
  |     MINE my_work.sql, then DB_QUERY.bat <this one> my_work.sql.
  | 
  | OZLOTTO: 1 of 8, the stored science looked at: started 2026-12-31 16:27:07.001
  | OZLOTTO: accepted through draw 1584, with 4 variants. Building DB_OZLOTTO_d1584_20261231_162707033.sqlite.
  |     ended 2026-12-31 16:27:07.033; elapsed 000 00:00:00.032
  | OZLOTTO: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 16:27:07.033
  |     ended 2026-12-31 16:27:07.132; elapsed 000 00:00:00.099
  | OZLOTTO: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 16:27:07.132
  |     ended 2026-12-31 16:27:07.198; elapsed 000 00:00:00.066
  | OZLOTTO: 4 of 8, the state of the ranking reports: started 2026-12-31 16:27:07.198
  |     ended 2026-12-31 16:27:07.204; elapsed 000 00:00:00.006
  | OZLOTTO: 5 of 8, the ranking reports: started 2026-12-31 16:27:07.204
  |     ended 2026-12-31 16:27:07.226; elapsed 000 00:00:00.021
  | OZLOTTO: 6 of 8, the field dictionary and the build's record: started 2026-12-31 16:27:07.226
  |     ended 2026-12-31 16:27:07.258; elapsed 000 00:00:00.032
  | OZLOTTO: 7 of 8, the checks on the complete database: started 2026-12-31 16:27:07.258
  |     ended 2026-12-31 16:27:07.341; elapsed 000 00:00:00.083
  | OZLOTTO: 8 of 8, the file closed, checked again and named: started 2026-12-31 16:27:07.341
  |     ended 2026-12-31 16:27:07.362; elapsed 000 00:00:00.020
  | 
  | DB_BUILD - OZLOTTO - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_162707033. The tree: PROD, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD, on the PC
  |     3900X.
  | The game: OZLOTTO, through draw 1584, the last accepted draw (results version 1).
  | The database: DB_OZLOTTO_d1584_20261231_162707033.sqlite, 2,215,936 bytes, in D:\DELETE_ME\a_p_r_i_r\T057\with
  |     spaces\w_PROD\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 16:27:07.001  2026-12-31 16:27:07.033  000 00:00:00.032
  |   the results, the forecasts and the scores    2026-12-31 16:27:07.033  2026-12-31 16:27:07.132  000 00:00:00.099
  |   the method figures and both OV-1 series      2026-12-31 16:27:07.132  2026-12-31 16:27:07.198  000 00:00:00.066
  |   the state of the ranking reports             2026-12-31 16:27:07.198  2026-12-31 16:27:07.204  000 00:00:00.006
  |   the ranking reports                          2026-12-31 16:27:07.204  2026-12-31 16:27:07.226  000 00:00:00.021
  |   the field dictionary and the build's record  2026-12-31 16:27:07.226  2026-12-31 16:27:07.258  000 00:00:00.032
  |   the checks on the complete database          2026-12-31 16:27:07.258  2026-12-31 16:27:07.341  000 00:00:00.083
  |   the file closed, checked again and named     2026-12-31 16:27:07.341  2026-12-31 16:27:07.362  000 00:00:00.020
  |   the whole                                    2026-12-31 16:27:07.001  2026-12-31 16:27:07.362  000 00:00:00.360
  | 
  | RANKING REPORTS LOADED: 3 files of 1 draws. Each is current by this tree's report inventory and settings (held, not
  |     pending, not stale, CSV switched on now) and agrees with the science on the counts checked. That is not proof of
  |     where a file came from: the inventory cannot show a report left behind by a reporting run that ended while a
  |     format was switched off. If that may have happened: close any open report file, complete Run_Reports.bat ALL with
  |     CSV on, then DB_BUILD.bat again.
  | RANKING REPORTS NOT LOADED: 327 files of 109 draws, of the 110 draws a report can run to. Everything else is loaded;
  |     the science is whole.
  |   OZLOTTO draws 1475 to 1583 (109 draws): tracks, methods, hit rates
  |     where:  results\research\OZLOTTO\reports\rankings\d<draw>\
  |     why:    none was kept: the reports were not asked for this draw
  |     so:     this database has no reported measures or rankings of that kind through those draws
  |     to fix: Run_Reports.bat ALL --game OZLOTTO makes every ranking report, then DB_BUILD.bat OZLOTTO
  | 
  | THE FIVE CONDITIONS OF ACCEPTANCE
  |   1. the accepted results agree with the last line of their ledger, and every draw is valid: passed.
  |   2. the science identity agrees with the files and the software and records no block, and the roster is sound:
  |       passed.
  |   3. the latest research job that covered this game finished it clearly at the accepted last draw: passed. The job log
  |       says: OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files,
  |       32 report files. prevailing OV-1: starts at draw 1585; no line yet
  |   4. that job records no failure that bears on this game: passed.
  |   5. the checks during and after loading: passed. (31 check queries, and SQLite's own two, on the complete database.
  |       On the closed file, opened again: SQLite's own two once more, and the file's mark, version and build row.)
  | 
  | INCLUDED: 4 variants (each has its software in this tree, supports this game and has no valid retirement file)
  |   E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   E_002/RECUR_MEAN_ALL_V1
  |   E_002/RECUR_MEAN_LAST8_V1
  |   E_002/RECUR_MEDIAN_ALL_V1
  | 
  | LEFT OUT, AND WHY: 0 (named in this report only, never in the database)
  |   none
  | 
  | SET ASIDE OR ONLY SHOWN
  |   nothing
  | 
  | WHERE E (THE DRAW A VARIANT WAS ESTABLISHED IN THIS TREE) IS NOT KNOWN
  |   nowhere: it is known for every variant
  | 
  | THE DATABASE SOFTWARE THAT BUILT IT
  |   fingerprint a2b1832987e7373f358b1d163a843e7e5ada1b704a52a4d5b7964915734f19e5 over 73 files; installed from the
  |       release RELEASE_3900X_20261231_162434, and checked against its record.
  |   It fits this tree's reporting part: the reports' columns are the definition's, and each reviewed function tried gave
  |       its known answer.
  | 
  | THE SETTINGS IN FORCE
  |   while loading: foreign_keys 1, recursive_triggers 1, journal_mode off, synchronous 0; double-quoted strings refused.
  |   the closed file, opened again read-only: foreign_keys 0, recursive_triggers 0, journal_mode delete, synchronous 2.
  |       (Foreign keys and recursive triggers are settings of a connection, never of a file: the supplied tools and the
  |       shell's start-up file switch them on at every opening.)
  | 
  | THE ROWS OF EACH TABLE
  |   build                          1
  |   game                           1
  |   barrel                         1
  |   main_hit_chance                8
  |   division                       7
  |   measure                       28
  |   sort                          36
  |   event                         11
  |   results_version                1
  |   draw                         112
  |   drawn_number               1,110
  |   variant                        4
  |   variant_game                   8
  |   forecast                     135
  |   forecast_number            6,345
  |   ticket_number              1,890
  |   scoring                      131
  |   ticket_result                262
  |   method_draw_figure           131
  |   report_inventory               1
  |   report_setting                39
  |   report_endpoint              112
  |   report_coverage              336
  |   track_ranking                  1
  |   track_result                   8
  |   method_ranking                 1
  |   method_result                  4
  |   hit_rate                      88
  |   ov1_series                     2
  |   ov1_lambda                    12
  |   ov1_line                     110
  |   ov1_log                      660
  |   ov1_weight                 5,170
  |   ov1_member                   131
  |   ov1_computed_in              110
  |   source_file                   14
  |   supplied_object               55
  |   dictionary                   990
  | 
  | Your research in an earlier database is still there, in that file. To carry it over: DB_SAVE.bat <the old database>
  |     MINE my_work.sql, then DB_QUERY.bat <this one> my_work.sql.
  | 
  | POWERBALL: built: DB_POWERBALL_d1254_20261231_162706198.sqlite; its report: DB_POWERBALL_d1254_20261231_162706198.build_report.txt
  | OZLOTTO: built: DB_OZLOTTO_d1584_20261231_162707033.sqlite; its report: DB_OZLOTTO_d1584_20261231_162707033.build_report.txt
  | 
  | **********************************************************************************************************************
  | *                                                                                                                    *
  | *  POWERBALL: RANKING REPORTS ARE MISSING OR INCOMPLETE IN THIS DATABASE FOR 109 OF THE 110 DRAWS THAT CAN HAVE      *
  | *      THEM.                                                                                                         *
  | *  The science is whole. Missing are only the reported measures and rankings through those draws.                    *
  | *                                                                                                                    *
  | *  WHAT TO DO:                                                                                                       *
  | *    draws 1145 to 1253 (109 draws): Run_Reports.bat ALL --game POWERBALL makes every ranking report, then           *
  | *        DB_BUILD.bat POWERBALL                                                                                      *
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD; DB_BUILD.bat is in  *
  | *      its DB folder.)                                                                                               *
  | *                                                                                                                    *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.                *
  | *                                                                                                                    *
  | **********************************************************************************************************************
  | 
  | 
  | **********************************************************************************************************************
  | *                                                                                                                    *
  | *  OZLOTTO: RANKING REPORTS ARE MISSING OR INCOMPLETE IN THIS DATABASE FOR 109 OF THE 110 DRAWS THAT CAN HAVE THEM.  *
  | *  The science is whole. Missing are only the reported measures and rankings through those draws.                    *
  | *                                                                                                                    *
  | *  WHAT TO DO:                                                                                                       *
  | *    draws 1475 to 1583 (109 draws): Run_Reports.bat ALL --game OZLOTTO makes every ranking report, then             *
  | *        DB_BUILD.bat OZLOTTO                                                                                        *
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD; DB_BUILD.bat is in  *
  | *      its DB folder.)                                                                                               *
  | *                                                                                                                    *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.                *
  | *                                                                                                                    *
  | **********************************************************************************************************************
  | 
  | Started 2026-12-31 16:27:05.908; ended 2026-12-31 16:27:07.368; elapsed 000 00:00:01.460.
  | DB_BUILD - END - every database asked for was built.
  | DB_MOVIE - START - the page that plays the draws as movies. Started 2026-12-31 16:27:07.582.
  |   POWERBALL: draws 1144 to 1254, from DB_POWERBALL_d1254_20261231_162706198.sqlite
  |   OZLOTTO: draws 1474 to 1584, from DB_OZLOTTO_d1584_20261231_162707033.sqlite
  |   Made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\DB\DB_MOVIE.html. Open it in your browser.
  | Started 2026-12-31 16:27:07.582; ended 2026-12-31 16:27:08.198; elapsed 000 00:00:00.616.
  | DB_MOVIE - END
  | AV_RUN - START - average vectors, REAL draws. Started 2026-12-31 16:27:10.165.
  | NOT DONE: DB_POWERBALL_d1254_20261231_162706198.sqlite: its last draw is 1254. What luck gives has been worked out for
  |     runs that end at any draw from 1597 to 1701; past that, Claude must first make the file
  |     chance_POWERBALL_by_length.csv longer.
  | Started 2026-12-31 16:27:10.165; ended 2026-12-31 16:27:10.182; elapsed 000 00:00:00.017.
  | AV_RUN - END - NOT DONE: see above.
  | WARNING: the databases are whole, but the study AV was not done: the lines above say why. When it is put right, run
  | AV_RUN.bat REAL in the DB\AV folder.
  | Started 2026-12-31 16:26:54.683; ended 2026-12-31 16:27:10.279; elapsed 000 00:00:15.596.
  | Run_Research - END
  exit code: 0
  CASE O4_PROD PASS
DB CHECK PASS: 2 cases, every one as expected
```

## Copied from D:\DELETE_ME\a_p_r_i_r\T057\pull.txt

```text
CASE A1: the new software takes the old one's place; the job makes everything again, once
  SEEN: of the old folders these are left (with files that Git does not know): []
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\Run_Research.bat" --no-update
  | Run_Research - START
  | Started 2026-12-31 16:27:21.773.
  | When the games are finished this job makes a backup of the tree. With large databases in DB that takes minutes; it says how far it has come.
  | RESEARCH JOB - START - 2026-12-31 16:27 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | REBUILD: everything, in both games (8 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 17908
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 19668 23340)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.01 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: reports held are stale: the reporting part changed; the engine changed
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.3 s (longest 0.6 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 30 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: processed target draw 1499 (results on file through 1584); so far 25 forecasts and 25 scores written
  | OZLOTTO: processed target draw 1524 (results on file through 1584); so far 50 forecasts and 50 scores written
  | OZLOTTO: processed target draw 1549 (results on file through 1584); so far 75 forecasts and 75 scores written
  | OZLOTTO: processed target draw 1574 (results on file through 1584); so far 100 forecasts and 100 scores written
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.2 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.06 s, draw 1584).
  | OZLOTTO: reports held are stale: the reporting part changed; the engine changed
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 0.9 s (longest 0.3 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 23 report files. prevailing OV-1: starts at draw 1709; no line yet
  | Making the backup of the DEV tree: 449 files, 44 MB before compression, of which 2 database(s) in DB are 5 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\DEV\DEV_3900X_20261231_162729_after_job.zip
  |     it took 3 s
  | RESEARCH JOB - END - 2026-12-31 16:27 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 30 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 23 report files. prevailing OV-1: starts at draw 1709; no line yet
  | REBUILT (said again): everything, in both games (8 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
  | The job finished.
  | Run_Studies - START
  | Started 2026-12-31 16:27:32.346.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the DEV tree D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068.
  | POWERBALL: walking forward (both routes at every target; this takes about a minute).
  | POWERBALL: REFUSED (to draw 1254): E68_STUDY_POWERBALL_to_1254.txt exists with other bytes; it is kept and nothing is written
  | OZLOTTO: walking forward (both routes at every target; this takes about a minute).
  | OZLOTTO: REFUSED (to draw 1584): E68_STUDY_OZLOTTO_to_1584.txt exists with other bytes; it is kept and nothing is written
  | E_68 POWERBALL: REFUSED; no reading this time (the reason is above and in D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068\E68_STUDY_LOG.txt).
  | E_68 OZLOTTO: REFUSED; no reading this time (the reason is above and in D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068\E68_STUDY_LOG.txt).
  | E_68 study finished: a game was refused or its continuity is uncertain; see above and the log.
  | WARNING: study E_68 did not end cleanly (exit code 3); its lines above say why.
  | STUDIES - END - not every study ended cleanly (see the WARNING line above for each one).
  | Started 2026-12-31 16:27:32.346; ended 2026-12-31 16:27:33.367; elapsed 000 00:00:01.021.
  | Run_Studies - END
  | Next, the results databases, where anything they are made from has changed: some minutes. Then the study AV, if it is needed.
  | DB_BUILD - START - in the DEV tree D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV: a new database of POWERBALL and of OZLOTTO, each a new file in D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\DB. No earlier database is touched. In December 2026, on the PC 3900X with 106 variants, POWERBALL took about 5 minutes and OZLOTTO about 2; both grow with the draws and the variants, and another PC may take longer.
  | Started 2026-12-31 16:27:33.528.
  | POWERBALL: 1 of 8, the stored science looked at: started 2026-12-31 16:27:33.859
  | POWERBALL: accepted through draw 1254, with 4 variants. Building DB_POWERBALL_d1254_20261231_162733879.sqlite.
  |     ended 2026-12-31 16:27:33.879; elapsed 000 00:00:00.021
  | POWERBALL: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 16:27:33.879
  |     ended 2026-12-31 16:27:34.376; elapsed 000 00:00:00.496
  | POWERBALL: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 16:27:34.376
  |     ended 2026-12-31 16:27:34.454; elapsed 000 00:00:00.078
  | POWERBALL: 4 of 8, the state of the ranking reports: started 2026-12-31 16:27:34.454
  |     ended 2026-12-31 16:27:34.461; elapsed 000 00:00:00.008
  | POWERBALL: 5 of 8, the ranking reports: started 2026-12-31 16:27:34.461
  |     ended 2026-12-31 16:27:34.491; elapsed 000 00:00:00.030
  | POWERBALL: 6 of 8, the field dictionary and the build's record: started 2026-12-31 16:27:34.491
  |     ended 2026-12-31 16:27:34.531; elapsed 000 00:00:00.039
  | POWERBALL: 7 of 8, the checks on the complete database: started 2026-12-31 16:27:34.531
  |     ended 2026-12-31 16:27:34.625; elapsed 000 00:00:00.094
  | POWERBALL: 8 of 8, the file closed, checked again and named: started 2026-12-31 16:27:34.625
  |     ended 2026-12-31 16:27:34.649; elapsed 000 00:00:00.024
  | 
  | DB_BUILD - POWERBALL - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_162733879. The tree: DEV, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV, on the PC 3900X.
  | The game: POWERBALL, through draw 1254, the last accepted draw (results version 1).
  | The database: DB_POWERBALL_d1254_20261231_162733879.sqlite, 2,572,288 bytes, in D:\DELETE_ME\a_p_r_i_r\T057\with
  |     spaces\w_DEV\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 16:27:33.859  2026-12-31 16:27:33.879  000 00:00:00.021
  |   the results, the forecasts and the scores    2026-12-31 16:27:33.879  2026-12-31 16:27:34.376  000 00:00:00.496
  |   the method figures and both OV-1 series      2026-12-31 16:27:34.376  2026-12-31 16:27:34.454  000 00:00:00.078
  |   the state of the ranking reports             2026-12-31 16:27:34.454  2026-12-31 16:27:34.461  000 00:00:00.008
  |   the ranking reports                          2026-12-31 16:27:34.461  2026-12-31 16:27:34.491  000 00:00:00.030
  |   the field dictionary and the build's record  2026-12-31 16:27:34.491  2026-12-31 16:27:34.531  000 00:00:00.039
  |   the checks on the complete database          2026-12-31 16:27:34.531  2026-12-31 16:27:34.625  000 00:00:00.094
  |   the file closed, checked again and named     2026-12-31 16:27:34.625  2026-12-31 16:27:34.649  000 00:00:00.024
  |   the whole                                    2026-12-31 16:27:33.859  2026-12-31 16:27:34.649  000 00:00:00.790
  | 
  | RANKING REPORTS LOADED: 3 files of 1 draws. Each is current by this tree's report inventory and settings (held, not
  |     pending, not stale, CSV switched on now) and agrees with the science on the counts checked. That is not proof of
  |     where a file came from: the inventory cannot show a report left behind by a reporting run that ended while a
  |     format was switched off. If that may have happened: close any open report file, complete Run_Reports.bat ALL with
  |     CSV on, then DB_BUILD.bat again.
  | RANKING REPORTS NOT LOADED: 327 files of 109 draws, of the 110 draws a report can run to. Everything else is loaded;
  |     the science is whole.
  |   POWERBALL draws 1145 to 1253 (109 draws): tracks, methods, hit rates
  |     where:  results\research\POWERBALL\reports\rankings\d<draw>\
  |     why:    none was kept: the reports were not asked for this draw
  |     so:     this database has no reported measures or rankings of that kind through those draws
  |     to fix: Run_Reports.bat ALL --game POWERBALL makes every ranking report, then DB_BUILD.bat POWERBALL
  | 
  | THE FIVE CONDITIONS OF ACCEPTANCE
  |   1. the accepted results agree with the last line of their ledger, and every draw is valid: passed.
  |   2. the science identity agrees with the files and the software and records no block, and the roster is sound:
  |       passed.
  |   3. the latest research job that covered this game finished it clearly at the accepted last draw: passed. The job log
  |       says: POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series
  |       files, 30 report files. prevailing OV-1: starts at draw 1592; no line yet
  |   4. that job records no failure that bears on this game: passed.
  |   5. the checks during and after loading: passed. (31 check queries, and SQLite's own two, on the complete database.
  |       On the closed file, opened again: SQLite's own two once more, and the file's mark, version and build row.)
  | 
  | INCLUDED: 4 variants (each has its software in this tree, supports this game and has no valid retirement file)
  |   E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   E_002/RECUR_MEAN_ALL_V1
  |   E_002/RECUR_MEAN_LAST8_V1
  |   E_002/RECUR_MEDIAN_ALL_V1
  | 
  | LEFT OUT, AND WHY: 0 (named in this report only, never in the database)
  |   none
  | 
  | SET ASIDE OR ONLY SHOWN
  |   nothing
  | 
  | WHERE E (THE DRAW A VARIANT WAS ESTABLISHED IN THIS TREE) IS NOT KNOWN
  |   nowhere: it is known for every variant
  | 
  | THE DATABASE SOFTWARE THAT BUILT IT
  |   fingerprint 0af1d4bfc628b70d256e31df75942e8b3ece38c1d23be954d19a244c4c5382db over 72 files; DEV's working files as
  |       they stand, approved or not.
  |   It fits this tree's reporting part: the reports' columns are the definition's, and each reviewed function tried gave
  |       its known answer.
  | 
  | THE SETTINGS IN FORCE
  |   while loading: foreign_keys 1, recursive_triggers 1, journal_mode off, synchronous 0; double-quoted strings refused.
  |   the closed file, opened again read-only: foreign_keys 0, recursive_triggers 0, journal_mode delete, synchronous 2.
  |       (Foreign keys and recursive triggers are settings of a connection, never of a file: the supplied tools and the
  |       shell's start-up file switch them on at every opening.)
  | 
  | THE ROWS OF EACH TABLE
  |   build                          1
  |   game                           1
  |   barrel                         2
  |   main_hit_chance                8
  |   division                       9
  |   measure                       40
  |   sort                          55
  |   event                         14
  |   results_version                1
  |   draw                         112
  |   drawn_number                 888
  |   variant                        4
  |   variant_game                   8
  |   forecast                     135
  |   forecast_number            7,425
  |   ticket_number              2,160
  |   scoring                      131
  |   ticket_result                262
  |   method_draw_figure           262
  |   report_inventory               1
  |   report_setting                58
  |   report_endpoint              112
  |   report_coverage              336
  |   track_ranking                  1
  |   track_result                   8
  |   method_ranking                 1
  |   method_result                  4
  |   hit_rate                     112
  |   ov1_series                     2
  |   ov1_lambda                    12
  |   ov1_line                     110
  |   ov1_log                      660
  |   ov1_weight                 3,850
  |   ov1_member                   131
  |   ov1_computed_in              110
  |   source_file                   14
  |   supplied_object               55
  |   dictionary                 1,231
  | 
  | Your research in an earlier database is still there, in that file. To carry it over: DB_SAVE.bat <the old database>
  |     MINE my_work.sql, then DB_QUERY.bat <this one> my_work.sql.
  | 
  | OZLOTTO: 1 of 8, the stored science looked at: started 2026-12-31 16:27:34.651
  | OZLOTTO: accepted through draw 1584, with 4 variants. Building DB_OZLOTTO_d1584_20261231_162734672.sqlite.
  |     ended 2026-12-31 16:27:34.672; elapsed 000 00:00:00.021
  | OZLOTTO: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 16:27:34.672
  |     ended 2026-12-31 16:27:34.774; elapsed 000 00:00:00.102
  | OZLOTTO: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 16:27:34.774
  |     ended 2026-12-31 16:27:34.843; elapsed 000 00:00:00.069
  | OZLOTTO: 4 of 8, the state of the ranking reports: started 2026-12-31 16:27:34.843
  |     ended 2026-12-31 16:27:34.848; elapsed 000 00:00:00.006
  | OZLOTTO: 5 of 8, the ranking reports: started 2026-12-31 16:27:34.848
  |     ended 2026-12-31 16:27:34.870; elapsed 000 00:00:00.021
  | OZLOTTO: 6 of 8, the field dictionary and the build's record: started 2026-12-31 16:27:34.870
  |     ended 2026-12-31 16:27:34.901; elapsed 000 00:00:00.031
  | OZLOTTO: 7 of 8, the checks on the complete database: started 2026-12-31 16:27:34.901
  |     ended 2026-12-31 16:27:34.985; elapsed 000 00:00:00.084
  | OZLOTTO: 8 of 8, the file closed, checked again and named: started 2026-12-31 16:27:34.985
  |     ended 2026-12-31 16:27:35.008; elapsed 000 00:00:00.023
  | 
  | DB_BUILD - OZLOTTO - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_162734672. The tree: DEV, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV, on the PC 3900X.
  | The game: OZLOTTO, through draw 1584, the last accepted draw (results version 1).
  | The database: DB_OZLOTTO_d1584_20261231_162734672.sqlite, 2,211,840 bytes, in D:\DELETE_ME\a_p_r_i_r\T057\with
  |     spaces\w_DEV\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 16:27:34.651  2026-12-31 16:27:34.672  000 00:00:00.021
  |   the results, the forecasts and the scores    2026-12-31 16:27:34.672  2026-12-31 16:27:34.774  000 00:00:00.102
  |   the method figures and both OV-1 series      2026-12-31 16:27:34.774  2026-12-31 16:27:34.843  000 00:00:00.069
  |   the state of the ranking reports             2026-12-31 16:27:34.843  2026-12-31 16:27:34.848  000 00:00:00.006
  |   the ranking reports                          2026-12-31 16:27:34.848  2026-12-31 16:27:34.870  000 00:00:00.021
  |   the field dictionary and the build's record  2026-12-31 16:27:34.870  2026-12-31 16:27:34.901  000 00:00:00.031
  |   the checks on the complete database          2026-12-31 16:27:34.901  2026-12-31 16:27:34.985  000 00:00:00.084
  |   the file closed, checked again and named     2026-12-31 16:27:34.985  2026-12-31 16:27:35.008  000 00:00:00.023
  |   the whole                                    2026-12-31 16:27:34.651  2026-12-31 16:27:35.008  000 00:00:00.357
  | 
  | RANKING REPORTS LOADED: 3 files of 1 draws. Each is current by this tree's report inventory and settings (held, not
  |     pending, not stale, CSV switched on now) and agrees with the science on the counts checked. That is not proof of
  |     where a file came from: the inventory cannot show a report left behind by a reporting run that ended while a
  |     format was switched off. If that may have happened: close any open report file, complete Run_Reports.bat ALL with
  |     CSV on, then DB_BUILD.bat again.
  | RANKING REPORTS NOT LOADED: 327 files of 109 draws, of the 110 draws a report can run to. Everything else is loaded;
  |     the science is whole.
  |   OZLOTTO draws 1475 to 1583 (109 draws): tracks, methods, hit rates
  |     where:  results\research\OZLOTTO\reports\rankings\d<draw>\
  |     why:    none was kept: the reports were not asked for this draw
  |     so:     this database has no reported measures or rankings of that kind through those draws
  |     to fix: Run_Reports.bat ALL --game OZLOTTO makes every ranking report, then DB_BUILD.bat OZLOTTO
  | 
  | THE FIVE CONDITIONS OF ACCEPTANCE
  |   1. the accepted results agree with the last line of their ledger, and every draw is valid: passed.
  |   2. the science identity agrees with the files and the software and records no block, and the roster is sound:
  |       passed.
  |   3. the latest research job that covered this game finished it clearly at the accepted last draw: passed. The job log
  |       says: OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files,
  |       23 report files. prevailing OV-1: starts at draw 1709; no line yet
  |   4. that job records no failure that bears on this game: passed.
  |   5. the checks during and after loading: passed. (31 check queries, and SQLite's own two, on the complete database.
  |       On the closed file, opened again: SQLite's own two once more, and the file's mark, version and build row.)
  | 
  | INCLUDED: 4 variants (each has its software in this tree, supports this game and has no valid retirement file)
  |   E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   E_002/RECUR_MEAN_ALL_V1
  |   E_002/RECUR_MEAN_LAST8_V1
  |   E_002/RECUR_MEDIAN_ALL_V1
  | 
  | LEFT OUT, AND WHY: 0 (named in this report only, never in the database)
  |   none
  | 
  | SET ASIDE OR ONLY SHOWN
  |   nothing
  | 
  | WHERE E (THE DRAW A VARIANT WAS ESTABLISHED IN THIS TREE) IS NOT KNOWN
  |   nowhere: it is known for every variant
  | 
  | THE DATABASE SOFTWARE THAT BUILT IT
  |   fingerprint 0af1d4bfc628b70d256e31df75942e8b3ece38c1d23be954d19a244c4c5382db over 72 files; DEV's working files as
  |       they stand, approved or not.
  |   It fits this tree's reporting part: the reports' columns are the definition's, and each reviewed function tried gave
  |       its known answer.
  | 
  | THE SETTINGS IN FORCE
  |   while loading: foreign_keys 1, recursive_triggers 1, journal_mode off, synchronous 0; double-quoted strings refused.
  |   the closed file, opened again read-only: foreign_keys 0, recursive_triggers 0, journal_mode delete, synchronous 2.
  |       (Foreign keys and recursive triggers are settings of a connection, never of a file: the supplied tools and the
  |       shell's start-up file switch them on at every opening.)
  | 
  | THE ROWS OF EACH TABLE
  |   build                          1
  |   game                           1
  |   barrel                         1
  |   main_hit_chance                8
  |   division                       7
  |   measure                       28
  |   sort                          36
  |   event                         11
  |   results_version                1
  |   draw                         112
  |   drawn_number               1,110
  |   variant                        4
  |   variant_game                   8
  |   forecast                     135
  |   forecast_number            6,345
  |   ticket_number              1,890
  |   scoring                      131
  |   ticket_result                262
  |   method_draw_figure           131
  |   report_inventory               1
  |   report_setting                39
  |   report_endpoint              112
  |   report_coverage              336
  |   track_ranking                  1
  |   track_result                   8
  |   method_ranking                 1
  |   method_result                  4
  |   hit_rate                      88
  |   ov1_series                     2
  |   ov1_lambda                    12
  |   ov1_line                     110
  |   ov1_log                      660
  |   ov1_weight                 5,170
  |   ov1_member                   131
  |   ov1_computed_in              110
  |   source_file                   14
  |   supplied_object               55
  |   dictionary                   990
  | 
  | Your research in an earlier database is still there, in that file. To carry it over: DB_SAVE.bat <the old database>
  |     MINE my_work.sql, then DB_QUERY.bat <this one> my_work.sql.
  | 
  | POWERBALL: built: DB_POWERBALL_d1254_20261231_162733879.sqlite; its report: DB_POWERBALL_d1254_20261231_162733879.build_report.txt
  | OZLOTTO: built: DB_OZLOTTO_d1584_20261231_162734672.sqlite; its report: DB_OZLOTTO_d1584_20261231_162734672.build_report.txt
  | 
  | *********************************************************************************************************************
  | *                                                                                                                   *
  | *  POWERBALL: RANKING REPORTS ARE MISSING OR INCOMPLETE IN THIS DATABASE FOR 109 OF THE 110 DRAWS THAT CAN HAVE     *
  | *      THEM.                                                                                                        *
  | *  The science is whole. Missing are only the reported measures and rankings through those draws.                   *
  | *                                                                                                                   *
  | *  WHAT TO DO:                                                                                                      *
  | *    draws 1145 to 1253 (109 draws): Run_Reports.bat ALL --game POWERBALL makes every ranking report, then          *
  | *        DB_BUILD.bat POWERBALL                                                                                     *
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV; DB_BUILD.bat is in  *
  | *      its DB folder.)                                                                                              *
  | *                                                                                                                   *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.               *
  | *                                                                                                                   *
  | *********************************************************************************************************************
  | 
  | 
  | **********************************************************************************************************************
  | *                                                                                                                    *
  | *  OZLOTTO: RANKING REPORTS ARE MISSING OR INCOMPLETE IN THIS DATABASE FOR 109 OF THE 110 DRAWS THAT CAN HAVE THEM.  *
  | *  The science is whole. Missing are only the reported measures and rankings through those draws.                    *
  | *                                                                                                                    *
  | *  WHAT TO DO:                                                                                                       *
  | *    draws 1475 to 1583 (109 draws): Run_Reports.bat ALL --game OZLOTTO makes every ranking report, then             *
  | *        DB_BUILD.bat OZLOTTO                                                                                        *
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV; DB_BUILD.bat is in   *
  | *      its DB folder.)                                                                                               *
  | *                                                                                                                    *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.                *
  | *                                                                                                                    *
  | **********************************************************************************************************************
  | 
  | Started 2026-12-31 16:27:33.528; ended 2026-12-31 16:27:35.015; elapsed 000 00:00:01.487.
  | DB_BUILD - END - every database asked for was built.
  | DB_MOVIE - START - the page that plays the draws as movies. Started 2026-12-31 16:27:35.242.
  |   POWERBALL: draws 1144 to 1254, from DB_POWERBALL_d1254_20261231_162733879.sqlite
  |   OZLOTTO: draws 1474 to 1584, from DB_OZLOTTO_d1584_20261231_162734672.sqlite
  |   Made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\DB\DB_MOVIE.html. Open it in your browser.
  | Started 2026-12-31 16:27:35.242; ended 2026-12-31 16:27:35.882; elapsed 000 00:00:00.640.
  | DB_MOVIE - END
  | AV_RUN - START - average vectors, REAL draws. Started 2026-12-31 16:27:36.680.
  | NOT DONE: DB_POWERBALL_d1254_20261231_162733879.sqlite: its last draw is 1254. What luck gives has been worked out for
  |     runs that end at any draw from 1597 to 1701; past that, Claude must first make the file
  |     chance_POWERBALL_by_length.csv longer.
  | Started 2026-12-31 16:27:36.680; ended 2026-12-31 16:27:36.695; elapsed 000 00:00:00.015.
  | AV_RUN - END - NOT DONE: see above.
  | WARNING: the databases are whole, but the study AV was not done: the lines above say why. When it is put right, run
  | AV_RUN.bat REAL in the DB\AV folder.
  | Started 2026-12-31 16:27:21.773; ended 2026-12-31 16:27:36.795; elapsed 000 00:00:15.022.
  | Run_Research - END
  exit code: 0
  CASE A1 PASS
CASE A2: the project's own proof, against the backup made before: SAME
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\.venv\Scripts\python.exe" -I -B "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\infrastructure\deploy\compare_science_with_backup.py" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\DEV\DEV_3900X_20261231_162429_on_demand.zip"
  | COMPARE SCIENCE WITH BACKUP - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV - the backup D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\DEV\DEV_3900X_20261231_162429_on_demand.zip
  | Read-only: nothing is written. Every field of every record is compared exactly, by type as well as value, except these, each only as its rule says:
  |   TIME: envelope.time of forecasts and scores: any value. Why: the clock time at which the line was computed: a line made again is made later. Nothing reads it.
  |   COMPUTED_IN: envelope.computed_in of forecasts and scores: may become this tree's own role, folder and PC. Why: which tree and PC computed the line: a line made again is computed in this tree, on this PC (the PC was added by the integrated design, S3 v0.5, RAT-163; nothing else about the line may differ). A line the backup has from another tree (after Copy_From_PROD data DEV) may become this tree's, never another's.
  |   RESULTS_FILE: envelope.results_version and envelope.results_sha256 of forecasts and scores: may change from a version the game's version ledger records to the version on file now, never to another. Why: which version of the accepted results file the line was computed with: a line made again is computed with the file as it is now, which is the same file in the backup and the tree (checked first). What a method was given is in its forecast's content (permitted_view_digest, a digest of exactly the earlier draws it saw), and what was scored is in its score's content (the numbers drawn): both are compared exactly, so a change to any draw a line depends on still shows.
  |   MADE_LATER: envelope.target_result_on_file of forecasts: may change from false to true, never back, and only for a draw whose result is on file now. Why: whether the draw's result was on file when the forecast was made: a forecast made again for a draw whose result has since arrived is made with the result on file. It is bookkeeping about the tree's files, not part of the forecast; the forecast's content, which is all the method computed, is compared.
  |   AUDIT_SPLIT: audit of prevailing OV-1 series and OV-1 series over all: whole counts, none negative, with the same total; counts may move from before the result to after it, and to this tree's role, never back. Why: an OV-1 line's audit counts its counted forecasts by MADE_LATER and COMPUTED_IN: it moves only as they do. The number counted, and the line's whole content, are compared exactly.
  | The engine the stored results were made with: in the backup 821891e4459b...; in the tree ea1f36c533b7....
  | The Python and packages the last research job recorded (records/JOB_LOG.jsonl; no part of the result): the same in the backup and the tree: Python 3.15.3; PySocks 1.7.1; attrs 26.1.0; certifi 2026.11.20; cffi 2.1.1; h11 0.16.0; idna 3.22; numpy 2.6.0; outcome 1.3.0.post0; pip 26.3.1; pycparser 3.12; scipy 1.18.1; selenium 4.55.0; sniffio 1.3.1; sortedcontainers 2.4.0; threadpoolctl 3.8.0; trio 0.35.0; trio-websocket 0.12.2; typing_extensions 4.16.0; urllib3 2.8.1; websocket-client 1.9.2; wsproto 1.3.2; xlsxwriter 3.3.7.
  | METHODS: 4 in the backup and 4 in the tree; the establishment (IN_PLACE_SINCE) and retirement (I_AM_RETIRED) files of the 4 in both compared byte for byte; missing 0, unexpected 0, changed 0
  | POWERBALL: the accepted results are the same file in both (version 1, through draw 1254; the version ledger records 1).
  | POWERBALL: forecasts: 4 lists, 135 lines in the backup and 135 in the tree; allowed differences used: TIME 135; missing 0, unexpected 0, changed 0
  | POWERBALL: scores: 4 lists, 131 lines in the backup and 131 in the tree; allowed differences used: TIME 131; missing 0, unexpected 0, changed 0
  | POWERBALL: prevailing OV-1 series: 1 lists, 0 lines in the backup and 0 in the tree; allowed differences used: none; missing 0, unexpected 0, changed 0
  | POWERBALL: OV-1 series over all: 1 lists, 110 lines in the backup and 110 in the tree; allowed differences used: none; missing 0, unexpected 0, changed 0
  | OZLOTTO: the accepted results are the same file in both (version 1, through draw 1584; the version ledger records 1).
  | OZLOTTO: forecasts: 4 lists, 135 lines in the backup and 135 in the tree; allowed differences used: TIME 135; missing 0, unexpected 0, changed 0
  | OZLOTTO: scores: 4 lists, 131 lines in the backup and 131 in the tree; allowed differences used: TIME 131; missing 0, unexpected 0, changed 0
  | OZLOTTO: prevailing OV-1 series: 1 lists, 0 lines in the backup and 0 in the tree; allowed differences used: none; missing 0, unexpected 0, changed 0
  | OZLOTTO: OV-1 series over all: 1 lists, 110 lines in the backup and 110 in the tree; allowed differences used: none; missing 0, unexpected 0, changed 0
  | RESULT: SAME: the methods, each one's establishment and retirement, and every forecast, score and OV-1 line of the tree are the same as in the backup, but for the allowed differences listed above.
  exit code: 0
  CASE A2 PASS
CASE A3: the next job writes nothing; nor does the one after a change in infrastructure\shared
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\Run_Research.bat" --no-update
  | Run_Research - START
  | Started 2026-12-31 16:27:37.561.
  | When the games are finished this job makes a backup of the tree. With large databases in DB that takes minutes; it says how far it has come.
  | RESEARCH JOB - START - 2026-12-31 16:27 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 19600
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 12676 16836)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.7 s (longest 0.05 s, draw 1579).
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1709; no line yet
  | Making the backup of the DEV tree: 453 files, 49 MB before compression, of which 4 database(s) in DB are 9 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\DEV\DEV_3900X_20261231_162741_after_job.zip
  |     it took 1 s
  | RESEARCH JOB - END - 2026-12-31 16:27 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1709; no line yet
  | The job finished.
  | Run_Studies - START
  | Started 2026-12-31 16:27:42.523.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the DEV tree D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068.
  | POWERBALL: walking forward (both routes at every target; this takes about a minute).
  | POWERBALL: REFUSED (to draw 1254): E68_STUDY_POWERBALL_to_1254.txt exists with other bytes; it is kept and nothing is written
  | OZLOTTO: walking forward (both routes at every target; this takes about a minute).
  | OZLOTTO: REFUSED (to draw 1584): E68_STUDY_OZLOTTO_to_1584.txt exists with other bytes; it is kept and nothing is written
  | E_68 POWERBALL: REFUSED; no reading this time (the reason is above and in D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068\E68_STUDY_LOG.txt).
  | E_68 OZLOTTO: REFUSED; no reading this time (the reason is above and in D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068\E68_STUDY_LOG.txt).
  | E_68 study finished: a game was refused or its continuity is uncertain; see above and the log.
  | WARNING: study E_68 did not end cleanly (exit code 3); its lines above say why.
  | STUDIES - END - not every study ended cleanly (see the WARNING line above for each one).
  | Started 2026-12-31 16:27:42.523; ended 2026-12-31 16:27:43.561; elapsed 000 00:00:01.038.
  | Run_Studies - END
  | Next, the results databases, where anything they are made from has changed: some minutes. Then the study AV, if it is needed.
  | POWERBALL: no new database is needed: DB_POWERBALL_d1254_20261231_162733879.sqlite matches this tree in all five comparisons.
  | OZLOTTO: no new database is needed: DB_OZLOTTO_d1584_20261231_162734672.sqlite matches this tree in all five comparisons.
  | DB_BUILD - END - nothing has changed since the last build, so nothing was built.
  | DB_MOVIE - START - the page that plays the draws as movies. Started 2026-12-31 16:27:44.157.
  |   POWERBALL: draws 1144 to 1254, from DB_POWERBALL_d1254_20261231_162733879.sqlite
  |   OZLOTTO: draws 1474 to 1584, from DB_OZLOTTO_d1584_20261231_162734672.sqlite
  |   Made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\DB\DB_MOVIE.html. Open it in your browser.
  | Started 2026-12-31 16:27:44.157; ended 2026-12-31 16:27:44.765; elapsed 000 00:00:00.608.
  | DB_MOVIE - END
  | AV_RUN - START - average vectors, REAL draws. Started 2026-12-31 16:27:45.557.
  | NOT DONE: DB_POWERBALL_d1254_20261231_162733879.sqlite: its last draw is 1254. What luck gives has been worked out for
  |     runs that end at any draw from 1597 to 1701; past that, Claude must first make the file
  |     chance_POWERBALL_by_length.csv longer.
  | Started 2026-12-31 16:27:45.557; ended 2026-12-31 16:27:45.572; elapsed 000 00:00:00.015.
  | AV_RUN - END - NOT DONE: see above.
  | WARNING: the databases are whole, but the study AV was not done: the lines above say why. When it is put right, run
  | AV_RUN.bat REAL in the DB\AV folder.
  | Started 2026-12-31 16:27:37.561; ended 2026-12-31 16:27:45.670; elapsed 000 00:00:08.109.
  | Run_Research - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\Run_Research.bat" --no-update
  | Run_Research - START
  | Started 2026-12-31 16:27:45.749.
  | When the games are finished this job makes a backup of the tree. With large databases in DB that takes minutes; it says how far it has come.
  | RESEARCH JOB - START - 2026-12-31 16:27 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 14868
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 7416 11152)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1251).
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1581).
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1709; no line yet
  | Making the backup of the DEV tree: 453 files, 49 MB before compression, of which 4 database(s) in DB are 9 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\DEV\DEV_3900X_20261231_162749_after_job.zip
  |     it took 1 s
  | RESEARCH JOB - END - 2026-12-31 16:27 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1709; no line yet
  | The job finished.
  | Run_Studies - START
  | Started 2026-12-31 16:27:50.592.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the DEV tree D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068.
  | POWERBALL: walking forward (both routes at every target; this takes about a minute).
  | POWERBALL: REFUSED (to draw 1254): E68_STUDY_POWERBALL_to_1254.txt exists with other bytes; it is kept and nothing is written
  | OZLOTTO: walking forward (both routes at every target; this takes about a minute).
  | OZLOTTO: REFUSED (to draw 1584): E68_STUDY_OZLOTTO_to_1584.txt exists with other bytes; it is kept and nothing is written
  | E_68 POWERBALL: REFUSED; no reading this time (the reason is above and in D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068\E68_STUDY_LOG.txt).
  | E_68 OZLOTTO: REFUSED; no reading this time (the reason is above and in D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068\E68_STUDY_LOG.txt).
  | E_68 study finished: a game was refused or its continuity is uncertain; see above and the log.
  | WARNING: study E_68 did not end cleanly (exit code 3); its lines above say why.
  | STUDIES - END - not every study ended cleanly (see the WARNING line above for each one).
  | Started 2026-12-31 16:27:50.592; ended 2026-12-31 16:27:51.656; elapsed 000 00:00:01.064.
  | Run_Studies - END
  | Next, the results databases, where anything they are made from has changed: some minutes. Then the study AV, if it is needed.
  | POWERBALL: no new database is needed: DB_POWERBALL_d1254_20261231_162733879.sqlite matches this tree in all five comparisons.
  | OZLOTTO: no new database is needed: DB_OZLOTTO_d1584_20261231_162734672.sqlite matches this tree in all five comparisons.
  | DB_BUILD - END - nothing has changed since the last build, so nothing was built.
  | DB_MOVIE - START - the page that plays the draws as movies. Started 2026-12-31 16:27:52.250.
  |   POWERBALL: draws 1144 to 1254, from DB_POWERBALL_d1254_20261231_162733879.sqlite
  |   OZLOTTO: draws 1474 to 1584, from DB_OZLOTTO_d1584_20261231_162734672.sqlite
  |   Made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\DB\DB_MOVIE.html. Open it in your browser.
  | Started 2026-12-31 16:27:52.250; ended 2026-12-31 16:27:52.848; elapsed 000 00:00:00.598.
  | DB_MOVIE - END
  | AV_RUN - START - average vectors, REAL draws. Started 2026-12-31 16:27:53.636.
  | NOT DONE: DB_POWERBALL_d1254_20261231_162733879.sqlite: its last draw is 1254. What luck gives has been worked out for
  |     runs that end at any draw from 1597 to 1701; past that, Claude must first make the file
  |     chance_POWERBALL_by_length.csv longer.
  | Started 2026-12-31 16:27:53.636; ended 2026-12-31 16:27:53.651; elapsed 000 00:00:00.015.
  | AV_RUN - END - NOT DONE: see above.
  | WARNING: the databases are whole, but the study AV was not done: the lines above say why. When it is put right, run
  | AV_RUN.bat REAL in the DB\AV folder.
  | Started 2026-12-31 16:27:45.749; ended 2026-12-31 16:27:53.751; elapsed 000 00:00:08.002.
  | Run_Research - END
  exit code: 0
  CASE A3 PASS
CASE A4: the approvals and two releases: one before DB is approved, one that carries it
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\Make_Installable.bat" ALL INFRA
  | Make_Installable - START
  | Started 2026-12-31 16:27:53.836.
  | already flagged, unchanged: E_001/FULL_HISTORY_RAW_COUNTS_V1 (fingerprint b86315c8ce9e...)
  | already flagged, unchanged: E_002/RECUR_MEAN_ALL_V1 (fingerprint 6214b45fbcab...)
  | already flagged, unchanged: E_002/RECUR_MEAN_LAST8_V1 (fingerprint 4a9cec6cb75c...)
  | already flagged, unchanged: E_002/RECUR_MEDIAN_ALL_V1 (fingerprint 6be9053a6c02...)
  | flagged: the infrastructure (engine ea1f36c533b7..., updater ea004e48e522..., reporting 889e42ed1512..., root files 3ab37fe16b5b..., shared and backup 31ab8b37d4ea..., installer e73224012d30...)
  | Done.
  | Started 2026-12-31 16:27:53.836; ended 2026-12-31 16:27:54.115; elapsed 000 00:00:00.279.
  | Make_Installable - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\Make_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer"
  | Make_Release - START
  | Started 2026-12-31 16:27:55.299.
  | MAKE RELEASE - START - 2026-12-31 16:27 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
  | Release made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\RELEASE_3900X_20261231_162755.zip
  |   parts: engine ea1f36c533b7..., updater ea004e48e522..., reporting 889e42ed1512..., infrastructure_folders 31ab8b37d4ea..., root 3ab37fe16b5b..., installer e73224012d30...
  |   methods: 4 named, 4 with their software, 0 retired in DEV
  |   left out: the database software (not approved as it stands; Make_Installable.bat DB)
  |   DB, the project's software: none in this release (a tree keeps what it has)
  |   DB, the owner's files: none selected
  | Next: unpack it whole into a new short folder outside every tree (in that folder: tar -xf "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\RELEASE_3900X_20261231_162755.zip"), then run Install_Release.bat from the unpacked folder.
  | MAKE RELEASE - END - 2026-12-31 16:27
  | Started 2026-12-31 16:27:55.299; ended 2026-12-31 16:27:55.719; elapsed 000 00:00:00.420.
  | Make_Release - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\Make_Installable.bat" DB
  | Make_Installable - START
  | Started 2026-12-31 16:27:55.847.
  | flagged: the database software (72 files, fingerprint 0af1d4bfc628...)
  |   For information, nothing of it approved: the owner's own list would send now: none.
  | Done.
  | Started 2026-12-31 16:27:55.847; ended 2026-12-31 16:27:56.130; elapsed 000 00:00:00.283.
  | Make_Installable - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\Make_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer"
  | Make_Release - START
  | Started 2026-12-31 16:27:57.307.
  | MAKE RELEASE - START - 2026-12-31 16:27 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
  | Release made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\RELEASE_3900X_20261231_162757.zip
  |   parts: engine ea1f36c533b7..., updater ea004e48e522..., reporting 889e42ed1512..., infrastructure_folders 31ab8b37d4ea..., root 3ab37fe16b5b..., installer e73224012d30...
  |   methods: 4 named, 4 with their software, 0 retired in DEV
  |   DB, the project's software: 73 files, fingerprint 0af1d4bfc628...
  |   DB, the owner's files: none selected
  | Next: unpack it whole into a new short folder outside every tree (in that folder: tar -xf "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\RELEASE_3900X_20261231_162757.zip"), then run Install_Release.bat from the unpacked folder.
  | MAKE RELEASE - END - 2026-12-31 16:27
  | Started 2026-12-31 16:27:57.307; ended 2026-12-31 16:27:58.067; elapsed 000 00:00:00.760.
  | Make_Release - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162757\RELEASE_3900X_20261231_162757\Install_Release.bat" --check
  | Install_Release - START
  | Started 2026-12-31 16:27:58.473.
  | Release RELEASE_3900X_20261231_162757: made on 3900X at 2026-12-31 16:27:57.
  |   parts: engine ea1f36c533b7..., updater ea004e48e522..., reporting 889e42ed1512..., root 3ab37fe16b5b..., infrastructure_folders 31ab8b37d4ea..., installer e73224012d30...
  |   methods: 4 named; 4 with their software; 0 retired in DEV; 0 left out (not approved as they stand in DEV, or retired and not held)
  |   DB, the project's software: 73 files, fingerprint 0af1d4bfc628...
  |   DB, the owner's files: none selected
  | This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | Nothing was changed.
  | Started 2026-12-31 16:27:58.473; ended 2026-12-31 16:27:59.364; elapsed 000 00:00:00.891.
  | Install_Release - END
  exit code: 0
  CASE A4 PASS
CASE A5: the study E_68 in DEV: its earlier reports moved aside, it goes on, with the same reports
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    md "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068_before_RAT_202"
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    move "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068\E68_STUDY_POWERBALL_to_*.*" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068_before_RAT_202\"
  | D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068\E68_STUDY_POWERBALL_to_1254.csv
  | D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068\E68_STUDY_POWERBALL_to_1254.txt
  |         2 file(s) moved.
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    move "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068\E68_STUDY_OZLOTTO_to_*.*" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068_before_RAT_202\"
  | D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068\E68_STUDY_OZLOTTO_to_1584.csv
  | D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068\E68_STUDY_OZLOTTO_to_1584.txt
  |         2 file(s) moved.
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\Run_Studies.bat"
  | Run_Studies - START
  | Started 2026-12-31 16:27:59.505.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the DEV tree D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068.
  | POWERBALL: walking forward (both routes at every target; this takes about a minute).
  | POWERBALL: DONE (to draw 1254)
  | OZLOTTO: walking forward (both routes at every target; this takes about a minute).
  | OZLOTTO: DONE (to draw 1584)
  | E_68 POWERBALL through 1254. Forward test: EMPTY (no draw of it is on file yet).
  | E_68 POWERBALL through 1254. Past reading (exploratory), 7 draws: now -0.450 bits, peak 0.722 bits: the 10-bit threshold has not been reached.
  | E_68 OZLOTTO through 1584. Forward test: EMPTY (no draw of it is on file yet).
  | E_68 OZLOTTO through 1584. Past reading (exploratory), 7 draws: now -1.281 bits, peak 0.000 bits: the 10-bit threshold has not been reached.
  | E_68 study finished: every game done or left as it was.
  | STUDIES - END - every study switched on ended cleanly.
  | Started 2026-12-31 16:27:59.505; ended 2026-12-31 16:28:00.683; elapsed 000 00:00:01.178.
  | Run_Studies - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\Run_Studies.bat"
  | Run_Studies - START
  | Started 2026-12-31 16:28:00.767.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the DEV tree D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\results\studies\E_068.
  | POWERBALL: walking forward (both routes at every target; this takes about a minute).
  | POWERBALL: LEFT AS IS (to draw 1254)
  | OZLOTTO: walking forward (both routes at every target; this takes about a minute).
  | OZLOTTO: LEFT AS IS (to draw 1584)
  | E_68 POWERBALL through 1254. Forward test: EMPTY (no draw of it is on file yet).
  | E_68 POWERBALL through 1254. Past reading (exploratory), 7 draws: now -0.450 bits, peak 0.722 bits: the 10-bit threshold has not been reached.
  | E_68 OZLOTTO through 1584. Forward test: EMPTY (no draw of it is on file yet).
  | E_68 OZLOTTO through 1584. Past reading (exploratory), 7 draws: now -1.281 bits, peak 0.000 bits: the 10-bit threshold has not been reached.
  | E_68 study finished: every game done or left as it was.
  | STUDIES - END - every study switched on ended cleanly.
  | Started 2026-12-31 16:28:00.767; ended 2026-12-31 16:28:01.808; elapsed 000 00:00:01.041.
  | Run_Studies - END
  exit code: 0
  CASE A5 PASS
DB CHECK PASS: 5 cases, every one as expected
```

## Copied from D:\DELETE_ME\a_p_r_i_r\T057\receive.txt

```text
CASE R1: PROD: an install meets a file held open by another program. It fails, the lock stays, no job runs; the same command, the lock taken away by hand, finishes it
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162757\RELEASE_3900X_20261231_162757\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD"
  | Install_Release - START
  | Started 2026-12-31 16:28:11.574.
  | The release RELEASE_3900X_20261231_162757 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:28 - the release RELEASE_3900X_20261231_162757 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162434; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_162757 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:28 - the release RELEASE_3900X_20261231_162757 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD
  |   the tree last applied RELEASE_3900X_20261231_162434; this release is later.
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_162757 (made on 3900X at 2026-12-31 16:27:57)
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD: an established tree; it last applied RELEASE_3900X_20261231_162434
  |   last draws in the target: POWERBALL 1254, OZLOTTO 1584
  |   infrastructure: 30 files added or replaced, 5 removed. The engine differs: the tree's job makes everything again, in both games.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_162757: 0 new, 22 replaced, 51 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     replace: AV/AV_README.md
  |     replace: AV/av_run.py
  |     replace: DB_DIAGRAMS_OZLOTTO.md
  |     replace: DB_DIAGRAMS_POWERBALL.md
  |     replace: DB_FIELD_REPORT_OZLOTTO.md
  |     replace: DB_FIELD_REPORT_POWERBALL.md
  |     replace: DB_INSTALL_PROJECT.ini
  |     replace: DB_README.md
  |     replace: system/db_acceptance.py
  |     replace: system/db_build.py
  |     replace: system/db_dictionary.py
  |     replace: system/db_fit.py
  |     replace: system/db_movie.py
  |     replace: system/db_open.py
  |     replace: system/db_python.py
  |     replace: system/db_query.py
  |     replace: system/db_report_fields.py
  |     replace: system/db_save.py
  |     replace: system/db_session.py
  |     replace: system/db_software.py
  |     replace: system/db_status.py
  |     replace: system/I_AM_INSTALLABLE
  |     remove: system/db_times.py (the project no longer supplies it)
  |   then: the tree's own research job, without fetching. Calculated again: everything, in both games (the engine differs).
  | Making the backup of the PROD tree: 286 files, 26 MB before compression, of which 2 database(s) in DB are 5 MB. Nothing is changed until it is whole.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made of the PROD tree: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162812_before_install.zip
  |     it took 1 s
  | FAILED after a change: PermissionError: [WinError 32] The process cannot access the file because it is being used by another process: 'D:\\DELETE_ME\\a_p_r_i_r\\T057\\with spaces\\w_PROD\\src\\research\\tree_lock.py'. THE TREE'S LOCK IS KEPT (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\records\TREE.lock). The backup made before the change: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162812_before_install.zip. Nothing is retried. Choose: run the same command again (the lock first deleted by hand, nothing of the tree running: the manual, section 8), restore the backup, or start afresh.
  | Started 2026-12-31 16:28:11.574; ended 2026-12-31 16:28:13.184; elapsed 000 00:00:01.610.
  | Install_Release - END
  exit code: 7
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\Run_Research.bat" --no-update
  | Run_Research - START
  | Started 2026-12-31 16:28:13.275.
  | When the games are finished this job makes a backup of the whole tree. Nothing is shown while it is made: with large databases in DB that takes minutes. It is not stuck.
  | Traceback (most recent call last):
  |   File "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\src\research_command.py", line 271, in <module>
  |     sys.exit(run_command(sys.argv[1:]))
  |              ~~~~~~~~~~~^^^^^^^^^^^^^^
  |   File "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\src\research_command.py", line 150, in run_command
  |     from research.settings import SettingsRefused
  | ModuleNotFoundError: No module named 'research.settings'. Did you mean: 'research.scoring'?
  | The studies and the databases were skipped: the research job did not end cleanly (exit code 1). They run after the next clean job, or with Run_Studies.bat and DB\DB_BUILD_AND_RUN_AV.bat.
  | Started 2026-12-31 16:28:13.275; ended 2026-12-31 16:28:13.440; elapsed 000 00:00:00.165.
  | Run_Research - END
  exit code: 1
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162757\RELEASE_3900X_20261231_162757\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD"
  | Install_Release - START
  | Started 2026-12-31 16:28:13.649.
  | The release RELEASE_3900X_20261231_162757 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:28 - the release RELEASE_3900X_20261231_162757 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162434; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_162757 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:28 - the release RELEASE_3900X_20261231_162757 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD
  |   the tree last applied RELEASE_3900X_20261231_162434; this release is later.
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_162757 (made on 3900X at 2026-12-31 16:27:57)
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD: an established tree; it last applied RELEASE_3900X_20261231_162434
  |   last draws in the target: POWERBALL 1254, OZLOTTO 1584
  |   infrastructure: 30 files added or replaced, 1 removed. The engine differs: the tree's job makes everything again, in both games.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_162757: 0 new, 22 replaced, 51 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     replace: AV/AV_README.md
  |     replace: AV/av_run.py
  |     replace: DB_DIAGRAMS_OZLOTTO.md
  |     replace: DB_DIAGRAMS_POWERBALL.md
  |     replace: DB_FIELD_REPORT_OZLOTTO.md
  |     replace: DB_FIELD_REPORT_POWERBALL.md
  |     replace: DB_INSTALL_PROJECT.ini
  |     replace: DB_README.md
  |     replace: system/db_acceptance.py
  |     replace: system/db_build.py
  |     replace: system/db_dictionary.py
  |     replace: system/db_fit.py
  |     replace: system/db_movie.py
  |     replace: system/db_open.py
  |     replace: system/db_python.py
  |     replace: system/db_query.py
  |     replace: system/db_report_fields.py
  |     replace: system/db_save.py
  |     replace: system/db_session.py
  |     replace: system/db_software.py
  |     replace: system/db_status.py
  |     replace: system/I_AM_INSTALLABLE
  |     remove: system/db_times.py (the project no longer supplies it)
  |   then: the tree's own research job, without fetching. Calculated again: everything, in both games (the engine differs).
  | Making the backup of the PROD tree: 282 files, 26 MB before compression, of which 2 database(s) in DB are 5 MB. Nothing is changed until it is whole.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made of the PROD tree: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162814_before_install.zip
  |     it took 0 s
  |   infrastructure: 30 files added or replaced, 1 removed. The engine differs: the tree's job makes everything again, in both games.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_162757: 0 new, 22 replaced, 51 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     replace: AV/AV_README.md
  |     replace: AV/av_run.py
  |     replace: DB_DIAGRAMS_OZLOTTO.md
  |     replace: DB_DIAGRAMS_POWERBALL.md
  |     replace: DB_FIELD_REPORT_OZLOTTO.md
  |     replace: DB_FIELD_REPORT_POWERBALL.md
  |     replace: DB_INSTALL_PROJECT.ini
  |     replace: DB_README.md
  |     replace: system/db_acceptance.py
  |     replace: system/db_build.py
  |     replace: system/db_dictionary.py
  |     replace: system/db_fit.py
  |     replace: system/db_movie.py
  |     replace: system/db_open.py
  |     replace: system/db_python.py
  |     replace: system/db_query.py
  |     replace: system/db_report_fields.py
  |     replace: system/db_save.py
  |     replace: system/db_session.py
  |     replace: system/db_software.py
  |     replace: system/db_status.py
  |     replace: system/I_AM_INSTALLABLE
  |     remove: system/db_times.py (the project no longer supplies it)
  | The installed record names RELEASE_3900X_20261231_162757 and 4 method(s) the tree is authorised to hold.
  | Now the tree's own research job (results updater left out: --no-update), under the lock held. At its end it makes a backup of its own, which takes about as long as the one above, and shows nothing until that is made:
  | RESEARCH JOB - START - 2026-12-31 16:28 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | REBUILD: everything, in both games (8 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 16408
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 23024 17572)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.01 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: reports held are stale: the reporting part changed; the engine changed
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.4 s (longest 0.6 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 30 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: processed target draw 1499 (results on file through 1584); so far 25 forecasts and 25 scores written
  | OZLOTTO: processed target draw 1524 (results on file through 1584); so far 50 forecasts and 50 scores written
  | OZLOTTO: processed target draw 1549 (results on file through 1584); so far 75 forecasts and 75 scores written
  | OZLOTTO: processed target draw 1574 (results on file through 1584); so far 100 forecasts and 100 scores written
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.2 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1579).
  | OZLOTTO: reports held are stale: the reporting part changed; the engine changed
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 0.9 s (longest 0.3 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 23 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Making the backup of the PROD tree: 293 files, 26 MB before compression, of which 2 database(s) in DB are 5 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162822_after_job.zip
  |     it took 1 s
  | RESEARCH JOB - END - 2026-12-31 16:28 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 30 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 23 report files. prevailing OV-1: starts at draw 1585; no line yet
  | REBUILT (said again): everything, in both games (8 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
  | The job finished.
  | INSTALL COMPLETED. The tree's job then ended with exit code 0: clean.
  | Started 2026-12-31 16:28:13.649; ended 2026-12-31 16:28:23.483; elapsed 000 00:00:09.834.
  | Install_Release - END
  exit code: 0
  CASE R1 PASS
CASE R2: PROD's own job after it, the study's earlier reports moved aside first: nothing is made again; its backup holds the two folders
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    md "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\results\studies\E_068_before_RAT_202"
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    move "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\results\studies\E_068\E68_STUDY_POWERBALL_to_*.*" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\results\studies\E_068_before_RAT_202\"
  | D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\results\studies\E_068\E68_STUDY_POWERBALL_to_1254.csv
  | D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\results\studies\E_068\E68_STUDY_POWERBALL_to_1254.txt
  |         2 file(s) moved.
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    move "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\results\studies\E_068\E68_STUDY_OZLOTTO_to_*.*" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\results\studies\E_068_before_RAT_202\"
  | D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\results\studies\E_068\E68_STUDY_OZLOTTO_to_1584.csv
  | D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\results\studies\E_068\E68_STUDY_OZLOTTO_to_1584.txt
  |         2 file(s) moved.
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\Run_Studies.bat"
  | Run_Studies - START
  | Started 2026-12-31 16:28:23.638.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the PROD tree D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\results\studies\E_068.
  | POWERBALL: walking forward (both routes at every target; this takes about a minute).
  | POWERBALL: DONE (to draw 1254)
  | OZLOTTO: walking forward (both routes at every target; this takes about a minute).
  | OZLOTTO: DONE (to draw 1584)
  | E_68 POWERBALL through 1254. Forward test: EMPTY (no draw of it is on file yet).
  | E_68 POWERBALL through 1254. Past reading (exploratory), 7 draws: now -0.450 bits, peak 0.722 bits: the 10-bit threshold has not been reached.
  | E_68 OZLOTTO through 1584. Forward test: EMPTY (no draw of it is on file yet).
  | E_68 OZLOTTO through 1584. Past reading (exploratory), 7 draws: now -1.281 bits, peak 0.000 bits: the 10-bit threshold has not been reached.
  | E_68 study finished: every game done or left as it was.
  | STUDIES - END - every study switched on ended cleanly.
  | Started 2026-12-31 16:28:23.638; ended 2026-12-31 16:28:24.664; elapsed 000 00:00:01.026.
  | Run_Studies - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\Run_Research.bat" --no-update
  | Run_Research - START
  | Started 2026-12-31 16:28:24.748.
  | When the games are finished this job makes a backup of the tree. With large databases in DB that takes minutes; it says how far it has come.
  | RESEARCH JOB - START - 2026-12-31 16:28 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 14172
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 11112 7976)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.07 s, draw 1581).
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Making the backup of the PROD tree: 297 files, 26 MB before compression, of which 2 database(s) in DB are 5 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip
  |     it took 1 s
  | RESEARCH JOB - END - 2026-12-31 16:28 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1585; no line yet
  | The job finished.
  | Run_Studies - START
  | Started 2026-12-31 16:28:29.148.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the PROD tree D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\results\studies\E_068.
  | POWERBALL: walking forward (both routes at every target; this takes about a minute).
  | POWERBALL: LEFT AS IS (to draw 1254)
  | OZLOTTO: walking forward (both routes at every target; this takes about a minute).
  | OZLOTTO: LEFT AS IS (to draw 1584)
  | E_68 POWERBALL through 1254. Forward test: EMPTY (no draw of it is on file yet).
  | E_68 POWERBALL through 1254. Past reading (exploratory), 7 draws: now -0.450 bits, peak 0.722 bits: the 10-bit threshold has not been reached.
  | E_68 OZLOTTO through 1584. Forward test: EMPTY (no draw of it is on file yet).
  | E_68 OZLOTTO through 1584. Past reading (exploratory), 7 draws: now -1.281 bits, peak 0.000 bits: the 10-bit threshold has not been reached.
  | E_68 study finished: every game done or left as it was.
  | STUDIES - END - every study switched on ended cleanly.
  | Started 2026-12-31 16:28:29.148; ended 2026-12-31 16:28:30.173; elapsed 000 00:00:01.025.
  | Run_Studies - END
  | Next, the results databases, where anything they are made from has changed: some minutes. Then the study AV, if it is needed.
  | DB_BUILD - START - in the PROD tree D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD: a new database of POWERBALL and of OZLOTTO, each a new file in D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\DB. No earlier database is touched. In December 2026, on the PC 3900X with 106 variants, POWERBALL took about 5 minutes and OZLOTTO about 2; both grow with the draws and the variants, and another PC may take longer.
  | Started 2026-12-31 16:28:30.326.
  | POWERBALL: 1 of 8, the stored science looked at: started 2026-12-31 16:28:30.652
  | POWERBALL: accepted through draw 1254, with 4 variants. Building DB_POWERBALL_d1254_20261231_162830684.sqlite.
  |     ended 2026-12-31 16:28:30.684; elapsed 000 00:00:00.032
  | POWERBALL: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 16:28:30.684
  |     ended 2026-12-31 16:28:31.161; elapsed 000 00:00:00.477
  | POWERBALL: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 16:28:31.161
  |     ended 2026-12-31 16:28:31.239; elapsed 000 00:00:00.078
  | POWERBALL: 4 of 8, the state of the ranking reports: started 2026-12-31 16:28:31.239
  |     ended 2026-12-31 16:28:31.246; elapsed 000 00:00:00.007
  | POWERBALL: 5 of 8, the ranking reports: started 2026-12-31 16:28:31.246
  |     ended 2026-12-31 16:28:31.276; elapsed 000 00:00:00.030
  | POWERBALL: 6 of 8, the field dictionary and the build's record: started 2026-12-31 16:28:31.276
  |     ended 2026-12-31 16:28:31.315; elapsed 000 00:00:00.039
  | POWERBALL: 7 of 8, the checks on the complete database: started 2026-12-31 16:28:31.315
  |     ended 2026-12-31 16:28:31.408; elapsed 000 00:00:00.093
  | POWERBALL: 8 of 8, the file closed, checked again and named: started 2026-12-31 16:28:31.408
  |     ended 2026-12-31 16:28:31.431; elapsed 000 00:00:00.023
  | 
  | DB_BUILD - POWERBALL - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_162830684. The tree: PROD, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD, on the PC
  |     3900X.
  | The game: POWERBALL, through draw 1254, the last accepted draw (results version 1).
  | The database: DB_POWERBALL_d1254_20261231_162830684.sqlite, 2,576,384 bytes, in D:\DELETE_ME\a_p_r_i_r\T057\with
  |     spaces\w_PROD\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 16:28:30.652  2026-12-31 16:28:30.684  000 00:00:00.032
  |   the results, the forecasts and the scores    2026-12-31 16:28:30.684  2026-12-31 16:28:31.161  000 00:00:00.477
  |   the method figures and both OV-1 series      2026-12-31 16:28:31.161  2026-12-31 16:28:31.239  000 00:00:00.078
  |   the state of the ranking reports             2026-12-31 16:28:31.239  2026-12-31 16:28:31.246  000 00:00:00.007
  |   the ranking reports                          2026-12-31 16:28:31.246  2026-12-31 16:28:31.276  000 00:00:00.030
  |   the field dictionary and the build's record  2026-12-31 16:28:31.276  2026-12-31 16:28:31.315  000 00:00:00.039
  |   the checks on the complete database          2026-12-31 16:28:31.315  2026-12-31 16:28:31.408  000 00:00:00.093
  |   the file closed, checked again and named     2026-12-31 16:28:31.408  2026-12-31 16:28:31.431  000 00:00:00.023
  |   the whole                                    2026-12-31 16:28:30.652  2026-12-31 16:28:31.431  000 00:00:00.779
  | 
  | RANKING REPORTS LOADED: 3 files of 1 draws. Each is current by this tree's report inventory and settings (held, not
  |     pending, not stale, CSV switched on now) and agrees with the science on the counts checked. That is not proof of
  |     where a file came from: the inventory cannot show a report left behind by a reporting run that ended while a
  |     format was switched off. If that may have happened: close any open report file, complete Run_Reports.bat ALL with
  |     CSV on, then DB_BUILD.bat again.
  | RANKING REPORTS NOT LOADED: 327 files of 109 draws, of the 110 draws a report can run to. Everything else is loaded;
  |     the science is whole.
  |   POWERBALL draws 1145 to 1253 (109 draws): tracks, methods, hit rates
  |     where:  results\research\POWERBALL\reports\rankings\d<draw>\
  |     why:    none was kept: the reports were not asked for this draw
  |     so:     this database has no reported measures or rankings of that kind through those draws
  |     to fix: Run_Reports.bat ALL --game POWERBALL makes every ranking report, then DB_BUILD.bat POWERBALL
  | 
  | THE FIVE CONDITIONS OF ACCEPTANCE
  |   1. the accepted results agree with the last line of their ledger, and every draw is valid: passed.
  |   2. the science identity agrees with the files and the software and records no block, and the roster is sound:
  |       passed.
  |   3. the latest research job that covered this game finished it clearly at the accepted last draw: passed. The job log
  |       says: POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0
  |       report files. prevailing OV-1: starts at draw 1255; no line yet
  |   4. that job records no failure that bears on this game: passed.
  |   5. the checks during and after loading: passed. (31 check queries, and SQLite's own two, on the complete database.
  |       On the closed file, opened again: SQLite's own two once more, and the file's mark, version and build row.)
  | 
  | INCLUDED: 4 variants (each has its software in this tree, supports this game and has no valid retirement file)
  |   E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   E_002/RECUR_MEAN_ALL_V1
  |   E_002/RECUR_MEAN_LAST8_V1
  |   E_002/RECUR_MEDIAN_ALL_V1
  | 
  | LEFT OUT, AND WHY: 0 (named in this report only, never in the database)
  |   none
  | 
  | SET ASIDE OR ONLY SHOWN
  |   nothing
  | 
  | WHERE E (THE DRAW A VARIANT WAS ESTABLISHED IN THIS TREE) IS NOT KNOWN
  |   nowhere: it is known for every variant
  | 
  | THE DATABASE SOFTWARE THAT BUILT IT
  |   fingerprint 0af1d4bfc628b70d256e31df75942e8b3ece38c1d23be954d19a244c4c5382db over 72 files; installed from the
  |       release RELEASE_3900X_20261231_162757, and checked against its record.
  |   It fits this tree's reporting part: the reports' columns are the definition's, and each reviewed function tried gave
  |       its known answer.
  | 
  | THE SETTINGS IN FORCE
  |   while loading: foreign_keys 1, recursive_triggers 1, journal_mode off, synchronous 0; double-quoted strings refused.
  |   the closed file, opened again read-only: foreign_keys 0, recursive_triggers 0, journal_mode delete, synchronous 2.
  |       (Foreign keys and recursive triggers are settings of a connection, never of a file: the supplied tools and the
  |       shell's start-up file switch them on at every opening.)
  | 
  | THE ROWS OF EACH TABLE
  |   build                          1
  |   game                           1
  |   barrel                         2
  |   main_hit_chance                8
  |   division                       9
  |   measure                       40
  |   sort                          55
  |   event                         14
  |   results_version                1
  |   draw                         112
  |   drawn_number                 888
  |   variant                        4
  |   variant_game                   8
  |   forecast                     135
  |   forecast_number            7,425
  |   ticket_number              2,160
  |   scoring                      131
  |   ticket_result                262
  |   method_draw_figure           262
  |   report_inventory               1
  |   report_setting                58
  |   report_endpoint              112
  |   report_coverage              336
  |   track_ranking                  1
  |   track_result                   8
  |   method_ranking                 1
  |   method_result                  4
  |   hit_rate                     112
  |   ov1_series                     2
  |   ov1_lambda                    12
  |   ov1_line                     110
  |   ov1_log                      660
  |   ov1_weight                 3,850
  |   ov1_member                   131
  |   ov1_computed_in              110
  |   source_file                   14
  |   supplied_object               55
  |   dictionary                 1,231
  | 
  | Your research in an earlier database is still there, in that file. To carry it over: DB_SAVE.bat <the old database>
  |     MINE my_work.sql, then DB_QUERY.bat <this one> my_work.sql.
  | 
  | OZLOTTO: 1 of 8, the stored science looked at: started 2026-12-31 16:28:31.433
  | OZLOTTO: accepted through draw 1584, with 4 variants. Building DB_OZLOTTO_d1584_20261231_162831465.sqlite.
  |     ended 2026-12-31 16:28:31.465; elapsed 000 00:00:00.032
  | OZLOTTO: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 16:28:31.465
  |     ended 2026-12-31 16:28:31.565; elapsed 000 00:00:00.100
  | OZLOTTO: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 16:28:31.565
  |     ended 2026-12-31 16:28:31.633; elapsed 000 00:00:00.068
  | OZLOTTO: 4 of 8, the state of the ranking reports: started 2026-12-31 16:28:31.633
  |     ended 2026-12-31 16:28:31.638; elapsed 000 00:00:00.005
  | OZLOTTO: 5 of 8, the ranking reports: started 2026-12-31 16:28:31.638
  |     ended 2026-12-31 16:28:31.659; elapsed 000 00:00:00.021
  | OZLOTTO: 6 of 8, the field dictionary and the build's record: started 2026-12-31 16:28:31.659
  |     ended 2026-12-31 16:28:31.691; elapsed 000 00:00:00.031
  | OZLOTTO: 7 of 8, the checks on the complete database: started 2026-12-31 16:28:31.691
  |     ended 2026-12-31 16:28:31.774; elapsed 000 00:00:00.083
  | OZLOTTO: 8 of 8, the file closed, checked again and named: started 2026-12-31 16:28:31.774
  |     ended 2026-12-31 16:28:31.795; elapsed 000 00:00:00.021
  | 
  | DB_BUILD - OZLOTTO - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_162831465. The tree: PROD, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD, on the PC
  |     3900X.
  | The game: OZLOTTO, through draw 1584, the last accepted draw (results version 1).
  | The database: DB_OZLOTTO_d1584_20261231_162831465.sqlite, 2,215,936 bytes, in D:\DELETE_ME\a_p_r_i_r\T057\with
  |     spaces\w_PROD\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 16:28:31.433  2026-12-31 16:28:31.465  000 00:00:00.032
  |   the results, the forecasts and the scores    2026-12-31 16:28:31.465  2026-12-31 16:28:31.565  000 00:00:00.100
  |   the method figures and both OV-1 series      2026-12-31 16:28:31.565  2026-12-31 16:28:31.633  000 00:00:00.068
  |   the state of the ranking reports             2026-12-31 16:28:31.633  2026-12-31 16:28:31.638  000 00:00:00.005
  |   the ranking reports                          2026-12-31 16:28:31.638  2026-12-31 16:28:31.659  000 00:00:00.021
  |   the field dictionary and the build's record  2026-12-31 16:28:31.659  2026-12-31 16:28:31.691  000 00:00:00.031
  |   the checks on the complete database          2026-12-31 16:28:31.691  2026-12-31 16:28:31.774  000 00:00:00.083
  |   the file closed, checked again and named     2026-12-31 16:28:31.774  2026-12-31 16:28:31.795  000 00:00:00.021
  |   the whole                                    2026-12-31 16:28:31.433  2026-12-31 16:28:31.795  000 00:00:00.362
  | 
  | RANKING REPORTS LOADED: 3 files of 1 draws. Each is current by this tree's report inventory and settings (held, not
  |     pending, not stale, CSV switched on now) and agrees with the science on the counts checked. That is not proof of
  |     where a file came from: the inventory cannot show a report left behind by a reporting run that ended while a
  |     format was switched off. If that may have happened: close any open report file, complete Run_Reports.bat ALL with
  |     CSV on, then DB_BUILD.bat again.
  | RANKING REPORTS NOT LOADED: 327 files of 109 draws, of the 110 draws a report can run to. Everything else is loaded;
  |     the science is whole.
  |   OZLOTTO draws 1475 to 1583 (109 draws): tracks, methods, hit rates
  |     where:  results\research\OZLOTTO\reports\rankings\d<draw>\
  |     why:    none was kept: the reports were not asked for this draw
  |     so:     this database has no reported measures or rankings of that kind through those draws
  |     to fix: Run_Reports.bat ALL --game OZLOTTO makes every ranking report, then DB_BUILD.bat OZLOTTO
  | 
  | THE FIVE CONDITIONS OF ACCEPTANCE
  |   1. the accepted results agree with the last line of their ledger, and every draw is valid: passed.
  |   2. the science identity agrees with the files and the software and records no block, and the roster is sound:
  |       passed.
  |   3. the latest research job that covered this game finished it clearly at the accepted last draw: passed. The job log
  |       says: OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0
  |       report files. prevailing OV-1: starts at draw 1585; no line yet
  |   4. that job records no failure that bears on this game: passed.
  |   5. the checks during and after loading: passed. (31 check queries, and SQLite's own two, on the complete database.
  |       On the closed file, opened again: SQLite's own two once more, and the file's mark, version and build row.)
  | 
  | INCLUDED: 4 variants (each has its software in this tree, supports this game and has no valid retirement file)
  |   E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   E_002/RECUR_MEAN_ALL_V1
  |   E_002/RECUR_MEAN_LAST8_V1
  |   E_002/RECUR_MEDIAN_ALL_V1
  | 
  | LEFT OUT, AND WHY: 0 (named in this report only, never in the database)
  |   none
  | 
  | SET ASIDE OR ONLY SHOWN
  |   nothing
  | 
  | WHERE E (THE DRAW A VARIANT WAS ESTABLISHED IN THIS TREE) IS NOT KNOWN
  |   nowhere: it is known for every variant
  | 
  | THE DATABASE SOFTWARE THAT BUILT IT
  |   fingerprint 0af1d4bfc628b70d256e31df75942e8b3ece38c1d23be954d19a244c4c5382db over 72 files; installed from the
  |       release RELEASE_3900X_20261231_162757, and checked against its record.
  |   It fits this tree's reporting part: the reports' columns are the definition's, and each reviewed function tried gave
  |       its known answer.
  | 
  | THE SETTINGS IN FORCE
  |   while loading: foreign_keys 1, recursive_triggers 1, journal_mode off, synchronous 0; double-quoted strings refused.
  |   the closed file, opened again read-only: foreign_keys 0, recursive_triggers 0, journal_mode delete, synchronous 2.
  |       (Foreign keys and recursive triggers are settings of a connection, never of a file: the supplied tools and the
  |       shell's start-up file switch them on at every opening.)
  | 
  | THE ROWS OF EACH TABLE
  |   build                          1
  |   game                           1
  |   barrel                         1
  |   main_hit_chance                8
  |   division                       7
  |   measure                       28
  |   sort                          36
  |   event                         11
  |   results_version                1
  |   draw                         112
  |   drawn_number               1,110
  |   variant                        4
  |   variant_game                   8
  |   forecast                     135
  |   forecast_number            6,345
  |   ticket_number              1,890
  |   scoring                      131
  |   ticket_result                262
  |   method_draw_figure           131
  |   report_inventory               1
  |   report_setting                39
  |   report_endpoint              112
  |   report_coverage              336
  |   track_ranking                  1
  |   track_result                   8
  |   method_ranking                 1
  |   method_result                  4
  |   hit_rate                      88
  |   ov1_series                     2
  |   ov1_lambda                    12
  |   ov1_line                     110
  |   ov1_log                      660
  |   ov1_weight                 5,170
  |   ov1_member                   131
  |   ov1_computed_in              110
  |   source_file                   14
  |   supplied_object               55
  |   dictionary                   990
  | 
  | Your research in an earlier database is still there, in that file. To carry it over: DB_SAVE.bat <the old database>
  |     MINE my_work.sql, then DB_QUERY.bat <this one> my_work.sql.
  | 
  | POWERBALL: built: DB_POWERBALL_d1254_20261231_162830684.sqlite; its report: DB_POWERBALL_d1254_20261231_162830684.build_report.txt
  | OZLOTTO: built: DB_OZLOTTO_d1584_20261231_162831465.sqlite; its report: DB_OZLOTTO_d1584_20261231_162831465.build_report.txt
  | 
  | **********************************************************************************************************************
  | *                                                                                                                    *
  | *  POWERBALL: RANKING REPORTS ARE MISSING OR INCOMPLETE IN THIS DATABASE FOR 109 OF THE 110 DRAWS THAT CAN HAVE      *
  | *      THEM.                                                                                                         *
  | *  The science is whole. Missing are only the reported measures and rankings through those draws.                    *
  | *                                                                                                                    *
  | *  WHAT TO DO:                                                                                                       *
  | *    draws 1145 to 1253 (109 draws): Run_Reports.bat ALL --game POWERBALL makes every ranking report, then           *
  | *        DB_BUILD.bat POWERBALL                                                                                      *
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD; DB_BUILD.bat is in  *
  | *      its DB folder.)                                                                                               *
  | *                                                                                                                    *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.                *
  | *                                                                                                                    *
  | **********************************************************************************************************************
  | 
  | 
  | **********************************************************************************************************************
  | *                                                                                                                    *
  | *  OZLOTTO: RANKING REPORTS ARE MISSING OR INCOMPLETE IN THIS DATABASE FOR 109 OF THE 110 DRAWS THAT CAN HAVE THEM.  *
  | *  The science is whole. Missing are only the reported measures and rankings through those draws.                    *
  | *                                                                                                                    *
  | *  WHAT TO DO:                                                                                                       *
  | *    draws 1475 to 1583 (109 draws): Run_Reports.bat ALL --game OZLOTTO makes every ranking report, then             *
  | *        DB_BUILD.bat OZLOTTO                                                                                        *
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD; DB_BUILD.bat is in  *
  | *      its DB folder.)                                                                                               *
  | *                                                                                                                    *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.                *
  | *                                                                                                                    *
  | **********************************************************************************************************************
  | 
  | Started 2026-12-31 16:28:30.326; ended 2026-12-31 16:28:31.802; elapsed 000 00:00:01.476.
  | DB_BUILD - END - every database asked for was built.
  | DB_MOVIE - START - the page that plays the draws as movies. Started 2026-12-31 16:28:32.027.
  |   POWERBALL: draws 1144 to 1254, from DB_POWERBALL_d1254_20261231_162830684.sqlite
  |   OZLOTTO: draws 1474 to 1584, from DB_OZLOTTO_d1584_20261231_162831465.sqlite
  |   Made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\DB\DB_MOVIE.html. Open it in your browser.
  | Started 2026-12-31 16:28:32.027; ended 2026-12-31 16:28:32.655; elapsed 000 00:00:00.628.
  | DB_MOVIE - END
  | AV_RUN - START - average vectors, REAL draws. Started 2026-12-31 16:28:33.457.
  | NOT DONE: DB_POWERBALL_d1254_20261231_162830684.sqlite: its last draw is 1254. What luck gives has been worked out for
  |     runs that end at any draw from 1597 to 1701; past that, Claude must first make the file
  |     chance_POWERBALL_by_length.csv longer.
  | Started 2026-12-31 16:28:33.457; ended 2026-12-31 16:28:33.476; elapsed 000 00:00:00.020.
  | AV_RUN - END - NOT DONE: see above.
  | WARNING: the databases are whole, but the study AV was not done: the lines above say why. When it is put right, run
  | AV_RUN.bat REAL in the DB\AV folder.
  | Started 2026-12-31 16:28:24.748; ended 2026-12-31 16:28:33.575; elapsed 000 00:00:08.827.
  | Run_Research - END
  exit code: 0
  CASE R2 PASS
CASE R3: QA, still old: today's copier refuses the new backup's software; the plan of a release without DB says that DB may not start
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162434\RELEASE_3900X_20261231_162434\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software
  | Copy_From_Backup - START
  | Started 2026-12-31 16:28:33.887.
  | The release RELEASE_3900X_20261231_162434 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:28 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162434\STAGED_PROD_3900X_20261231_162828_after_job_7ig56z8k\backup (removed when this command ends; no code from it is run).
  | REFUSED: the backup cannot be the source of this copy: its software: the launchers differ from the record. Nothing was changed. Use another backup.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162434\STAGED_PROD_3900X_20261231_162828_after_job_7ig56z8k was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip T:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip T:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:28:33.887; ended 2026-12-31 16:28:34.654; elapsed 000 00:00:00.767.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162434\RELEASE_3900X_20261231_162434\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" both
  | Copy_From_Backup - START
  | Started 2026-12-31 16:28:34.872.
  | The release RELEASE_3900X_20261231_162434 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:28 - both of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162434\STAGED_PROD_3900X_20261231_162828_after_job__hlnrhov\backup (removed when this command ends; no code from it is run).
  | REFUSED: the backup cannot be the source of this copy: its software: the launchers differ from the record. Nothing was changed. Use another backup.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162434\STAGED_PROD_3900X_20261231_162828_after_job__hlnrhov was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip T:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip T:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:28:34.872; ended 2026-12-31 16:28:35.650; elapsed 000 00:00:00.778.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162434\RELEASE_3900X_20261231_162434\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software --older
  | Copy_From_Backup - START
  | Started 2026-12-31 16:28:35.867.
  | The release RELEASE_3900X_20261231_162434 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:28 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162434\STAGED_PROD_3900X_20261231_162828_after_job_rurivhon\backup (removed when this command ends; no code from it is run).
  | REFUSED: the backup cannot be the source of this copy: its software: the launchers differ from the record. Nothing was changed. Use another backup.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162434\STAGED_PROD_3900X_20261231_162828_after_job_rurivhon was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip T:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip T:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:28:35.867; ended 2026-12-31 16:28:36.727; elapsed 000 00:00:00.860.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162755\RELEASE_3900X_20261231_162755\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" --show
  | Install_Release - START
  | Started 2026-12-31 16:28:37.062.
  | The release RELEASE_3900X_20261231_162755 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:28 - the release RELEASE_3900X_20261231_162755 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162434; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_162755 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:28 - the release RELEASE_3900X_20261231_162755 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  |   the tree last applied RELEASE_3900X_20261231_162434; this release is later.
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_162755 (made on 3900X at 2026-12-31 16:27:55)
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: an established tree; it last applied RELEASE_3900X_20261231_162434
  |   last draws in the target: POWERBALL 1254, OZLOTTO 1584
  |   infrastructure: 30 files added or replaced, 5 removed. The engine differs: the tree's job makes everything again, in both games.
  |   DB, the project's files: none in this release; this tree keeps what it has
  |   DB, the owner's files: none in this release (a selection of none)
  |   DB: the DB programs this tree keeps did not come with this software and may not start with it. If they do not, that is put right by a release that carries the project's DB software (in DEV: Make_Installable.bat DB, then Make_Release.bat), installed.
  |   then: the tree's own research job, without fetching. Calculated again: everything, in both games (the engine differs).
  | Shown only (--show): nothing was written.
  | Started 2026-12-31 16:28:37.062; ended 2026-12-31 16:28:38.215; elapsed 000 00:00:01.153.
  | Install_Release - END
  exit code: 0
  CASE R3 PASS
CASE R4: helper 2a (a stand-in) brings the new release into the QA
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\helpers\2a_Update_QA_3900X.bat"
  | 
  | Release ZIP : D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\RELEASE_3900X_20261231_162757.zip
  | Unpacked at : D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\RELEASE_3900X_20261231_162757
  | Target tree : D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | Unpack or reuse this release, check it and show the plan for D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA? (nothing is installed yet) [the rehearsal answers Y]
  | Install_Release - START
  | Started 2026-12-31 16:28:38.719.
  | Release RELEASE_3900X_20261231_162757: made on 3900X at 2026-12-31 16:27:57.
  |   parts: engine ea1f36c533b7..., updater ea004e48e522..., reporting 889e42ed1512..., root 3ab37fe16b5b..., infrastructure_folders 31ab8b37d4ea..., installer e73224012d30...
  |   methods: 4 named; 4 with their software; 0 retired in DEV; 0 left out (not approved as they stand in DEV, or retired and not held)
  |   DB, the project's software: 73 files, fingerprint 0af1d4bfc628...
  |   DB, the owner's files: none selected
  | This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | Nothing was changed.
  | Started 2026-12-31 16:28:38.719; ended 2026-12-31 16:28:39.575; elapsed 000 00:00:00.857.
  | Install_Release - END
  | Install_Release - START
  | Started 2026-12-31 16:28:39.774.
  | The release RELEASE_3900X_20261231_162757 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:28 - the release RELEASE_3900X_20261231_162757 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162434; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_162757 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:28 - the release RELEASE_3900X_20261231_162757 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  |   the tree last applied RELEASE_3900X_20261231_162434; this release is later.
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_162757 (made on 3900X at 2026-12-31 16:27:57)
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: an established tree; it last applied RELEASE_3900X_20261231_162434
  |   last draws in the target: POWERBALL 1254, OZLOTTO 1584
  |   infrastructure: 30 files added or replaced, 5 removed. The engine differs: the tree's job makes everything again, in both games.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_162757: 0 new, 22 replaced, 51 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     replace: AV/AV_README.md
  |     replace: AV/av_run.py
  |     replace: DB_DIAGRAMS_OZLOTTO.md
  |     replace: DB_DIAGRAMS_POWERBALL.md
  |     replace: DB_FIELD_REPORT_OZLOTTO.md
  |     replace: DB_FIELD_REPORT_POWERBALL.md
  |     replace: DB_INSTALL_PROJECT.ini
  |     replace: DB_README.md
  |     replace: system/db_acceptance.py
  |     replace: system/db_build.py
  |     replace: system/db_dictionary.py
  |     replace: system/db_fit.py
  |     replace: system/db_movie.py
  |     replace: system/db_open.py
  |     replace: system/db_python.py
  |     replace: system/db_query.py
  |     replace: system/db_report_fields.py
  |     replace: system/db_save.py
  |     replace: system/db_session.py
  |     replace: system/db_software.py
  |     replace: system/db_status.py
  |     replace: system/I_AM_INSTALLABLE
  |     remove: system/db_times.py (the project no longer supplies it)
  |   then: the tree's own research job, without fetching. Calculated again: everything, in both games (the engine differs).
  | Shown only (--show): nothing was written.
  | Started 2026-12-31 16:28:39.774; ended 2026-12-31 16:28:40.605; elapsed 000 00:00:00.831.
  | Install_Release - END
  | 
  | Install RELEASE_3900X_20261231_162757 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA now? [the rehearsal answers Y]
  | Install_Release - START
  | Started 2026-12-31 16:28:40.810.
  | The release RELEASE_3900X_20261231_162757 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:28 - the release RELEASE_3900X_20261231_162757 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162434; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_162757 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:28 - the release RELEASE_3900X_20261231_162757 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  |   the tree last applied RELEASE_3900X_20261231_162434; this release is later.
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_162757 (made on 3900X at 2026-12-31 16:27:57)
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: an established tree; it last applied RELEASE_3900X_20261231_162434
  |   last draws in the target: POWERBALL 1254, OZLOTTO 1584
  |   infrastructure: 30 files added or replaced, 5 removed. The engine differs: the tree's job makes everything again, in both games.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_162757: 0 new, 22 replaced, 51 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     replace: AV/AV_README.md
  |     replace: AV/av_run.py
  |     replace: DB_DIAGRAMS_OZLOTTO.md
  |     replace: DB_DIAGRAMS_POWERBALL.md
  |     replace: DB_FIELD_REPORT_OZLOTTO.md
  |     replace: DB_FIELD_REPORT_POWERBALL.md
  |     replace: DB_INSTALL_PROJECT.ini
  |     replace: DB_README.md
  |     replace: system/db_acceptance.py
  |     replace: system/db_build.py
  |     replace: system/db_dictionary.py
  |     replace: system/db_fit.py
  |     replace: system/db_movie.py
  |     replace: system/db_open.py
  |     replace: system/db_python.py
  |     replace: system/db_query.py
  |     replace: system/db_report_fields.py
  |     replace: system/db_save.py
  |     replace: system/db_session.py
  |     replace: system/db_software.py
  |     replace: system/db_status.py
  |     replace: system/I_AM_INSTALLABLE
  |     remove: system/db_times.py (the project no longer supplies it)
  |   then: the tree's own research job, without fetching. Calculated again: everything, in both games (the engine differs).
  | Making the backup of the QA tree: 286 files, 26 MB before compression, of which 2 database(s) in DB are 5 MB. Nothing is changed until it is whole.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA\QA_3900X_20261231_162841_before_install.zip
  |     it took 0 s
  |   infrastructure: 30 files added or replaced, 5 removed. The engine differs: the tree's job makes everything again, in both games.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_162757: 0 new, 22 replaced, 51 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     replace: AV/AV_README.md
  |     replace: AV/av_run.py
  |     replace: DB_DIAGRAMS_OZLOTTO.md
  |     replace: DB_DIAGRAMS_POWERBALL.md
  |     replace: DB_FIELD_REPORT_OZLOTTO.md
  |     replace: DB_FIELD_REPORT_POWERBALL.md
  |     replace: DB_INSTALL_PROJECT.ini
  |     replace: DB_README.md
  |     replace: system/db_acceptance.py
  |     replace: system/db_build.py
  |     replace: system/db_dictionary.py
  |     replace: system/db_fit.py
  |     replace: system/db_movie.py
  |     replace: system/db_open.py
  |     replace: system/db_python.py
  |     replace: system/db_query.py
  |     replace: system/db_report_fields.py
  |     replace: system/db_save.py
  |     replace: system/db_session.py
  |     replace: system/db_software.py
  |     replace: system/db_status.py
  |     replace: system/I_AM_INSTALLABLE
  |     remove: system/db_times.py (the project no longer supplies it)
  | The installed record names RELEASE_3900X_20261231_162757 and 4 method(s) the tree is authorised to hold.
  | Now the tree's own research job (results updater left out: --no-update), under the lock held. At its end it makes a backup of its own, which takes about as long as the one above, and shows nothing until that is made:
  | RESEARCH JOB - START - 2026-12-31 16:28 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | REBUILD: everything, in both games (8 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 24080
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 24936 8720)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.003 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: reports held are stale: the reporting part changed; the engine changed
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.5 s (longest 0.6 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 30 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: processed target draw 1499 (results on file through 1584); so far 25 forecasts and 25 scores written
  | OZLOTTO: processed target draw 1524 (results on file through 1584); so far 50 forecasts and 50 scores written
  | OZLOTTO: processed target draw 1549 (results on file through 1584); so far 75 forecasts and 75 scores written
  | OZLOTTO: processed target draw 1574 (results on file through 1584); so far 100 forecasts and 100 scores written
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.2 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.4 s (longest 0.05 s, draw 1584).
  | OZLOTTO: reports held are stale: the reporting part changed; the engine changed
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.0 s (longest 0.4 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 23 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Making the backup of the QA tree: 293 files, 26 MB before compression, of which 2 database(s) in DB are 5 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA\QA_3900X_20261231_162849_after_job.zip
  |     it took 1 s
  | RESEARCH JOB - END - 2026-12-31 16:28 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 30 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 23 report files. prevailing OV-1: starts at draw 1585; no line yet
  | REBUILT (said again): everything, in both games (8 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
  | The job finished.
  | INSTALL COMPLETED. The tree's job then ended with exit code 0: clean.
  | Started 2026-12-31 16:28:40.810; ended 2026-12-31 16:28:50.707; elapsed 000 00:00:09.898.
  | Install_Release - END
  | 
  | DONE: RELEASE_3900X_20261231_162757 installed into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA.
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\DB\DB_BUILD.bat" BOTH
  | DB_BUILD - START - in the QA tree D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: a new database of POWERBALL and of OZLOTTO, each a new file in D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\DB. No earlier database is touched. In December 2026, on the PC 3900X with 106 variants, POWERBALL took about 5 minutes and OZLOTTO about 2; both grow with the draws and the variants, and another PC may take longer.
  | Started 2026-12-31 16:28:50.899.
  | POWERBALL: 1 of 8, the stored science looked at: started 2026-12-31 16:28:51.125
  | POWERBALL: accepted through draw 1254, with 4 variants. Building DB_POWERBALL_d1254_20261231_162851157.sqlite.
  |     ended 2026-12-31 16:28:51.158; elapsed 000 00:00:00.032
  | POWERBALL: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 16:28:51.158
  |     ended 2026-12-31 16:28:51.665; elapsed 000 00:00:00.508
  | POWERBALL: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 16:28:51.665
  |     ended 2026-12-31 16:28:51.742; elapsed 000 00:00:00.077
  | POWERBALL: 4 of 8, the state of the ranking reports: started 2026-12-31 16:28:51.742
  |     ended 2026-12-31 16:28:51.749; elapsed 000 00:00:00.007
  | POWERBALL: 5 of 8, the ranking reports: started 2026-12-31 16:28:51.749
  |     ended 2026-12-31 16:28:51.779; elapsed 000 00:00:00.030
  | POWERBALL: 6 of 8, the field dictionary and the build's record: started 2026-12-31 16:28:51.779
  |     ended 2026-12-31 16:28:51.818; elapsed 000 00:00:00.039
  | POWERBALL: 7 of 8, the checks on the complete database: started 2026-12-31 16:28:51.818
  |     ended 2026-12-31 16:28:51.911; elapsed 000 00:00:00.093
  | POWERBALL: 8 of 8, the file closed, checked again and named: started 2026-12-31 16:28:51.911
  |     ended 2026-12-31 16:28:51.943; elapsed 000 00:00:00.033
  | 
  | DB_BUILD - POWERBALL - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_162851157. The tree: QA, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA, on the PC 3900X.
  | The game: POWERBALL, through draw 1254, the last accepted draw (results version 1).
  | The database: DB_POWERBALL_d1254_20261231_162851157.sqlite, 2,572,288 bytes, in D:\DELETE_ME\a_p_r_i_r\T057\with
  |     spaces\w_QA\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 16:28:51.125  2026-12-31 16:28:51.158  000 00:00:00.032
  |   the results, the forecasts and the scores    2026-12-31 16:28:51.158  2026-12-31 16:28:51.665  000 00:00:00.508
  |   the method figures and both OV-1 series      2026-12-31 16:28:51.665  2026-12-31 16:28:51.742  000 00:00:00.077
  |   the state of the ranking reports             2026-12-31 16:28:51.742  2026-12-31 16:28:51.749  000 00:00:00.007
  |   the ranking reports                          2026-12-31 16:28:51.749  2026-12-31 16:28:51.779  000 00:00:00.030
  |   the field dictionary and the build's record  2026-12-31 16:28:51.779  2026-12-31 16:28:51.818  000 00:00:00.039
  |   the checks on the complete database          2026-12-31 16:28:51.818  2026-12-31 16:28:51.911  000 00:00:00.093
  |   the file closed, checked again and named     2026-12-31 16:28:51.911  2026-12-31 16:28:51.943  000 00:00:00.033
  |   the whole                                    2026-12-31 16:28:51.125  2026-12-31 16:28:51.943  000 00:00:00.818
  | 
  | RANKING REPORTS LOADED: 3 files of 1 draws. Each is current by this tree's report inventory and settings (held, not
  |     pending, not stale, CSV switched on now) and agrees with the science on the counts checked. That is not proof of
  |     where a file came from: the inventory cannot show a report left behind by a reporting run that ended while a
  |     format was switched off. If that may have happened: close any open report file, complete Run_Reports.bat ALL with
  |     CSV on, then DB_BUILD.bat again.
  | RANKING REPORTS NOT LOADED: 327 files of 109 draws, of the 110 draws a report can run to. Everything else is loaded;
  |     the science is whole.
  |   POWERBALL draws 1145 to 1253 (109 draws): tracks, methods, hit rates
  |     where:  results\research\POWERBALL\reports\rankings\d<draw>\
  |     why:    none was kept: the reports were not asked for this draw
  |     so:     this database has no reported measures or rankings of that kind through those draws
  |     to fix: Run_Reports.bat ALL --game POWERBALL makes every ranking report, then DB_BUILD.bat POWERBALL
  | 
  | THE FIVE CONDITIONS OF ACCEPTANCE
  |   1. the accepted results agree with the last line of their ledger, and every draw is valid: passed.
  |   2. the science identity agrees with the files and the software and records no block, and the roster is sound:
  |       passed.
  |   3. the latest research job that covered this game finished it clearly at the accepted last draw: passed. The job log
  |       says: POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series
  |       files, 30 report files. prevailing OV-1: starts at draw 1255; no line yet
  |   4. that job records no failure that bears on this game: passed.
  |   5. the checks during and after loading: passed. (31 check queries, and SQLite's own two, on the complete database.
  |       On the closed file, opened again: SQLite's own two once more, and the file's mark, version and build row.)
  | 
  | INCLUDED: 4 variants (each has its software in this tree, supports this game and has no valid retirement file)
  |   E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   E_002/RECUR_MEAN_ALL_V1
  |   E_002/RECUR_MEAN_LAST8_V1
  |   E_002/RECUR_MEDIAN_ALL_V1
  | 
  | LEFT OUT, AND WHY: 0 (named in this report only, never in the database)
  |   none
  | 
  | SET ASIDE OR ONLY SHOWN
  |   nothing
  | 
  | WHERE E (THE DRAW A VARIANT WAS ESTABLISHED IN THIS TREE) IS NOT KNOWN
  |   nowhere: it is known for every variant
  | 
  | THE DATABASE SOFTWARE THAT BUILT IT
  |   fingerprint 0af1d4bfc628b70d256e31df75942e8b3ece38c1d23be954d19a244c4c5382db over 72 files; installed from the
  |       release RELEASE_3900X_20261231_162757, and checked against its record.
  |   It fits this tree's reporting part: the reports' columns are the definition's, and each reviewed function tried gave
  |       its known answer.
  | 
  | THE SETTINGS IN FORCE
  |   while loading: foreign_keys 1, recursive_triggers 1, journal_mode off, synchronous 0; double-quoted strings refused.
  |   the closed file, opened again read-only: foreign_keys 0, recursive_triggers 0, journal_mode delete, synchronous 2.
  |       (Foreign keys and recursive triggers are settings of a connection, never of a file: the supplied tools and the
  |       shell's start-up file switch them on at every opening.)
  | 
  | THE ROWS OF EACH TABLE
  |   build                          1
  |   game                           1
  |   barrel                         2
  |   main_hit_chance                8
  |   division                       9
  |   measure                       40
  |   sort                          55
  |   event                         14
  |   results_version                1
  |   draw                         112
  |   drawn_number                 888
  |   variant                        4
  |   variant_game                   8
  |   forecast                     135
  |   forecast_number            7,425
  |   ticket_number              2,160
  |   scoring                      131
  |   ticket_result                262
  |   method_draw_figure           262
  |   report_inventory               1
  |   report_setting                58
  |   report_endpoint              112
  |   report_coverage              336
  |   track_ranking                  1
  |   track_result                   8
  |   method_ranking                 1
  |   method_result                  4
  |   hit_rate                     112
  |   ov1_series                     2
  |   ov1_lambda                    12
  |   ov1_line                     110
  |   ov1_log                      660
  |   ov1_weight                 3,850
  |   ov1_member                   131
  |   ov1_computed_in              110
  |   source_file                   14
  |   supplied_object               55
  |   dictionary                 1,231
  | 
  | Your research in an earlier database is still there, in that file. To carry it over: DB_SAVE.bat <the old database>
  |     MINE my_work.sql, then DB_QUERY.bat <this one> my_work.sql.
  | 
  | OZLOTTO: 1 of 8, the stored science looked at: started 2026-12-31 16:28:51.946
  | OZLOTTO: accepted through draw 1584, with 4 variants. Building DB_OZLOTTO_d1584_20261231_162851978.sqlite.
  |     ended 2026-12-31 16:28:51.978; elapsed 000 00:00:00.033
  | OZLOTTO: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 16:28:51.979
  |     ended 2026-12-31 16:28:52.080; elapsed 000 00:00:00.101
  | OZLOTTO: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 16:28:52.080
  |     ended 2026-12-31 16:28:52.147; elapsed 000 00:00:00.067
  | OZLOTTO: 4 of 8, the state of the ranking reports: started 2026-12-31 16:28:52.148
  |     ended 2026-12-31 16:28:52.153; elapsed 000 00:00:00.005
  | OZLOTTO: 5 of 8, the ranking reports: started 2026-12-31 16:28:52.153
  |     ended 2026-12-31 16:28:52.174; elapsed 000 00:00:00.021
  | OZLOTTO: 6 of 8, the field dictionary and the build's record: started 2026-12-31 16:28:52.174
  |     ended 2026-12-31 16:28:52.205; elapsed 000 00:00:00.031
  | OZLOTTO: 7 of 8, the checks on the complete database: started 2026-12-31 16:28:52.205
  |     ended 2026-12-31 16:28:52.289; elapsed 000 00:00:00.083
  | OZLOTTO: 8 of 8, the file closed, checked again and named: started 2026-12-31 16:28:52.289
  |     ended 2026-12-31 16:28:52.309; elapsed 000 00:00:00.020
  | 
  | DB_BUILD - OZLOTTO - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_162851978. The tree: QA, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA, on the PC 3900X.
  | The game: OZLOTTO, through draw 1584, the last accepted draw (results version 1).
  | The database: DB_OZLOTTO_d1584_20261231_162851978.sqlite, 2,211,840 bytes, in D:\DELETE_ME\a_p_r_i_r\T057\with
  |     spaces\w_QA\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 16:28:51.946  2026-12-31 16:28:51.978  000 00:00:00.033
  |   the results, the forecasts and the scores    2026-12-31 16:28:51.979  2026-12-31 16:28:52.080  000 00:00:00.101
  |   the method figures and both OV-1 series      2026-12-31 16:28:52.080  2026-12-31 16:28:52.147  000 00:00:00.067
  |   the state of the ranking reports             2026-12-31 16:28:52.148  2026-12-31 16:28:52.153  000 00:00:00.005
  |   the ranking reports                          2026-12-31 16:28:52.153  2026-12-31 16:28:52.174  000 00:00:00.021
  |   the field dictionary and the build's record  2026-12-31 16:28:52.174  2026-12-31 16:28:52.205  000 00:00:00.031
  |   the checks on the complete database          2026-12-31 16:28:52.205  2026-12-31 16:28:52.289  000 00:00:00.083
  |   the file closed, checked again and named     2026-12-31 16:28:52.289  2026-12-31 16:28:52.309  000 00:00:00.020
  |   the whole                                    2026-12-31 16:28:51.946  2026-12-31 16:28:52.309  000 00:00:00.363
  | 
  | RANKING REPORTS LOADED: 3 files of 1 draws. Each is current by this tree's report inventory and settings (held, not
  |     pending, not stale, CSV switched on now) and agrees with the science on the counts checked. That is not proof of
  |     where a file came from: the inventory cannot show a report left behind by a reporting run that ended while a
  |     format was switched off. If that may have happened: close any open report file, complete Run_Reports.bat ALL with
  |     CSV on, then DB_BUILD.bat again.
  | RANKING REPORTS NOT LOADED: 327 files of 109 draws, of the 110 draws a report can run to. Everything else is loaded;
  |     the science is whole.
  |   OZLOTTO draws 1475 to 1583 (109 draws): tracks, methods, hit rates
  |     where:  results\research\OZLOTTO\reports\rankings\d<draw>\
  |     why:    none was kept: the reports were not asked for this draw
  |     so:     this database has no reported measures or rankings of that kind through those draws
  |     to fix: Run_Reports.bat ALL --game OZLOTTO makes every ranking report, then DB_BUILD.bat OZLOTTO
  | 
  | THE FIVE CONDITIONS OF ACCEPTANCE
  |   1. the accepted results agree with the last line of their ledger, and every draw is valid: passed.
  |   2. the science identity agrees with the files and the software and records no block, and the roster is sound:
  |       passed.
  |   3. the latest research job that covered this game finished it clearly at the accepted last draw: passed. The job log
  |       says: OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files,
  |       23 report files. prevailing OV-1: starts at draw 1585; no line yet
  |   4. that job records no failure that bears on this game: passed.
  |   5. the checks during and after loading: passed. (31 check queries, and SQLite's own two, on the complete database.
  |       On the closed file, opened again: SQLite's own two once more, and the file's mark, version and build row.)
  | 
  | INCLUDED: 4 variants (each has its software in this tree, supports this game and has no valid retirement file)
  |   E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   E_002/RECUR_MEAN_ALL_V1
  |   E_002/RECUR_MEAN_LAST8_V1
  |   E_002/RECUR_MEDIAN_ALL_V1
  | 
  | LEFT OUT, AND WHY: 0 (named in this report only, never in the database)
  |   none
  | 
  | SET ASIDE OR ONLY SHOWN
  |   nothing
  | 
  | WHERE E (THE DRAW A VARIANT WAS ESTABLISHED IN THIS TREE) IS NOT KNOWN
  |   nowhere: it is known for every variant
  | 
  | THE DATABASE SOFTWARE THAT BUILT IT
  |   fingerprint 0af1d4bfc628b70d256e31df75942e8b3ece38c1d23be954d19a244c4c5382db over 72 files; installed from the
  |       release RELEASE_3900X_20261231_162757, and checked against its record.
  |   It fits this tree's reporting part: the reports' columns are the definition's, and each reviewed function tried gave
  |       its known answer.
  | 
  | THE SETTINGS IN FORCE
  |   while loading: foreign_keys 1, recursive_triggers 1, journal_mode off, synchronous 0; double-quoted strings refused.
  |   the closed file, opened again read-only: foreign_keys 0, recursive_triggers 0, journal_mode delete, synchronous 2.
  |       (Foreign keys and recursive triggers are settings of a connection, never of a file: the supplied tools and the
  |       shell's start-up file switch them on at every opening.)
  | 
  | THE ROWS OF EACH TABLE
  |   build                          1
  |   game                           1
  |   barrel                         1
  |   main_hit_chance                8
  |   division                       7
  |   measure                       28
  |   sort                          36
  |   event                         11
  |   results_version                1
  |   draw                         112
  |   drawn_number               1,110
  |   variant                        4
  |   variant_game                   8
  |   forecast                     135
  |   forecast_number            6,345
  |   ticket_number              1,890
  |   scoring                      131
  |   ticket_result                262
  |   method_draw_figure           131
  |   report_inventory               1
  |   report_setting                39
  |   report_endpoint              112
  |   report_coverage              336
  |   track_ranking                  1
  |   track_result                   8
  |   method_ranking                 1
  |   method_result                  4
  |   hit_rate                      88
  |   ov1_series                     2
  |   ov1_lambda                    12
  |   ov1_line                     110
  |   ov1_log                      660
  |   ov1_weight                 5,170
  |   ov1_member                   131
  |   ov1_computed_in              110
  |   source_file                   14
  |   supplied_object               55
  |   dictionary                   990
  | 
  | Your research in an earlier database is still there, in that file. To carry it over: DB_SAVE.bat <the old database>
  |     MINE my_work.sql, then DB_QUERY.bat <this one> my_work.sql.
  | 
  | POWERBALL: built: DB_POWERBALL_d1254_20261231_162851157.sqlite; its report: DB_POWERBALL_d1254_20261231_162851157.build_report.txt
  | OZLOTTO: built: DB_OZLOTTO_d1584_20261231_162851978.sqlite; its report: DB_OZLOTTO_d1584_20261231_162851978.build_report.txt
  | 
  | ********************************************************************************************************************
  | *                                                                                                                  *
  | *  POWERBALL: RANKING REPORTS ARE MISSING OR INCOMPLETE IN THIS DATABASE FOR 109 OF THE 110 DRAWS THAT CAN HAVE    *
  | *      THEM.                                                                                                       *
  | *  The science is whole. Missing are only the reported measures and rankings through those draws.                  *
  | *                                                                                                                  *
  | *  WHAT TO DO:                                                                                                     *
  | *    draws 1145 to 1253 (109 draws): Run_Reports.bat ALL --game POWERBALL makes every ranking report, then         *
  | *        DB_BUILD.bat POWERBALL                                                                                    *
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA; DB_BUILD.bat is in  *
  | *      its DB folder.)                                                                                             *
  | *                                                                                                                  *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.              *
  | *                                                                                                                  *
  | ********************************************************************************************************************
  | 
  | 
  | **********************************************************************************************************************
  | *                                                                                                                    *
  | *  OZLOTTO: RANKING REPORTS ARE MISSING OR INCOMPLETE IN THIS DATABASE FOR 109 OF THE 110 DRAWS THAT CAN HAVE THEM.  *
  | *  The science is whole. Missing are only the reported measures and rankings through those draws.                    *
  | *                                                                                                                    *
  | *  WHAT TO DO:                                                                                                       *
  | *    draws 1475 to 1583 (109 draws): Run_Reports.bat ALL --game OZLOTTO makes every ranking report, then             *
  | *        DB_BUILD.bat OZLOTTO                                                                                        *
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA; DB_BUILD.bat is in    *
  | *      its DB folder.)                                                                                               *
  | *                                                                                                                    *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.                *
  | *                                                                                                                    *
  | **********************************************************************************************************************
  | 
  | Started 2026-12-31 16:28:50.899; ended 2026-12-31 16:28:52.315; elapsed 000 00:00:01.417.
  | DB_BUILD - END - every database asked for was built.
  | DB_MOVIE - START - the page that plays the draws as movies. Started 2026-12-31 16:28:52.533.
  |   POWERBALL: draws 1144 to 1254, from DB_POWERBALL_d1254_20261231_162851157.sqlite
  |   OZLOTTO: draws 1474 to 1584, from DB_OZLOTTO_d1584_20261231_162851978.sqlite
  |   Made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\DB\DB_MOVIE.html. Open it in your browser.
  | Started 2026-12-31 16:28:52.533; ended 2026-12-31 16:28:53.119; elapsed 000 00:00:00.586.
  | DB_MOVIE - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\Backup.bat"
  | Backup - START
  | Started 2026-12-31 16:28:53.244.
  | Making a backup of this tree. With large databases in DB that takes minutes; it says how far it has come.
  | Making the backup of the QA tree: 297 files, 31 MB before compression, of which 4 database(s) in DB are 9 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made of the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA\QA_3900X_20261231_162853_on_demand.zip
  |     it took 1 s
  | Started 2026-12-31 16:28:53.244; ended 2026-12-31 16:28:54.064; elapsed 000 00:00:00.820.
  | Backup - END
  exit code: 0
  CASE R4 PASS
CASE R5: the new QA: today's installer, today's copier and an old backup are refused
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162434\RELEASE_3900X_20261231_162434\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 16:28:54.333.
  | The release RELEASE_3900X_20261231_162434 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:28 - the release RELEASE_3900X_20261231_162434 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | REFUSED: the tree last applied RELEASE_3900X_20261231_162757, and RELEASE_3900X_20261231_162434 is older. Nothing was changed. If you mean it, run the same command again with --older.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat T:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:28:54.333; ended 2026-12-31 16:28:54.467; elapsed 000 00:00:00.134.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162434\RELEASE_3900X_20261231_162434\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" data
  | Copy_From_Backup - START
  | Started 2026-12-31 16:28:54.686.
  | The release RELEASE_3900X_20261231_162434 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:28 - data of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162434\STAGED_PROD_3900X_20261231_162828_after_job_zri03_mr\backup (removed when this command ends; no code from it is run).
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA cannot run its own job afterwards: THE INSTALLED SOFTWARE DIFFERS FROM ITS RECORD (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\records\INSTALLED.json): the launchers differ from the record. Nothing has been changed. Put it right with the release's installer again, or a restore of this tree's own backup, or a fresh tree. A backup still works (Backup.bat).. A copy of data alone never pauses. Nothing was changed.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162434\STAGED_PROD_3900X_20261231_162828_after_job_zri03_mr was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip T:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip T:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:28:54.686; ended 2026-12-31 16:28:55.098; elapsed 000 00:00:00.412.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162757\RELEASE_3900X_20261231_162757\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162703_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" both
  | Copy_From_Backup - START
  | Started 2026-12-31 16:28:55.318.
  | The release RELEASE_3900X_20261231_162757 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:28 - both of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162703_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162703_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162757\STAGED_PROD_3900X_20261231_162703_after_job_xpwbblyf\backup (removed when this command ends; no code from it is run).
  | REFUSED: the tree last applied RELEASE_3900X_20261231_162757, and RELEASE_3900X_20261231_162434 is older. Nothing was changed. If you mean it, run the same command again with --older.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162757\STAGED_PROD_3900X_20261231_162703_after_job_xpwbblyf was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:28:55.318; ended 2026-12-31 16:28:56.108; elapsed 000 00:00:00.791.
  | Copy_From_Backup - END
  exit code: 2
  CASE R5 PASS
CASE R6: with --older the old backup takes the QA back whole; the new release brings it forward
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162757\RELEASE_3900X_20261231_162757\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162703_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" both --older
  | Copy_From_Backup - START
  | Started 2026-12-31 16:28:56.390.
  | The release RELEASE_3900X_20261231_162757 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:28 - both of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162703_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162703_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162757\STAGED_PROD_3900X_20261231_162703_after_job_u12hc5kr\backup (removed when this command ends; no code from it is run).
  |   the tree last applied RELEASE_3900X_20261231_162757; RELEASE_3900X_20261231_162434 is older or of unknown order: accepted with --older.
  |   the tree last applied RELEASE_3900X_20261231_162757; RELEASE_3900X_20261231_162434 is older or of unknown order: accepted with --older.
  |   the DB software of RELEASE_3900X_20261231_162434 may lack definitions archived since.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:28 - both of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162703_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | THE PLAN:
  |   source: a PROD backup, staged at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162757\STAGED_PROD_3900X_20261231_162703_after_job_u12hc5kr\backup
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: an established tree
  |   last draws: POWERBALL backup 1254, tree 1254; OZLOTTO backup 1584, tree 1584
  |   the tree last applied RELEASE_3900X_20261231_162757; RELEASE_3900X_20261231_162434 is older or of unknown order: accepted with --older.
  |   the tree last applied RELEASE_3900X_20261231_162757; RELEASE_3900X_20261231_162434 is older or of unknown order: accepted with --older.
  |   the DB software of RELEASE_3900X_20261231_162434 may lack definitions archived since.
  |   data: both games' accepted pairs, the methods' lists, both OV-1 series, each game's record and the engine's marker are replaced by the backup's; the tree keeps its settings, report settings, logs, reports and inventory (their own test decides what is made again).
  |   software: src (the methods with their start and retirement files), infrastructure\shared, infrastructure\backup, the root files and the installed record are replaced by the backup's; one line naming the backup is added to the record (a trusted snapshot, not an approval: DEV's next release has the last word).
  |   NOTE: this backup is from before the folder infrastructure (RAT-202) and brings none: infrastructure\shared and infrastructure\backup are taken away from this tree, with every file in them. The software of the backup does without them.
  |   BACKUP_EXCLUDE.ini (what a backup leaves out): the backup holds none, so this tree keeps its own, if it has one.
  |   calculated again: the copied work is judged by the ordinary checks (the engine is the same).
  |   notices about starts and retirements from the next job are expected.
  |   then: the tree's own research job, without fetching.
  |   DB, the project's files: 74 files from RELEASE_3900X_20261231_162434: 1 new, 22 replaced, 51 already in place
  |   DB, the owner's files: none in this backup (a selection of none)
  |     replace: AV/AV_README.md
  |     replace: AV/av_run.py
  |     replace: DB_DIAGRAMS_OZLOTTO.md
  |     replace: DB_DIAGRAMS_POWERBALL.md
  |     replace: DB_FIELD_REPORT_OZLOTTO.md
  |     replace: DB_FIELD_REPORT_POWERBALL.md
  |     replace: DB_INSTALL_PROJECT.ini
  |     replace: DB_README.md
  |     replace: system/db_acceptance.py
  |     replace: system/db_build.py
  |     replace: system/db_dictionary.py
  |     replace: system/db_fit.py
  |     replace: system/db_movie.py
  |     replace: system/db_open.py
  |     replace: system/db_python.py
  |     replace: system/db_query.py
  |     replace: system/db_report_fields.py
  |     replace: system/db_save.py
  |     replace: system/db_session.py
  |     replace: system/db_software.py
  |     replace: system/db_status.py
  |     replace: system/I_AM_INSTALLABLE
  | Making the backup of the QA tree: 297 files, 31 MB before compression, of which 4 database(s) in DB are 9 MB. Nothing is changed until it is whole.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA\QA_3900X_20261231_162857_before_copy_of_both.zip
  |     it took 1 s
  | Copied: both.
  |   DB, the project's files: 74 files from RELEASE_3900X_20261231_162434: 1 new, 22 replaced, 51 already in place
  |   DB, the owner's files: none in this backup (a selection of none)
  |     replace: AV/AV_README.md
  |     replace: AV/av_run.py
  |     replace: DB_DIAGRAMS_OZLOTTO.md
  |     replace: DB_DIAGRAMS_POWERBALL.md
  |     replace: DB_FIELD_REPORT_OZLOTTO.md
  |     replace: DB_FIELD_REPORT_POWERBALL.md
  |     replace: DB_INSTALL_PROJECT.ini
  |     replace: DB_README.md
  |     replace: system/db_acceptance.py
  |     replace: system/db_build.py
  |     replace: system/db_dictionary.py
  |     replace: system/db_fit.py
  |     replace: system/db_movie.py
  |     replace: system/db_open.py
  |     replace: system/db_python.py
  |     replace: system/db_query.py
  |     replace: system/db_report_fields.py
  |     replace: system/db_save.py
  |     replace: system/db_session.py
  |     replace: system/db_software.py
  |     replace: system/db_status.py
  |     replace: system/I_AM_INSTALLABLE
  | Now the tree's own research job (results updater left out: --no-update), under the lock held. At its end it makes a backup of its own, which takes about as long as the one above, and shows nothing until that is made:
  | RESEARCH JOB - START - 2026-12-31 16:29 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 3388
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 9044 8792)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: reports held are stale: the reporting part changed; the engine changed
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.7 s (longest 0.8 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 32 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1583).
  | OZLOTTO: reports held are stale: the reporting part changed; the engine changed
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.2 s (longest 0.5 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 25 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA\QA_3900X_20261231_162906_after_job.zip
  | RESEARCH JOB - END - 2026-12-31 16:29 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 32 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 25 report files. prevailing OV-1: starts at draw 1585; no line yet
  | The job finished.
  | COPY COMPLETED. The tree's job then ended with exit code 0: clean.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162757\STAGED_PROD_3900X_20261231_162703_after_job_u12hc5kr was removed.
  | Started 2026-12-31 16:28:56.390; ended 2026-12-31 16:29:07.882; elapsed 000 00:00:11.492.
  | Copy_From_Backup - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162757\RELEASE_3900X_20261231_162757\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 16:29:08.103.
  | The release RELEASE_3900X_20261231_162757 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:29 - the release RELEASE_3900X_20261231_162757 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162434; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_162757 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:29 - the release RELEASE_3900X_20261231_162757 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  |   the tree last applied RELEASE_3900X_20261231_162434; this release is later.
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_162757 (made on 3900X at 2026-12-31 16:27:57)
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: an established tree; it last applied RELEASE_3900X_20261231_162434
  |   last draws in the target: POWERBALL 1254, OZLOTTO 1584
  |   infrastructure: 30 files added or replaced, 5 removed. The engine differs: the tree's job makes everything again, in both games.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_162757: 0 new, 22 replaced, 51 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     replace: AV/AV_README.md
  |     replace: AV/av_run.py
  |     replace: DB_DIAGRAMS_OZLOTTO.md
  |     replace: DB_DIAGRAMS_POWERBALL.md
  |     replace: DB_FIELD_REPORT_OZLOTTO.md
  |     replace: DB_FIELD_REPORT_POWERBALL.md
  |     replace: DB_INSTALL_PROJECT.ini
  |     replace: DB_README.md
  |     replace: system/db_acceptance.py
  |     replace: system/db_build.py
  |     replace: system/db_dictionary.py
  |     replace: system/db_fit.py
  |     replace: system/db_movie.py
  |     replace: system/db_open.py
  |     replace: system/db_python.py
  |     replace: system/db_query.py
  |     replace: system/db_report_fields.py
  |     replace: system/db_save.py
  |     replace: system/db_session.py
  |     replace: system/db_software.py
  |     replace: system/db_status.py
  |     replace: system/I_AM_INSTALLABLE
  |     remove: system/db_times.py (the project no longer supplies it)
  |   then: the tree's own research job, without fetching. Calculated again: everything, in both games (the engine differs).
  | Making the backup of the QA tree: 290 files, 31 MB before compression, of which 4 database(s) in DB are 9 MB. Nothing is changed until it is whole.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA\QA_3900X_20261231_162908_before_install.zip
  |     it took 1 s
  |   infrastructure: 30 files added or replaced, 5 removed. The engine differs: the tree's job makes everything again, in both games.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_162757: 0 new, 22 replaced, 51 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     replace: AV/AV_README.md
  |     replace: AV/av_run.py
  |     replace: DB_DIAGRAMS_OZLOTTO.md
  |     replace: DB_DIAGRAMS_POWERBALL.md
  |     replace: DB_FIELD_REPORT_OZLOTTO.md
  |     replace: DB_FIELD_REPORT_POWERBALL.md
  |     replace: DB_INSTALL_PROJECT.ini
  |     replace: DB_README.md
  |     replace: system/db_acceptance.py
  |     replace: system/db_build.py
  |     replace: system/db_dictionary.py
  |     replace: system/db_fit.py
  |     replace: system/db_movie.py
  |     replace: system/db_open.py
  |     replace: system/db_python.py
  |     replace: system/db_query.py
  |     replace: system/db_report_fields.py
  |     replace: system/db_save.py
  |     replace: system/db_session.py
  |     replace: system/db_software.py
  |     replace: system/db_status.py
  |     replace: system/I_AM_INSTALLABLE
  |     remove: system/db_times.py (the project no longer supplies it)
  | The installed record names RELEASE_3900X_20261231_162757 and 4 method(s) the tree is authorised to hold.
  | Now the tree's own research job (results updater left out: --no-update), under the lock held. At its end it makes a backup of its own, which takes about as long as the one above, and shows nothing until that is made:
  | RESEARCH JOB - START - 2026-12-31 16:29 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | REBUILD: everything, in both games (8 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 16408
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 19792 17272)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.01 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.005 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1251).
  | POWERBALL: reports held are stale: the reporting part changed; the engine changed
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.7 s (longest 0.8 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.4 s (longest 0.4 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: processed target draw 1499 (results on file through 1584); so far 25 forecasts and 25 scores written
  | OZLOTTO: processed target draw 1524 (results on file through 1584); so far 50 forecasts and 50 scores written
  | OZLOTTO: processed target draw 1549 (results on file through 1584); so far 75 forecasts and 75 scores written
  | OZLOTTO: processed target draw 1574 (results on file through 1584); so far 100 forecasts and 100 scores written
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.06 s, draw 1579).
  | OZLOTTO: reports held are stale: the reporting part changed; the engine changed
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.1 s (longest 0.4 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 25 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Making the backup of the QA tree: 297 files, 31 MB before compression, of which 4 database(s) in DB are 9 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA\QA_3900X_20261231_162917_after_job.zip
  |     it took 1 s
  | RESEARCH JOB - END - 2026-12-31 16:29 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 25 report files. prevailing OV-1: starts at draw 1585; no line yet
  | REBUILT (said again): everything, in both games (8 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
  | The job finished.
  | INSTALL COMPLETED. The tree's job then ended with exit code 0: clean.
  | Started 2026-12-31 16:29:08.103; ended 2026-12-31 16:29:18.846; elapsed 000 00:00:10.744.
  | Install_Release - END
  exit code: 0
  CASE R6 PASS
CASE R7: helper 3 (a stand-in): PROD's software and data into the QA
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\helpers\3_QA_Copy_From_PROD_SOFTWARE_AND_DATA_3900X.bat"
  | 
  | Backup (source) : D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip
  | QA (destination): D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | Release ZIP     : D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\RELEASE_3900X_20261231_162757.zip
  | Unpacked at     : D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\RELEASE_3900X_20261231_162757
  | Unpack or reuse this release, check it, and check the backup against QA? (nothing is copied yet) [the rehearsal answers Y]
  | The release folder already exists and will be reused after its own check: "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\RELEASE_3900X_20261231_162757"
  | Install_Release - START
  | Started 2026-12-31 16:29:19.152.
  | Release RELEASE_3900X_20261231_162757: made on 3900X at 2026-12-31 16:27:57.
  |   parts: engine ea1f36c533b7..., updater ea004e48e522..., reporting 889e42ed1512..., root 3ab37fe16b5b..., infrastructure_folders 31ab8b37d4ea..., installer e73224012d30...
  |   methods: 4 named; 4 with their software; 0 retired in DEV; 0 left out (not approved as they stand in DEV, or retired and not held)
  |   DB, the project's software: 73 files, fingerprint 0af1d4bfc628...
  |   DB, the owner's files: none selected
  | This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | Nothing was changed.
  | Started 2026-12-31 16:29:19.152; ended 2026-12-31 16:29:19.199; elapsed 000 00:00:00.047.
  | Install_Release - END
  | Copy_From_Backup - START
  | Started 2026-12-31 16:29:19.400.
  | CHECK OF A BACKUP - D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip (with the release RELEASE_3900X_20261231_162757)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  |   the path-and-CRC check: passed.
  |   kind: a backup of a tree
  |   role (read from its settings file): PROD
  |   instance word (read from its settings file): none
  |   its name says: role PROD, PC 3900X, made 20261231 162828, why "after_job"
  |   installed record: the release RELEASE_3900X_20261231_162757
  |   POWERBALL: last draw in its results file: 1254 (read as text; not a check that the pair is accepted)
  |   OZLOTTO: last draw in its results file: 1584 (read as text; not a check that the pair is accepted)
  |   the engine its calculations were made with: ea1f36c533b7...
  |   a lock inside: no
  |   the results pairs, checked by D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA's own .venv Python (stage 2):
  |   POWERBALL: an accepted pair, through draw 1254
  |   OZLOTTO: an accepted pair, through draw 1584
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\STAGED_PROD_3900X_20261231_162828_after_job_iyfhsg60 was removed.
  | Nothing was changed. Compare what it shows with what you expect, and with the tree you would replace. No check says whether the backup's stored calculations are current.
  | Started 2026-12-31 16:29:19.400; ended 2026-12-31 16:29:20.160; elapsed 000 00:00:00.760.
  | Copy_From_Backup - END
  | 
  | READ BOTH GAMES' PAIR MESSAGES ABOVE. An exit code of 0 does not prove that both pairs were accepted.
  | Are both games' pairs accepted, and shall the copy's plan be shown? [the rehearsal answers Y]
  | Copy_From_Backup - START
  | Started 2026-12-31 16:29:20.364.
  | The release RELEASE_3900X_20261231_162757 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:29 - both of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\STAGED_PROD_3900X_20261231_162828_after_job_cvwo781z\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:29 - both of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | THE PLAN:
  |   source: a PROD backup, staged at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\STAGED_PROD_3900X_20261231_162828_after_job_cvwo781z\backup
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: an established tree
  |   last draws: POWERBALL backup 1254, tree 1254; OZLOTTO backup 1584, tree 1584
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  |   data: both games' accepted pairs, the methods' lists, both OV-1 series, each game's record and the engine's marker are replaced by the backup's; the tree keeps its settings, report settings, logs, reports and inventory (their own test decides what is made again).
  |   software: src (the methods with their start and retirement files), infrastructure\shared, infrastructure\backup, the root files and the installed record are replaced by the backup's; one line naming the backup is added to the record (a trusted snapshot, not an approval: DEV's next release has the last word).
  |   BACKUP_EXCLUDE.ini (what a backup leaves out): the backup holds none, so this tree keeps its own, if it has one.
  |   calculated again: the copied work is judged by the ordinary checks (the engine is the same).
  |   notices about starts and retirements from the next job are expected.
  |   then: the tree's own research job, without fetching.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_162757: 0 new, 0 replaced, 73 already in place
  |   DB, the owner's files: none in this backup (a selection of none)
  | Shown only (--show): nothing was written.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\STAGED_PROD_3900X_20261231_162828_after_job_cvwo781z was removed.
  | Started 2026-12-31 16:29:20.364; ended 2026-12-31 16:29:22.405; elapsed 000 00:00:02.041.
  | Copy_From_Backup - END
  | 
  | Copy software and data from this backup into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA now? [the rehearsal answers Y]
  | Copy_From_Backup - START
  | Started 2026-12-31 16:29:22.608.
  | The release RELEASE_3900X_20261231_162757 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:29 - both of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\STAGED_PROD_3900X_20261231_162828_after_job_e7t6svgj\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:29 - both of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | THE PLAN:
  |   source: a PROD backup, staged at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\STAGED_PROD_3900X_20261231_162828_after_job_e7t6svgj\backup
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: an established tree
  |   last draws: POWERBALL backup 1254, tree 1254; OZLOTTO backup 1584, tree 1584
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  |   data: both games' accepted pairs, the methods' lists, both OV-1 series, each game's record and the engine's marker are replaced by the backup's; the tree keeps its settings, report settings, logs, reports and inventory (their own test decides what is made again).
  |   software: src (the methods with their start and retirement files), infrastructure\shared, infrastructure\backup, the root files and the installed record are replaced by the backup's; one line naming the backup is added to the record (a trusted snapshot, not an approval: DEV's next release has the last word).
  |   BACKUP_EXCLUDE.ini (what a backup leaves out): the backup holds none, so this tree keeps its own, if it has one.
  |   calculated again: the copied work is judged by the ordinary checks (the engine is the same).
  |   notices about starts and retirements from the next job are expected.
  |   then: the tree's own research job, without fetching.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_162757: 0 new, 0 replaced, 73 already in place
  |   DB, the owner's files: none in this backup (a selection of none)
  | Making the backup of the QA tree: 297 files, 31 MB before compression, of which 4 database(s) in DB are 9 MB. Nothing is changed until it is whole.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA\QA_3900X_20261231_162924_before_copy_of_both.zip
  |     it took 1 s
  | Copied: both.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_162757: 0 new, 0 replaced, 73 already in place
  |   DB, the owner's files: none in this backup (a selection of none)
  | Now the tree's own research job (results updater left out: --no-update), under the lock held. At its end it makes a backup of its own, which takes about as long as the one above, and shows nothing until that is made:
  | RESEARCH JOB - START - 2026-12-31 16:29 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 24444
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 19712 25756)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1249).
  | POWERBALL: reports held are stale: E_001/FULL_HISTORY_RAW_COUNTS_V1: its forecasts list changed before its end
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.3 s (longest 0.6 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 32 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1581).
  | OZLOTTO: reports held are stale: E_001/FULL_HISTORY_RAW_COUNTS_V1: its forecasts list changed before its end
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 0.9 s (longest 0.3 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 25 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Making the backup of the QA tree: 297 files, 31 MB before compression, of which 4 database(s) in DB are 9 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA\QA_3900X_20261231_162932_after_job.zip
  |     it took 1 s
  | RESEARCH JOB - END - 2026-12-31 16:29 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 32 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 25 report files. prevailing OV-1: starts at draw 1585; no line yet
  | The job finished.
  | COPY COMPLETED. The tree's job then ended with exit code 0: clean.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\STAGED_PROD_3900X_20261231_162828_after_job_e7t6svgj was removed.
  | Started 2026-12-31 16:29:22.608; ended 2026-12-31 16:29:32.971; elapsed 000 00:00:10.364.
  | Copy_From_Backup - END
  | 
  | DONE: QA copied from "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip".
  exit code: 0
  CASE R7 PASS
CASE R8: helper 4 (a stand-in): PROD's data into DEV
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\helpers\4_DEV_Copy_From_PROD_DATA_3900X.bat"
  | 
  | Backup (source) : D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip
  | DEV (destination): D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
  | Release ZIP     : D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\RELEASE_3900X_20261231_162757.zip
  | Unpacked at     : D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\RELEASE_3900X_20261231_162757
  | Unpack or reuse this release, check it, and check the backup against DEV? (nothing is copied yet) [the rehearsal answers Y]
  | The release folder already exists and will be reused after its own check: "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\RELEASE_3900X_20261231_162757"
  | Install_Release - START
  | Started 2026-12-31 16:29:33.331.
  | Release RELEASE_3900X_20261231_162757: made on 3900X at 2026-12-31 16:27:57.
  |   parts: engine ea1f36c533b7..., updater ea004e48e522..., reporting 889e42ed1512..., root 3ab37fe16b5b..., infrastructure_folders 31ab8b37d4ea..., installer e73224012d30...
  |   methods: 4 named; 4 with their software; 0 retired in DEV; 0 left out (not approved as they stand in DEV, or retired and not held)
  |   DB, the project's software: 73 files, fingerprint 0af1d4bfc628...
  |   DB, the owner's files: none selected
  | This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | Nothing was changed.
  | Started 2026-12-31 16:29:33.331; ended 2026-12-31 16:29:33.379; elapsed 000 00:00:00.048.
  | Install_Release - END
  | Copy_From_Backup - START
  | Started 2026-12-31 16:29:33.635.
  | CHECK OF A BACKUP - D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip (with the release RELEASE_3900X_20261231_162757)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  |   the path-and-CRC check: passed.
  |   kind: a backup of a tree
  |   role (read from its settings file): PROD
  |   instance word (read from its settings file): none
  |   its name says: role PROD, PC 3900X, made 20261231 162828, why "after_job"
  |   installed record: the release RELEASE_3900X_20261231_162757
  |   POWERBALL: last draw in its results file: 1254 (read as text; not a check that the pair is accepted)
  |   OZLOTTO: last draw in its results file: 1584 (read as text; not a check that the pair is accepted)
  |   the engine its calculations were made with: ea1f36c533b7...
  |   a lock inside: no
  |   the results pairs, checked by D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV's own .venv Python (stage 2):
  |   POWERBALL: an accepted pair, through draw 1254
  |   OZLOTTO: an accepted pair, through draw 1584
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\STAGED_PROD_3900X_20261231_162828_after_job_7d9931ds was removed.
  | Nothing was changed. Compare what it shows with what you expect, and with the tree you would replace. No check says whether the backup's stored calculations are current.
  | Started 2026-12-31 16:29:33.635; ended 2026-12-31 16:29:34.494; elapsed 000 00:00:00.859.
  | Copy_From_Backup - END
  | 
  | READ BOTH GAMES' PAIR MESSAGES ABOVE. An exit code of 0 does not prove that both pairs were accepted.
  | Are both games' pairs accepted, and shall the copy's plan be shown? [the rehearsal answers Y]
  | Copy_From_Backup - START
  | Started 2026-12-31 16:29:34.703.
  | The release RELEASE_3900X_20261231_162757 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:29 - data of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\STAGED_PROD_3900X_20261231_162828_after_job_vwjw7s08\backup (removed when this command ends; no code from it is run).
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:29 - data of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
  | THE PLAN:
  |   source: a PROD backup, staged at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\STAGED_PROD_3900X_20261231_162828_after_job_vwjw7s08\backup
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV: an established tree
  |   last draws: POWERBALL backup 1254, tree 1254; OZLOTTO backup 1584, tree 1584
  |   data: both games' accepted pairs, the methods' lists, both OV-1 series, each game's record and the engine's marker are replaced by the backup's; the tree keeps its settings, report settings, logs, reports and inventory (their own test decides what is made again).
  |   calculated again: the copied work is judged by the ordinary checks (the engine is the same).
  |   notices about starts and retirements from the next job are expected.
  |   then: the tree's own research job, without fetching.
  | Shown only (--show): nothing was written.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\STAGED_PROD_3900X_20261231_162828_after_job_vwjw7s08 was removed.
  | Started 2026-12-31 16:29:34.703; ended 2026-12-31 16:29:35.832; elapsed 000 00:00:01.129.
  | Copy_From_Backup - END
  | 
  | READ BOTH GAMES' LAST DRAWS ON EACH SIDE IN THE PLAN ABOVE.
  | Copy the data of this backup into DEV now? [the rehearsal answers Y]
  | Copy_From_Backup - START
  | Started 2026-12-31 16:29:36.035.
  | The release RELEASE_3900X_20261231_162757 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:29 - data of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\STAGED_PROD_3900X_20261231_162828_after_job_fdjshzky\backup (removed when this command ends; no code from it is run).
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:29 - data of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
  | THE PLAN:
  |   source: a PROD backup, staged at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\STAGED_PROD_3900X_20261231_162828_after_job_fdjshzky\backup
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV: an established tree
  |   last draws: POWERBALL backup 1254, tree 1254; OZLOTTO backup 1584, tree 1584
  |   data: both games' accepted pairs, the methods' lists, both OV-1 series, each game's record and the engine's marker are replaced by the backup's; the tree keeps its settings, report settings, logs, reports and inventory (their own test decides what is made again).
  |   calculated again: the copied work is judged by the ordinary checks (the engine is the same).
  |   notices about starts and retirements from the next job are expected.
  |   then: the tree's own research job, without fetching.
  | Making the backup of the DEV tree: 457 files, 49 MB before compression, of which 4 database(s) in DB are 9 MB. Nothing is changed until it is whole.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made of the DEV tree: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\DEV\DEV_3900X_20261231_162936_before_copy_of_data.zip
  |     it took 1 s
  | Copied: data.
  | Now the tree's own research job (results updater left out: --no-update), under the lock held. At its end it makes a backup of its own, which takes about as long as the one above, and shows nothing until that is made:
  | RESEARCH JOB - START - 2026-12-31 16:29 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WARNING W3: POWERBALL: E_001/FULL_HISTORY_RAW_COUNTS_V1: its start differs from the last record (the record: counted from draw 1255, a start draw of 1254; the file now: a start draw of 1591). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING W3: POWERBALL: E_002/RECUR_MEAN_ALL_V1: its start differs from the last record (the record: counted from draw 1255, a start draw of 1254; the file now: a start draw of 1591). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING W3: POWERBALL: E_002/RECUR_MEAN_LAST8_V1: its start differs from the last record (the record: counted from draw 1255, a start draw of 1254; the file now: a start draw of 1591). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING W3: POWERBALL: E_002/RECUR_MEDIAN_ALL_V1: its start differs from the last record (the record: counted from draw 1255, a start draw of 1254; the file now: a start draw of 1591). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING W3: OZLOTTO: E_001/FULL_HISTORY_RAW_COUNTS_V1: its start differs from the last record (the record: counted from draw 1585, a start draw of 1584; the file now: a start draw of 1708). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING W3: OZLOTTO: E_002/RECUR_MEAN_ALL_V1: its start differs from the last record (the record: counted from draw 1585, a start draw of 1584; the file now: a start draw of 1708). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING W3: OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: its start differs from the last record (the record: counted from draw 1585, a start draw of 1584; the file now: a start draw of 1708). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING W3: OZLOTTO: E_002/RECUR_MEDIAN_ALL_V1: its start differs from the last record (the record: counted from draw 1585, a start draw of 1584; the file now: a start draw of 1708). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 21764
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 25668 6760)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: reports held are stale: E_001/FULL_HISTORY_RAW_COUNTS_V1: its forecasts list changed before its end
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.5 s (longest 0.6 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 32 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1581).
  | OZLOTTO: reports held are stale: E_001/FULL_HISTORY_RAW_COUNTS_V1: its forecasts list changed before its end
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.0 s (longest 0.4 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 25 report files. prevailing OV-1: starts at draw 1709; no line yet
  | Making the backup of the DEV tree: 457 files, 49 MB before compression, of which 4 database(s) in DB are 9 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\DEV\DEV_3900X_20261231_162944_after_job.zip
  |     it took 1 s
  | RESEARCH JOB - END - 2026-12-31 16:29 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 32 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 25 report files. prevailing OV-1: starts at draw 1709; no line yet
  | WARNING (said again): W3: POWERBALL: E_001/FULL_HISTORY_RAW_COUNTS_V1: its start differs from the last record (the record: counted from draw 1255, a start draw of 1254; the file now: a start draw of 1591). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING (said again): W3: POWERBALL: E_002/RECUR_MEAN_ALL_V1: its start differs from the last record (the record: counted from draw 1255, a start draw of 1254; the file now: a start draw of 1591). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING (said again): W3: POWERBALL: E_002/RECUR_MEAN_LAST8_V1: its start differs from the last record (the record: counted from draw 1255, a start draw of 1254; the file now: a start draw of 1591). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING (said again): W3: POWERBALL: E_002/RECUR_MEDIAN_ALL_V1: its start differs from the last record (the record: counted from draw 1255, a start draw of 1254; the file now: a start draw of 1591). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING (said again): W3: OZLOTTO: E_001/FULL_HISTORY_RAW_COUNTS_V1: its start differs from the last record (the record: counted from draw 1585, a start draw of 1584; the file now: a start draw of 1708). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING (said again): W3: OZLOTTO: E_002/RECUR_MEAN_ALL_V1: its start differs from the last record (the record: counted from draw 1585, a start draw of 1584; the file now: a start draw of 1708). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING (said again): W3: OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: its start differs from the last record (the record: counted from draw 1585, a start draw of 1584; the file now: a start draw of 1708). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING (said again): W3: OZLOTTO: E_002/RECUR_MEDIAN_ALL_V1: its start differs from the last record (the record: counted from draw 1585, a start draw of 1584; the file now: a start draw of 1708). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | The job finished.
  | COPY COMPLETED. The tree's job then ended with exit code 0: clean.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\unpacked by the helpers\STAGED_PROD_3900X_20261231_162828_after_job_fdjshzky was removed.
  | Started 2026-12-31 16:29:36.035; ended 2026-12-31 16:29:45.912; elapsed 000 00:00:09.876.
  | Copy_From_Backup - END
  | 
  | DONE: DEV's data copied from "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip".
  exit code: 0
  CASE R8 PASS
CASE R9: an empty folder: the new release pauses, with nothing of infrastructure in it yet
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_162757\RELEASE_3900X_20261231_162757\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\fresh_QA"
  | Install_Release - START
  | Started 2026-12-31 16:29:46.150.
  | The release RELEASE_3900X_20261231_162757 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:29 - the release RELEASE_3900X_20261231_162757 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\fresh_QA (stage 1, this PC's own Python)
  | THE PRELIMINARY PLAN (the environment is not ready):
  |   source: the release RELEASE_3900X_20261231_162757 (made on 3900X at 2026-12-31 16:27:57)
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\fresh_QA: an empty folder
  |   environment: the operation pauses after putting in only the five environment files and the two example settings files, because there is no settings file (ENVIRONMENT.ini); there is no .venv (or no .venv\Scripts\python.exe in it)
  |   The full plan cannot be shown until the environment is ready: rebuild it as the instructions will say, then run the same command again.
  | Put in: create_venv.bat, install_upgrade_dependencies_into_venv.bat, activate_venv.bat, deactivate_venv.bat, requirements.txt, ENVIRONMENT.example.ini, REPORT_SETTINGS.example.ini, BACKUP_EXCLUDE.example.ini.
  | NOT FINISHED: paused for the environment. Do this, then run the same command again:
  |   1. Keep this tree's Scheduled Tasks off, and see that no job of it is running.
  |   2. Install Python on this PC if it is not there.
  |   3. Write D:\DELETE_ME\a_p_r_i_r\T057\with spaces\fresh_QA\ENVIRONMENT.ini from ENVIRONMENT.example.ini beside it: role = QA, backup_root, pc (this PC), workers and spread for this PC (the manual, section 5).
  |   4. Delete any old D:\DELETE_ME\a_p_r_i_r\T057\with spaces\fresh_QA\.venv (nothing in it is kept).
  |   5. In D:\DELETE_ME\a_p_r_i_r\T057\with spaces\fresh_QA: create_venv.bat, then install_upgrade_dependencies_into_venv.bat (the scripts just put in; no program makes, fills or deletes a .venv by itself).
  |   6. Run the same Install_Release.bat command again.
  | Started 2026-12-31 16:29:46.150; ended 2026-12-31 16:29:46.300; elapsed 000 00:00:00.150.
  | Install_Release - END
  exit code: 6
  CASE R9 PASS
CASE R10: the study AV in the PROD, on its own invented histories (about a minute)
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\DB\AV\AV_RUN.bat" INVENTED
  | AV_RUN - START - average vectors, INVENTED draws. Started 2026-12-31 16:29:47.130.
  | POWERBALL: draws 1144 to 1597, from invented fair history 1. INVENTED: pure chance.
  |     reading the chance files             0.1 s
  |     pairing                              0.2 s
  |     paths, average arrows and goals      0.6 s
  |     settling the boxes                   6.2 s
  |     WORST by cost                        2.0 s
  |     WORST by density                     1.0 s
  |     scoring                              0.2 s
  |     the two followers                    0.0 s
  |     forecasting the next draw            0.4 s
  |     counting where forecasts fell        0.2 s
  |     the look at the centre               3.9 s
  |     writing the database                 9.9 s
  |     checking the database               40.2 s
  |     all of it                           64.7 s
  |   made: AV_POWERBALL_INVENTED_1_20261231_162947253.sqlite (91 MB); every check passed
  |   its 20 totals are those of history 1 in the chance file: this PC and the cloud agree
  | OZLOTTO: draws 1474 to 1714, from invented fair history 1. INVENTED: pure chance.
  |     reading the chance files             0.1 s
  |     pairing                              0.1 s
  |     paths, average arrows and goals      0.4 s
  |     settling the boxes                   3.9 s
  |     WORST by cost                        1.4 s
  |     WORST by density                     0.8 s
  |     scoring                              0.2 s
  |     the two followers                    0.0 s
  |     forecasting the next draw            0.5 s
  |     counting where forecasts fell        0.2 s
  |     the look at the centre               2.3 s
  |     writing the database                 6.1 s
  |     checking the database               25.4 s
  |     all of it                           41.5 s
  |   made: AV_OZLOTTO_INVENTED_1_20261231_163052161.sqlite (60 MB); every check passed
  |   its 20 totals are those of history 1 in the chance file: this PC and the cloud agree
  |   made: AV_REPORT_INVENTED.html, and in short AV_REPORT_INVENTED.txt (000 00:00:10.077). Open D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\DB\AV_REPORT_INVENTED.html in your browser.
  | When you have read it, these can go: AV_POWERBALL_INVENTED_1_20261231_162947253.sqlite, AV_OZLOTTO_INVENTED_1_20261231_163052161.sqlite, AV_REPORT_INVENTED.html, AV_REPORT_INVENTED.txt
  |   (in D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_PROD\DB). Each backup of this tree carries them until then.
  | Started 2026-12-31 16:29:47.130; ended 2026-12-31 16:31:43.791; elapsed 000 00:01:56.661.
  | AV_RUN - END
  exit code: 0
  CASE R10 PASS
DB CHECK PASS: 10 cases, every one as expected
```

## Copied from D:\DELETE_ME\a_p_r_i_r\T057\links.txt

```text
CASE L0: a later release, in which a method, the reporting part and the updater are changed
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\Make_Installable.bat" ALL INFRA
  | Make_Installable - START
  | Started 2026-12-31 16:31:54.616.
  | flagged: E_001/FULL_HISTORY_RAW_COUNTS_V1 (fingerprint 4cacdff61122...)
  | already flagged, unchanged: E_002/RECUR_MEAN_ALL_V1 (fingerprint 6214b45fbcab...)
  | already flagged, unchanged: E_002/RECUR_MEAN_LAST8_V1 (fingerprint 4a9cec6cb75c...)
  | already flagged, unchanged: E_002/RECUR_MEDIAN_ALL_V1 (fingerprint 6be9053a6c02...)
  | flagged: the infrastructure (engine ea1f36c533b7..., updater 89f4880a5750..., reporting 9ff31357e766..., root files 3ab37fe16b5b..., shared and backup 31ab8b37d4ea..., installer e73224012d30...)
  | Done.
  | Started 2026-12-31 16:31:54.616; ended 2026-12-31 16:31:54.920; elapsed 000 00:00:00.304.
  | Make_Installable - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV\Make_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer"
  | Make_Release - START
  | Started 2026-12-31 16:31:56.105.
  | MAKE RELEASE - START - 2026-12-31 16:31 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV
  | Release made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\RELEASE_3900X_20261231_163156.zip
  |   parts: engine ea1f36c533b7..., updater 89f4880a5750..., reporting 9ff31357e766..., infrastructure_folders 31ab8b37d4ea..., root 3ab37fe16b5b..., installer e73224012d30...
  |   methods: 4 named, 4 with their software, 0 retired in DEV
  |   DB, the project's software: 73 files, fingerprint 0af1d4bfc628...
  |   DB, the owner's files: none selected
  | Next: unpack it whole into a new short folder outside every tree (in that folder: tar -xf "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\RELEASE_3900X_20261231_163156.zip"), then run Install_Release.bat from the unpacked folder.
  | MAKE RELEASE - END - 2026-12-31 16:31
  | Started 2026-12-31 16:31:56.105; ended 2026-12-31 16:31:56.873; elapsed 000 00:00:00.768.
  | Make_Release - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" --show
  | Install_Release - START
  | Started 2026-12-31 16:31:57.295.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:31 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:31 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_163156 (made on 3900X at 2026-12-31 16:31:56)
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: an established tree; it last applied RELEASE_3900X_20261231_162757
  |   last draws in the target: POWERBALL 1254, OZLOTTO 1584
  |   infrastructure: 2 files added or replaced, 0 removed. The engine is the same (only the updater, the reporting part, infrastructure\shared, infrastructure\backup or the root files differ): no forecast or score is made again on its account.
  |   replace: E_001/FULL_HISTORY_RAW_COUNTS_V1 (its results in this tree are made again)
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_163156: 0 new, 0 replaced, 73 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |   then: the tree's own research job, without fetching. Calculated again: the results of the 1 method(s) added or replaced.
  | Shown only (--show): nothing was written.
  | Started 2026-12-31 16:31:57.295; ended 2026-12-31 16:31:58.976; elapsed 000 00:00:01.681.
  | Install_Release - END
  exit code: 0
  CASE L0 PASS
CASE L1: src lies elsewhere, a junction in its place, a file of another's in it
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    mklink /J "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\src"
  | Junction created for D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src <<===>> D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\src
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" --show
  | Install_Release - START
  | Started 2026-12-31 16:31:59.290.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:31 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:31 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src is a link or a junction to another place, not a real folder of this tree. Nothing was written or deleted. Remove the link (never what it points to) and run the command again.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:31:59.290; ended 2026-12-31 16:31:59.912; elapsed 000 00:00:00.623.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 16:32:00.175.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src is a link or a junction to another place, not a real folder of this tree. Nothing was written or deleted. Remove the link (never what it points to) and run the command again.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:00.175; ended 2026-12-31 16:32:00.872; elapsed 000 00:00:00.697.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software --show
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:01.105.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_9vf9druw\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src is a link or a junction to another place, not a real folder of this tree. Nothing was written or deleted. Remove the link (never what it points to) and run the command again.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_9vf9druw was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:01.105; ended 2026-12-31 16:32:02.857; elapsed 000 00:00:01.752.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:03.086.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_rccpm555\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src is a link or a junction to another place, not a real folder of this tree. Nothing was written or deleted. Remove the link (never what it points to) and run the command again.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_rccpm555 was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:03.086; ended 2026-12-31 16:32:04.830; elapsed 000 00:00:01.744.
  | Copy_From_Backup - END
  exit code: 2
  CASE L1 PASS
CASE L2: infrastructure lies elsewhere, a junction in its place, a file of another's in it
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    mklink /J "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\infrastructure"
  | Junction created for D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure <<===>> D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\infrastructure
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" --show
  | Install_Release - START
  | Started 2026-12-31 16:32:05.145.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure is a link or a junction to another place, not a real folder of this tree. Nothing was written or deleted. Remove the link (never what it points to) and run the command again.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:05.145; ended 2026-12-31 16:32:05.797; elapsed 000 00:00:00.651.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 16:32:06.011.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure is a link or a junction to another place, not a real folder of this tree. Nothing was written or deleted. Remove the link (never what it points to) and run the command again.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:06.011; ended 2026-12-31 16:32:06.627; elapsed 000 00:00:00.617.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software --show
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:06.842.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_ekzwhxhn\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure is a link or a junction to another place, not a real folder of this tree. Nothing was written or deleted. Remove the link (never what it points to) and run the command again.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_ekzwhxhn was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:06.842; ended 2026-12-31 16:32:08.594; elapsed 000 00:00:01.753.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:08.809.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_tu7d1l5h\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure is a link or a junction to another place, not a real folder of this tree. Nothing was written or deleted. Remove the link (never what it points to) and run the command again.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_tu7d1l5h was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:08.809; ended 2026-12-31 16:32:10.559; elapsed 000 00:00:01.750.
  | Copy_From_Backup - END
  exit code: 2
  CASE L2 PASS
CASE L3: infrastructure/shared lies elsewhere, a junction in its place, a file of another's in it
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    mklink /J "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\shared" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\infrastructure shared"
  | Junction created for D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\shared <<===>> D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\infrastructure shared
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" --show
  | Install_Release - START
  | Started 2026-12-31 16:32:10.866.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\shared is a link or a junction to another place, not a real folder of this tree. Nothing was written or deleted. Remove the link (never what it points to) and run the command again.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:10.866; ended 2026-12-31 16:32:11.493; elapsed 000 00:00:00.627.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 16:32:11.709.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\shared is a link or a junction to another place, not a real folder of this tree. Nothing was written or deleted. Remove the link (never what it points to) and run the command again.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:11.709; ended 2026-12-31 16:32:12.337; elapsed 000 00:00:00.627.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software --show
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:12.580.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_s7logmca\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\shared is a link or a junction to another place, not a real folder of this tree. Nothing was written or deleted. Remove the link (never what it points to) and run the command again.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_s7logmca was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:12.580; ended 2026-12-31 16:32:14.325; elapsed 000 00:00:01.745.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:14.543.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_z4qsdff2\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\shared is a link or a junction to another place, not a real folder of this tree. Nothing was written or deleted. Remove the link (never what it points to) and run the command again.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_z4qsdff2 was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:14.543; ended 2026-12-31 16:32:16.293; elapsed 000 00:00:01.749.
  | Copy_From_Backup - END
  exit code: 2
  CASE L3 PASS
CASE L4: infrastructure/backup lies elsewhere, a junction in its place, a file of another's in it
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    mklink /J "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\backup" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\infrastructure backup"
  | Junction created for D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\backup <<===>> D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\infrastructure backup
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" --show
  | Install_Release - START
  | Started 2026-12-31 16:32:16.596.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\backup is a link or a junction to another place, not a real folder of this tree. Nothing was written or deleted. Remove the link (never what it points to) and run the command again.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:16.596; ended 2026-12-31 16:32:17.218; elapsed 000 00:00:00.623.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 16:32:17.432.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\backup is a link or a junction to another place, not a real folder of this tree. Nothing was written or deleted. Remove the link (never what it points to) and run the command again.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:17.432; ended 2026-12-31 16:32:18.050; elapsed 000 00:00:00.617.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software --show
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:18.264.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_d9fqhzh0\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\backup is a link or a junction to another place, not a real folder of this tree. Nothing was written or deleted. Remove the link (never what it points to) and run the command again.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_d9fqhzh0 was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:18.264; ended 2026-12-31 16:32:20.008; elapsed 000 00:00:01.745.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:20.222.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_n7u1t7io\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\backup is a link or a junction to another place, not a real folder of this tree. Nothing was written or deleted. Remove the link (never what it points to) and run the command again.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_n7u1t7io was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:20.222; ended 2026-12-31 16:32:21.968; elapsed 000 00:00:01.746.
  | Copy_From_Backup - END
  exit code: 2
  CASE L4 PASS
CASE L5: src/reporting lies elsewhere, a junction in its place, a file of another's in it
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    mklink /J "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\reporting" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\src reporting"
  | Junction created for D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\reporting <<===>> D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\src reporting
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" --show
  | Install_Release - START
  | Started 2026-12-31 16:32:22.273.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\reporting is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:22.273; ended 2026-12-31 16:32:22.896; elapsed 000 00:00:00.623.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 16:32:23.110.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\reporting is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:23.110; ended 2026-12-31 16:32:23.726; elapsed 000 00:00:00.617.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software --show
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:23.946.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_svr_k_01\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\reporting is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_svr_k_01 was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:23.946; ended 2026-12-31 16:32:25.693; elapsed 000 00:00:01.747.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:25.910.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_c6d6vxml\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\reporting is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_c6d6vxml was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:25.910; ended 2026-12-31 16:32:27.651; elapsed 000 00:00:01.741.
  | Copy_From_Backup - END
  exit code: 2
  CASE L5 PASS
CASE L6: src/updater lies elsewhere, a junction in its place, a file of another's in it
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    mklink /J "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\updater" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\src updater"
  | Junction created for D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\updater <<===>> D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\src updater
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" --show
  | Install_Release - START
  | Started 2026-12-31 16:32:27.959.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\updater is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:27.959; ended 2026-12-31 16:32:28.581; elapsed 000 00:00:00.622.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 16:32:28.796.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\updater is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:28.796; ended 2026-12-31 16:32:29.411; elapsed 000 00:00:00.615.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software --show
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:29.624.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_lol8cd4k\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\updater is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_lol8cd4k was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:29.624; ended 2026-12-31 16:32:31.367; elapsed 000 00:00:01.742.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:31.581.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_kpswmfp1\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\updater is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_kpswmfp1 was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:31.581; ended 2026-12-31 16:32:33.323; elapsed 000 00:00:01.742.
  | Copy_From_Backup - END
  exit code: 2
  CASE L6 PASS
CASE L7: src/methods lies elsewhere, a junction in its place, a file of another's in it
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    mklink /J "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\methods" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\src methods"
  | Junction created for D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\methods <<===>> D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\src methods
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" --show
  | Install_Release - START
  | Started 2026-12-31 16:32:33.634.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\methods is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:33.634; ended 2026-12-31 16:32:34.255; elapsed 000 00:00:00.621.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 16:32:34.472.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\methods is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:34.472; ended 2026-12-31 16:32:35.088; elapsed 000 00:00:00.616.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software --show
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:35.305.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_5_0yl3c1\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\methods is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_5_0yl3c1 was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:35.305; ended 2026-12-31 16:32:37.049; elapsed 000 00:00:01.744.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:37.267.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_1xma3un8\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\methods is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_1xma3un8 was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:37.267; ended 2026-12-31 16:32:39.011; elapsed 000 00:00:01.744.
  | Copy_From_Backup - END
  exit code: 2
  CASE L7 PASS
CASE L8: src/methods/E_001 lies elsewhere, a junction in its place, a file of another's in it
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    mklink /J "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\methods\E_001" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\src methods E_001"
  | Junction created for D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\methods\E_001 <<===>> D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\src methods E_001
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" --show
  | Install_Release - START
  | Started 2026-12-31 16:32:39.318.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\methods\E_001 is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:39.318; ended 2026-12-31 16:32:39.941; elapsed 000 00:00:00.622.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 16:32:40.155.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\methods\E_001 is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:40.155; ended 2026-12-31 16:32:40.777; elapsed 000 00:00:00.622.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software --show
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:40.992.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_rs2mwy9n\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\methods\E_001 is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_rs2mwy9n was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:40.992; ended 2026-12-31 16:32:42.739; elapsed 000 00:00:01.747.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:42.953.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_xr8xzy3h\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\src\methods\E_001 is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_xr8xzy3h was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:42.953; ended 2026-12-31 16:32:44.733; elapsed 000 00:00:01.780.
  | Copy_From_Backup - END
  exit code: 2
  CASE L8 PASS
CASE L9: infrastructure/shared/of_his_own lies elsewhere, a junction in its place, a file of another's in it
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    mklink /J "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\shared\of_his_own" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\infrastructure shared of_his_own"
  | Junction created for D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\shared\of_his_own <<===>> D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\infrastructure shared of_his_own
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" --show
  | Install_Release - START
  | Started 2026-12-31 16:32:45.039.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\shared\of_his_own is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:45.039; ended 2026-12-31 16:32:45.662; elapsed 000 00:00:00.623.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 16:32:45.876.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\shared\of_his_own is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:45.876; ended 2026-12-31 16:32:46.495; elapsed 000 00:00:00.620.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software --show
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:46.712.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_5l0yg4yv\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\shared\of_his_own is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_5l0yg4yv was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:46.712; ended 2026-12-31 16:32:48.460; elapsed 000 00:00:01.748.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:48.677.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_jcjrpmw9\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\shared\of_his_own is a link or a junction to another place, not a folder of its own. Remove the link (never what it points to). Nothing was changed.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_jcjrpmw9 was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:48.677; ended 2026-12-31 16:32:50.428; elapsed 000 00:00:01.751.
  | Copy_From_Backup - END
  exit code: 2
  CASE L9 PASS
CASE L10: a file where infrastructure must be
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" --show
  | Install_Release - START
  | Started 2026-12-31 16:32:50.705.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure is not a real folder of this tree (it is a file, or its real place is D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure). Nothing was written or deleted. Put it right by hand and run the command again.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:50.705; ended 2026-12-31 16:32:51.326; elapsed 000 00:00:00.620.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 16:32:51.542.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure is not a real folder of this tree (it is a file, or its real place is D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure). Nothing was written or deleted. Put it right by hand and run the command again.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:51.542; ended 2026-12-31 16:32:52.160; elapsed 000 00:00:00.618.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software --show
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:52.373.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_tira81iq\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure is not a real folder of this tree (it is a file, or its real place is D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure). Nothing was written or deleted. Put it right by hand and run the command again.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_tira81iq was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:52.373; ended 2026-12-31 16:32:54.118; elapsed 000 00:00:01.744.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:54.332.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_d5grf1aq\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure is not a real folder of this tree (it is a file, or its real place is D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure). Nothing was written or deleted. Put it right by hand and run the command again.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_d5grf1aq was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:54.332; ended 2026-12-31 16:32:56.084; elapsed 000 00:00:01.752.
  | Copy_From_Backup - END
  exit code: 2
  CASE L10 PASS
CASE L11: a folder that may not be listed: refused by name, never taken for empty
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    icacls "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\backup" /deny "*S-1-1-0:(RD)"
  | processed file: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\backup
  | Successfully processed 1 files; Failed processing 0 files
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" --show
  | Install_Release - START
  | Started 2026-12-31 16:32:56.390.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: [WinError 5] Access is denied: 'D:\\DELETE_ME\\a_p_r_i_r\\T057\\with spaces\\w_QA\\infrastructure\\backup'. Nothing was changed.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:56.390; ended 2026-12-31 16:32:57.014; elapsed 000 00:00:00.623.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 16:32:57.226.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:32 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: [WinError 5] Access is denied: 'D:\\DELETE_ME\\a_p_r_i_r\\T057\\with spaces\\w_QA\\infrastructure\\backup'. Nothing was changed.
  | HOW TO INSTALL A RELEASE (the manual, section 11.2):
  |   1. In DEV, Make_Release.bat writes the release ZIP, RELEASE_<PC>_<date>_<time>.zip. Normally use the latest
  |      approved one; keep it in a transfer folder on this PC. (A release ZIP, not a backup ZIP.)
  |   2. Unpack the WHOLE release ZIP into a new, empty folder outside every tree. If anything about the release is
  |      refused, delete that folder and unpack the ZIP again.
  |   3. The target: for a new tree, an empty folder whose name ends in QA or PROD; for an update, the tree itself, with
  |      nothing of it running (its Scheduled Tasks off). An established tree is backed up before it is changed.
  |   4. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      see the plan first, giving the target's full path:
  |        Install_Release.bat G:\a_p_r_i_r_QA --show
  |   5. Then the same command without --show. Add --older only to install a release older than the tree last applied.
  |   6. If it ends NOT FINISHED (exit 6), do the environment steps it gives, then run step 5 again.
  |   7. Install_Release.bat --check only checks the unpacked release; it changes nothing.
  | Started 2026-12-31 16:32:57.226; ended 2026-12-31 16:32:57.841; elapsed 000 00:00:00.615.
  | Install_Release - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software --show
  | Copy_From_Backup - START
  | Started 2026-12-31 16:32:58.056.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_kcjom3ya\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:32 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: [WinError 5] Access is denied: 'D:\\DELETE_ME\\a_p_r_i_r\\T057\\with spaces\\w_QA\\infrastructure\\backup'. Nothing was changed.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_kcjom3ya was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:32:58.056; ended 2026-12-31 16:32:59.801; elapsed 000 00:00:01.745.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software
  | Copy_From_Backup - START
  | Started 2026-12-31 16:33:00.017.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:33 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_282pjgjk\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:33 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | REFUSED: [WinError 5] Access is denied: 'D:\\DELETE_ME\\a_p_r_i_r\\T057\\with spaces\\w_QA\\infrastructure\\backup'. Nothing was changed.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_282pjgjk was removed.
  | HOW TO COPY FROM A BACKUP (the manual, section 11.3):
  |   1. Use an unpacked release: normally the latest approved, made in DEV by Make_Release.bat and kept in this PC's
  |      transfer folder, unpacked whole into a new folder outside every tree.
  |   2. Choose the backup ZIP (ROLE_PC_date_time_why.zip, in a backup folder; not a release ZIP) and the scope:
  |      data (a PROD's or a QA's into DEV, a PROD's into a QA), software (a PROD's into a QA), or both (a PROD's into
  |      a QA, or into a PROD or an empty _PROD folder). Nothing of the target may be running.
  |   3. In a command window in the unpacked release folder (for example D:\transfer\RELEASE_3900X_20261215_203000),
  |      look at the backup first (it changes nothing), giving full paths; with a tree named, its .venv checks the pairs:
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA
  |      or, with no healthy tree (for a restore), the backup alone (its pairs are then not checked):
  |        Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip
  |      If the pair check is "not completed", the backup has not failed: name a tree whose .venv is ready, or rebuild
  |      that tree's .venv with its own environment scripts.
  |   4. See the plan:
  |        Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_job.zip G:\a_p_r_i_r_QA data --show
  |   5. Then the same command without --show (the target is backed up first). Add --older only to copy older data or
  |      software than the tree holds.
  |   6. If it ends NOT FINISHED (exit 6), or is refused because the target's .venv is not at its list, do the
  |      environment steps it gives, then run step 5 again.
  | Started 2026-12-31 16:33:00.017; ended 2026-12-31 16:33:01.912; elapsed 000 00:00:01.895.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    icacls "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\backup" /remove:d "*S-1-1-0"
  | processed file: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\infrastructure\backup
  | Successfully processed 1 files; Failed processing 0 files
  exit code: 0
  CASE L11 PASS
CASE L12: a fact, and no verdict: what an ordinary backup does at a junction in DB, where the owner may well have one
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    mklink /J "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\DB\his" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\a folder of his"
  | Junction created for D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\DB\his <<===>> D:\DELETE_ME\a_p_r_i_r\T057\with spaces\elsewhere\a folder of his
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\Backup.bat"
  | Backup - START
  | Started 2026-12-31 16:33:02.110.
  | Making a backup of this tree. With large databases in DB that takes minutes; it says how far it has come.
  | Making the backup of the QA tree: 298 files, 31 MB before compression, of which 4 database(s) in DB are 9 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made of the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA\QA_3900X_20261231_163302_on_demand.zip
  |     it took 1 s
  | Started 2026-12-31 16:33:02.110; ended 2026-12-31 16:33:02.907; elapsed 000 00:00:00.797.
  | Backup - END
  exit code: 0
  SEEN: the backup holds the file that lies behind the junction
  CASE L12 PASS
CASE L13: every folder in its place again: the same two commands do their work
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 16:33:03.125.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:33 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:33 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_163156 (made on 3900X at 2026-12-31 16:31:56)
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: an established tree; it last applied RELEASE_3900X_20261231_162757
  |   last draws in the target: POWERBALL 1254, OZLOTTO 1584
  |   infrastructure: 2 files added or replaced, 0 removed. The engine is the same (only the updater, the reporting part, infrastructure\shared, infrastructure\backup or the root files differ): no forecast or score is made again on its account.
  |   replace: E_001/FULL_HISTORY_RAW_COUNTS_V1 (its results in this tree are made again)
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_163156: 0 new, 0 replaced, 73 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |   then: the tree's own research job, without fetching. Calculated again: the results of the 1 method(s) added or replaced.
  | Making the backup of the QA tree: 297 files, 31 MB before compression, of which 4 database(s) in DB are 9 MB. Nothing is changed until it is whole.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA\QA_3900X_20261231_163303_before_install.zip
  |     it took 1 s
  |   infrastructure: 2 files added or replaced, 0 removed. The engine is the same (only the updater, the reporting part, infrastructure\shared, infrastructure\backup or the root files differ): no forecast or score is made again on its account.
  |   replace: E_001/FULL_HISTORY_RAW_COUNTS_V1 (its results in this tree are made again)
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_163156: 0 new, 0 replaced, 73 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  | The installed record names RELEASE_3900X_20261231_163156 and 4 method(s) the tree is authorised to hold.
  | Now the tree's own research job (results updater left out: --no-update), under the lock held. At its end it makes a backup of its own, which takes about as long as the one above, and shows nothing until that is made:
  | RESEARCH JOB - START - 2026-12-31 16:33 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | POWERBALL: E_001/FULL_HISTORY_RAW_COUNTS_V1 is a new version since the last record: it counts afresh.
  | OZLOTTO: E_001/FULL_HISTORY_RAW_COUNTS_V1 is a new version since the last record: it counts afresh.
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 26144
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 14496 25936)
  | REBUILD: POWERBALL: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 111 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.00 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1251).
  | POWERBALL: reports held are stale: the reporting part changed; the methods, a fingerprint, a first target, an establishment draw or a retirement changed
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.3 s (longest 0.6 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 111 forecasts, 110 scores, 1 series files, 32 report files. prevailing OV-1: starts at draw 1255; no line yet
  | REBUILD: OZLOTTO: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: processed target draw 1499 (results on file through 1584); so far 25 forecasts and 25 scores written
  | OZLOTTO: processed target draw 1524 (results on file through 1584); so far 50 forecasts and 50 scores written
  | OZLOTTO: processed target draw 1549 (results on file through 1584); so far 75 forecasts and 75 scores written
  | OZLOTTO: processed target draw 1574 (results on file through 1584); so far 100 forecasts and 100 scores written
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 111 calculations (forecasts, NO_FORECASTs and failures), 0.2 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.2 s for 111 calls (mean 0.002 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1579).
  | OZLOTTO: reports held are stale: the reporting part changed; the methods, a fingerprint, a first target, an establishment draw or a retirement changed
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 0.9 s (longest 0.3 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 111 forecasts, 110 scores, 1 series files, 25 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Making the backup of the QA tree: 297 files, 31 MB before compression, of which 4 database(s) in DB are 9 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA\QA_3900X_20261231_163311_after_job.zip
  |     it took 1 s
  | RESEARCH JOB - END - 2026-12-31 16:33 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 111 forecasts, 110 scores, 1 series files, 32 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 111 forecasts, 110 scores, 1 series files, 25 report files. prevailing OV-1: starts at draw 1585; no line yet
  | REBUILT (said again): POWERBALL: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
  | REBUILT (said again): OZLOTTO: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
  | The job finished.
  | INSTALL COMPLETED. The tree's job then ended with exit code 0: clean.
  | Started 2026-12-31 16:33:03.125; ended 2026-12-31 16:33:12.814; elapsed 000 00:00:09.689.
  | Install_Release - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA" software --older
  | Copy_From_Backup - START
  | Started 2026-12-31 16:33:13.037.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 16:33 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_162828_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_fjv5d7hq\backup (removed when this command ends; no code from it is run).
  |   the tree last applied RELEASE_3900X_20261231_163156; RELEASE_3900X_20261231_162757 is older or of unknown order: accepted with --older.
  |   the tree last applied RELEASE_3900X_20261231_163156; RELEASE_3900X_20261231_162757 is older or of unknown order: accepted with --older.
  |   the DB software of RELEASE_3900X_20261231_162757 may lack definitions archived since.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 16:33 - software of D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\PROD\PROD_3900X_20261231_162828_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | THE PLAN:
  |   source: a PROD backup, staged at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_fjv5d7hq\backup
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: an established tree
  |   last draws: POWERBALL backup 1254, tree 1254; OZLOTTO backup 1584, tree 1584
  |   the tree last applied RELEASE_3900X_20261231_163156; RELEASE_3900X_20261231_162757 is older or of unknown order: accepted with --older.
  |   the tree last applied RELEASE_3900X_20261231_163156; RELEASE_3900X_20261231_162757 is older or of unknown order: accepted with --older.
  |   the DB software of RELEASE_3900X_20261231_162757 may lack definitions archived since.
  |   software: src (the methods with their start and retirement files), infrastructure\shared, infrastructure\backup, the root files and the installed record are replaced by the backup's; one line naming the backup is added to the record (a trusted snapshot, not an approval: DEV's next release has the last word).
  |   BACKUP_EXCLUDE.ini (what a backup leaves out): the backup holds none, so this tree keeps its own, if it has one.
  |   calculated again: the stored work is judged by the ordinary checks (the arriving engine is the one the tree's stored work was made with).
  |   then: the tree's own research job, without fetching.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_162757: 0 new, 0 replaced, 73 already in place
  |   DB, the owner's files: none in this backup (a selection of none)
  | Making the backup of the QA tree: 297 files, 31 MB before compression, of which 4 database(s) in DB are 9 MB. Nothing is changed until it is whole.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA\QA_3900X_20261231_163314_before_copy_of_software.zip
  |     it took 1 s
  | Copied: software.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_162757: 0 new, 0 replaced, 73 already in place
  |   DB, the owner's files: none in this backup (a selection of none)
  | Now the tree's own research job (results updater left out: --no-update), under the lock held. At its end it makes a backup of its own, which takes about as long as the one above, and shows nothing until that is made:
  | RESEARCH JOB - START - 2026-12-31 16:33 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | POWERBALL: E_001/FULL_HISTORY_RAW_COUNTS_V1 is a new version since the last record: it counts afresh.
  | OZLOTTO: E_001/FULL_HISTORY_RAW_COUNTS_V1 is a new version since the last record: it counts afresh.
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 16936
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 11856 6596)
  | REBUILD: POWERBALL: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 111 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.00 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: reports held are stale: the reporting part changed; the methods, a fingerprint, a first target, an establishment draw or a retirement changed
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.6 s (longest 0.7 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 111 forecasts, 110 scores, 0 series files, 30 report files. prevailing OV-1: starts at draw 1255; no line yet
  | REBUILD: OZLOTTO: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: processed target draw 1499 (results on file through 1584); so far 25 forecasts and 25 scores written
  | OZLOTTO: processed target draw 1524 (results on file through 1584); so far 50 forecasts and 50 scores written
  | OZLOTTO: processed target draw 1549 (results on file through 1584); so far 75 forecasts and 75 scores written
  | OZLOTTO: processed target draw 1574 (results on file through 1584); so far 100 forecasts and 100 scores written
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 111 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1581).
  | OZLOTTO: reports held are stale: the reporting part changed; the methods, a fingerprint, a first target, an establishment draw or a retirement changed
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.1 s (longest 0.4 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 111 forecasts, 110 scores, 0 series files, 23 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Making the backup of the QA tree: 297 files, 31 MB before compression, of which 4 database(s) in DB are 9 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA\QA_3900X_20261231_163323_after_job.zip
  |     it took 1 s
  | RESEARCH JOB - END - 2026-12-31 16:33 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 111 forecasts, 110 scores, 0 series files, 30 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 111 forecasts, 110 scores, 0 series files, 23 report files. prevailing OV-1: starts at draw 1585; no line yet
  | REBUILT (said again): POWERBALL: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
  | REBUILT (said again): OZLOTTO: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
  | The job finished.
  | COPY COMPLETED. The tree's job then ended with exit code 0: clean.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\STAGED_PROD_3900X_20261231_162828_after_job_fjv5d7hq was removed.
  | Started 2026-12-31 16:33:13.037; ended 2026-12-31 16:33:24.378; elapsed 000 00:00:11.341.
  | Copy_From_Backup - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T057\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\transfer\unpacked_163156\RELEASE_3900X_20261231_163156\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 16:33:24.592.
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 16:33 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_163156 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 16:33 - the release RELEASE_3900X_20261231_163156 into D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  |   the tree last applied RELEASE_3900X_20261231_162757; this release is later.
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_163156 (made on 3900X at 2026-12-31 16:31:56)
  |   target: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA: an established tree; it last applied RELEASE_3900X_20261231_162757
  |   last draws in the target: POWERBALL 1254, OZLOTTO 1584
  |   infrastructure: 2 files added or replaced, 0 removed. The engine is the same (only the updater, the reporting part, infrastructure\shared, infrastructure\backup or the root files differ): no forecast or score is made again on its account.
  |   replace: E_001/FULL_HISTORY_RAW_COUNTS_V1 (its results in this tree are made again)
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_163156: 0 new, 0 replaced, 73 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |   then: the tree's own research job, without fetching. Calculated again: the results of the 1 method(s) added or replaced.
  | Making the backup of the QA tree: 297 files, 31 MB before compression, of which 4 database(s) in DB are 9 MB. Nothing is changed until it is whole.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA\QA_3900X_20261231_163325_before_install.zip
  |     it took 1 s
  |   infrastructure: 2 files added or replaced, 0 removed. The engine is the same (only the updater, the reporting part, infrastructure\shared, infrastructure\backup or the root files differ): no forecast or score is made again on its account.
  |   replace: E_001/FULL_HISTORY_RAW_COUNTS_V1 (its results in this tree are made again)
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_163156: 0 new, 0 replaced, 73 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  | The installed record names RELEASE_3900X_20261231_163156 and 4 method(s) the tree is authorised to hold.
  | Now the tree's own research job (results updater left out: --no-update), under the lock held. At its end it makes a backup of its own, which takes about as long as the one above, and shows nothing until that is made:
  | RESEARCH JOB - START - 2026-12-31 16:33 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | POWERBALL: E_001/FULL_HISTORY_RAW_COUNTS_V1 is a new version since the last record: it counts afresh.
  | OZLOTTO: E_001/FULL_HISTORY_RAW_COUNTS_V1 is a new version since the last record: it counts afresh.
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 20292
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 13480 9696)
  | REBUILD: POWERBALL: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 111 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.00 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: reports held are stale: the reporting part changed; the methods, a fingerprint, a first target, an establishment draw or a retirement changed
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.4 s (longest 0.6 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 111 forecasts, 110 scores, 0 series files, 30 report files. prevailing OV-1: starts at draw 1255; no line yet
  | REBUILD: OZLOTTO: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: processed target draw 1499 (results on file through 1584); so far 25 forecasts and 25 scores written
  | OZLOTTO: processed target draw 1524 (results on file through 1584); so far 50 forecasts and 50 scores written
  | OZLOTTO: processed target draw 1549 (results on file through 1584); so far 75 forecasts and 75 scores written
  | OZLOTTO: processed target draw 1574 (results on file through 1584); so far 100 forecasts and 100 scores written
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 111 calculations (forecasts, NO_FORECASTs and failures), 0.2 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.2 s for 111 calls (mean 0.002 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1584).
  | OZLOTTO: reports held are stale: the reporting part changed; the methods, a fingerprint, a first target, an establishment draw or a retirement changed
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.0 s (longest 0.4 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 111 forecasts, 110 scores, 0 series files, 23 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Making the backup of the QA tree: 297 files, 31 MB before compression, of which 4 database(s) in DB are 9 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\QA\QA_3900X_20261231_163333_after_job.zip
  |     it took 1 s
  | RESEARCH JOB - END - 2026-12-31 16:33 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 111 forecasts, 110 scores, 0 series files, 30 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 111 forecasts, 110 scores, 0 series files, 23 report files. prevailing OV-1: starts at draw 1585; no line yet
  | REBUILT (said again): POWERBALL: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
  | REBUILT (said again): OZLOTTO: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
  | The job finished.
  | INSTALL COMPLETED. The tree's job then ended with exit code 0: clean.
  | Started 2026-12-31 16:33:24.592; ended 2026-12-31 16:33:34.202; elapsed 000 00:00:09.610.
  | Install_Release - END
  exit code: 0
  CASE L13 PASS
DB CHECK PASS: 14 cases, every one as expected
```
