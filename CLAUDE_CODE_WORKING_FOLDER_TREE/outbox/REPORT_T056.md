# REPORT_T056 - RAT-202 on Windows: infrastructure apart from research, from today's release to the new one and back

RESULT: STOP at step 10

- Task file: inbox/TASK_T056.md (r2) at main-repository commit fa896cbf9f4cc7d4f1551a7d50bb8431277713c5 (the file's own last commit: d783df0023e98441ae5f9ef23837eee3aa93e6d7)
- Run by: Claude Code (local runner), 31 December 2026; the report written from 14:44 (+10:30)
- Owner options used: defaults; started by the project owner with the words "Do CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056.md"
- Machine: Windows 11 Pro 10.0.26300; Python 3.15.3 at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe (as an interpreter only, -I -B)

At step 10, 5 of the 10 cases were not as expected: R4, R5, R6, R7, R8. Steps 11 and 12 (cases L0 to L13, and the project's own tests) were NOT run.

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
| 10 | Cases R1 to R10 | 1 | STOP: 5 of 10 cases not as expected: R4, R5, R6, R7, R8 |
| 11 | Cases L0 to L13 | not run | - |
| 12 | The project's own tests | not run | - |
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
00f320cc24797c7b6418a3df7baf0dc008d644cc
git log --format=%H -1 -- a_p_r_i_r_DEV
908a3f99d4711492c30a10e1182656e9a90bb25b
```

### Step 2

```text
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T056"; echo "EXIT $?"
```
```text
real path of the scratch folder: D:\DELETE_ME
folders on the way that are links or junctions: []
task folder: D:\DELETE_ME\a_p_r_i_r\T056 (not there yet)
SCRATCH CHECK PASS
EXIT 0
```

### Step 3

```text
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T056/tmp" "D:/DELETE_ME/a_p_r_i_r/T056/pip_cache" && cd "D:/DELETE_ME/a_p_r_i_r/T056" && TMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B -c "import sys; print('Python', sys.version.split()[0])"; echo "EXIT $?"
```
```text
Python 3.15.3
EXIT 0
```
```text
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV ':!a_p_r_i_r_DEV/DB/DB_INSTALL_OWNER.ini' > "D:/DELETE_ME/a_p_r_i_r/T056/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T056" && TMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T056\files.txt" "D:\DELETE_ME\a_p_r_i_r\T056\s_DEV"; echo "EXIT $?"
```
```text
files listed: 853; copied and read back: 853; families kept: all
COPY PASS
EXIT 0
```
```text
cd "D:/DELETE_ME/a_p_r_i_r/T056" && TMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" software "D:\DELETE_ME\a_p_r_i_r\T056" "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality"; echo "EXIT $?"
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
cd "D:/DELETE_ME/a_p_r_i_r/T056" && TMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" settings "D:\DELETE_ME\a_p_r_i_r\T056" DEV; echo "EXIT $?"
```
```text
; Written by TASK_T053 for a scratch tree. The scratch trees and their backup folders:
; [DEV] tree_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV
; [DEV] backup_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\DEV
; [QA] tree_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
; [QA] backup_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\QA
; [PROD] tree_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD
; [PROD] backup_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD
[environment]
role = DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\DEV
pc = 3900X
workers = 2
every path above lies under D:\DELETE_ME
SETTINGS PASS
EXIT 0
```

### Step 5

```text
cd "D:/DELETE_ME/a_p_r_i_r/T056" && TMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T056\pip_cache' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" environment "D:\DELETE_ME\a_p_r_i_r\T056" DEV > "D:/DELETE_ME/a_p_r_i_r/T056/env_DEV.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T056/env_DEV.txt"
```
```text
EXIT 0
  CASE E_DEV PASS
DB CHECK PASS: 1 cases, every one as expected
```

### Step 6

```text
cd "D:/DELETE_ME/a_p_r_i_r/T056" && TMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" before "D:\DELETE_ME\a_p_r_i_r\T056" > "D:/DELETE_ME/a_p_r_i_r/T056/before.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T056/before.txt"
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
cd "D:/DELETE_ME/a_p_r_i_r/T056" && TMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" settings "D:\DELETE_ME\a_p_r_i_r\T056" QA; echo "EXIT $?"
```
```text
; Written by TASK_T053 for a scratch tree. The scratch trees and their backup folders:
; [DEV] tree_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV
; [DEV] backup_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\DEV
; [QA] tree_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
; [QA] backup_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\QA
; [PROD] tree_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD
; [PROD] backup_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD
[environment]
role = QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\QA
pc = 3900X
workers = 2
every path above lies under D:\DELETE_ME
SETTINGS PASS
EXIT 0
```
```text
cd "D:/DELETE_ME/a_p_r_i_r/T056" && TMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" settings "D:\DELETE_ME\a_p_r_i_r\T056" PROD; echo "EXIT $?"
```
```text
; Written by TASK_T053 for a scratch tree. The scratch trees and their backup folders:
; [DEV] tree_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV
; [DEV] backup_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\DEV
; [QA] tree_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
; [QA] backup_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\QA
; [PROD] tree_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD
; [PROD] backup_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD
[environment]
role = PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD
pc = 3900X
workers = 2
every path above lies under D:\DELETE_ME
SETTINGS PASS
EXIT 0
```
```text
cd "D:/DELETE_ME/a_p_r_i_r/T056" && TMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T056\pip_cache' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" environment "D:\DELETE_ME\a_p_r_i_r\T056" QA > "D:/DELETE_ME/a_p_r_i_r/T056/env_QA.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T056/env_QA.txt"
```
```text
EXIT 0
  CASE E_QA PASS
DB CHECK PASS: 1 cases, every one as expected
```
```text
cd "D:/DELETE_ME/a_p_r_i_r/T056" && TMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T056\pip_cache' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" environment "D:\DELETE_ME\a_p_r_i_r\T056" PROD > "D:/DELETE_ME/a_p_r_i_r/T056/env_PROD.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T056/env_PROD.txt"
```
```text
EXIT 0
  CASE E_PROD PASS
DB CHECK PASS: 1 cases, every one as expected
```

### Step 8

```text
cd "D:/DELETE_ME/a_p_r_i_r/T056" && TMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" today "D:\DELETE_ME\a_p_r_i_r\T056" > "D:/DELETE_ME/a_p_r_i_r/T056/today.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T056/today.txt"
```
```text
EXIT 0
  CASE O4_QA PASS
  CASE O4_PROD PASS
DB CHECK PASS: 2 cases, every one as expected
```

### Step 9

```text
cd "D:/DELETE_ME/a_p_r_i_r/T056" && TMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" pull "D:\DELETE_ME\a_p_r_i_r\T056" > "D:/DELETE_ME/a_p_r_i_r/T056/pull.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T056/pull.txt"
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

### Step 10 (the STOP)

```text
cd "D:/DELETE_ME/a_p_r_i_r/T056" && TMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T056\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" receive "D:\DELETE_ME\a_p_r_i_r\T056" "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" > "D:/DELETE_ME/a_p_r_i_r/T056/receive.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T056/receive.txt"
```
```text
EXIT 1
  CASE R1 PASS
  CASE R2 PASS
  CASE R3 PASS
  > NOT SO: the exit code is 0 (it is 128)
  > NOT SO: it says "DONE:"
  > NOT SO: the QA has the new layout, and nothing of the old
  CASE R4 NOT AS EXPECTED
  > NOT SO: the exit code is 2 (it is 0)
  > NOT SO: it says "--older"
  > NOT SO: the exit code is 2 (it is 0)
  > NOT SO: the exit code is 2 (it is 0)
  > NOT SO: it says "--older"
  > NOT SO: not a file of the QA is changed
  CASE R5 NOT AS EXPECTED
  > NOT SO: it says "are taken away from this tree"
  CASE R6 NOT AS EXPECTED
  > NOT SO: the exit code is 0 (it is 128)
  > NOT SO: it says "DONE:"
  CASE R7 NOT AS EXPECTED
  > NOT SO: the exit code is 0 (it is 128)
  > NOT SO: it says "DONE:"
  CASE R8 NOT AS EXPECTED
  CASE R9 PASS
  CASE R10 PASS
STOP: 5 of 10 cases not as expected: R4, R5, R6, R7, R8
```

### Steps 11 and 12

Not run (rulebook rule 10). There is no `links.txt` and no `tests.txt`.

## Clean-up

None, as the task says; after the STOP the scratch folder was left exactly as it was. This run created `D:\DELETE_ME\a_p_r_i_r\T056`, not removed, with these folders in it:

```text
D:\DELETE_ME\a_p_r_i_r\T056\new software
D:\DELETE_ME\a_p_r_i_r\T056\old software
D:\DELETE_ME\a_p_r_i_r\T056\pip_cache
D:\DELETE_ME\a_p_r_i_r\T056\s_DEV
D:\DELETE_ME\a_p_r_i_r\T056\tmp
D:\DELETE_ME\a_p_r_i_r\T056\with spaces
D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups
D:\DELETE_ME\a_p_r_i_r\T056\with spaces\fresh_QA
D:\DELETE_ME\a_p_r_i_r\T056\with spaces\helpers
D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer
D:\DELETE_ME\a_p_r_i_r\T056\with spaces\unpacked by the helpers
D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV
D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD
D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
```

## Deviations

- No command of the task was changed, repeated or run beside another.
- After the STOP, for this report only, the runner read files of the task's folder (`receive.txt`, the stand-in helper 2a) and ran `type -a tar` and `tar --version` in its own Git Bash. Nothing was changed by it.

## Observations

- In R4, R7 and R8 the stand-in helper stopped at its unpack step. Each printed:

```text
tar: Cannot connect to D: resolve failed

STOPPED: "tar -xf (unpack)" ended with exit code 128. Nothing further was run by this BAT.
```

- The stand-in helper 2a, line 48, calls `tar` by its bare name: `tar -xf "%ZIP%" -C "%PARENT%"`, where `%ZIP%` is a full path that begins `D:\`.
- In the runner's Git Bash, from which the task's program was started, `type -a tar` and the first line of `tar --version` print:

```text
tar is /usr/bin/tar
tar is /bin/tar
tar is /usr/bin/tar
tar is /c/WINDOWS/system32/tar
tar (GNU tar) 1.35
```

- When R5 began, the QA had not received the new release. In R5 the old installer printed that the tree "last applied RELEASE_3900X_20261231_143651" (the old release), and it ended with exit code 0 where the case expects 2.
- In R4 the commands after the helper (`DB_BUILD.bat` and `Backup.bat`) ran against a QA that still had the old layout.
- Git's list of changed and untracked files in the main repository, before this report, was the same as when the conversation began: `DB_INSTALL_OWNER.ini` changed and two untracked files in `a_p_r_i_r_DEV\DB`. None of them was opened.

## Copied from D:\DELETE_ME\a_p_r_i_r\T056\env_DEV.txt

```text
CASE E_DEV: the DEV's own two environment scripts make its Python
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\create_venv.bat"
  | [VENV] Making .venv with this Python:
  | Python 3.15.3
  | [VENV] SUCCESS: .venv made beside this file. Next: install_upgrade_dependencies_into_venv.bat
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\install_upgrade_dependencies_into_venv.bat"
  | [DEPS] Mode UPGRADE. This .venv runs:
  | Python 3.15.3
  | [DEPS] The required packages, written to requirements.txt: numpy scipy selenium threadpoolctl xlsxwriter
  | [DEPS] Upgrading pip in this .venv ...
  | Requirement already satisfied: pip in .\w_DEV\.venv\Lib\site-packages (26.3)
  | Collecting pip
  |   Downloading pip-26.3.1-py3-none-any.whl.metadata (4.6 kB)
  | Downloading pip-26.3.1-py3-none-any.whl (2.0 MB)
  |    ---------------------------------------- 2.0/2.0 MB 65.1 MB/s  0:00:00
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
  |    ---------------------------------------- 14.3/14.3 MB 66.4 MB/s  0:00:00
  | Downloading scipy-1.18.1-cp315-cp315-win_amd64.whl (37.4 MB)
  |    ---------------------------------------- 37.4/37.4 MB 45.1 MB/s  0:00:00
  | Downloading selenium-4.55.0-py3-none-any.whl (12.3 MB)
  |    ---------------------------------------- 12.3/12.3 MB 7.5 MB/s  0:00:01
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

## Copied from D:\DELETE_ME\a_p_r_i_r\T056\before.txt

```text
CASE O1: DEV with the old software: invented results, its job, its backup
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" invented "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV" 110
  | POWERBALL: invented results through draw 1254
  | OZLOTTO: invented results through draw 1584
  | INVENTED RESULTS WRITTEN
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\Run_Research.bat" --no-update
  | Run_Research - START
  | Started 2026-12-31 14:36:26.239.
  | When the games are finished this job makes a backup of the whole tree. Nothing is shown while it is made: with large databases in DB that takes minutes. It is not stuck.
  | RESEARCH JOB - START - 2026-12-31 14:36 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 18328
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 12580 6380)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1249).
  | POWERBALL: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: the ordinary LAST reports are being made. If earlier reports were deleted: Run_Reports.bat ALL --game POWERBALL makes every ranking report again; Run_Reports.bat ALL --workbooks --game POWERBALL makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game POWERBALL makes one draw's.
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 2.0 s (longest 0.9 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.4 s (longest 0.4 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: processed target draw 1499 (results on file through 1584); so far 25 forecasts and 25 scores written
  | OZLOTTO: processed target draw 1524 (results on file through 1584); so far 50 forecasts and 50 scores written
  | OZLOTTO: processed target draw 1549 (results on file through 1584); so far 75 forecasts and 75 scores written
  | OZLOTTO: processed target draw 1574 (results on file through 1584); so far 100 forecasts and 100 scores written
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.2 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.7 s (longest 0.05 s, draw 1584).
  | OZLOTTO: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: the ordinary LAST reports are being made. If earlier reports were deleted: Run_Reports.bat ALL --game OZLOTTO makes every ranking report again; Run_Reports.bat ALL --workbooks --game OZLOTTO makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game OZLOTTO makes one draw's.
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 0.9 s (longest 0.3 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1709; no line yet
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\DEV\DEV_3900X_20261231_143635_after_job.zip
  | RESEARCH JOB - END - 2026-12-31 14:36 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1709; no line yet
  | The job finished.
  | Run_Studies - START
  | Started 2026-12-31 14:36:41.251.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the DEV tree D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068.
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
  | Started 2026-12-31 14:36:41.251; ended 2026-12-31 14:36:42.264; elapsed 000 00:00:01.013.
  | Run_Studies - END
  | Next, the results databases, where anything they are made from has changed: some minutes. Then the study AV, if it is needed.
  | DB_BUILD - START - in the DEV tree D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV: a new database of POWERBALL and of OZLOTTO, each a new file in D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\DB. No earlier database is touched. In December 2026, on the PC 3900X with 106 variants, POWERBALL took about 5 minutes and OZLOTTO about 2; both grow with the draws and the variants, and another PC may take longer.
  | Started 2026-12-31 14:36:42.416.
  | POWERBALL: 1 of 8, the stored science looked at: started 2026-12-31 14:36:42.648
  | POWERBALL: accepted through draw 1254, with 4 variants. Building DB_POWERBALL_d1254_20261231_143642670.sqlite.
  |     ended 2026-12-31 14:36:42.670; elapsed 000 00:00:00.022
  | POWERBALL: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 14:36:42.670
  |     ended 2026-12-31 14:36:43.188; elapsed 000 00:00:00.518
  | POWERBALL: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 14:36:43.188
  |     ended 2026-12-31 14:36:43.265; elapsed 000 00:00:00.077
  | POWERBALL: 4 of 8, the state of the ranking reports: started 2026-12-31 14:36:43.265
  |     ended 2026-12-31 14:36:43.273; elapsed 000 00:00:00.008
  | POWERBALL: 5 of 8, the ranking reports: started 2026-12-31 14:36:43.273
  |     ended 2026-12-31 14:36:43.302; elapsed 000 00:00:00.030
  | POWERBALL: 6 of 8, the field dictionary and the build's record: started 2026-12-31 14:36:43.302
  |     ended 2026-12-31 14:36:43.342; elapsed 000 00:00:00.040
  | POWERBALL: 7 of 8, the checks on the complete database: started 2026-12-31 14:36:43.342
  |     ended 2026-12-31 14:36:43.435; elapsed 000 00:00:00.093
  | POWERBALL: 8 of 8, the file closed, checked again and named: started 2026-12-31 14:36:43.435
  |     ended 2026-12-31 14:36:43.468; elapsed 000 00:00:00.033
  | 
  | DB_BUILD - POWERBALL - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_143642670. The tree: DEV, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV, on the PC 3900X.
  | The game: POWERBALL, through draw 1254, the last accepted draw (results version 1).
  | The database: DB_POWERBALL_d1254_20261231_143642670.sqlite, 2,572,288 bytes, in D:\DELETE_ME\a_p_r_i_r\T056\with
  |     spaces\w_DEV\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 14:36:42.648  2026-12-31 14:36:42.670  000 00:00:00.022
  |   the results, the forecasts and the scores    2026-12-31 14:36:42.670  2026-12-31 14:36:43.188  000 00:00:00.518
  |   the method figures and both OV-1 series      2026-12-31 14:36:43.188  2026-12-31 14:36:43.265  000 00:00:00.077
  |   the state of the ranking reports             2026-12-31 14:36:43.265  2026-12-31 14:36:43.273  000 00:00:00.008
  |   the ranking reports                          2026-12-31 14:36:43.273  2026-12-31 14:36:43.302  000 00:00:00.030
  |   the field dictionary and the build's record  2026-12-31 14:36:43.302  2026-12-31 14:36:43.342  000 00:00:00.040
  |   the checks on the complete database          2026-12-31 14:36:43.342  2026-12-31 14:36:43.435  000 00:00:00.093
  |   the file closed, checked again and named     2026-12-31 14:36:43.435  2026-12-31 14:36:43.468  000 00:00:00.033
  |   the whole                                    2026-12-31 14:36:42.648  2026-12-31 14:36:43.468  000 00:00:00.820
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
  | OZLOTTO: 1 of 8, the stored science looked at: started 2026-12-31 14:36:43.470
  | OZLOTTO: accepted through draw 1584, with 4 variants. Building DB_OZLOTTO_d1584_20261231_143643491.sqlite.
  |     ended 2026-12-31 14:36:43.491; elapsed 000 00:00:00.021
  | OZLOTTO: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 14:36:43.491
  |     ended 2026-12-31 14:36:43.591; elapsed 000 00:00:00.100
  | OZLOTTO: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 14:36:43.591
  |     ended 2026-12-31 14:36:43.658; elapsed 000 00:00:00.067
  | OZLOTTO: 4 of 8, the state of the ranking reports: started 2026-12-31 14:36:43.658
  |     ended 2026-12-31 14:36:43.664; elapsed 000 00:00:00.006
  | OZLOTTO: 5 of 8, the ranking reports: started 2026-12-31 14:36:43.664
  |     ended 2026-12-31 14:36:43.685; elapsed 000 00:00:00.021
  | OZLOTTO: 6 of 8, the field dictionary and the build's record: started 2026-12-31 14:36:43.685
  |     ended 2026-12-31 14:36:43.717; elapsed 000 00:00:00.032
  | OZLOTTO: 7 of 8, the checks on the complete database: started 2026-12-31 14:36:43.717
  |     ended 2026-12-31 14:36:43.801; elapsed 000 00:00:00.084
  | OZLOTTO: 8 of 8, the file closed, checked again and named: started 2026-12-31 14:36:43.801
  |     ended 2026-12-31 14:36:43.821; elapsed 000 00:00:00.020
  | 
  | DB_BUILD - OZLOTTO - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_143643491. The tree: DEV, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV, on the PC 3900X.
  | The game: OZLOTTO, through draw 1584, the last accepted draw (results version 1).
  | The database: DB_OZLOTTO_d1584_20261231_143643491.sqlite, 2,211,840 bytes, in D:\DELETE_ME\a_p_r_i_r\T056\with
  |     spaces\w_DEV\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 14:36:43.470  2026-12-31 14:36:43.491  000 00:00:00.021
  |   the results, the forecasts and the scores    2026-12-31 14:36:43.491  2026-12-31 14:36:43.591  000 00:00:00.100
  |   the method figures and both OV-1 series      2026-12-31 14:36:43.591  2026-12-31 14:36:43.658  000 00:00:00.067
  |   the state of the ranking reports             2026-12-31 14:36:43.658  2026-12-31 14:36:43.664  000 00:00:00.006
  |   the ranking reports                          2026-12-31 14:36:43.664  2026-12-31 14:36:43.685  000 00:00:00.021
  |   the field dictionary and the build's record  2026-12-31 14:36:43.685  2026-12-31 14:36:43.717  000 00:00:00.032
  |   the checks on the complete database          2026-12-31 14:36:43.717  2026-12-31 14:36:43.801  000 00:00:00.084
  |   the file closed, checked again and named     2026-12-31 14:36:43.801  2026-12-31 14:36:43.821  000 00:00:00.020
  |   the whole                                    2026-12-31 14:36:43.470  2026-12-31 14:36:43.821  000 00:00:00.351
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
  | POWERBALL: built: DB_POWERBALL_d1254_20261231_143642670.sqlite; its report: DB_POWERBALL_d1254_20261231_143642670.build_report.txt
  | OZLOTTO: built: DB_OZLOTTO_d1584_20261231_143643491.sqlite; its report: DB_OZLOTTO_d1584_20261231_143643491.build_report.txt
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
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV; DB_BUILD.bat is in  *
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
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV; DB_BUILD.bat is in   *
  | *      its DB folder.)                                                                                               *
  | *                                                                                                                    *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.                *
  | *                                                                                                                    *
  | **********************************************************************************************************************
  | 
  | Started 2026-12-31 14:36:42.416; ended 2026-12-31 14:36:43.828; elapsed 000 00:00:01.411.
  | DB_BUILD - END - every database asked for was built.
  | DB_MOVIE - START - the page that plays the draws as movies. Started 2026-12-31 14:36:44.047.
  |   POWERBALL: draws 1144 to 1254, from DB_POWERBALL_d1254_20261231_143642670.sqlite
  |   OZLOTTO: draws 1474 to 1584, from DB_OZLOTTO_d1584_20261231_143643491.sqlite
  |   Made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\DB\DB_MOVIE.html. Open it in your browser.
  | Started 2026-12-31 14:36:44.047; ended 2026-12-31 14:36:44.656; elapsed 000 00:00:00.609.
  | DB_MOVIE - END
  | AV_RUN - START - average vectors, REAL draws. Started 2026-12-31 14:36:46.474.
  | NOT DONE: DB_POWERBALL_d1254_20261231_143642670.sqlite: its last draw is 1254. What luck gives has been worked out for
  |     runs that end at any draw from 1597 to 1701; past that, Claude must first make the file
  |     chance_POWERBALL_by_length.csv longer.
  | Started 2026-12-31 14:36:46.474; ended 2026-12-31 14:36:46.489; elapsed 000 00:00:00.016.
  | AV_RUN - END - NOT DONE: see above.
  | WARNING: the databases are whole, but the study AV was not done: the lines above say why. When it is put right, run
  | AV_RUN.bat REAL in the DB\AV folder.
  | Started 2026-12-31 14:36:26.239; ended 2026-12-31 14:36:46.588; elapsed 000 00:00:20.349.
  | Run_Research - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\Backup.bat"
  | Backup - START
  | Started 2026-12-31 14:36:46.675.
  | Making a backup of this tree. Nothing is shown until it is made: with large databases in DB that takes minutes. It is not stuck.
  | Backup made of the DEV tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\DEV\DEV_3900X_20261231_143646_on_demand.zip
  | Started 2026-12-31 14:36:46.675; ended 2026-12-31 14:36:50.061; elapsed 000 00:00:03.386.
  | Backup - END
  exit code: 0
  CASE O1 PASS
CASE O2: the old software's three approvals and its release
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\Make_Installable.bat" ALL INFRA DB
  | Make_Installable - START
  | Started 2026-12-31 14:36:50.147.
  | already flagged, unchanged: E_001/FULL_HISTORY_RAW_COUNTS_V1 (fingerprint b86315c8ce9e...)
  | already flagged, unchanged: E_002/RECUR_MEAN_ALL_V1 (fingerprint 6214b45fbcab...)
  | already flagged, unchanged: E_002/RECUR_MEAN_LAST8_V1 (fingerprint 4a9cec6cb75c...)
  | already flagged, unchanged: E_002/RECUR_MEDIAN_ALL_V1 (fingerprint 6be9053a6c02...)
  | already flagged, unchanged: the infrastructure (engine 821891e4459b..., updater 643fb965d5b3..., reporting 570792214c17..., root files 79dec36b6921..., installer f091bc185ed6...)
  | already flagged, unchanged: the database software (73 files, fingerprint a2b1832987e7...)
  |   For information, nothing of it approved: the owner's own list would send now: none.
  | Done.
  | Started 2026-12-31 14:36:50.147; ended 2026-12-31 14:36:50.440; elapsed 000 00:00:00.293.
  | Make_Installable - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\Make_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer"
  | Make_Release - START
  | Started 2026-12-31 14:36:51.625.
  | MAKE RELEASE - START - 2026-12-31 14:36 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV
  | Release made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\RELEASE_3900X_20261231_143651.zip
  |   parts: engine 821891e4459b..., updater 643fb965d5b3..., reporting 570792214c17..., root 79dec36b6921..., installer f091bc185ed6...
  |   methods: 4 named, 4 with their software, 0 retired in DEV
  |   DB, the project's software: 74 files, fingerprint a2b1832987e7...
  |   DB, the owner's files: none selected
  | Next: unpack it whole into a new short folder outside every tree (in that folder: tar -xf "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\RELEASE_3900X_20261231_143651.zip"), then run Install_Release.bat from the unpacked folder.
  | MAKE RELEASE - END - 2026-12-31 14:36
  | Started 2026-12-31 14:36:51.625; ended 2026-12-31 14:36:52.377; elapsed 000 00:00:00.752.
  | Make_Release - END
  exit code: 0
  CASE O2 PASS
CASE O3: the old release into two empty folders: each pauses for its settings and Python
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\RELEASE_3900X_20261231_143651\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 14:36:52.783.
  | The release RELEASE_3900X_20261231_143651 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 14:36 - the release RELEASE_3900X_20261231_143651 into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA (stage 1, this PC's own Python)
  | THE PRELIMINARY PLAN (the environment is not ready):
  |   source: the release RELEASE_3900X_20261231_143651 (made on 3900X at 2026-12-31 14:36:51)
  |   target: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA: an empty folder
  |   environment: the operation pauses after putting in only the five environment files and the two example settings files, because there is no settings file (ENVIRONMENT.ini); there is no .venv (or no .venv\Scripts\python.exe in it)
  |   The full plan cannot be shown until the environment is ready: rebuild it as the instructions will say, then run the same command again.
  | Put in: create_venv.bat, install_upgrade_dependencies_into_venv.bat, activate_venv.bat, deactivate_venv.bat, requirements.txt, ENVIRONMENT.example.ini, REPORT_SETTINGS.example.ini.
  | NOT FINISHED: paused for the environment. Do this, then run the same command again:
  |   1. Keep this tree's Scheduled Tasks off, and see that no job of it is running.
  |   2. Install Python on this PC if it is not there.
  |   3. Write D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\ENVIRONMENT.ini from ENVIRONMENT.example.ini beside it: role = QA, backup_root, pc (this PC), workers and spread for this PC (the manual, section 5).
  |   4. Delete any old D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\.venv (nothing in it is kept).
  |   5. In D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA: create_venv.bat, then install_upgrade_dependencies_into_venv.bat (the scripts just put in; no program makes, fills or deletes a .venv by itself).
  |   6. Run the same Install_Release.bat command again.
  | Started 2026-12-31 14:36:52.783; ended 2026-12-31 14:36:53.755; elapsed 000 00:00:00.973.
  | Install_Release - END
  exit code: 6
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\RELEASE_3900X_20261231_143651\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD"
  | Install_Release - START
  | Started 2026-12-31 14:36:53.974.
  | The release RELEASE_3900X_20261231_143651 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 14:36 - the release RELEASE_3900X_20261231_143651 into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD (stage 1, this PC's own Python)
  | THE PRELIMINARY PLAN (the environment is not ready):
  |   source: the release RELEASE_3900X_20261231_143651 (made on 3900X at 2026-12-31 14:36:51)
  |   target: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD: an empty folder
  |   environment: the operation pauses after putting in only the five environment files and the two example settings files, because there is no settings file (ENVIRONMENT.ini); there is no .venv (or no .venv\Scripts\python.exe in it)
  |   The full plan cannot be shown until the environment is ready: rebuild it as the instructions will say, then run the same command again.
  | Put in: create_venv.bat, install_upgrade_dependencies_into_venv.bat, activate_venv.bat, deactivate_venv.bat, requirements.txt, ENVIRONMENT.example.ini, REPORT_SETTINGS.example.ini.
  | NOT FINISHED: paused for the environment. Do this, then run the same command again:
  |   1. Keep this tree's Scheduled Tasks off, and see that no job of it is running.
  |   2. Install Python on this PC if it is not there.
  |   3. Write D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\ENVIRONMENT.ini from ENVIRONMENT.example.ini beside it: role = PROD, backup_root, pc (this PC), workers and spread for this PC (the manual, section 5).
  |   4. Delete any old D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\.venv (nothing in it is kept).
  |   5. In D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD: create_venv.bat, then install_upgrade_dependencies_into_venv.bat (the scripts just put in; no program makes, fills or deletes a .venv by itself).
  |   6. Run the same Install_Release.bat command again.
  | Started 2026-12-31 14:36:53.974; ended 2026-12-31 14:36:54.135; elapsed 000 00:00:00.161.
  | Install_Release - END
  exit code: 6
  CASE O3 PASS
DB CHECK PASS: 3 cases, every one as expected
```

## Copied from D:\DELETE_ME\a_p_r_i_r\T056\env_QA.txt

```text
CASE E_QA: the QA's own two environment scripts make its Python
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\create_venv.bat"
  | [VENV] Making .venv with this Python:
  | Python 3.15.3
  | [VENV] SUCCESS: .venv made beside this file. Next: install_upgrade_dependencies_into_venv.bat
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\install_upgrade_dependencies_into_venv.bat"
  | [DEPS] Mode UPGRADE. This .venv runs:
  | Python 3.15.3
  | [DEPS] The required packages, written to requirements.txt: numpy scipy selenium threadpoolctl xlsxwriter
  | [DEPS] Upgrading pip in this .venv ...
  | Requirement already satisfied: pip in .\w_QA\.venv\Lib\site-packages (26.3)
  | Collecting pip
  |   Downloading pip-26.3.1-py3-none-any.whl.metadata (4.6 kB)
  | Downloading pip-26.3.1-py3-none-any.whl (2.0 MB)
  |    ---------------------------------------- 2.0/2.0 MB 57.4 MB/s  0:00:00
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
  |    ---------------------------------------- 14.3/14.3 MB 64.4 MB/s  0:00:00
  | Downloading scipy-1.18.1-cp315-cp315-win_amd64.whl (37.4 MB)
  |    ---------------------------------------- 37.4/37.4 MB 59.8 MB/s  0:00:00
  | Downloading selenium-4.55.0-py3-none-any.whl (12.3 MB)
  |    ---------------------------------------- 12.3/12.3 MB 58.7 MB/s  0:00:00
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

## Copied from D:\DELETE_ME\a_p_r_i_r\T056\env_PROD.txt

```text
CASE E_PROD: the PROD's own two environment scripts make its Python
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\create_venv.bat"
  | [VENV] Making .venv with this Python:
  | Python 3.15.3
  | [VENV] SUCCESS: .venv made beside this file. Next: install_upgrade_dependencies_into_venv.bat
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\install_upgrade_dependencies_into_venv.bat"
  | [DEPS] Mode UPGRADE. This .venv runs:
  | Python 3.15.3
  | [DEPS] The required packages, written to requirements.txt: numpy scipy selenium threadpoolctl xlsxwriter
  | [DEPS] Upgrading pip in this .venv ...
  | Requirement already satisfied: pip in .\w_PROD\.venv\Lib\site-packages (26.3)
  | Collecting pip
  |   Downloading pip-26.3.1-py3-none-any.whl.metadata (4.6 kB)
  | Downloading pip-26.3.1-py3-none-any.whl (2.0 MB)
  |    ---------------------------------------- 2.0/2.0 MB 61.5 MB/s  0:00:00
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
  |    ---------------------------------------- 14.3/14.3 MB 63.2 MB/s  0:00:00
  | Downloading scipy-1.18.1-cp315-cp315-win_amd64.whl (37.4 MB)
  |    ---------------------------------------- 37.4/37.4 MB 54.6 MB/s  0:00:00
  | Downloading selenium-4.55.0-py3-none-any.whl (12.3 MB)
  |    ---------------------------------------- 12.3/12.3 MB 58.2 MB/s  0:00:00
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

## Copied from D:\DELETE_ME\a_p_r_i_r\T056\today.txt

```text
CASE O4_QA: the QA of today: installed, invented results, its job, its backup
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\RELEASE_3900X_20261231_143651\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 14:39:09.797.
  | The release RELEASE_3900X_20261231_143651 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 14:39 - the release RELEASE_3900X_20261231_143651 into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA (stage 1, this PC's own Python)
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_143651 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 14:39 - the release RELEASE_3900X_20261231_143651 into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_143651 (made on 3900X at 2026-12-31 14:36:51)
  |   target: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA: a fresh folder paused for its environment
  |   infrastructure: 67 files added or replaced, 0 removed. The engine differs: the tree's job makes everything again, in both games.
  |   add: E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   add: E_002/RECUR_MEAN_ALL_V1
  |   add: E_002/RECUR_MEAN_LAST8_V1
  |   add: E_002/RECUR_MEDIAN_ALL_V1
  |   DB, the project's files: 74 files from RELEASE_3900X_20261231_143651: 74 new, 0 replaced, 0 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     this tree's record of DB files does not exist yet: it is written afresh, and nothing could be told to be removed
  |   then: no job (a fresh tree): your first ordinary Run_Research.bat fetches each game's whole history.
  |   infrastructure: 67 files added or replaced, 0 removed. The engine differs: the tree's job makes everything again, in both games.
  |   add: E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   add: E_002/RECUR_MEAN_ALL_V1
  |   add: E_002/RECUR_MEAN_LAST8_V1
  |   add: E_002/RECUR_MEDIAN_ALL_V1
  |   DB, the project's files: 74 files from RELEASE_3900X_20261231_143651: 74 new, 0 replaced, 0 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     this tree's record of DB files does not exist yet: it is written afresh, and nothing could be told to be removed
  | The installed record names RELEASE_3900X_20261231_143651 and 4 method(s) the tree is authorised to hold.
  | INSTALL COMPLETED. No job: a fresh tree. Next: switch its Scheduled Tasks on when you wish, and run your first ordinary Run_Research.bat (it fetches each game's whole history; its first reports are LAST).
  | Started 2026-12-31 14:39:09.797; ended 2026-12-31 14:39:11.970; elapsed 000 00:00:02.174.
  | Install_Release - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\Run_Research.bat" --no-update
  | Run_Research - START
  | Started 2026-12-31 14:39:12.065.
  | When the games are finished this job makes a backup of the whole tree. Nothing is shown while it is made: with large databases in DB that takes minutes. It is not stuck.
  | RESEARCH JOB - START - 2026-12-31 14:39 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 19568
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 25760 8216)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.003 s, longest 0.01 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: the ordinary LAST reports are being made. If earlier reports were deleted: Run_Reports.bat ALL --game POWERBALL makes every ranking report again; Run_Reports.bat ALL --workbooks --game POWERBALL makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game POWERBALL makes one draw's.
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.3 s (longest 0.5 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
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
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\QA\QA_3900X_20261231_143920_after_job.zip
  | RESEARCH JOB - END - 2026-12-31 14:39 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1585; no line yet
  | The job finished.
  | Run_Studies - START
  | Started 2026-12-31 14:39:21.973.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the QA tree D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\results\studies\E_068.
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
  | Started 2026-12-31 14:39:21.973; ended 2026-12-31 14:39:22.999; elapsed 000 00:00:01.026.
  | Run_Studies - END
  | Next, the results databases, where anything they are made from has changed: some minutes. Then the study AV, if it is needed.
  | DB_BUILD - START - in the QA tree D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA: a new database of POWERBALL and of OZLOTTO, each a new file in D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\DB. No earlier database is touched. In December 2026, on the PC 3900X with 106 variants, POWERBALL took about 5 minutes and OZLOTTO about 2; both grow with the draws and the variants, and another PC may take longer.
  | Started 2026-12-31 14:39:23.152.
  | POWERBALL: 1 of 8, the stored science looked at: started 2026-12-31 14:39:23.386
  | POWERBALL: accepted through draw 1254, with 4 variants. Building DB_POWERBALL_d1254_20261231_143923418.sqlite.
  |     ended 2026-12-31 14:39:23.418; elapsed 000 00:00:00.032
  | POWERBALL: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 14:39:23.418
  |     ended 2026-12-31 14:39:23.921; elapsed 000 00:00:00.502
  | POWERBALL: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 14:39:23.921
  |     ended 2026-12-31 14:39:23.997; elapsed 000 00:00:00.076
  | POWERBALL: 4 of 8, the state of the ranking reports: started 2026-12-31 14:39:23.997
  |     ended 2026-12-31 14:39:24.003; elapsed 000 00:00:00.006
  | POWERBALL: 5 of 8, the ranking reports: started 2026-12-31 14:39:24.003
  |     ended 2026-12-31 14:39:24.033; elapsed 000 00:00:00.029
  | POWERBALL: 6 of 8, the field dictionary and the build's record: started 2026-12-31 14:39:24.033
  |     ended 2026-12-31 14:39:24.073; elapsed 000 00:00:00.040
  | POWERBALL: 7 of 8, the checks on the complete database: started 2026-12-31 14:39:24.073
  |     ended 2026-12-31 14:39:24.165; elapsed 000 00:00:00.093
  | POWERBALL: 8 of 8, the file closed, checked again and named: started 2026-12-31 14:39:24.165
  |     ended 2026-12-31 14:39:24.201; elapsed 000 00:00:00.035
  | 
  | DB_BUILD - POWERBALL - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_143923418. The tree: QA, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA, on the PC 3900X.
  | The game: POWERBALL, through draw 1254, the last accepted draw (results version 1).
  | The database: DB_POWERBALL_d1254_20261231_143923418.sqlite, 2,572,288 bytes, in D:\DELETE_ME\a_p_r_i_r\T056\with
  |     spaces\w_QA\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 14:39:23.386  2026-12-31 14:39:23.418  000 00:00:00.032
  |   the results, the forecasts and the scores    2026-12-31 14:39:23.418  2026-12-31 14:39:23.921  000 00:00:00.502
  |   the method figures and both OV-1 series      2026-12-31 14:39:23.921  2026-12-31 14:39:23.997  000 00:00:00.076
  |   the state of the ranking reports             2026-12-31 14:39:23.997  2026-12-31 14:39:24.003  000 00:00:00.006
  |   the ranking reports                          2026-12-31 14:39:24.003  2026-12-31 14:39:24.033  000 00:00:00.029
  |   the field dictionary and the build's record  2026-12-31 14:39:24.033  2026-12-31 14:39:24.073  000 00:00:00.040
  |   the checks on the complete database          2026-12-31 14:39:24.073  2026-12-31 14:39:24.165  000 00:00:00.093
  |   the file closed, checked again and named     2026-12-31 14:39:24.165  2026-12-31 14:39:24.201  000 00:00:00.035
  |   the whole                                    2026-12-31 14:39:23.386  2026-12-31 14:39:24.201  000 00:00:00.815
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
  |       release RELEASE_3900X_20261231_143651, and checked against its record.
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
  | OZLOTTO: 1 of 8, the stored science looked at: started 2026-12-31 14:39:24.203
  | OZLOTTO: accepted through draw 1584, with 4 variants. Building DB_OZLOTTO_d1584_20261231_143924234.sqlite.
  |     ended 2026-12-31 14:39:24.234; elapsed 000 00:00:00.032
  | OZLOTTO: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 14:39:24.234
  |     ended 2026-12-31 14:39:24.334; elapsed 000 00:00:00.099
  | OZLOTTO: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 14:39:24.334
  |     ended 2026-12-31 14:39:24.399; elapsed 000 00:00:00.066
  | OZLOTTO: 4 of 8, the state of the ranking reports: started 2026-12-31 14:39:24.399
  |     ended 2026-12-31 14:39:24.405; elapsed 000 00:00:00.006
  | OZLOTTO: 5 of 8, the ranking reports: started 2026-12-31 14:39:24.405
  |     ended 2026-12-31 14:39:24.426; elapsed 000 00:00:00.021
  | OZLOTTO: 6 of 8, the field dictionary and the build's record: started 2026-12-31 14:39:24.426
  |     ended 2026-12-31 14:39:24.459; elapsed 000 00:00:00.032
  | OZLOTTO: 7 of 8, the checks on the complete database: started 2026-12-31 14:39:24.459
  |     ended 2026-12-31 14:39:24.542; elapsed 000 00:00:00.083
  | OZLOTTO: 8 of 8, the file closed, checked again and named: started 2026-12-31 14:39:24.542
  |     ended 2026-12-31 14:39:24.562; elapsed 000 00:00:00.020
  | 
  | DB_BUILD - OZLOTTO - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_143924234. The tree: QA, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA, on the PC 3900X.
  | The game: OZLOTTO, through draw 1584, the last accepted draw (results version 1).
  | The database: DB_OZLOTTO_d1584_20261231_143924234.sqlite, 2,211,840 bytes, in D:\DELETE_ME\a_p_r_i_r\T056\with
  |     spaces\w_QA\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 14:39:24.203  2026-12-31 14:39:24.234  000 00:00:00.032
  |   the results, the forecasts and the scores    2026-12-31 14:39:24.234  2026-12-31 14:39:24.334  000 00:00:00.099
  |   the method figures and both OV-1 series      2026-12-31 14:39:24.334  2026-12-31 14:39:24.399  000 00:00:00.066
  |   the state of the ranking reports             2026-12-31 14:39:24.399  2026-12-31 14:39:24.405  000 00:00:00.006
  |   the ranking reports                          2026-12-31 14:39:24.405  2026-12-31 14:39:24.426  000 00:00:00.021
  |   the field dictionary and the build's record  2026-12-31 14:39:24.426  2026-12-31 14:39:24.459  000 00:00:00.032
  |   the checks on the complete database          2026-12-31 14:39:24.459  2026-12-31 14:39:24.542  000 00:00:00.083
  |   the file closed, checked again and named     2026-12-31 14:39:24.542  2026-12-31 14:39:24.562  000 00:00:00.020
  |   the whole                                    2026-12-31 14:39:24.203  2026-12-31 14:39:24.562  000 00:00:00.359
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
  |       release RELEASE_3900X_20261231_143651, and checked against its record.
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
  | POWERBALL: built: DB_POWERBALL_d1254_20261231_143923418.sqlite; its report: DB_POWERBALL_d1254_20261231_143923418.build_report.txt
  | OZLOTTO: built: DB_OZLOTTO_d1584_20261231_143924234.sqlite; its report: DB_OZLOTTO_d1584_20261231_143924234.build_report.txt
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
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA; DB_BUILD.bat is in  *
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
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA; DB_BUILD.bat is in    *
  | *      its DB folder.)                                                                                               *
  | *                                                                                                                    *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.                *
  | *                                                                                                                    *
  | **********************************************************************************************************************
  | 
  | Started 2026-12-31 14:39:23.152; ended 2026-12-31 14:39:24.569; elapsed 000 00:00:01.417.
  | DB_BUILD - END - every database asked for was built.
  | DB_MOVIE - START - the page that plays the draws as movies. Started 2026-12-31 14:39:24.788.
  |   POWERBALL: draws 1144 to 1254, from DB_POWERBALL_d1254_20261231_143923418.sqlite
  |   OZLOTTO: draws 1474 to 1584, from DB_OZLOTTO_d1584_20261231_143924234.sqlite
  |   Made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\DB\DB_MOVIE.html. Open it in your browser.
  | Started 2026-12-31 14:39:24.788; ended 2026-12-31 14:39:25.379; elapsed 000 00:00:00.591.
  | DB_MOVIE - END
  | AV_RUN - START - average vectors, REAL draws. Started 2026-12-31 14:39:27.178.
  | NOT DONE: DB_POWERBALL_d1254_20261231_143923418.sqlite: its last draw is 1254. What luck gives has been worked out for
  |     runs that end at any draw from 1597 to 1701; past that, Claude must first make the file
  |     chance_POWERBALL_by_length.csv longer.
  | Started 2026-12-31 14:39:27.178; ended 2026-12-31 14:39:27.195; elapsed 000 00:00:00.017.
  | AV_RUN - END - NOT DONE: see above.
  | WARNING: the databases are whole, but the study AV was not done: the lines above say why. When it is put right, run
  | AV_RUN.bat REAL in the DB\AV folder.
  | Started 2026-12-31 14:39:12.065; ended 2026-12-31 14:39:27.295; elapsed 000 00:00:15.230.
  | Run_Research - END
  exit code: 0
  CASE O4_QA PASS
CASE O4_PROD: the PROD of today: installed, invented results, its job, its backup
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\RELEASE_3900X_20261231_143651\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD"
  | Install_Release - START
  | Started 2026-12-31 14:39:27.534.
  | The release RELEASE_3900X_20261231_143651 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 14:39 - the release RELEASE_3900X_20261231_143651 into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD (stage 1, this PC's own Python)
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_143651 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 14:39 - the release RELEASE_3900X_20261231_143651 into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_143651 (made on 3900X at 2026-12-31 14:36:51)
  |   target: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD: a fresh folder paused for its environment
  |   infrastructure: 67 files added or replaced, 0 removed. The engine differs: the tree's job makes everything again, in both games.
  |   add: E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   add: E_002/RECUR_MEAN_ALL_V1
  |   add: E_002/RECUR_MEAN_LAST8_V1
  |   add: E_002/RECUR_MEDIAN_ALL_V1
  |   DB, the project's files: 74 files from RELEASE_3900X_20261231_143651: 74 new, 0 replaced, 0 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     this tree's record of DB files does not exist yet: it is written afresh, and nothing could be told to be removed
  |   then: no job (a fresh tree): your first ordinary Run_Research.bat fetches each game's whole history.
  |   infrastructure: 67 files added or replaced, 0 removed. The engine differs: the tree's job makes everything again, in both games.
  |   add: E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   add: E_002/RECUR_MEAN_ALL_V1
  |   add: E_002/RECUR_MEAN_LAST8_V1
  |   add: E_002/RECUR_MEDIAN_ALL_V1
  |   DB, the project's files: 74 files from RELEASE_3900X_20261231_143651: 74 new, 0 replaced, 0 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     this tree's record of DB files does not exist yet: it is written afresh, and nothing could be told to be removed
  | The installed record names RELEASE_3900X_20261231_143651 and 4 method(s) the tree is authorised to hold.
  | INSTALL COMPLETED. No job: a fresh tree. Next: switch its Scheduled Tasks on when you wish, and run your first ordinary Run_Research.bat (it fetches each game's whole history; its first reports are LAST).
  | Started 2026-12-31 14:39:27.534; ended 2026-12-31 14:39:29.569; elapsed 000 00:00:02.036.
  | Install_Release - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\Run_Research.bat" --no-update
  | Run_Research - START
  | Started 2026-12-31 14:39:29.662.
  | When the games are finished this job makes a backup of the whole tree. Nothing is shown while it is made: with large databases in DB that takes minutes. It is not stuck.
  | RESEARCH JOB - START - 2026-12-31 14:39 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 24748
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 10192 26316)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.01 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: the ordinary LAST reports are being made. If earlier reports were deleted: Run_Reports.bat ALL --game POWERBALL makes every ranking report again; Run_Reports.bat ALL --workbooks --game POWERBALL makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game POWERBALL makes one draw's.
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.8 s (longest 0.8 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: processed target draw 1499 (results on file through 1584); so far 25 forecasts and 25 scores written
  | OZLOTTO: processed target draw 1524 (results on file through 1584); so far 50 forecasts and 50 scores written
  | OZLOTTO: processed target draw 1549 (results on file through 1584); so far 75 forecasts and 75 scores written
  | OZLOTTO: processed target draw 1574 (results on file through 1584); so far 100 forecasts and 100 scores written
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.2 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1584).
  | OZLOTTO: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: the ordinary LAST reports are being made. If earlier reports were deleted: Run_Reports.bat ALL --game OZLOTTO makes every ranking report again; Run_Reports.bat ALL --workbooks --game OZLOTTO makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game OZLOTTO makes one draw's.
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 0.9 s (longest 0.3 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_143938_after_job.zip
  | RESEARCH JOB - END - 2026-12-31 14:39 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1585; no line yet
  | The job finished.
  | Run_Studies - START
  | Started 2026-12-31 14:39:40.026.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the PROD tree D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\results\studies\E_068.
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
  | Started 2026-12-31 14:39:40.026; ended 2026-12-31 14:39:41.075; elapsed 000 00:00:01.049.
  | Run_Studies - END
  | Next, the results databases, where anything they are made from has changed: some minutes. Then the study AV, if it is needed.
  | DB_BUILD - START - in the PROD tree D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD: a new database of POWERBALL and of OZLOTTO, each a new file in D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\DB. No earlier database is touched. In December 2026, on the PC 3900X with 106 variants, POWERBALL took about 5 minutes and OZLOTTO about 2; both grow with the draws and the variants, and another PC may take longer.
  | Started 2026-12-31 14:39:41.228.
  | POWERBALL: 1 of 8, the stored science looked at: started 2026-12-31 14:39:41.461
  | POWERBALL: accepted through draw 1254, with 4 variants. Building DB_POWERBALL_d1254_20261231_143941493.sqlite.
  |     ended 2026-12-31 14:39:41.493; elapsed 000 00:00:00.033
  | POWERBALL: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 14:39:41.493
  |     ended 2026-12-31 14:39:41.998; elapsed 000 00:00:00.505
  | POWERBALL: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 14:39:41.998
  |     ended 2026-12-31 14:39:42.075; elapsed 000 00:00:00.076
  | POWERBALL: 4 of 8, the state of the ranking reports: started 2026-12-31 14:39:42.075
  |     ended 2026-12-31 14:39:42.081; elapsed 000 00:00:00.006
  | POWERBALL: 5 of 8, the ranking reports: started 2026-12-31 14:39:42.081
  |     ended 2026-12-31 14:39:42.111; elapsed 000 00:00:00.030
  | POWERBALL: 6 of 8, the field dictionary and the build's record: started 2026-12-31 14:39:42.111
  |     ended 2026-12-31 14:39:42.150; elapsed 000 00:00:00.039
  | POWERBALL: 7 of 8, the checks on the complete database: started 2026-12-31 14:39:42.150
  |     ended 2026-12-31 14:39:42.244; elapsed 000 00:00:00.094
  | POWERBALL: 8 of 8, the file closed, checked again and named: started 2026-12-31 14:39:42.244
  |     ended 2026-12-31 14:39:42.278; elapsed 000 00:00:00.033
  | 
  | DB_BUILD - POWERBALL - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_143941493. The tree: PROD, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD, on the PC
  |     3900X.
  | The game: POWERBALL, through draw 1254, the last accepted draw (results version 1).
  | The database: DB_POWERBALL_d1254_20261231_143941493.sqlite, 2,576,384 bytes, in D:\DELETE_ME\a_p_r_i_r\T056\with
  |     spaces\w_PROD\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 14:39:41.461  2026-12-31 14:39:41.493  000 00:00:00.033
  |   the results, the forecasts and the scores    2026-12-31 14:39:41.493  2026-12-31 14:39:41.998  000 00:00:00.505
  |   the method figures and both OV-1 series      2026-12-31 14:39:41.998  2026-12-31 14:39:42.075  000 00:00:00.076
  |   the state of the ranking reports             2026-12-31 14:39:42.075  2026-12-31 14:39:42.081  000 00:00:00.006
  |   the ranking reports                          2026-12-31 14:39:42.081  2026-12-31 14:39:42.111  000 00:00:00.030
  |   the field dictionary and the build's record  2026-12-31 14:39:42.111  2026-12-31 14:39:42.150  000 00:00:00.039
  |   the checks on the complete database          2026-12-31 14:39:42.150  2026-12-31 14:39:42.244  000 00:00:00.094
  |   the file closed, checked again and named     2026-12-31 14:39:42.244  2026-12-31 14:39:42.278  000 00:00:00.033
  |   the whole                                    2026-12-31 14:39:41.461  2026-12-31 14:39:42.278  000 00:00:00.817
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
  |       release RELEASE_3900X_20261231_143651, and checked against its record.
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
  | OZLOTTO: 1 of 8, the stored science looked at: started 2026-12-31 14:39:42.280
  | OZLOTTO: accepted through draw 1584, with 4 variants. Building DB_OZLOTTO_d1584_20261231_143942312.sqlite.
  |     ended 2026-12-31 14:39:42.312; elapsed 000 00:00:00.032
  | OZLOTTO: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 14:39:42.312
  |     ended 2026-12-31 14:39:42.411; elapsed 000 00:00:00.100
  | OZLOTTO: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 14:39:42.411
  |     ended 2026-12-31 14:39:42.477; elapsed 000 00:00:00.066
  | OZLOTTO: 4 of 8, the state of the ranking reports: started 2026-12-31 14:39:42.477
  |     ended 2026-12-31 14:39:42.483; elapsed 000 00:00:00.006
  | OZLOTTO: 5 of 8, the ranking reports: started 2026-12-31 14:39:42.483
  |     ended 2026-12-31 14:39:42.504; elapsed 000 00:00:00.021
  | OZLOTTO: 6 of 8, the field dictionary and the build's record: started 2026-12-31 14:39:42.504
  |     ended 2026-12-31 14:39:42.536; elapsed 000 00:00:00.032
  | OZLOTTO: 7 of 8, the checks on the complete database: started 2026-12-31 14:39:42.536
  |     ended 2026-12-31 14:39:42.619; elapsed 000 00:00:00.083
  | OZLOTTO: 8 of 8, the file closed, checked again and named: started 2026-12-31 14:39:42.619
  |     ended 2026-12-31 14:39:42.639; elapsed 000 00:00:00.020
  | 
  | DB_BUILD - OZLOTTO - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_143942312. The tree: PROD, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD, on the PC
  |     3900X.
  | The game: OZLOTTO, through draw 1584, the last accepted draw (results version 1).
  | The database: DB_OZLOTTO_d1584_20261231_143942312.sqlite, 2,215,936 bytes, in D:\DELETE_ME\a_p_r_i_r\T056\with
  |     spaces\w_PROD\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 14:39:42.280  2026-12-31 14:39:42.312  000 00:00:00.032
  |   the results, the forecasts and the scores    2026-12-31 14:39:42.312  2026-12-31 14:39:42.411  000 00:00:00.100
  |   the method figures and both OV-1 series      2026-12-31 14:39:42.411  2026-12-31 14:39:42.477  000 00:00:00.066
  |   the state of the ranking reports             2026-12-31 14:39:42.477  2026-12-31 14:39:42.483  000 00:00:00.006
  |   the ranking reports                          2026-12-31 14:39:42.483  2026-12-31 14:39:42.504  000 00:00:00.021
  |   the field dictionary and the build's record  2026-12-31 14:39:42.504  2026-12-31 14:39:42.536  000 00:00:00.032
  |   the checks on the complete database          2026-12-31 14:39:42.536  2026-12-31 14:39:42.619  000 00:00:00.083
  |   the file closed, checked again and named     2026-12-31 14:39:42.619  2026-12-31 14:39:42.639  000 00:00:00.020
  |   the whole                                    2026-12-31 14:39:42.280  2026-12-31 14:39:42.639  000 00:00:00.359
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
  |       release RELEASE_3900X_20261231_143651, and checked against its record.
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
  | POWERBALL: built: DB_POWERBALL_d1254_20261231_143941493.sqlite; its report: DB_POWERBALL_d1254_20261231_143941493.build_report.txt
  | OZLOTTO: built: DB_OZLOTTO_d1584_20261231_143942312.sqlite; its report: DB_OZLOTTO_d1584_20261231_143942312.build_report.txt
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
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD; DB_BUILD.bat is in  *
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
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD; DB_BUILD.bat is in  *
  | *      its DB folder.)                                                                                               *
  | *                                                                                                                    *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.                *
  | *                                                                                                                    *
  | **********************************************************************************************************************
  | 
  | Started 2026-12-31 14:39:41.228; ended 2026-12-31 14:39:42.646; elapsed 000 00:00:01.418.
  | DB_BUILD - END - every database asked for was built.
  | DB_MOVIE - START - the page that plays the draws as movies. Started 2026-12-31 14:39:42.864.
  |   POWERBALL: draws 1144 to 1254, from DB_POWERBALL_d1254_20261231_143941493.sqlite
  |   OZLOTTO: draws 1474 to 1584, from DB_OZLOTTO_d1584_20261231_143942312.sqlite
  |   Made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\DB\DB_MOVIE.html. Open it in your browser.
  | Started 2026-12-31 14:39:42.864; ended 2026-12-31 14:39:43.455; elapsed 000 00:00:00.591.
  | DB_MOVIE - END
  | AV_RUN - START - average vectors, REAL draws. Started 2026-12-31 14:39:45.255.
  | NOT DONE: DB_POWERBALL_d1254_20261231_143941493.sqlite: its last draw is 1254. What luck gives has been worked out for
  |     runs that end at any draw from 1597 to 1701; past that, Claude must first make the file
  |     chance_POWERBALL_by_length.csv longer.
  | Started 2026-12-31 14:39:45.255; ended 2026-12-31 14:39:45.272; elapsed 000 00:00:00.017.
  | AV_RUN - END - NOT DONE: see above.
  | WARNING: the databases are whole, but the study AV was not done: the lines above say why. When it is put right, run
  | AV_RUN.bat REAL in the DB\AV folder.
  | Started 2026-12-31 14:39:29.662; ended 2026-12-31 14:39:45.372; elapsed 000 00:00:15.710.
  | Run_Research - END
  exit code: 0
  CASE O4_PROD PASS
DB CHECK PASS: 2 cases, every one as expected
```

## Copied from D:\DELETE_ME\a_p_r_i_r\T056\pull.txt

```text
CASE A1: the new software takes the old one's place; the job makes everything again, once
  SEEN: of the old folders these are left (with files that Git does not know): []
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\Run_Research.bat" --no-update
  | Run_Research - START
  | Started 2026-12-31 14:39:54.275.
  | When the games are finished this job makes a backup of the tree. With large databases in DB that takes minutes; it says how far it has come.
  | RESEARCH JOB - START - 2026-12-31 14:39 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | REBUILD: everything, in both games (8 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 6464
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 16168 18860)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.005 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: reports held are stale: the reporting part changed; the engine changed
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.4 s (longest 0.6 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 30 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: processed target draw 1499 (results on file through 1584); so far 25 forecasts and 25 scores written
  | OZLOTTO: processed target draw 1524 (results on file through 1584); so far 50 forecasts and 50 scores written
  | OZLOTTO: processed target draw 1549 (results on file through 1584); so far 75 forecasts and 75 scores written
  | OZLOTTO: processed target draw 1574 (results on file through 1584); so far 100 forecasts and 100 scores written
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.2 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.6 s (longest 0.07 s, draw 1580).
  | OZLOTTO: reports held are stale: the reporting part changed; the engine changed
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.5 s (longest 0.6 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 23 report files. prevailing OV-1: starts at draw 1709; no line yet
  | Making the backup of the DEV tree: 449 files, 44 MB before compression, of which 2 database(s) in DB are 5 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\DEV\DEV_3900X_20261231_144002_after_job.zip
  |     it took 3 s
  | RESEARCH JOB - END - 2026-12-31 14:40 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 30 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 23 report files. prevailing OV-1: starts at draw 1709; no line yet
  | REBUILT (said again): everything, in both games (8 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
  | The job finished.
  | Run_Studies - START
  | Started 2026-12-31 14:40:05.418.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the DEV tree D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068.
  | POWERBALL: walking forward (both routes at every target; this takes about a minute).
  | POWERBALL: REFUSED (to draw 1254): E68_STUDY_POWERBALL_to_1254.txt exists with other bytes; it is kept and nothing is written
  | OZLOTTO: walking forward (both routes at every target; this takes about a minute).
  | OZLOTTO: REFUSED (to draw 1584): E68_STUDY_OZLOTTO_to_1584.txt exists with other bytes; it is kept and nothing is written
  | E_68 POWERBALL: REFUSED; no reading this time (the reason is above and in D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068\E68_STUDY_LOG.txt).
  | E_68 OZLOTTO: REFUSED; no reading this time (the reason is above and in D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068\E68_STUDY_LOG.txt).
  | E_68 study finished: a game was refused or its continuity is uncertain; see above and the log.
  | WARNING: study E_68 did not end cleanly (exit code 3); its lines above say why.
  | STUDIES - END - not every study ended cleanly (see the WARNING line above for each one).
  | Started 2026-12-31 14:40:05.418; ended 2026-12-31 14:40:06.443; elapsed 000 00:00:01.025.
  | Run_Studies - END
  | Next, the results databases, where anything they are made from has changed: some minutes. Then the study AV, if it is needed.
  | DB_BUILD - START - in the DEV tree D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV: a new database of POWERBALL and of OZLOTTO, each a new file in D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\DB. No earlier database is touched. In December 2026, on the PC 3900X with 106 variants, POWERBALL took about 5 minutes and OZLOTTO about 2; both grow with the draws and the variants, and another PC may take longer.
  | Started 2026-12-31 14:40:06.601.
  | POWERBALL: 1 of 8, the stored science looked at: started 2026-12-31 14:40:06.928
  | POWERBALL: accepted through draw 1254, with 4 variants. Building DB_POWERBALL_d1254_20261231_144006948.sqlite.
  |     ended 2026-12-31 14:40:06.949; elapsed 000 00:00:00.021
  | POWERBALL: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 14:40:06.949
  |     ended 2026-12-31 14:40:07.433; elapsed 000 00:00:00.484
  | POWERBALL: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 14:40:07.433
  |     ended 2026-12-31 14:40:07.509; elapsed 000 00:00:00.076
  | POWERBALL: 4 of 8, the state of the ranking reports: started 2026-12-31 14:40:07.509
  |     ended 2026-12-31 14:40:07.517; elapsed 000 00:00:00.007
  | POWERBALL: 5 of 8, the ranking reports: started 2026-12-31 14:40:07.517
  |     ended 2026-12-31 14:40:07.546; elapsed 000 00:00:00.029
  | POWERBALL: 6 of 8, the field dictionary and the build's record: started 2026-12-31 14:40:07.546
  |     ended 2026-12-31 14:40:07.585; elapsed 000 00:00:00.039
  | POWERBALL: 7 of 8, the checks on the complete database: started 2026-12-31 14:40:07.585
  |     ended 2026-12-31 14:40:07.678; elapsed 000 00:00:00.093
  | POWERBALL: 8 of 8, the file closed, checked again and named: started 2026-12-31 14:40:07.678
  |     ended 2026-12-31 14:40:07.700; elapsed 000 00:00:00.023
  | 
  | DB_BUILD - POWERBALL - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_144006948. The tree: DEV, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV, on the PC 3900X.
  | The game: POWERBALL, through draw 1254, the last accepted draw (results version 1).
  | The database: DB_POWERBALL_d1254_20261231_144006948.sqlite, 2,572,288 bytes, in D:\DELETE_ME\a_p_r_i_r\T056\with
  |     spaces\w_DEV\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 14:40:06.928  2026-12-31 14:40:06.949  000 00:00:00.021
  |   the results, the forecasts and the scores    2026-12-31 14:40:06.949  2026-12-31 14:40:07.433  000 00:00:00.484
  |   the method figures and both OV-1 series      2026-12-31 14:40:07.433  2026-12-31 14:40:07.509  000 00:00:00.076
  |   the state of the ranking reports             2026-12-31 14:40:07.509  2026-12-31 14:40:07.517  000 00:00:00.007
  |   the ranking reports                          2026-12-31 14:40:07.517  2026-12-31 14:40:07.546  000 00:00:00.029
  |   the field dictionary and the build's record  2026-12-31 14:40:07.546  2026-12-31 14:40:07.585  000 00:00:00.039
  |   the checks on the complete database          2026-12-31 14:40:07.585  2026-12-31 14:40:07.678  000 00:00:00.093
  |   the file closed, checked again and named     2026-12-31 14:40:07.678  2026-12-31 14:40:07.700  000 00:00:00.023
  |   the whole                                    2026-12-31 14:40:06.928  2026-12-31 14:40:07.701  000 00:00:00.773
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
  | OZLOTTO: 1 of 8, the stored science looked at: started 2026-12-31 14:40:07.702
  | OZLOTTO: accepted through draw 1584, with 4 variants. Building DB_OZLOTTO_d1584_20261231_144007722.sqlite.
  |     ended 2026-12-31 14:40:07.722; elapsed 000 00:00:00.020
  | OZLOTTO: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 14:40:07.722
  |     ended 2026-12-31 14:40:07.822; elapsed 000 00:00:00.100
  | OZLOTTO: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 14:40:07.822
  |     ended 2026-12-31 14:40:07.888; elapsed 000 00:00:00.066
  | OZLOTTO: 4 of 8, the state of the ranking reports: started 2026-12-31 14:40:07.888
  |     ended 2026-12-31 14:40:07.894; elapsed 000 00:00:00.005
  | OZLOTTO: 5 of 8, the ranking reports: started 2026-12-31 14:40:07.894
  |     ended 2026-12-31 14:40:07.915; elapsed 000 00:00:00.021
  | OZLOTTO: 6 of 8, the field dictionary and the build's record: started 2026-12-31 14:40:07.915
  |     ended 2026-12-31 14:40:07.946; elapsed 000 00:00:00.031
  | OZLOTTO: 7 of 8, the checks on the complete database: started 2026-12-31 14:40:07.946
  |     ended 2026-12-31 14:40:08.030; elapsed 000 00:00:00.083
  | OZLOTTO: 8 of 8, the file closed, checked again and named: started 2026-12-31 14:40:08.030
  |     ended 2026-12-31 14:40:08.051; elapsed 000 00:00:00.021
  | 
  | DB_BUILD - OZLOTTO - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_144007722. The tree: DEV, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV, on the PC 3900X.
  | The game: OZLOTTO, through draw 1584, the last accepted draw (results version 1).
  | The database: DB_OZLOTTO_d1584_20261231_144007722.sqlite, 2,211,840 bytes, in D:\DELETE_ME\a_p_r_i_r\T056\with
  |     spaces\w_DEV\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 14:40:07.702  2026-12-31 14:40:07.722  000 00:00:00.020
  |   the results, the forecasts and the scores    2026-12-31 14:40:07.722  2026-12-31 14:40:07.822  000 00:00:00.100
  |   the method figures and both OV-1 series      2026-12-31 14:40:07.822  2026-12-31 14:40:07.888  000 00:00:00.066
  |   the state of the ranking reports             2026-12-31 14:40:07.888  2026-12-31 14:40:07.894  000 00:00:00.005
  |   the ranking reports                          2026-12-31 14:40:07.894  2026-12-31 14:40:07.915  000 00:00:00.021
  |   the field dictionary and the build's record  2026-12-31 14:40:07.915  2026-12-31 14:40:07.946  000 00:00:00.031
  |   the checks on the complete database          2026-12-31 14:40:07.946  2026-12-31 14:40:08.030  000 00:00:00.083
  |   the file closed, checked again and named     2026-12-31 14:40:08.030  2026-12-31 14:40:08.051  000 00:00:00.021
  |   the whole                                    2026-12-31 14:40:07.702  2026-12-31 14:40:08.051  000 00:00:00.348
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
  | POWERBALL: built: DB_POWERBALL_d1254_20261231_144006948.sqlite; its report: DB_POWERBALL_d1254_20261231_144006948.build_report.txt
  | OZLOTTO: built: DB_OZLOTTO_d1584_20261231_144007722.sqlite; its report: DB_OZLOTTO_d1584_20261231_144007722.build_report.txt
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
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV; DB_BUILD.bat is in  *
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
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV; DB_BUILD.bat is in   *
  | *      its DB folder.)                                                                                               *
  | *                                                                                                                    *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.                *
  | *                                                                                                                    *
  | **********************************************************************************************************************
  | 
  | Started 2026-12-31 14:40:06.601; ended 2026-12-31 14:40:08.058; elapsed 000 00:00:01.457.
  | DB_BUILD - END - every database asked for was built.
  | DB_MOVIE - START - the page that plays the draws as movies. Started 2026-12-31 14:40:08.278.
  |   POWERBALL: draws 1144 to 1254, from DB_POWERBALL_d1254_20261231_144006948.sqlite
  |   OZLOTTO: draws 1474 to 1584, from DB_OZLOTTO_d1584_20261231_144007722.sqlite
  |   Made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\DB\DB_MOVIE.html. Open it in your browser.
  | Started 2026-12-31 14:40:08.278; ended 2026-12-31 14:40:08.877; elapsed 000 00:00:00.599.
  | DB_MOVIE - END
  | AV_RUN - START - average vectors, REAL draws. Started 2026-12-31 14:40:09.679.
  | NOT DONE: DB_POWERBALL_d1254_20261231_144006948.sqlite: its last draw is 1254. What luck gives has been worked out for
  |     runs that end at any draw from 1597 to 1701; past that, Claude must first make the file
  |     chance_POWERBALL_by_length.csv longer.
  | Started 2026-12-31 14:40:09.679; ended 2026-12-31 14:40:09.695; elapsed 000 00:00:00.016.
  | AV_RUN - END - NOT DONE: see above.
  | WARNING: the databases are whole, but the study AV was not done: the lines above say why. When it is put right, run
  | AV_RUN.bat REAL in the DB\AV folder.
  | Started 2026-12-31 14:39:54.275; ended 2026-12-31 14:40:09.796; elapsed 000 00:00:15.521.
  | Run_Research - END
  exit code: 0
  CASE A1 PASS
CASE A2: the project's own proof, against the backup made before: SAME
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\.venv\Scripts\python.exe" -I -B "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\infrastructure\deploy\compare_science_with_backup.py" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\DEV\DEV_3900X_20261231_143646_on_demand.zip"
  | COMPARE SCIENCE WITH BACKUP - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV - the backup D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\DEV\DEV_3900X_20261231_143646_on_demand.zip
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
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\Run_Research.bat" --no-update
  | Run_Research - START
  | Started 2026-12-31 14:40:10.673.
  | When the games are finished this job makes a backup of the tree. With large databases in DB that takes minutes; it says how far it has come.
  | RESEARCH JOB - START - 2026-12-31 14:40 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 26488
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 11056 22936)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1709; no line yet
  | Making the backup of the DEV tree: 453 files, 49 MB before compression, of which 4 database(s) in DB are 9 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\DEV\DEV_3900X_20261231_144014_after_job.zip
  |     it took 1 s
  | RESEARCH JOB - END - 2026-12-31 14:40 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1709; no line yet
  | The job finished.
  | Run_Studies - START
  | Started 2026-12-31 14:40:15.605.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the DEV tree D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068.
  | POWERBALL: walking forward (both routes at every target; this takes about a minute).
  | POWERBALL: REFUSED (to draw 1254): E68_STUDY_POWERBALL_to_1254.txt exists with other bytes; it is kept and nothing is written
  | OZLOTTO: walking forward (both routes at every target; this takes about a minute).
  | OZLOTTO: REFUSED (to draw 1584): E68_STUDY_OZLOTTO_to_1584.txt exists with other bytes; it is kept and nothing is written
  | E_68 POWERBALL: REFUSED; no reading this time (the reason is above and in D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068\E68_STUDY_LOG.txt).
  | E_68 OZLOTTO: REFUSED; no reading this time (the reason is above and in D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068\E68_STUDY_LOG.txt).
  | E_68 study finished: a game was refused or its continuity is uncertain; see above and the log.
  | WARNING: study E_68 did not end cleanly (exit code 3); its lines above say why.
  | STUDIES - END - not every study ended cleanly (see the WARNING line above for each one).
  | Started 2026-12-31 14:40:15.605; ended 2026-12-31 14:40:16.621; elapsed 000 00:00:01.016.
  | Run_Studies - END
  | Next, the results databases, where anything they are made from has changed: some minutes. Then the study AV, if it is needed.
  | POWERBALL: no new database is needed: DB_POWERBALL_d1254_20261231_144006948.sqlite matches this tree in all five comparisons.
  | OZLOTTO: no new database is needed: DB_OZLOTTO_d1584_20261231_144007722.sqlite matches this tree in all five comparisons.
  | DB_BUILD - END - nothing has changed since the last build, so nothing was built.
  | DB_MOVIE - START - the page that plays the draws as movies. Started 2026-12-31 14:40:17.221.
  |   POWERBALL: draws 1144 to 1254, from DB_POWERBALL_d1254_20261231_144006948.sqlite
  |   OZLOTTO: draws 1474 to 1584, from DB_OZLOTTO_d1584_20261231_144007722.sqlite
  |   Made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\DB\DB_MOVIE.html. Open it in your browser.
  | Started 2026-12-31 14:40:17.221; ended 2026-12-31 14:40:17.824; elapsed 000 00:00:00.603.
  | DB_MOVIE - END
  | AV_RUN - START - average vectors, REAL draws. Started 2026-12-31 14:40:18.841.
  | NOT DONE: DB_POWERBALL_d1254_20261231_144006948.sqlite: its last draw is 1254. What luck gives has been worked out for
  |     runs that end at any draw from 1597 to 1701; past that, Claude must first make the file
  |     chance_POWERBALL_by_length.csv longer.
  | Started 2026-12-31 14:40:18.841; ended 2026-12-31 14:40:18.863; elapsed 000 00:00:00.022.
  | AV_RUN - END - NOT DONE: see above.
  | WARNING: the databases are whole, but the study AV was not done: the lines above say why. When it is put right, run
  | AV_RUN.bat REAL in the DB\AV folder.
  | Started 2026-12-31 14:40:10.673; ended 2026-12-31 14:40:18.983; elapsed 000 00:00:08.310.
  | Run_Research - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\Run_Research.bat" --no-update
  | Run_Research - START
  | Started 2026-12-31 14:40:19.075.
  | When the games are finished this job makes a backup of the tree. With large databases in DB that takes minutes; it says how far it has come.
  | RESEARCH JOB - START - 2026-12-31 14:40 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 25836
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 23544 14488)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.6 s (longest 0.05 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1581).
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1709; no line yet
  | Making the backup of the DEV tree: 453 files, 49 MB before compression, of which 4 database(s) in DB are 9 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\DEV\DEV_3900X_20261231_144022_after_job.zip
  |     it took 1 s
  | RESEARCH JOB - END - 2026-12-31 14:40 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1709; no line yet
  | The job finished.
  | Run_Studies - START
  | Started 2026-12-31 14:40:24.008.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the DEV tree D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068.
  | POWERBALL: walking forward (both routes at every target; this takes about a minute).
  | POWERBALL: REFUSED (to draw 1254): E68_STUDY_POWERBALL_to_1254.txt exists with other bytes; it is kept and nothing is written
  | OZLOTTO: walking forward (both routes at every target; this takes about a minute).
  | OZLOTTO: REFUSED (to draw 1584): E68_STUDY_OZLOTTO_to_1584.txt exists with other bytes; it is kept and nothing is written
  | E_68 POWERBALL: REFUSED; no reading this time (the reason is above and in D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068\E68_STUDY_LOG.txt).
  | E_68 OZLOTTO: REFUSED; no reading this time (the reason is above and in D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068\E68_STUDY_LOG.txt).
  | E_68 study finished: a game was refused or its continuity is uncertain; see above and the log.
  | WARNING: study E_68 did not end cleanly (exit code 3); its lines above say why.
  | STUDIES - END - not every study ended cleanly (see the WARNING line above for each one).
  | Started 2026-12-31 14:40:24.008; ended 2026-12-31 14:40:25.023; elapsed 000 00:00:01.015.
  | Run_Studies - END
  | Next, the results databases, where anything they are made from has changed: some minutes. Then the study AV, if it is needed.
  | POWERBALL: no new database is needed: DB_POWERBALL_d1254_20261231_144006948.sqlite matches this tree in all five comparisons.
  | OZLOTTO: no new database is needed: DB_OZLOTTO_d1584_20261231_144007722.sqlite matches this tree in all five comparisons.
  | DB_BUILD - END - nothing has changed since the last build, so nothing was built.
  | DB_MOVIE - START - the page that plays the draws as movies. Started 2026-12-31 14:40:25.619.
  |   POWERBALL: draws 1144 to 1254, from DB_POWERBALL_d1254_20261231_144006948.sqlite
  |   OZLOTTO: draws 1474 to 1584, from DB_OZLOTTO_d1584_20261231_144007722.sqlite
  |   Made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\DB\DB_MOVIE.html. Open it in your browser.
  | Started 2026-12-31 14:40:25.619; ended 2026-12-31 14:40:26.218; elapsed 000 00:00:00.599.
  | DB_MOVIE - END
  | AV_RUN - START - average vectors, REAL draws. Started 2026-12-31 14:40:27.047.
  | NOT DONE: DB_POWERBALL_d1254_20261231_144006948.sqlite: its last draw is 1254. What luck gives has been worked out for
  |     runs that end at any draw from 1597 to 1701; past that, Claude must first make the file
  |     chance_POWERBALL_by_length.csv longer.
  | Started 2026-12-31 14:40:27.047; ended 2026-12-31 14:40:27.063; elapsed 000 00:00:00.016.
  | AV_RUN - END - NOT DONE: see above.
  | WARNING: the databases are whole, but the study AV was not done: the lines above say why. When it is put right, run
  | AV_RUN.bat REAL in the DB\AV folder.
  | Started 2026-12-31 14:40:19.075; ended 2026-12-31 14:40:27.162; elapsed 000 00:00:08.087.
  | Run_Research - END
  exit code: 0
  CASE A3 PASS
CASE A4: the approvals and two releases: one before DB is approved, one that carries it
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\Make_Installable.bat" ALL INFRA
  | Make_Installable - START
  | Started 2026-12-31 14:40:27.246.
  | already flagged, unchanged: E_001/FULL_HISTORY_RAW_COUNTS_V1 (fingerprint b86315c8ce9e...)
  | already flagged, unchanged: E_002/RECUR_MEAN_ALL_V1 (fingerprint 6214b45fbcab...)
  | already flagged, unchanged: E_002/RECUR_MEAN_LAST8_V1 (fingerprint 4a9cec6cb75c...)
  | already flagged, unchanged: E_002/RECUR_MEDIAN_ALL_V1 (fingerprint 6be9053a6c02...)
  | flagged: the infrastructure (engine ea1f36c533b7..., updater ea004e48e522..., reporting 889e42ed1512..., root files 3ab37fe16b5b..., shared and backup 31ab8b37d4ea..., installer e73224012d30...)
  | Done.
  | Started 2026-12-31 14:40:27.246; ended 2026-12-31 14:40:27.527; elapsed 000 00:00:00.281.
  | Make_Installable - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\Make_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer"
  | Make_Release - START
  | Started 2026-12-31 14:40:28.710.
  | MAKE RELEASE - START - 2026-12-31 14:40 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV
  | Release made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\RELEASE_3900X_20261231_144028.zip
  |   parts: engine ea1f36c533b7..., updater ea004e48e522..., reporting 889e42ed1512..., infrastructure_folders 31ab8b37d4ea..., root 3ab37fe16b5b..., installer e73224012d30...
  |   methods: 4 named, 4 with their software, 0 retired in DEV
  |   left out: the database software (not approved as it stands; Make_Installable.bat DB)
  |   DB, the project's software: none in this release (a tree keeps what it has)
  |   DB, the owner's files: none selected
  | Next: unpack it whole into a new short folder outside every tree (in that folder: tar -xf "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\RELEASE_3900X_20261231_144028.zip"), then run Install_Release.bat from the unpacked folder.
  | MAKE RELEASE - END - 2026-12-31 14:40
  | Started 2026-12-31 14:40:28.710; ended 2026-12-31 14:40:29.132; elapsed 000 00:00:00.422.
  | Make_Release - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\Make_Installable.bat" DB
  | Make_Installable - START
  | Started 2026-12-31 14:40:29.261.
  | flagged: the database software (72 files, fingerprint 0af1d4bfc628...)
  |   For information, nothing of it approved: the owner's own list would send now: none.
  | Done.
  | Started 2026-12-31 14:40:29.261; ended 2026-12-31 14:40:29.544; elapsed 000 00:00:00.283.
  | Make_Installable - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\Make_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer"
  | Make_Release - START
  | Started 2026-12-31 14:40:30.721.
  | MAKE RELEASE - START - 2026-12-31 14:40 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV
  | Release made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\RELEASE_3900X_20261231_144030.zip
  |   parts: engine ea1f36c533b7..., updater ea004e48e522..., reporting 889e42ed1512..., infrastructure_folders 31ab8b37d4ea..., root 3ab37fe16b5b..., installer e73224012d30...
  |   methods: 4 named, 4 with their software, 0 retired in DEV
  |   DB, the project's software: 73 files, fingerprint 0af1d4bfc628...
  |   DB, the owner's files: none selected
  | Next: unpack it whole into a new short folder outside every tree (in that folder: tar -xf "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\RELEASE_3900X_20261231_144030.zip"), then run Install_Release.bat from the unpacked folder.
  | MAKE RELEASE - END - 2026-12-31 14:40
  | Started 2026-12-31 14:40:30.721; ended 2026-12-31 14:40:31.504; elapsed 000 00:00:00.783.
  | Make_Release - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_144030\RELEASE_3900X_20261231_144030\Install_Release.bat" --check
  | Install_Release - START
  | Started 2026-12-31 14:40:31.913.
  | Release RELEASE_3900X_20261231_144030: made on 3900X at 2026-12-31 14:40:30.
  |   parts: engine ea1f36c533b7..., updater ea004e48e522..., reporting 889e42ed1512..., root 3ab37fe16b5b..., infrastructure_folders 31ab8b37d4ea..., installer e73224012d30...
  |   methods: 4 named; 4 with their software; 0 retired in DEV; 0 left out (not approved as they stand in DEV, or retired and not held)
  |   DB, the project's software: 73 files, fingerprint 0af1d4bfc628...
  |   DB, the owner's files: none selected
  | This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | Nothing was changed.
  | Started 2026-12-31 14:40:31.913; ended 2026-12-31 14:40:32.795; elapsed 000 00:00:00.882.
  | Install_Release - END
  exit code: 0
  CASE A4 PASS
CASE A5: the study E_68 in DEV: its earlier reports moved aside, it goes on, with the same reports
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    md "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068_before_RAT_202"
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    move "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068\E68_STUDY_POWERBALL_to_*.*" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068_before_RAT_202\"
  | D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068\E68_STUDY_POWERBALL_to_1254.csv
  | D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068\E68_STUDY_POWERBALL_to_1254.txt
  |         2 file(s) moved.
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    move "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068\E68_STUDY_OZLOTTO_to_*.*" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068_before_RAT_202\"
  | D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068\E68_STUDY_OZLOTTO_to_1584.csv
  | D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068\E68_STUDY_OZLOTTO_to_1584.txt
  |         2 file(s) moved.
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\Run_Studies.bat"
  | Run_Studies - START
  | Started 2026-12-31 14:40:32.938.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the DEV tree D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068.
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
  | Started 2026-12-31 14:40:32.938; ended 2026-12-31 14:40:33.987; elapsed 000 00:00:01.049.
  | Run_Studies - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\Run_Studies.bat"
  | Run_Studies - START
  | Started 2026-12-31 14:40:34.075.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the DEV tree D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV\results\studies\E_068.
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
  | Started 2026-12-31 14:40:34.075; ended 2026-12-31 14:40:35.101; elapsed 000 00:00:01.026.
  | Run_Studies - END
  exit code: 0
  CASE A5 PASS
DB CHECK PASS: 5 cases, every one as expected
```

## Copied from D:\DELETE_ME\a_p_r_i_r\T056\receive.txt

```text
CASE R1: PROD: an install meets a file held open by another program. It fails, the lock stays, no job runs; the same command, the lock taken away by hand, finishes it
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_144030\RELEASE_3900X_20261231_144030\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD"
  | Install_Release - START
  | Started 2026-12-31 14:40:45.526.
  | The release RELEASE_3900X_20261231_144030 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 14:40 - the release RELEASE_3900X_20261231_144030 into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_143651; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_144030 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 14:40 - the release RELEASE_3900X_20261231_144030 into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD
  |   the tree last applied RELEASE_3900X_20261231_143651; this release is later.
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_144030 (made on 3900X at 2026-12-31 14:40:30)
  |   target: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD: an established tree; it last applied RELEASE_3900X_20261231_143651
  |   last draws in the target: POWERBALL 1254, OZLOTTO 1584
  |   infrastructure: 30 files added or replaced, 5 removed. The engine differs: the tree's job makes everything again, in both games.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_144030: 0 new, 22 replaced, 51 already in place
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
  | Backup made of the PROD tree: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_144046_before_install.zip
  |     it took 1 s
  | FAILED after a change: PermissionError: [WinError 32] The process cannot access the file because it is being used by another process: 'D:\\DELETE_ME\\a_p_r_i_r\\T056\\with spaces\\w_PROD\\src\\research\\tree_lock.py'. THE TREE'S LOCK IS KEPT (D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\records\TREE.lock). The backup made before the change: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_144046_before_install.zip. Nothing is retried. Choose: run the same command again (the lock first deleted by hand, nothing of the tree running: the manual, section 8), restore the backup, or start afresh.
  | Started 2026-12-31 14:40:45.526; ended 2026-12-31 14:40:47.107; elapsed 000 00:00:01.581.
  | Install_Release - END
  exit code: 7
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\Run_Research.bat" --no-update
  | Run_Research - START
  | Started 2026-12-31 14:40:47.198.
  | When the games are finished this job makes a backup of the whole tree. Nothing is shown while it is made: with large databases in DB that takes minutes. It is not stuck.
  | Traceback (most recent call last):
  |   File "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\src\research_command.py", line 271, in <module>
  |     sys.exit(run_command(sys.argv[1:]))
  |              ~~~~~~~~~~~^^^^^^^^^^^^^^
  |   File "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\src\research_command.py", line 150, in run_command
  |     from research.settings import SettingsRefused
  | ModuleNotFoundError: No module named 'research.settings'. Did you mean: 'research.scoring'?
  | The studies and the databases were skipped: the research job did not end cleanly (exit code 1). They run after the next clean job, or with Run_Studies.bat and DB\DB_BUILD_AND_RUN_AV.bat.
  | Started 2026-12-31 14:40:47.198; ended 2026-12-31 14:40:47.366; elapsed 000 00:00:00.168.
  | Run_Research - END
  exit code: 1
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_144030\RELEASE_3900X_20261231_144030\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD"
  | Install_Release - START
  | Started 2026-12-31 14:40:47.573.
  | The release RELEASE_3900X_20261231_144030 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 14:40 - the release RELEASE_3900X_20261231_144030 into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_143651; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_144030 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 14:40 - the release RELEASE_3900X_20261231_144030 into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD
  |   the tree last applied RELEASE_3900X_20261231_143651; this release is later.
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_144030 (made on 3900X at 2026-12-31 14:40:30)
  |   target: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD: an established tree; it last applied RELEASE_3900X_20261231_143651
  |   last draws in the target: POWERBALL 1254, OZLOTTO 1584
  |   infrastructure: 30 files added or replaced, 1 removed. The engine differs: the tree's job makes everything again, in both games.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_144030: 0 new, 22 replaced, 51 already in place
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
  | Backup made of the PROD tree: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_144048_before_install.zip
  |     it took 1 s
  |   infrastructure: 30 files added or replaced, 1 removed. The engine differs: the tree's job makes everything again, in both games.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_144030: 0 new, 22 replaced, 51 already in place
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
  | The installed record names RELEASE_3900X_20261231_144030 and 4 method(s) the tree is authorised to hold.
  | Now the tree's own research job (results updater left out: --no-update), under the lock held. At its end it makes a backup of its own, which takes about as long as the one above, and shows nothing until that is made:
  | RESEARCH JOB - START - 2026-12-31 14:40 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | REBUILD: everything, in both games (8 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 6504
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 20024 8536)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s).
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
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.2 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1584).
  | OZLOTTO: reports held are stale: the reporting part changed; the engine changed
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 0.9 s (longest 0.3 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 23 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Making the backup of the PROD tree: 293 files, 26 MB before compression, of which 2 database(s) in DB are 5 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_144056_after_job.zip
  |     it took 1 s
  | RESEARCH JOB - END - 2026-12-31 14:40 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 30 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 23 report files. prevailing OV-1: starts at draw 1585; no line yet
  | REBUILT (said again): everything, in both games (8 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
  | The job finished.
  | INSTALL COMPLETED. The tree's job then ended with exit code 0: clean.
  | Started 2026-12-31 14:40:47.573; ended 2026-12-31 14:40:57.481; elapsed 000 00:00:09.908.
  | Install_Release - END
  exit code: 0
  CASE R1 PASS
CASE R2: PROD's own job after it, the study's earlier reports moved aside first: nothing is made again; its backup holds the two folders
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    md "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\results\studies\E_068_before_RAT_202"
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    move "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\results\studies\E_068\E68_STUDY_POWERBALL_to_*.*" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\results\studies\E_068_before_RAT_202\"
  | D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\results\studies\E_068\E68_STUDY_POWERBALL_to_1254.csv
  | D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\results\studies\E_068\E68_STUDY_POWERBALL_to_1254.txt
  |         2 file(s) moved.
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    move "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\results\studies\E_068\E68_STUDY_OZLOTTO_to_*.*" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\results\studies\E_068_before_RAT_202\"
  | D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\results\studies\E_068\E68_STUDY_OZLOTTO_to_1584.csv
  | D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\results\studies\E_068\E68_STUDY_OZLOTTO_to_1584.txt
  |         2 file(s) moved.
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\Run_Studies.bat"
  | Run_Studies - START
  | Started 2026-12-31 14:40:57.638.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the PROD tree D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\results\studies\E_068.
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
  | Started 2026-12-31 14:40:57.638; ended 2026-12-31 14:40:58.675; elapsed 000 00:00:01.037.
  | Run_Studies - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\Run_Research.bat" --no-update
  | Run_Research - START
  | Started 2026-12-31 14:40:58.759.
  | When the games are finished this job makes a backup of the tree. With large databases in DB that takes minutes; it says how far it has come.
  | RESEARCH JOB - START - 2026-12-31 14:40 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 9164
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 25180 19096)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.07 s, draw 1250).
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1579).
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Making the backup of the PROD tree: 297 files, 26 MB before compression, of which 2 database(s) in DB are 5 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_144102_after_job.zip
  |     it took 0 s
  | RESEARCH JOB - END - 2026-12-31 14:41 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1585; no line yet
  | The job finished.
  | Run_Studies - START
  | Started 2026-12-31 14:41:03.120.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the PROD tree D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\results\studies\E_068.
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
  | Started 2026-12-31 14:41:03.120; ended 2026-12-31 14:41:04.150; elapsed 000 00:00:01.030.
  | Run_Studies - END
  | Next, the results databases, where anything they are made from has changed: some minutes. Then the study AV, if it is needed.
  | DB_BUILD - START - in the PROD tree D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD: a new database of POWERBALL and of OZLOTTO, each a new file in D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\DB. No earlier database is touched. In December 2026, on the PC 3900X with 106 variants, POWERBALL took about 5 minutes and OZLOTTO about 2; both grow with the draws and the variants, and another PC may take longer.
  | Started 2026-12-31 14:41:04.305.
  | POWERBALL: 1 of 8, the stored science looked at: started 2026-12-31 14:41:04.633
  | POWERBALL: accepted through draw 1254, with 4 variants. Building DB_POWERBALL_d1254_20261231_144104665.sqlite.
  |     ended 2026-12-31 14:41:04.665; elapsed 000 00:00:00.033
  | POWERBALL: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 14:41:04.665
  |     ended 2026-12-31 14:41:05.146; elapsed 000 00:00:00.480
  | POWERBALL: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 14:41:05.146
  |     ended 2026-12-31 14:41:05.224; elapsed 000 00:00:00.078
  | POWERBALL: 4 of 8, the state of the ranking reports: started 2026-12-31 14:41:05.224
  |     ended 2026-12-31 14:41:05.231; elapsed 000 00:00:00.007
  | POWERBALL: 5 of 8, the ranking reports: started 2026-12-31 14:41:05.231
  |     ended 2026-12-31 14:41:05.261; elapsed 000 00:00:00.029
  | POWERBALL: 6 of 8, the field dictionary and the build's record: started 2026-12-31 14:41:05.261
  |     ended 2026-12-31 14:41:05.299; elapsed 000 00:00:00.038
  | POWERBALL: 7 of 8, the checks on the complete database: started 2026-12-31 14:41:05.299
  |     ended 2026-12-31 14:41:05.392; elapsed 000 00:00:00.092
  | POWERBALL: 8 of 8, the file closed, checked again and named: started 2026-12-31 14:41:05.392
  |     ended 2026-12-31 14:41:05.414; elapsed 000 00:00:00.023
  | 
  | DB_BUILD - POWERBALL - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_144104665. The tree: PROD, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD, on the PC
  |     3900X.
  | The game: POWERBALL, through draw 1254, the last accepted draw (results version 1).
  | The database: DB_POWERBALL_d1254_20261231_144104665.sqlite, 2,576,384 bytes, in D:\DELETE_ME\a_p_r_i_r\T056\with
  |     spaces\w_PROD\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 14:41:04.633  2026-12-31 14:41:04.665  000 00:00:00.033
  |   the results, the forecasts and the scores    2026-12-31 14:41:04.665  2026-12-31 14:41:05.146  000 00:00:00.480
  |   the method figures and both OV-1 series      2026-12-31 14:41:05.146  2026-12-31 14:41:05.224  000 00:00:00.078
  |   the state of the ranking reports             2026-12-31 14:41:05.224  2026-12-31 14:41:05.231  000 00:00:00.007
  |   the ranking reports                          2026-12-31 14:41:05.231  2026-12-31 14:41:05.261  000 00:00:00.029
  |   the field dictionary and the build's record  2026-12-31 14:41:05.261  2026-12-31 14:41:05.299  000 00:00:00.038
  |   the checks on the complete database          2026-12-31 14:41:05.299  2026-12-31 14:41:05.392  000 00:00:00.092
  |   the file closed, checked again and named     2026-12-31 14:41:05.392  2026-12-31 14:41:05.414  000 00:00:00.023
  |   the whole                                    2026-12-31 14:41:04.633  2026-12-31 14:41:05.414  000 00:00:00.782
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
  |       release RELEASE_3900X_20261231_144030, and checked against its record.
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
  | OZLOTTO: 1 of 8, the stored science looked at: started 2026-12-31 14:41:05.416
  | OZLOTTO: accepted through draw 1584, with 4 variants. Building DB_OZLOTTO_d1584_20261231_144105448.sqlite.
  |     ended 2026-12-31 14:41:05.448; elapsed 000 00:00:00.032
  | OZLOTTO: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 14:41:05.448
  |     ended 2026-12-31 14:41:05.550; elapsed 000 00:00:00.102
  | OZLOTTO: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 14:41:05.550
  |     ended 2026-12-31 14:41:05.616; elapsed 000 00:00:00.066
  | OZLOTTO: 4 of 8, the state of the ranking reports: started 2026-12-31 14:41:05.616
  |     ended 2026-12-31 14:41:05.621; elapsed 000 00:00:00.005
  | OZLOTTO: 5 of 8, the ranking reports: started 2026-12-31 14:41:05.621
  |     ended 2026-12-31 14:41:05.642; elapsed 000 00:00:00.021
  | OZLOTTO: 6 of 8, the field dictionary and the build's record: started 2026-12-31 14:41:05.642
  |     ended 2026-12-31 14:41:05.674; elapsed 000 00:00:00.031
  | OZLOTTO: 7 of 8, the checks on the complete database: started 2026-12-31 14:41:05.674
  |     ended 2026-12-31 14:41:05.757; elapsed 000 00:00:00.083
  | OZLOTTO: 8 of 8, the file closed, checked again and named: started 2026-12-31 14:41:05.757
  |     ended 2026-12-31 14:41:05.777; elapsed 000 00:00:00.020
  | 
  | DB_BUILD - OZLOTTO - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_144105448. The tree: PROD, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD, on the PC
  |     3900X.
  | The game: OZLOTTO, through draw 1584, the last accepted draw (results version 1).
  | The database: DB_OZLOTTO_d1584_20261231_144105448.sqlite, 2,215,936 bytes, in D:\DELETE_ME\a_p_r_i_r\T056\with
  |     spaces\w_PROD\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 14:41:05.416  2026-12-31 14:41:05.448  000 00:00:00.032
  |   the results, the forecasts and the scores    2026-12-31 14:41:05.448  2026-12-31 14:41:05.550  000 00:00:00.102
  |   the method figures and both OV-1 series      2026-12-31 14:41:05.550  2026-12-31 14:41:05.616  000 00:00:00.066
  |   the state of the ranking reports             2026-12-31 14:41:05.616  2026-12-31 14:41:05.621  000 00:00:00.005
  |   the ranking reports                          2026-12-31 14:41:05.621  2026-12-31 14:41:05.642  000 00:00:00.021
  |   the field dictionary and the build's record  2026-12-31 14:41:05.642  2026-12-31 14:41:05.674  000 00:00:00.031
  |   the checks on the complete database          2026-12-31 14:41:05.674  2026-12-31 14:41:05.757  000 00:00:00.083
  |   the file closed, checked again and named     2026-12-31 14:41:05.757  2026-12-31 14:41:05.777  000 00:00:00.020
  |   the whole                                    2026-12-31 14:41:05.416  2026-12-31 14:41:05.777  000 00:00:00.361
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
  |       release RELEASE_3900X_20261231_144030, and checked against its record.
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
  | POWERBALL: built: DB_POWERBALL_d1254_20261231_144104665.sqlite; its report: DB_POWERBALL_d1254_20261231_144104665.build_report.txt
  | OZLOTTO: built: DB_OZLOTTO_d1584_20261231_144105448.sqlite; its report: DB_OZLOTTO_d1584_20261231_144105448.build_report.txt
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
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD; DB_BUILD.bat is in  *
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
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD; DB_BUILD.bat is in  *
  | *      its DB folder.)                                                                                               *
  | *                                                                                                                    *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.                *
  | *                                                                                                                    *
  | **********************************************************************************************************************
  | 
  | Started 2026-12-31 14:41:04.305; ended 2026-12-31 14:41:05.784; elapsed 000 00:00:01.479.
  | DB_BUILD - END - every database asked for was built.
  | DB_MOVIE - START - the page that plays the draws as movies. Started 2026-12-31 14:41:06.004.
  |   POWERBALL: draws 1144 to 1254, from DB_POWERBALL_d1254_20261231_144104665.sqlite
  |   OZLOTTO: draws 1474 to 1584, from DB_OZLOTTO_d1584_20261231_144105448.sqlite
  |   Made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\DB\DB_MOVIE.html. Open it in your browser.
  | Started 2026-12-31 14:41:06.004; ended 2026-12-31 14:41:06.597; elapsed 000 00:00:00.592.
  | DB_MOVIE - END
  | AV_RUN - START - average vectors, REAL draws. Started 2026-12-31 14:41:07.395.
  | NOT DONE: DB_POWERBALL_d1254_20261231_144104665.sqlite: its last draw is 1254. What luck gives has been worked out for
  |     runs that end at any draw from 1597 to 1701; past that, Claude must first make the file
  |     chance_POWERBALL_by_length.csv longer.
  | Started 2026-12-31 14:41:07.395; ended 2026-12-31 14:41:07.410; elapsed 000 00:00:00.016.
  | AV_RUN - END - NOT DONE: see above.
  | WARNING: the databases are whole, but the study AV was not done: the lines above say why. When it is put right, run
  | AV_RUN.bat REAL in the DB\AV folder.
  | Started 2026-12-31 14:40:58.759; ended 2026-12-31 14:41:07.510; elapsed 000 00:00:08.751.
  | Run_Research - END
  exit code: 0
  CASE R2 PASS
CASE R3: QA, still old: today's copier refuses the new backup's software; the plan of a release without DB says that DB may not start
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\RELEASE_3900X_20261231_143651\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_144102_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA" software
  | Copy_From_Backup - START
  | Started 2026-12-31 14:41:07.821.
  | The release RELEASE_3900X_20261231_143651 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 14:41 - software of D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_144102_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_144102_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\STAGED_PROD_3900X_20261231_144102_after_job_bcpzgv52\backup (removed when this command ends; no code from it is run).
  | REFUSED: the backup cannot be the source of this copy: its software: the launchers differ from the record. Nothing was changed. Use another backup.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\STAGED_PROD_3900X_20261231_144102_after_job_bcpzgv52 was removed.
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
  | Started 2026-12-31 14:41:07.821; ended 2026-12-31 14:41:08.652; elapsed 000 00:00:00.831.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\RELEASE_3900X_20261231_143651\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_144102_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA" both
  | Copy_From_Backup - START
  | Started 2026-12-31 14:41:08.906.
  | The release RELEASE_3900X_20261231_143651 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 14:41 - both of D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_144102_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_144102_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\STAGED_PROD_3900X_20261231_144102_after_job_c8ns280s\backup (removed when this command ends; no code from it is run).
  | REFUSED: the backup cannot be the source of this copy: its software: the launchers differ from the record. Nothing was changed. Use another backup.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\STAGED_PROD_3900X_20261231_144102_after_job_c8ns280s was removed.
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
  | Started 2026-12-31 14:41:08.906; ended 2026-12-31 14:41:09.677; elapsed 000 00:00:00.771.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\RELEASE_3900X_20261231_143651\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_144102_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA" software --older
  | Copy_From_Backup - START
  | Started 2026-12-31 14:41:09.896.
  | The release RELEASE_3900X_20261231_143651 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 14:41 - software of D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_144102_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_144102_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\STAGED_PROD_3900X_20261231_144102_after_job_0omu0tb9\backup (removed when this command ends; no code from it is run).
  | REFUSED: the backup cannot be the source of this copy: its software: the launchers differ from the record. Nothing was changed. Use another backup.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\STAGED_PROD_3900X_20261231_144102_after_job_0omu0tb9 was removed.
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
  | Started 2026-12-31 14:41:09.896; ended 2026-12-31 14:41:10.660; elapsed 000 00:00:00.764.
  | Copy_From_Backup - END
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_144028\RELEASE_3900X_20261231_144028\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA" --show
  | Install_Release - START
  | Started 2026-12-31 14:41:10.959.
  | The release RELEASE_3900X_20261231_144028 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 14:41 - the release RELEASE_3900X_20261231_144028 into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_143651; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_144028 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 14:41 - the release RELEASE_3900X_20261231_144028 into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  |   the tree last applied RELEASE_3900X_20261231_143651; this release is later.
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_144028 (made on 3900X at 2026-12-31 14:40:28)
  |   target: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA: an established tree; it last applied RELEASE_3900X_20261231_143651
  |   last draws in the target: POWERBALL 1254, OZLOTTO 1584
  |   infrastructure: 30 files added or replaced, 5 removed. The engine differs: the tree's job makes everything again, in both games.
  |   DB, the project's files: none in this release; this tree keeps what it has
  |   DB, the owner's files: none in this release (a selection of none)
  |   DB: the DB programs this tree keeps did not come with this software and may not start with it. If they do not, that is put right by a release that carries the project's DB software (in DEV: Make_Installable.bat DB, then Make_Release.bat), installed.
  |   then: the tree's own research job, without fetching. Calculated again: everything, in both games (the engine differs).
  | Shown only (--show): nothing was written.
  | Started 2026-12-31 14:41:10.959; ended 2026-12-31 14:41:12.111; elapsed 000 00:00:01.152.
  | Install_Release - END
  exit code: 0
  CASE R3 PASS
CASE R4: helper 2a (a stand-in) brings the new release into the QA
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\helpers\2a_Update_QA_3900X.bat"
  | 
  | Release ZIP : D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\RELEASE_3900X_20261231_144030.zip
  | Unpacked at : D:\DELETE_ME\a_p_r_i_r\T056\with spaces\unpacked by the helpers\RELEASE_3900X_20261231_144030
  | Target tree : D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | Unpack or reuse this release, check it and show the plan for D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA? (nothing is installed yet) [the rehearsal answers Y]
  | tar: Cannot connect to D: resolve failed
  | 
  | STOPPED: "tar -xf (unpack)" ended with exit code 128. Nothing further was run by this BAT.
  exit code: 128
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\DB\DB_BUILD.bat" BOTH
  | DB_BUILD - START - in the QA tree D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA: a new database of POWERBALL and of OZLOTTO, each a new file in D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\DB. No earlier database is touched. In December 2026, on the PC 3900X with 106 variants, POWERBALL took about 5 minutes and OZLOTTO about 2; both grow with the draws and the variants, and another PC may take longer.
  | Started 2026-12-31 14:41:15.172.
  | POWERBALL: 1 of 8, the stored science looked at: started 2026-12-31 14:41:15.395
  | POWERBALL: accepted through draw 1254, with 4 variants. Building DB_POWERBALL_d1254_20261231_144115428.sqlite.
  |     ended 2026-12-31 14:41:15.428; elapsed 000 00:00:00.033
  | POWERBALL: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 14:41:15.428
  |     ended 2026-12-31 14:41:15.930; elapsed 000 00:00:00.502
  | POWERBALL: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 14:41:15.930
  |     ended 2026-12-31 14:41:16.007; elapsed 000 00:00:00.077
  | POWERBALL: 4 of 8, the state of the ranking reports: started 2026-12-31 14:41:16.007
  |     ended 2026-12-31 14:41:16.014; elapsed 000 00:00:00.006
  | POWERBALL: 5 of 8, the ranking reports: started 2026-12-31 14:41:16.014
  |     ended 2026-12-31 14:41:16.043; elapsed 000 00:00:00.030
  | POWERBALL: 6 of 8, the field dictionary and the build's record: started 2026-12-31 14:41:16.043
  |     ended 2026-12-31 14:41:16.083; elapsed 000 00:00:00.039
  | POWERBALL: 7 of 8, the checks on the complete database: started 2026-12-31 14:41:16.083
  |     ended 2026-12-31 14:41:16.176; elapsed 000 00:00:00.093
  | POWERBALL: 8 of 8, the file closed, checked again and named: started 2026-12-31 14:41:16.176
  |     ended 2026-12-31 14:41:16.208; elapsed 000 00:00:00.033
  | 
  | DB_BUILD - POWERBALL - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_144115428. The tree: QA, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA, on the PC 3900X.
  | The game: POWERBALL, through draw 1254, the last accepted draw (results version 1).
  | The database: DB_POWERBALL_d1254_20261231_144115428.sqlite, 2,572,288 bytes, in D:\DELETE_ME\a_p_r_i_r\T056\with
  |     spaces\w_QA\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 14:41:15.395  2026-12-31 14:41:15.428  000 00:00:00.033
  |   the results, the forecasts and the scores    2026-12-31 14:41:15.428  2026-12-31 14:41:15.930  000 00:00:00.502
  |   the method figures and both OV-1 series      2026-12-31 14:41:15.930  2026-12-31 14:41:16.007  000 00:00:00.077
  |   the state of the ranking reports             2026-12-31 14:41:16.007  2026-12-31 14:41:16.014  000 00:00:00.006
  |   the ranking reports                          2026-12-31 14:41:16.014  2026-12-31 14:41:16.043  000 00:00:00.030
  |   the field dictionary and the build's record  2026-12-31 14:41:16.043  2026-12-31 14:41:16.083  000 00:00:00.039
  |   the checks on the complete database          2026-12-31 14:41:16.083  2026-12-31 14:41:16.176  000 00:00:00.093
  |   the file closed, checked again and named     2026-12-31 14:41:16.176  2026-12-31 14:41:16.208  000 00:00:00.033
  |   the whole                                    2026-12-31 14:41:15.395  2026-12-31 14:41:16.208  000 00:00:00.813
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
  |       release RELEASE_3900X_20261231_143651, and checked against its record.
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
  | OZLOTTO: 1 of 8, the stored science looked at: started 2026-12-31 14:41:16.211
  | OZLOTTO: accepted through draw 1584, with 4 variants. Building DB_OZLOTTO_d1584_20261231_144116243.sqlite.
  |     ended 2026-12-31 14:41:16.243; elapsed 000 00:00:00.032
  | OZLOTTO: 2 of 8, the results, the forecasts and the scores: started 2026-12-31 14:41:16.243
  |     ended 2026-12-31 14:41:16.344; elapsed 000 00:00:00.101
  | OZLOTTO: 3 of 8, the method figures and both OV-1 series: started 2026-12-31 14:41:16.344
  |     ended 2026-12-31 14:41:16.411; elapsed 000 00:00:00.067
  | OZLOTTO: 4 of 8, the state of the ranking reports: started 2026-12-31 14:41:16.411
  |     ended 2026-12-31 14:41:16.417; elapsed 000 00:00:00.006
  | OZLOTTO: 5 of 8, the ranking reports: started 2026-12-31 14:41:16.417
  |     ended 2026-12-31 14:41:16.438; elapsed 000 00:00:00.021
  | OZLOTTO: 6 of 8, the field dictionary and the build's record: started 2026-12-31 14:41:16.438
  |     ended 2026-12-31 14:41:16.470; elapsed 000 00:00:00.032
  | OZLOTTO: 7 of 8, the checks on the complete database: started 2026-12-31 14:41:16.470
  |     ended 2026-12-31 14:41:16.553; elapsed 000 00:00:00.083
  | OZLOTTO: 8 of 8, the file closed, checked again and named: started 2026-12-31 14:41:16.553
  |     ended 2026-12-31 14:41:16.573; elapsed 000 00:00:00.020
  | 
  | DB_BUILD - OZLOTTO - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261231_144116243. The tree: QA, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA, on the PC 3900X.
  | The game: OZLOTTO, through draw 1584, the last accepted draw (results version 1).
  | The database: DB_OZLOTTO_d1584_20261231_144116243.sqlite, 2,211,840 bytes, in D:\DELETE_ME\a_p_r_i_r\T056\with
  |     spaces\w_QA\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4.
  | 
  | THE TIMES (by this PC's clock, for information only)
  |   stage                                        started                  ended                    elapsed
  |   the stored science looked at                 2026-12-31 14:41:16.211  2026-12-31 14:41:16.243  000 00:00:00.032
  |   the results, the forecasts and the scores    2026-12-31 14:41:16.243  2026-12-31 14:41:16.344  000 00:00:00.101
  |   the method figures and both OV-1 series      2026-12-31 14:41:16.344  2026-12-31 14:41:16.411  000 00:00:00.067
  |   the state of the ranking reports             2026-12-31 14:41:16.411  2026-12-31 14:41:16.417  000 00:00:00.006
  |   the ranking reports                          2026-12-31 14:41:16.417  2026-12-31 14:41:16.438  000 00:00:00.021
  |   the field dictionary and the build's record  2026-12-31 14:41:16.438  2026-12-31 14:41:16.470  000 00:00:00.032
  |   the checks on the complete database          2026-12-31 14:41:16.470  2026-12-31 14:41:16.553  000 00:00:00.083
  |   the file closed, checked again and named     2026-12-31 14:41:16.553  2026-12-31 14:41:16.573  000 00:00:00.020
  |   the whole                                    2026-12-31 14:41:16.210  2026-12-31 14:41:16.573  000 00:00:00.363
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
  |       release RELEASE_3900X_20261231_143651, and checked against its record.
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
  | POWERBALL: built: DB_POWERBALL_d1254_20261231_144115428.sqlite; its report: DB_POWERBALL_d1254_20261231_144115428.build_report.txt
  | OZLOTTO: built: DB_OZLOTTO_d1584_20261231_144116243.sqlite; its report: DB_OZLOTTO_d1584_20261231_144116243.build_report.txt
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
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA; DB_BUILD.bat is in  *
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
  | *  (Run_Reports.bat is in the tree's own folder, D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA; DB_BUILD.bat is in    *
  | *      its DB folder.)                                                                                               *
  | *                                                                                                                    *
  | *  Why, draw by draw: under RANKING REPORTS NOT LOADED in this build's report, above and in its file.                *
  | *                                                                                                                    *
  | **********************************************************************************************************************
  | 
  | Started 2026-12-31 14:41:15.172; ended 2026-12-31 14:41:16.580; elapsed 000 00:00:01.408.
  | DB_BUILD - END - every database asked for was built.
  | DB_MOVIE - START - the page that plays the draws as movies. Started 2026-12-31 14:41:16.796.
  |   POWERBALL: draws 1144 to 1254, from DB_POWERBALL_d1254_20261231_144115428.sqlite
  |   OZLOTTO: draws 1474 to 1584, from DB_OZLOTTO_d1584_20261231_144116243.sqlite
  |   Made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\DB\DB_MOVIE.html. Open it in your browser.
  | Started 2026-12-31 14:41:16.796; ended 2026-12-31 14:41:17.392; elapsed 000 00:00:00.596.
  | DB_MOVIE - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\Backup.bat"
  | Backup - START
  | Started 2026-12-31 14:41:17.521.
  | Making a backup of this tree. Nothing is shown until it is made: with large databases in DB that takes minutes. It is not stuck.
  | Backup made of the QA tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\QA\QA_3900X_20261231_144117_on_demand.zip
  | Started 2026-12-31 14:41:17.521; ended 2026-12-31 14:41:18.998; elapsed 000 00:00:01.477.
  | Backup - END
  exit code: 0
  > NOT SO: the exit code is 0 (it is 128)
  > NOT SO: it says "DONE:"
  > NOT SO: the QA has the new layout, and nothing of the old
  CASE R4 NOT AS EXPECTED
CASE R5: the new QA: today's installer, today's copier and an old backup are refused
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\RELEASE_3900X_20261231_143651\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 14:41:19.268.
  | The release RELEASE_3900X_20261231_143651 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 14:41 - the release RELEASE_3900X_20261231_143651 into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA (stage 1, this PC's own Python)
  |   the release the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_143651 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 14:41 - the release RELEASE_3900X_20261231_143651 into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  |   the release the tree last applied is this one: only what is left is done.
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_143651 (made on 3900X at 2026-12-31 14:36:51)
  |   target: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA: an established tree; it last applied RELEASE_3900X_20261231_143651
  |   last draws in the target: POWERBALL 1254, OZLOTTO 1584
  |   software: nothing to install; the tree already holds every approved part the release brings.
  |   DB, the project's files: 74 files from RELEASE_3900X_20261231_143651: 0 new, 0 replaced, 74 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |   then: the tree's own research job, without fetching. Calculated again: nothing, unless the job finds owed work.
  |   software: nothing to install; the tree already holds every approved part the release brings.
  |   DB, the project's files: 74 files from RELEASE_3900X_20261231_143651: 0 new, 0 replaced, 74 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  | The installed record names RELEASE_3900X_20261231_143651 and 4 method(s) the tree is authorised to hold (it already said so: not written again).
  | Now the tree's own research job (results updater left out: --no-update), under the lock held. At its end it makes a backup of its own, which takes about as long as the one above, and shows nothing until that is made:
  | RESEARCH JOB - START - 2026-12-31 14:41 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 20204
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 6296 17520)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1579).
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\QA\QA_3900X_20261231_144124_after_job.zip
  | RESEARCH JOB - END - 2026-12-31 14:41 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1585; no line yet
  | The job finished.
  | INSTALL COMPLETED. The tree's job then ended with exit code 0: clean.
  | Started 2026-12-31 14:41:19.268; ended 2026-12-31 14:41:25.437; elapsed 000 00:00:06.169.
  | Install_Release - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\RELEASE_3900X_20261231_143651\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_144102_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA" data
  | Copy_From_Backup - START
  | Started 2026-12-31 14:41:25.658.
  | The release RELEASE_3900X_20261231_143651 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 14:41 - data of D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_144102_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_144102_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\STAGED_PROD_3900X_20261231_144102_after_job_yg01h59n\backup (removed when this command ends; no code from it is run).
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 14:41 - data of D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_144102_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | THE PLAN:
  |   source: a PROD backup, staged at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\STAGED_PROD_3900X_20261231_144102_after_job_yg01h59n\backup
  |   target: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA: an established tree
  |   last draws: POWERBALL backup 1254, tree 1254; OZLOTTO backup 1584, tree 1584
  |   data: both games' accepted pairs, the methods' lists, both OV-1 series, each game's record and the engine's marker are replaced by the backup's; the tree keeps its settings, report settings, logs, reports and inventory (their own test decides what is made again).
  |   calculated again: everything, in both games (the copied work was made with another engine).
  |   notices about starts and retirements from the next job are expected.
  |   then: the tree's own research job, without fetching.
  | Making the backup of the QA tree: 290 files, 31 MB before compression, of which 4 database(s) in DB are 9 MB. Nothing is changed until it is whole. With large databases in DB it takes minutes.
  | Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\QA\QA_3900X_20261231_144126_before_copy_of_data.zip
  |     it took 1 s
  | Copied: data.
  | Now the tree's own research job (results updater left out: --no-update), under the lock held. At its end it makes a backup of its own, which takes about as long as the one above, and shows nothing until that is made:
  | RESEARCH JOB - START - 2026-12-31 14:41 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | REBUILD: everything, in both games (8 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 23716
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 6456 20244)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.4 s (longest 0.05 s, draw 1254).
  | POWERBALL: reports held are stale: E_001/FULL_HISTORY_RAW_COUNTS_V1: its forecasts list changed before its end
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.3 s (longest 0.6 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 30 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: processed target draw 1499 (results on file through 1584); so far 25 forecasts and 25 scores written
  | OZLOTTO: processed target draw 1524 (results on file through 1584); so far 50 forecasts and 50 scores written
  | OZLOTTO: processed target draw 1549 (results on file through 1584); so far 75 forecasts and 75 scores written
  | OZLOTTO: processed target draw 1574 (results on file through 1584); so far 100 forecasts and 100 scores written
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.2 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1584).
  | OZLOTTO: reports held are stale: E_001/FULL_HISTORY_RAW_COUNTS_V1: its forecasts list changed before its end
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 0.9 s (longest 0.3 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 23 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\QA\QA_3900X_20261231_144135_after_job.zip
  | RESEARCH JOB - END - 2026-12-31 14:41 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 30 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 23 report files. prevailing OV-1: starts at draw 1585; no line yet
  | REBUILT (said again): everything, in both games (8 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
  | The job finished.
  | COPY COMPLETED. The tree's job then ended with exit code 0: clean.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_143651\STAGED_PROD_3900X_20261231_144102_after_job_yg01h59n was removed.
  | Started 2026-12-31 14:41:25.658; ended 2026-12-31 14:41:37.380; elapsed 000 00:00:11.722.
  | Copy_From_Backup - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_144030\RELEASE_3900X_20261231_144030\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_143938_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA" both
  | Copy_From_Backup - START
  | Started 2026-12-31 14:41:37.603.
  | The release RELEASE_3900X_20261231_144030 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 14:41 - both of D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_143938_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_143938_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_144030\STAGED_PROD_3900X_20261231_143938_after_job_btp60rnv\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 14:41 - both of D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_143938_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | THE PLAN:
  |   source: a PROD backup, staged at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_144030\STAGED_PROD_3900X_20261231_143938_after_job_btp60rnv\backup
  |   target: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA: an established tree
  |   last draws: POWERBALL backup 1254, tree 1254; OZLOTTO backup 1584, tree 1584
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  |   data: both games' accepted pairs, the methods' lists, both OV-1 series, each game's record and the engine's marker are replaced by the backup's; the tree keeps its settings, report settings, logs, reports and inventory (their own test decides what is made again).
  |   software: src (the methods with their start and retirement files), infrastructure\shared, infrastructure\backup, the root files and the installed record are replaced by the backup's; one line naming the backup is added to the record (a trusted snapshot, not an approval: DEV's next release has the last word).
  |   BACKUP_EXCLUDE.ini (what a backup leaves out): the backup holds none, so this tree keeps its own, if it has one.
  |   calculated again: the copied work is judged by the ordinary checks (the engine is the same).
  |   notices about starts and retirements from the next job are expected.
  |   then: the tree's own research job, without fetching.
  |   DB, the project's files: 74 files from RELEASE_3900X_20261231_143651: 0 new, 0 replaced, 74 already in place
  |   DB, the owner's files: none in this backup (a selection of none)
  | Making the backup of the QA tree: 290 files, 31 MB before compression, of which 4 database(s) in DB are 9 MB. Nothing is changed until it is whole.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\QA\QA_3900X_20261231_144139_before_copy_of_both.zip
  |     it took 1 s
  | Copied: both.
  |   DB, the project's files: 74 files from RELEASE_3900X_20261231_143651: 0 new, 0 replaced, 74 already in place
  |   DB, the owner's files: none in this backup (a selection of none)
  | Now the tree's own research job (results updater left out: --no-update), under the lock held. At its end it makes a backup of its own, which takes about as long as the one above, and shows nothing until that is made:
  | RESEARCH JOB - START - 2026-12-31 14:41 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 22468
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 19880 24816)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: reports held are stale: E_001/FULL_HISTORY_RAW_COUNTS_V1: its forecasts list changed before its end
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.8 s (longest 0.8 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 32 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.4 s (longest 0.05 s, draw 1584).
  | OZLOTTO: reports held are stale: E_001/FULL_HISTORY_RAW_COUNTS_V1: its forecasts list changed before its end
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.1 s (longest 0.4 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 25 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\QA\QA_3900X_20261231_144147_after_job.zip
  | RESEARCH JOB - END - 2026-12-31 14:41 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 32 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 25 report files. prevailing OV-1: starts at draw 1585; no line yet
  | The job finished.
  | COPY COMPLETED. The tree's job then ended with exit code 0: clean.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_144030\STAGED_PROD_3900X_20261231_143938_after_job_btp60rnv was removed.
  | Started 2026-12-31 14:41:37.603; ended 2026-12-31 14:41:49.013; elapsed 000 00:00:11.411.
  | Copy_From_Backup - END
  exit code: 0
  > NOT SO: the exit code is 2 (it is 0)
  > NOT SO: it says "--older"
  > NOT SO: the exit code is 2 (it is 0)
  > NOT SO: the exit code is 2 (it is 0)
  > NOT SO: it says "--older"
  > NOT SO: not a file of the QA is changed
  CASE R5 NOT AS EXPECTED
CASE R6: with --older the old backup takes the QA back whole; the new release brings it forward
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_144030\RELEASE_3900X_20261231_144030\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_143938_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA" both --older
  | Copy_From_Backup - START
  | Started 2026-12-31 14:41:49.297.
  | The release RELEASE_3900X_20261231_144030 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-31 14:41 - both of D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_143938_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA (stage 1, this PC's own Python)
  | Checking and unpacking the whole backup PROD_3900X_20261231_143938_after_job.zip. Nothing is shown meanwhile: with large databases in DB that takes minutes.
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_144030\STAGED_PROD_3900X_20261231_143938_after_job_5apan77l\backup (removed when this command ends; no code from it is run).
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-31 14:41 - both of D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_143938_after_job.zip into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | THE PLAN:
  |   source: a PROD backup, staged at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_144030\STAGED_PROD_3900X_20261231_143938_after_job_5apan77l\backup
  |   target: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA: an established tree
  |   last draws: POWERBALL backup 1254, tree 1254; OZLOTTO backup 1584, tree 1584
  |   the software the tree last applied is this one: only what is left is done.
  |   the DB software the tree last applied is this one: only what is left is done.
  |   data: both games' accepted pairs, the methods' lists, both OV-1 series, each game's record and the engine's marker are replaced by the backup's; the tree keeps its settings, report settings, logs, reports and inventory (their own test decides what is made again).
  |   software: src (the methods with their start and retirement files), infrastructure\shared, infrastructure\backup, the root files and the installed record are replaced by the backup's; one line naming the backup is added to the record (a trusted snapshot, not an approval: DEV's next release has the last word).
  |   BACKUP_EXCLUDE.ini (what a backup leaves out): the backup holds none, so this tree keeps its own, if it has one.
  |   calculated again: the copied work is judged by the ordinary checks (the engine is the same).
  |   notices about starts and retirements from the next job are expected.
  |   then: the tree's own research job, without fetching.
  |   DB, the project's files: 74 files from RELEASE_3900X_20261231_143651: 0 new, 0 replaced, 74 already in place
  |   DB, the owner's files: none in this backup (a selection of none)
  | Making the backup of the QA tree: 290 files, 31 MB before compression, of which 4 database(s) in DB are 9 MB. Nothing is changed until it is whole.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\QA\QA_3900X_20261231_144150_before_copy_of_both.zip
  |     it took 1 s
  | Copied: both.
  |   DB, the project's files: 74 files from RELEASE_3900X_20261231_143651: 0 new, 0 replaced, 74 already in place
  |   DB, the owner's files: none in this backup (a selection of none)
  | Now the tree's own research job (results updater left out: --no-update), under the lock held. At its end it makes a backup of its own, which takes about as long as the one above, and shows nothing until that is made:
  | RESEARCH JOB - START - 2026-12-31 14:41 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 4424
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 9744 604)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1581).
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\QA\QA_3900X_20261231_144156_after_job.zip
  | RESEARCH JOB - END - 2026-12-31 14:41 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1585; no line yet
  | The job finished.
  | COPY COMPLETED. The tree's job then ended with exit code 0: clean.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_144030\STAGED_PROD_3900X_20261231_143938_after_job_5apan77l was removed.
  | Started 2026-12-31 14:41:49.297; ended 2026-12-31 14:41:57.633; elapsed 000 00:00:08.336.
  | Copy_From_Backup - END
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_144030\RELEASE_3900X_20261231_144030\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA"
  | Install_Release - START
  | Started 2026-12-31 14:41:57.854.
  | The release RELEASE_3900X_20261231_144030 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 14:41 - the release RELEASE_3900X_20261231_144030 into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261231_143651; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261231_144030 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-31 14:41 - the release RELEASE_3900X_20261231_144030 into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  |   the tree last applied RELEASE_3900X_20261231_143651; this release is later.
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261231_144030 (made on 3900X at 2026-12-31 14:40:30)
  |   target: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA: an established tree; it last applied RELEASE_3900X_20261231_143651
  |   last draws in the target: POWERBALL 1254, OZLOTTO 1584
  |   infrastructure: 30 files added or replaced, 5 removed. The engine differs: the tree's job makes everything again, in both games.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_144030: 0 new, 22 replaced, 51 already in place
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
  | Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\QA\QA_3900X_20261231_144158_before_install.zip
  |     it took 1 s
  |   infrastructure: 30 files added or replaced, 5 removed. The engine differs: the tree's job makes everything again, in both games.
  |   DB, the project's files: 73 files from RELEASE_3900X_20261231_144030: 0 new, 22 replaced, 51 already in place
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
  | The installed record names RELEASE_3900X_20261231_144030 and 4 method(s) the tree is authorised to hold.
  | Now the tree's own research job (results updater left out: --no-update), under the lock held. At its end it makes a backup of its own, which takes about as long as the one above, and shows nothing until that is made:
  | RESEARCH JOB - START - 2026-12-31 14:42 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | REBUILD: everything, in both games (8 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 9236
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 8580 20900)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.01 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.005 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: reports held are stale: the reporting part changed; the engine changed
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.6 s (longest 0.7 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: processed target draw 1499 (results on file through 1584); so far 25 forecasts and 25 scores written
  | OZLOTTO: processed target draw 1524 (results on file through 1584); so far 50 forecasts and 50 scores written
  | OZLOTTO: processed target draw 1549 (results on file through 1584); so far 75 forecasts and 75 scores written
  | OZLOTTO: processed target draw 1574 (results on file through 1584); so far 100 forecasts and 100 scores written
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.2 s for 111 calls (mean 0.002 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1584).
  | OZLOTTO: reports held are stale: the reporting part changed; the engine changed
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 0.9 s (longest 0.3 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 25 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Making the backup of the QA tree: 297 files, 31 MB before compression, of which 4 database(s) in DB are 9 MB.
  |   no BACKUP_EXCLUDE.ini in this tree: nothing is left out
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\QA\QA_3900X_20261231_144207_after_job.zip
  |     it took 1 s
  | RESEARCH JOB - END - 2026-12-31 14:42 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 25 report files. prevailing OV-1: starts at draw 1585; no line yet
  | REBUILT (said again): everything, in both games (8 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
  | The job finished.
  | INSTALL COMPLETED. The tree's job then ended with exit code 0: clean.
  | Started 2026-12-31 14:41:57.854; ended 2026-12-31 14:42:08.153; elapsed 000 00:00:10.299.
  | Install_Release - END
  exit code: 0
  > NOT SO: it says "are taken away from this tree"
  CASE R6 NOT AS EXPECTED
CASE R7: helper 3 (a stand-in): PROD's software and data into the QA
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\helpers\3_QA_Copy_From_PROD_SOFTWARE_AND_DATA_3900X.bat"
  | 
  | Backup (source) : D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_144102_after_job.zip
  | QA (destination): D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_QA
  | Release ZIP     : D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\RELEASE_3900X_20261231_144030.zip
  | Unpacked at     : D:\DELETE_ME\a_p_r_i_r\T056\with spaces\unpacked by the helpers\RELEASE_3900X_20261231_144030
  | Unpack or reuse this release, check it, and check the backup against QA? (nothing is copied yet) [the rehearsal answers Y]
  | tar: Cannot connect to D: resolve failed
  | 
  | STOPPED: "tar -xf (unpack)" ended with exit code 128. Nothing further was run by this BAT.
  exit code: 128
  > NOT SO: the exit code is 0 (it is 128)
  > NOT SO: it says "DONE:"
  CASE R7 NOT AS EXPECTED
CASE R8: helper 4 (a stand-in): PROD's data into DEV
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\helpers\4_DEV_Copy_From_PROD_DATA_3900X.bat"
  | 
  | Backup (source) : D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_144102_after_job.zip
  | DEV (destination): D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_DEV
  | Release ZIP     : D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\RELEASE_3900X_20261231_144030.zip
  | Unpacked at     : D:\DELETE_ME\a_p_r_i_r\T056\with spaces\unpacked by the helpers\RELEASE_3900X_20261231_144030
  | Unpack or reuse this release, check it, and check the backup against DEV? (nothing is copied yet) [the rehearsal answers Y]
  | tar: Cannot connect to D: resolve failed
  | 
  | STOPPED: "tar -xf (unpack)" ended with exit code 128. Nothing further was run by this BAT.
  | If it was refused for DEV's .venv: follow its instructions above, then run again: "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\helpers\4_DEV_Copy_From_PROD_DATA_3900X.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\backups\PROD\PROD_3900X_20261231_144102_after_job.zip" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\RELEASE_3900X_20261231_144030.zip"
  exit code: 128
  > NOT SO: the exit code is 0 (it is 128)
  > NOT SO: it says "DONE:"
  CASE R8 NOT AS EXPECTED
CASE R9: an empty folder: the new release pauses, with nothing of infrastructure in it yet
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\transfer\unpacked_144030\RELEASE_3900X_20261231_144030\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\fresh_QA"
  | Install_Release - START
  | Started 2026-12-31 14:42:14.031.
  | The release RELEASE_3900X_20261231_144030 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-31 14:42 - the release RELEASE_3900X_20261231_144030 into D:\DELETE_ME\a_p_r_i_r\T056\with spaces\fresh_QA (stage 1, this PC's own Python)
  | THE PRELIMINARY PLAN (the environment is not ready):
  |   source: the release RELEASE_3900X_20261231_144030 (made on 3900X at 2026-12-31 14:40:30)
  |   target: D:\DELETE_ME\a_p_r_i_r\T056\with spaces\fresh_QA: an empty folder
  |   environment: the operation pauses after putting in only the five environment files and the two example settings files, because there is no settings file (ENVIRONMENT.ini); there is no .venv (or no .venv\Scripts\python.exe in it)
  |   The full plan cannot be shown until the environment is ready: rebuild it as the instructions will say, then run the same command again.
  | Put in: create_venv.bat, install_upgrade_dependencies_into_venv.bat, activate_venv.bat, deactivate_venv.bat, requirements.txt, ENVIRONMENT.example.ini, REPORT_SETTINGS.example.ini, BACKUP_EXCLUDE.example.ini.
  | NOT FINISHED: paused for the environment. Do this, then run the same command again:
  |   1. Keep this tree's Scheduled Tasks off, and see that no job of it is running.
  |   2. Install Python on this PC if it is not there.
  |   3. Write D:\DELETE_ME\a_p_r_i_r\T056\with spaces\fresh_QA\ENVIRONMENT.ini from ENVIRONMENT.example.ini beside it: role = QA, backup_root, pc (this PC), workers and spread for this PC (the manual, section 5).
  |   4. Delete any old D:\DELETE_ME\a_p_r_i_r\T056\with spaces\fresh_QA\.venv (nothing in it is kept).
  |   5. In D:\DELETE_ME\a_p_r_i_r\T056\with spaces\fresh_QA: create_venv.bat, then install_upgrade_dependencies_into_venv.bat (the scripts just put in; no program makes, fills or deletes a .venv by itself).
  |   6. Run the same Install_Release.bat command again.
  | Started 2026-12-31 14:42:14.031; ended 2026-12-31 14:42:14.184; elapsed 000 00:00:00.153.
  | Install_Release - END
  exit code: 6
  CASE R9 PASS
CASE R10: the study AV in the PROD, on its own invented histories (about a minute)
  typed in D:\DELETE_ME\a_p_r_i_r\T056\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\DB\AV\AV_RUN.bat" INVENTED
  | AV_RUN - START - average vectors, INVENTED draws. Started 2026-12-31 14:42:14.976.
  | POWERBALL: draws 1144 to 1597, from invented fair history 1. INVENTED: pure chance.
  |     reading the chance files             0.1 s
  |     pairing                              0.2 s
  |     paths, average arrows and goals      0.5 s
  |     settling the boxes                   5.9 s
  |     WORST by cost                        1.8 s
  |     WORST by density                     0.9 s
  |     scoring                              0.2 s
  |     the two followers                    0.0 s
  |     forecasting the next draw            0.4 s
  |     counting where forecasts fell        0.1 s
  |     the look at the centre               3.8 s
  |     writing the database                 9.4 s
  |     checking the database               40.3 s
  |     all of it                           63.8 s
  |   made: AV_POWERBALL_INVENTED_1_20261231_144215096.sqlite (91 MB); every check passed
  |   its 20 totals are those of history 1 in the chance file: this PC and the cloud agree
  | OZLOTTO: draws 1474 to 1714, from invented fair history 1. INVENTED: pure chance.
  |     reading the chance files             0.1 s
  |     pairing                              0.1 s
  |     paths, average arrows and goals      0.4 s
  |     settling the boxes                   3.7 s
  |     WORST by cost                        1.4 s
  |     WORST by density                     0.8 s
  |     scoring                              0.2 s
  |     the two followers                    0.0 s
  |     forecasting the next draw            0.4 s
  |     counting where forecasts fell        0.2 s
  |     the look at the centre               2.6 s
  |     writing the database                 5.9 s
  |     checking the database               25.4 s
  |     all of it                           41.3 s
  |   made: AV_OZLOTTO_INVENTED_1_20261231_144319030.sqlite (60 MB); every check passed
  |   its 20 totals are those of history 1 in the chance file: this PC and the cloud agree
  |   made: AV_REPORT_INVENTED.html, and in short AV_REPORT_INVENTED.txt (000 00:00:10.070). Open D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\DB\AV_REPORT_INVENTED.html in your browser.
  | When you have read it, these can go: AV_POWERBALL_INVENTED_1_20261231_144215096.sqlite, AV_OZLOTTO_INVENTED_1_20261231_144319030.sqlite, AV_REPORT_INVENTED.html, AV_REPORT_INVENTED.txt
  |   (in D:\DELETE_ME\a_p_r_i_r\T056\with spaces\w_PROD\DB). Each backup of this tree carries them until then.
  | Started 2026-12-31 14:42:14.976; ended 2026-12-31 14:44:10.445; elapsed 000 00:01:55.469.
  | AV_RUN - END
  exit code: 0
  CASE R10 PASS
STOP: 5 of 10 cases not as expected: R4, R5, R6, R7, R8
```
