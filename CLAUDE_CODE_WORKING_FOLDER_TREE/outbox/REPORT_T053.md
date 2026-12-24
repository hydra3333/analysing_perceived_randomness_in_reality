# REPORT_T053 - R-052 on Windows: the results database's commands and its delivery, then DEV's whole suite

RESULT: STOP at step 12

- Task file: inbox/TASK_T053.md at main-repository commit c51f894a988567945583cfeeb3b896a20515cb3d
- Run by: Claude Code (local runner), 25 December 2026, 04:08 to 05:14 CAST (UTC+10:30)
- Owner options used: the GO for this task (the real DEV tree's Python borrowed as an interpreter, section 2A item 7(b)); `READY` at step 11
- Machine: Windows 11 Pro 10.0.26300; Python 3.15.3 at `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe`

The STOP is at step 12, on the suite's skip count alone: 2036 tests ran, with 0 failures and 0 errors, but
`SKIPPED 6`, where step 12 expects 3, 4 or 5. The sixth skip is not one the task file names:
`test_research_db_lists.ARefusedEntry.test_an_entry_through_a_link_and_a_link_inside_a_listed_folder_are_faults`,
with the reason `this account cannot make a link`. Step 12 says: any other skip is a STOP. Steps 1 to 11 were
every one as expected. Nothing was retried, rerun, reset or undone; nothing was cleaned up.

## Steps

| Step | What | Exit code | Result line |
|---|---|---|---|
| 1 | The rulebook in force, the repository's state, the helper and the program as committed | (no EXIT line) | `1`; no output; all three hashes as expected |
| 2 | The scratch folder is an ordinary folder on D:, this task's folder new | 0 | `SCRATCH CHECK PASS` |
| 3 | The Python borrowed; two copies of DEV's committed software | 0, 0, 0 | `Python 3.15.3`; `COPY PASS` (813/813, all families); `COPY PASS` (813/291, E_001 E_002) |
| 4 | The scratch DEV's settings file | 0 | `SETTINGS PASS` |
| 5 | The scratch DEV's own Python | 0 | `CASE E_DEV PASS`; `DB CHECK PASS: 1 cases, every one as expected` |
| 6 | Invented results, and the research job with `--no-update` | 0 | `CASE J01 PASS`; `DB CHECK PASS: 1 cases, every one as expected` |
| 7 | The cases R01 to R07 | 0 | `CASE R01 PASS` to `CASE R07 PASS`; `DB CHECK PASS: 7 cases, every one as expected` |
| 8 | The QA's and the PROD's settings files, then their Pythons | 0, 0, 0, 0 | `SETTINGS PASS` twice; `CASE E_QA PASS`, `CASE E_PROD PASS`; `DB CHECK PASS: 1 cases, every one as expected` twice |
| 9 | The cases D01 to D05 | 0 | `CASE D01 PASS` to `CASE D05 PASS`; `DB CHECK PASS: 5 cases, every one as expected` |
| 10 | The cases W01 to W15 | 0 | `CASE W01 PASS` to `CASE W15 PASS`; `DB CHECK PASS: 15 cases, every one as expected` |
| 11 | The owner is ready | (no command) | the owner replied `READY` |
| 12 | DEV's whole test suite on Windows | 0 | `Ran 2036 tests in 1628.411s`; `OK (skipped=6)`; `TESTS RUN 2036; FAILURES 0; ERRORS 0; SKIPPED 6` - **STOP: 6 skips, and one of them not named by the task file** |
| 13 | The report | - | this file |

## Outputs

### Step 1

```text
$ grep -c "^\*\*Version:\*\* v0.11" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
1

$ git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
(no output)

$ git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
cff66cf905ced8e8ecc011a8b870c1d39ef00b58

$ git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T053_db_check.py
a87fe9fb8224cfd0bda317b866ece94e5c57f594

$ git log --format=%H -1 -- a_p_r_i_r_DEV
2d739cacd20bb3d71978efe4be76da9701fef338
```

### Step 2

Command, as run from MAIN:

```text
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T053"; echo "EXIT $?"
```

```text
real path of the scratch folder: D:\DELETE_ME
folders on the way that are links or junctions: []
task folder: D:\DELETE_ME\a_p_r_i_r\T053 (not there yet)
SCRATCH CHECK PASS
EXIT 0
```

### Step 3

First command:

```text
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T053/tmp" "D:/DELETE_ME/a_p_r_i_r/T053/pip_cache" && cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' "E:\...\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B -c "import sys; print('Python', sys.version.split()[0])"; echo "EXIT $?"
```

```text
Python 3.15.3
EXIT 0
```

Second command:

```text
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T053/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP=... TEMP=... "E:\...\python.exe" -I -B "E:\...\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T053\files.txt" "D:\DELETE_ME\a_p_r_i_r\T053\s_DEV"; echo "EXIT $?"
```

```text
files listed: 813; copied and read back: 813; families kept: all
COPY PASS
EXIT 0
```

Third command:

```text
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP=... TEMP=... "E:\...\python.exe" -I -B "E:\...\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T053\files.txt" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV" --families E_001,E_002; echo "EXIT $?"
```

```text
files listed: 813; copied and read back: 291; families kept: ['E_001', 'E_002']
COPY PASS
EXIT 0
```

### Step 4

```text
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP=... TEMP=... "E:\...\python.exe" -I -B "E:\...\TASK_T053_db_check.py" settings "D:\DELETE_ME\a_p_r_i_r\T053" DEV; echo "EXIT $?"
```

```text
; Written by TASK_T053 for a scratch tree. The scratch trees and their backup folders:
; [DEV] tree_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV
; [DEV] backup_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\DEV
; [QA] tree_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA
; [QA] backup_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\QA
; [PROD] tree_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD
; [PROD] backup_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\PROD
[environment]
role = DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\DEV
pc = 3900X
workers = 2
every path above lies under D:\DELETE_ME
SETTINGS PASS
EXIT 0
```

### Step 5

```text
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP=... TEMP=... PIP_CACHE_DIR=... "E:\...\python.exe" -I -B "E:\...\TASK_T053_db_check.py" environment "D:\DELETE_ME\a_p_r_i_r\T053" DEV > "D:/DELETE_ME/a_p_r_i_r/T053/env_DEV.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |DB CHECK|SETTINGS|STOP)" "D:/DELETE_ME/a_p_r_i_r/T053/env_DEV.txt"
```

```text
EXIT 0
  CASE E_DEV PASS
DB CHECK PASS: 1 cases, every one as expected
```

### Step 6

```text
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP=... TEMP=... "E:\...\python.exe" -I -B "E:\...\TASK_T053_db_check.py" job "D:\DELETE_ME\a_p_r_i_r\T053" > "D:/DELETE_ME/a_p_r_i_r/T053/job.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |DB CHECK|SETTINGS|STOP)" "D:/DELETE_ME/a_p_r_i_r/T053/job.txt"
```

```text
EXIT 0
  CASE J01 PASS
DB CHECK PASS: 1 cases, every one as expected
```

### Step 7

```text
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP=... TEMP=... "E:\...\python.exe" -I -B "E:\...\TASK_T053_db_check.py" release "D:\DELETE_ME\a_p_r_i_r\T053" > "D:/DELETE_ME/a_p_r_i_r/T053/release.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |DB CHECK|SETTINGS|STOP)" "D:/DELETE_ME/a_p_r_i_r/T053/release.txt"
```

```text
EXIT 0
  CASE R01 PASS
  CASE R02 PASS
  CASE R03 PASS
  CASE R04 PASS
  CASE R05 PASS
  CASE R06 PASS
  CASE R07 PASS
DB CHECK PASS: 7 cases, every one as expected
```

### Step 8

First command:

```text
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP=... TEMP=... "E:\...\python.exe" -I -B "E:\...\TASK_T053_db_check.py" settings "D:\DELETE_ME\a_p_r_i_r\T053" QA; echo "EXIT $?"
```

```text
; Written by TASK_T053 for a scratch tree. The scratch trees and their backup folders:
; [DEV] tree_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV
; [DEV] backup_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\DEV
; [QA] tree_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA
; [QA] backup_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\QA
; [PROD] tree_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD
; [PROD] backup_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\PROD
[environment]
role = QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\QA
pc = 3900X
workers = 2
every path above lies under D:\DELETE_ME
SETTINGS PASS
EXIT 0
```

Second command:

```text
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP=... TEMP=... "E:\...\python.exe" -I -B "E:\...\TASK_T053_db_check.py" settings "D:\DELETE_ME\a_p_r_i_r\T053" PROD; echo "EXIT $?"
```

```text
; Written by TASK_T053 for a scratch tree. The scratch trees and their backup folders:
; [DEV] tree_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV
; [DEV] backup_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\DEV
; [QA] tree_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA
; [QA] backup_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\QA
; [PROD] tree_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD
; [PROD] backup_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\PROD
[environment]
role = PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\PROD
pc = 3900X
workers = 2
every path above lies under D:\DELETE_ME
SETTINGS PASS
EXIT 0
```

Third command:

```text
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP=... TEMP=... PIP_CACHE_DIR=... "E:\...\python.exe" -I -B "E:\...\TASK_T053_db_check.py" environment "D:\DELETE_ME\a_p_r_i_r\T053" QA > "D:/DELETE_ME/a_p_r_i_r/T053/env_QA.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |DB CHECK|SETTINGS|STOP)" "D:/DELETE_ME/a_p_r_i_r/T053/env_QA.txt"
```

```text
EXIT 0
  CASE E_QA PASS
DB CHECK PASS: 1 cases, every one as expected
```

Fourth command:

```text
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP=... TEMP=... PIP_CACHE_DIR=... "E:\...\python.exe" -I -B "E:\...\TASK_T053_db_check.py" environment "D:\DELETE_ME\a_p_r_i_r\T053" PROD > "D:/DELETE_ME/a_p_r_i_r/T053/env_PROD.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |DB CHECK|SETTINGS|STOP)" "D:/DELETE_ME/a_p_r_i_r/T053/env_PROD.txt"
```

```text
EXIT 0
  CASE E_PROD PASS
DB CHECK PASS: 1 cases, every one as expected
```

### Step 9

```text
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP=... TEMP=... "E:\...\python.exe" -I -B "E:\...\TASK_T053_db_check.py" deliver "D:\DELETE_ME\a_p_r_i_r\T053" > "D:/DELETE_ME/a_p_r_i_r/T053/deliver.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |DB CHECK|SETTINGS|STOP)" "D:/DELETE_ME/a_p_r_i_r/T053/deliver.txt"
```

```text
EXIT 0
  CASE D01 PASS
  CASE D02 PASS
  CASE D03 PASS
  CASE D04 PASS
  CASE D05 PASS
DB CHECK PASS: 5 cases, every one as expected
```

### Step 10

```text
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP=... TEMP=... "E:\...\python.exe" -I -B "E:\...\TASK_T053_db_check.py" work "D:\DELETE_ME\a_p_r_i_r\T053" > "D:/DELETE_ME/a_p_r_i_r/T053/work.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |DB CHECK|SETTINGS|STOP)" "D:/DELETE_ME/a_p_r_i_r/T053/work.txt"
```

```text
EXIT 0
  CASE W01 PASS
  CASE W02 PASS
  CASE W03 PASS
  CASE W04 PASS
  CASE W05 PASS
  CASE W06 PASS
  CASE W07 PASS
  CASE W08 PASS
  CASE W09 PASS
  CASE W10 PASS
  CASE W11 PASS
  CASE W12 PASS
  CASE W13 PASS
  CASE W14 PASS
  CASE W15 PASS
DB CHECK PASS: 15 cases, every one as expected
```

### Step 11

The runner said, word for word: "The suite starts: DEV's whole suite on Windows, about 30 to 40 minutes. Reply
READY to start." The project owner replied `READY`.

### Step 12

The command is the one the task file gives. Its expected run of 30 to 40 minutes is longer than the ten minutes a
command may run in the foreground, so, as the task file's "Paths" section directs, the same command, unchanged, was
started in the background and waited for; it was never ended, and nothing else was started while it ran.

```text
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp_suite' "E:\...\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\...\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T053\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T053\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T053/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|Ran |OK|FAILED|TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T053/suite.txt"
```

```text
EXIT 0
Python: E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe; temporary folder: D:\DELETE_ME\a_p_r_i_r\T053\tmp_suite
Ran 2036 tests in 1628.411s
OK (skipped=6)
TESTS RUN 2036; FAILURES 0; ERRORS 0; SKIPPED 6
SKIPPED: test_research_db_lists.ARefusedEntry.test_an_entry_through_a_link_and_a_link_inside_a_listed_folder_are_faults: this account cannot make a link
SKIPPED: test_research_db_lists.TheTwoListsApart.test_two_files_whose_names_differ_only_in_case_are_a_fault_and_one_file_named_twice_is_not: this disk does not tell the two names apart, so there can be no two
SKIPPED: test_research_db_query.AllOrNothing.test_ctrl_c_in_a_long_statement_stops_it_and_keeps_nothing: the signal is sent as Linux sends it; on Windows it is pressed by hand
SKIPPED: test_research_method_status.RetireTest.test_a_file_that_cannot_be_reached_stops: needs a file that cannot be read (POSIX, not root)
SKIPPED: test_research_study_E_068.TheProgramRefuses.test_a_linked_output_folder_or_log_is_refused_on_the_console_only: this machine cannot make a symbolic link to a file
SKIPPED: test_research_study_E_068.TheProgramRefuses.test_a_linked_report_name_planned_or_earlier_is_refused_for_the_game_and_not_followed: this machine cannot make a symbolic link to a file
```

Blocks of `suite.txt` beginning `FAIL:` or `ERROR:`: none; `suite.txt` holds no such line (a count of lines matching
`^(FAIL|ERROR):` gave `0`).

Every `SKIPPED:` line of `suite.txt` is quoted above; there are six, and `suite.txt` holds no other.

Against step 12's expectation: `EXIT 0`, `Ran 2036 tests`, `FAILURES 0` and `ERRORS 0` are as expected. The three
skips step 12 names as always skipped on this PC are present (`test_research_db_lists...` with `this disk does not
tell the two names apart, so there can be no two`; `test_research_db_query...` with `the signal is sent as Linux
sends it; on Windows it is pressed by hand`; `test_research_method_status...` with `needs a file that cannot be
read (POSIX, not root)`), and so are both of the two `test_research_study_E_068...` skips with the reason `this
machine cannot make a symbolic link to a file`, which step 12 allows as the other two. That is five. The sixth,
`test_research_db_lists.ARefusedEntry.test_an_entry_through_a_link_and_a_link_inside_a_listed_folder_are_faults`
with the reason `this account cannot make a link`, is not one step 12 names, and `SKIPPED 6` is not 3, 4 or 5.
Step 12: "Any failure or error, another total, or any other skip: STOP."

## Clean-up

None. The task file says nothing is cleaned up: the project owner deletes `D:\DELETE_ME\a_p_r_i_r\T053` himself
when the reviewer has read this report. Rulebook section 2A item 9: on a STOP the scratch folder is left exactly as
it is. Its contents at the end of the task:

```text
D:\DELETE_ME\a_p_r_i_r\T053\deliver.txt
D:\DELETE_ME\a_p_r_i_r\T053\env_DEV.txt
D:\DELETE_ME\a_p_r_i_r\T053\env_PROD.txt
D:\DELETE_ME\a_p_r_i_r\T053\env_QA.txt
D:\DELETE_ME\a_p_r_i_r\T053\files.txt
D:\DELETE_ME\a_p_r_i_r\T053\job.txt
D:\DELETE_ME\a_p_r_i_r\T053\pip_cache
D:\DELETE_ME\a_p_r_i_r\T053\release.txt
D:\DELETE_ME\a_p_r_i_r\T053\s_DEV
D:\DELETE_ME\a_p_r_i_r\T053\suite.txt
D:\DELETE_ME\a_p_r_i_r\T053\tmp
D:\DELETE_ME\a_p_r_i_r\T053\tmp_suite
D:\DELETE_ME\a_p_r_i_r\T053\with spaces
D:\DELETE_ME\a_p_r_i_r\T053\work.txt
```

Folders this task created under `D:\DELETE_ME\`, none of them removed:

- `D:\DELETE_ME\a_p_r_i_r\T053` (and the folder `D:\DELETE_ME\a_p_r_i_r` above it)
- `D:\DELETE_ME\a_p_r_i_r\T053\tmp`, `...\tmp_suite`, `...\pip_cache`
- `D:\DELETE_ME\a_p_r_i_r\T053\s_DEV`
- `D:\DELETE_ME\a_p_r_i_r\T053\with spaces`, with the scratch trees `...\with spaces\w_DEV`, `...\with spaces\w_QA`,
  `...\with spaces\w_PROD` and their backup folders `...\with spaces\backups\DEV`, `...\with spaces\backups\QA`,
  `...\with spaces\backups\PROD`, together with whatever the task's own commands made inside them

Nothing was created or changed anywhere else, apart from this report in `outbox\`.

## Deviations

Step 12's command was started in the background rather than in the foreground, because its run of 1628 s is longer
than the ten minutes a command may run in the foreground; the task file's "Paths" section provides for exactly this,
and the command itself was unchanged. No other deviation.

## Observations

- Step 12 ran 2036 tests in 1628.411 s on this PC (TASK_T052's 1633 tests took 1421 s).
- The sixth skip's reason, `this account cannot make a link`, differs from the reason of the two
  `test_research_study_E_068` skips, `this machine cannot make a symbolic link to a file`, which step 12 names.
- Nothing was retried, rerun, reset or undone after the STOP, and no process was ended.

## Copied from D:\DELETE_ME\a_p_r_i_r\T053\env_DEV.txt

```text
CASE E_DEV: the DEV's own two environment scripts make its Python
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\create_venv.bat"
  | [VENV] Making .venv with this Python:
  | Python 3.15.3
  | [VENV] SUCCESS: .venv made beside this file. Next: install_upgrade_dependencies_into_venv.bat
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\install_upgrade_dependencies_into_venv.bat"
  | [DEPS] Mode UPGRADE. This .venv runs:
  | Python 3.15.3
  | [DEPS] The required packages, written to requirements.txt: numpy scipy selenium threadpoolctl xlsxwriter
  | [DEPS] Upgrading pip in this .venv ...
  | Requirement already satisfied: pip in .\w_DEV\.venv\Lib\site-packages (26.3)
  | Collecting pip
  |   Downloading pip-26.3.1-py3-none-any.whl.metadata (4.6 kB)
  | Downloading pip-26.3.1-py3-none-any.whl (2.0 MB)
  |    ---------------------------------------- 2.0/2.0 MB 49.8 MB/s  0:00:00
  | Installing collected packages: pip
  |   Attempting uninstall: pip
  |     Found existing installation: pip 26.3
  |     Uninstalling pip-26.3:
  |       Successfully uninstalled pip-26.3
  | Successfully installed pip-26.3.1
  | [DEPS] Installing and upgrading the required packages and everything they use ...
  | Collecting numpy
  |   Downloading numpy-2.5.5-cp315-cp315-win_amd64.whl.metadata (6.6 kB)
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
  | Downloading numpy-2.5.5-cp315-cp315-win_amd64.whl (12.7 MB)
  |    ---------------------------------------- 12.7/12.7 MB 13.6 MB/s  0:00:00
  | Downloading scipy-1.18.1-cp315-cp315-win_amd64.whl (37.4 MB)
  |    ---------------------------------------- 37.4/37.4 MB 26.4 MB/s  0:00:01
  | Downloading selenium-4.55.0-py3-none-any.whl (12.3 MB)
  |    ---------------------------------------- 12.3/12.3 MB 34.4 MB/s  0:00:00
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
  | Successfully installed attrs-26.1.0 certifi-2026.11.20 cffi-2.1.1 h11-0.16.0 idna-3.22 numpy-2.5.5 outcome-1.3.0.post0 pycparser-3.12 pysocks-1.7.1 scipy-1.18.1 selenium-4.55.0 sniffio-1.3.1 sortedcontainers-2.4.0 threadpoolctl-3.8.0 trio-0.35.0 trio-websocket-0.12.2 typing_extensions-4.16.0 urllib3-2.8.1 websocket-client-1.9.2 wsproto-1.3.2 xlsxwriter-3.3.7
  | [DEPS] Checking ...
  | No broken requirements found.
  | [DEPS] Record of what is installed: transitory_data\dependency_snapshots\installed_packages.txt
  | [DEPS] SUCCESS: this .venv has every required package, and they are consistent.
  exit code: 0
  CASE E_DEV PASS
DB CHECK PASS: 1 cases, every one as expected
```

## Copied from D:\DELETE_ME\a_p_r_i_r\T053\job.txt

```text
CASE J01: invented results, then the research job: the stored science a build reads
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" invented "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV" 110
  | POWERBALL: invented results through draw 1254
  | OZLOTTO: invented results through draw 1584
  | INVENTED RESULTS WRITTEN
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\Run_Research.bat" --no-update
  | RESEARCH JOB - START - 2026-12-25 04:38 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 16276
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 16844 21684)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.01 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: the ordinary LAST reports are being made. If earlier reports were deleted: Run_Reports.bat ALL --game POWERBALL makes every ranking report again; Run_Reports.bat ALL --workbooks --game POWERBALL makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game POWERBALL makes one draw's.
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.5 s (longest 0.6 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: processed target draw 1499 (results on file through 1584); so far 25 forecasts and 25 scores written
  | OZLOTTO: processed target draw 1524 (results on file through 1584); so far 50 forecasts and 50 scores written
  | OZLOTTO: processed target draw 1549 (results on file through 1584); so far 75 forecasts and 75 scores written
  | OZLOTTO: processed target draw 1574 (results on file through 1584); so far 100 forecasts and 100 scores written
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.2 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1581).
  | OZLOTTO: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: the ordinary LAST reports are being made. If earlier reports were deleted: Run_Reports.bat ALL --game OZLOTTO makes every ranking report again; Run_Reports.bat ALL --workbooks --game OZLOTTO makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game OZLOTTO makes one draw's.
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.0 s (longest 0.4 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1709; no line yet
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\DEV\DEV_3900X_20261225_043841_after_job.zip
  | RESEARCH JOB - END - 2026-12-25 04:38 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1592; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1709; no line yet
  | The job finished.
  | STUDIES - START - the studies of this tree, one after another.
  | E_68 study (E68_RING_TOTAL_PHASE_STUDY_V1) in the DEV tree D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL, OZLOTTO.
  | Reports go to D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\results\studies\E_068.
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
  exit code: 0
  CASE J01 PASS
DB CHECK PASS: 1 cases, every one as expected
```

## Copied from D:\DELETE_ME\a_p_r_i_r\T053\release.txt

```text
CASE R01: the methods and the infrastructure are approved; the database software not yet
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\Make_Installable.bat" ALL INFRA
  | already flagged, unchanged: E_001/FULL_HISTORY_RAW_COUNTS_V1 (fingerprint b86315c8ce9e...)
  | already flagged, unchanged: E_002/RECUR_MEAN_ALL_V1 (fingerprint 6214b45fbcab...)
  | already flagged, unchanged: E_002/RECUR_MEAN_LAST8_V1 (fingerprint 4a9cec6cb75c...)
  | already flagged, unchanged: E_002/RECUR_MEDIAN_ALL_V1 (fingerprint 6be9053a6c02...)
  | flagged: the infrastructure (engine 821891e4459b..., updater 643fb965d5b3..., reporting 570792214c17..., root files 10511be1b9c3..., installer fe21a4515918...)
  | Done.
  exit code: 0
  CASE R01 PASS
CASE R02: a release is made without the database software, and says so
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\Make_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer"
  | MAKE RELEASE - START - 2026-12-25 04:38 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV
  | Release made: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\RELEASE_3900X_20261225_043852.zip
  |   parts: engine 821891e4459b..., updater 643fb965d5b3..., reporting 570792214c17..., root 10511be1b9c3..., installer fe21a4515918...
  |   methods: 4 named, 4 with their software, 0 retired in DEV
  |   left out: the database software (not approved as it stands; Make_Installable.bat DB)
  |   DB, the project's software: none in this release (a tree keeps what it has)
  |   DB, the owner's files: none selected
  | Next: unpack it whole into a new short folder outside every tree (in that folder: tar -xf "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\RELEASE_3900X_20261225_043852.zip"), then run Install_Release.bat from the unpacked folder.
  | MAKE RELEASE - END - 2026-12-25 04:38
  exit code: 0
  CASE R02 PASS
CASE R03: the first approval of the database software, from a tree that never had one
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\Make_Installable.bat" DB
  | flagged: the database software (52 files, fingerprint d94e42e60c54...)
  |   For information, nothing of it approved: the owner's own list would send now: none.
  | Done.
  exit code: 0
  CASE R03 PASS
CASE R04: an edit of the guide alone undoes DB's approval and not the infrastructure's
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\Make_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer"
  | MAKE RELEASE - START - 2026-12-25 04:38 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV
  | Release made: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\RELEASE_3900X_20261225_043853.zip
  |   parts: engine 821891e4459b..., updater 643fb965d5b3..., reporting 570792214c17..., root 10511be1b9c3..., installer fe21a4515918...
  |   methods: 4 named, 4 with their software, 0 retired in DEV
  |   left out: the database software (not approved as it stands; Make_Installable.bat DB)
  |   DB, the project's software: none in this release (a tree keeps what it has)
  |   DB, the owner's files: none selected
  | Next: unpack it whole into a new short folder outside every tree (in that folder: tar -xf "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\RELEASE_3900X_20261225_043853.zip"), then run Install_Release.bat from the unpacked folder.
  | MAKE RELEASE - END - 2026-12-25 04:38
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\Make_Installable.bat" INFRA
  | already flagged, unchanged: the infrastructure (engine 821891e4459b..., updater 643fb965d5b3..., reporting 570792214c17..., root files 10511be1b9c3..., installer fe21a4515918...)
  | Done.
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\Make_Installable.bat" DB
  | flagged: the database software (52 files, fingerprint c7ac838cfd9e...)
  |   For information, nothing of it approved: the owner's own list would send now: none.
  | Done.
  exit code: 0
  CASE R04 PASS
CASE R05: the reviewer's first case: a file of the owner's several folders deep. Listed twice, in two cases, it is refused by its lines; by its folder and by itself, it travels once
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\Make_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer"
  | MAKE RELEASE - START - 2026-12-25 04:38 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV
  | REFUSED: DB_INSTALL_OWNER.ini, line 5, "My Work\2026 NOTES\Prize Questions\First Look.SQL": it is the entry of line 4 again (names are compared without regard to case). Correct the list, or restore what it names, and run the command again.
  | Nothing was written.
  | HOW TO MAKE A RELEASE (the manual, section 11.1):
  |   1. In DEV, approve what is to ship: Make_Installable.bat for each changed method, and INFRA after a change to the
  |      engine, the updater, the reporting or the root files, and DB after a change to the database software; commit
  |      each flag.
  |   2. DEV's .venv must match its list: install_upgrade_dependencies_into_venv.bat VERIFY says whether it does.
  |   3. Choose an existing folder outside DEV (the settings' transfer_root is used if you name none).
  |   4. Run, in DEV's folder:
  |        Make_Release.bat D:\transfer
  |   5. It writes RELEASE_<PC>_<date>_<time>.zip there and never writes over a ZIP; copy it to each PC's transfer
  |      folder and unpack it whole there into a new folder (the manual, section 11.2).
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\Make_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer"
  | MAKE RELEASE - START - 2026-12-25 04:38 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV
  | Release made: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\RELEASE_3900X_20261225_043854.zip
  |   parts: engine 821891e4459b..., updater 643fb965d5b3..., reporting 570792214c17..., root 10511be1b9c3..., installer fe21a4515918...
  |   methods: 4 named, 4 with their software, 0 retired in DEV
  |   DB, the project's software: 53 files, fingerprint c7ac838cfd9e...
  |   DB, the owner's files: My Work/2026 notes/prize questions/first look.sql
  | Next: unpack it whole into a new short folder outside every tree (in that folder: tar -xf "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\RELEASE_3900X_20261225_043854.zip"), then run Install_Release.bat from the unpacked folder.
  | MAKE RELEASE - END - 2026-12-25 04:38
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\unpacked_043854\RELEASE_3900X_20261225_043854\Install_Release.bat" --check
  | Release RELEASE_3900X_20261225_043854: made on 3900X at 2026-12-25 04:38:54.
  |   parts: engine 821891e4459b..., updater 643fb965d5b3..., reporting 570792214c17..., root 10511be1b9c3..., installer fe21a4515918...
  |   methods: 4 named; 4 with their software; 0 retired in DEV; 0 left out (not approved as they stand in DEV, or retired and not held)
  |   DB, the project's software: 53 files, fingerprint c7ac838cfd9e...
  |   DB, the owner's files: My Work/2026 notes/prize questions/first look.sql
  | This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | Nothing was changed.
  exit code: 0
  CASE R05 PASS
CASE R06: a listed folder that may not be listed stops the release, and names it
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    icacls "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\closed folder" /deny "*S-1-1-0:(RD)"
  | processed file: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\closed folder
  | Successfully processed 1 files; Failed processing 0 files
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\Make_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer"
  | MAKE RELEASE - START - 2026-12-25 04:38 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV
  | REFUSED: DB_INSTALL_OWNER.ini, line 2, "closed folder": not everything under it can be listed (PermissionError: [WinError 5] Access is denied: 'D:\\DELETE_ME\\a_p_r_i_r\\T053\\with spaces\\w_DEV\\DB\\closed folder'), and a set is never given in part. Correct the list, or restore what it names, and run the command again.
  | Nothing was written.
  | HOW TO MAKE A RELEASE (the manual, section 11.1):
  |   1. In DEV, approve what is to ship: Make_Installable.bat for each changed method, and INFRA after a change to the
  |      engine, the updater, the reporting or the root files, and DB after a change to the database software; commit
  |      each flag.
  |   2. DEV's .venv must match its list: install_upgrade_dependencies_into_venv.bat VERIFY says whether it does.
  |   3. Choose an existing folder outside DEV (the settings' transfer_root is used if you name none).
  |   4. Run, in DEV's folder:
  |        Make_Release.bat D:\transfer
  |   5. It writes RELEASE_<PC>_<date>_<time>.zip there and never writes over a ZIP; copy it to each PC's transfer
  |      folder and unpack it whole there into a new folder (the manual, section 11.2).
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    icacls "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\closed folder" /remove:d "*S-1-1-0"
  | processed file: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\closed folder
  | Successfully processed 1 files; Failed processing 0 files
  exit code: 0
  CASE R06 PASS
CASE R07: the last release into two new trees: each pauses for its settings and Python
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\Make_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer"
  | MAKE RELEASE - START - 2026-12-25 04:38 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV
  | Release made: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\RELEASE_3900X_20261225_043856.zip
  |   parts: engine 821891e4459b..., updater 643fb965d5b3..., reporting 570792214c17..., root 10511be1b9c3..., installer fe21a4515918...
  |   methods: 4 named, 4 with their software, 0 retired in DEV
  |   DB, the project's software: 53 files, fingerprint c7ac838cfd9e...
  |   DB, the owner's files: my work/2026 notes/prize questions/first look.sql
  | Next: unpack it whole into a new short folder outside every tree (in that folder: tar -xf "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\RELEASE_3900X_20261225_043856.zip"), then run Install_Release.bat from the unpacked folder.
  | MAKE RELEASE - END - 2026-12-25 04:38
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\unpacked_043856\RELEASE_3900X_20261225_043856\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA"
  | The release RELEASE_3900X_20261225_043856 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-25 04:38 - the release RELEASE_3900X_20261225_043856 into D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA (stage 1, this PC's own Python)
  | THE PRELIMINARY PLAN (the environment is not ready):
  |   source: the release RELEASE_3900X_20261225_043856 (made on 3900X at 2026-12-25 04:38:56)
  |   target: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA: an empty folder
  |   environment: the operation pauses after putting in only the five environment files and the two example settings files, because there is no settings file (ENVIRONMENT.ini); there is no .venv (or no .venv\Scripts\python.exe in it)
  |   The full plan cannot be shown until the environment is ready: rebuild it as the instructions will say, then run the same command again.
  | Put in: create_venv.bat, install_upgrade_dependencies_into_venv.bat, activate_venv.bat, deactivate_venv.bat, requirements.txt, ENVIRONMENT.example.ini, REPORT_SETTINGS.example.ini.
  | NOT FINISHED: paused for the environment. Do this, then run the same command again:
  |   1. Keep this tree's Scheduled Tasks off, and see that no job of it is running.
  |   2. Install Python on this PC if it is not there.
  |   3. Write D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA\ENVIRONMENT.ini from ENVIRONMENT.example.ini beside it: role = QA, backup_root, pc (this PC), workers and spread for this PC (the manual, section 5).
  |   4. Delete any old D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA\.venv (nothing in it is kept).
  |   5. In D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA: create_venv.bat, then install_upgrade_dependencies_into_venv.bat (the scripts just put in; no program makes, fills or deletes a .venv by itself).
  |   6. Run the same Install_Release.bat command again.
  exit code: 6
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\unpacked_043856\RELEASE_3900X_20261225_043856\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD"
  | The release RELEASE_3900X_20261225_043856 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-25 04:38 - the release RELEASE_3900X_20261225_043856 into D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD (stage 1, this PC's own Python)
  | THE PRELIMINARY PLAN (the environment is not ready):
  |   source: the release RELEASE_3900X_20261225_043856 (made on 3900X at 2026-12-25 04:38:56)
  |   target: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD: an empty folder
  |   environment: the operation pauses after putting in only the five environment files and the two example settings files, because there is no settings file (ENVIRONMENT.ini); there is no .venv (or no .venv\Scripts\python.exe in it)
  |   The full plan cannot be shown until the environment is ready: rebuild it as the instructions will say, then run the same command again.
  | Put in: create_venv.bat, install_upgrade_dependencies_into_venv.bat, activate_venv.bat, deactivate_venv.bat, requirements.txt, ENVIRONMENT.example.ini, REPORT_SETTINGS.example.ini.
  | NOT FINISHED: paused for the environment. Do this, then run the same command again:
  |   1. Keep this tree's Scheduled Tasks off, and see that no job of it is running.
  |   2. Install Python on this PC if it is not there.
  |   3. Write D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD\ENVIRONMENT.ini from ENVIRONMENT.example.ini beside it: role = PROD, backup_root, pc (this PC), workers and spread for this PC (the manual, section 5).
  |   4. Delete any old D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD\.venv (nothing in it is kept).
  |   5. In D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD: create_venv.bat, then install_upgrade_dependencies_into_venv.bat (the scripts just put in; no program makes, fills or deletes a .venv by itself).
  |   6. Run the same Install_Release.bat command again.
  exit code: 6
  CASE R07 PASS
DB CHECK PASS: 7 cases, every one as expected
```

## Copied from D:\DELETE_ME\a_p_r_i_r\T053\env_QA.txt

```text
CASE E_QA: the QA's own two environment scripts make its Python
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA\create_venv.bat"
  | [VENV] Making .venv with this Python:
  | Python 3.15.3
  | [VENV] SUCCESS: .venv made beside this file. Next: install_upgrade_dependencies_into_venv.bat
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA\install_upgrade_dependencies_into_venv.bat"
  | [DEPS] Mode UPGRADE. This .venv runs:
  | Python 3.15.3
  | [DEPS] The required packages, written to requirements.txt: numpy scipy selenium threadpoolctl xlsxwriter
  | [DEPS] Upgrading pip in this .venv ...
  | Requirement already satisfied: pip in .\w_QA\.venv\Lib\site-packages (26.3)
  | Collecting pip
  |   Downloading pip-26.3.1-py3-none-any.whl.metadata (4.6 kB)
  | Downloading pip-26.3.1-py3-none-any.whl (2.0 MB)
  |    ---------------------------------------- 2.0/2.0 MB 66.9 MB/s  0:00:00
  | Installing collected packages: pip
  |   Attempting uninstall: pip
  |     Found existing installation: pip 26.3
  |     Uninstalling pip-26.3:
  |       Successfully uninstalled pip-26.3
  | Successfully installed pip-26.3.1
  | [DEPS] Installing and upgrading the required packages and everything they use ...
  | Collecting numpy
  |   Downloading numpy-2.5.5-cp315-cp315-win_amd64.whl.metadata (6.6 kB)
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
  | Downloading numpy-2.5.5-cp315-cp315-win_amd64.whl (12.7 MB)
  |    ---------------------------------------- 12.7/12.7 MB 61.0 MB/s  0:00:00
  | Downloading scipy-1.18.1-cp315-cp315-win_amd64.whl (37.4 MB)
  |    ---------------------------------------- 37.4/37.4 MB 62.9 MB/s  0:00:00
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
  | Successfully installed attrs-26.1.0 certifi-2026.11.20 cffi-2.1.1 h11-0.16.0 idna-3.22 numpy-2.5.5 outcome-1.3.0.post0 pycparser-3.12 pysocks-1.7.1 scipy-1.18.1 selenium-4.55.0 sniffio-1.3.1 sortedcontainers-2.4.0 threadpoolctl-3.8.0 trio-0.35.0 trio-websocket-0.12.2 typing_extensions-4.16.0 urllib3-2.8.1 websocket-client-1.9.2 wsproto-1.3.2 xlsxwriter-3.3.7
  | [DEPS] Checking ...
  | No broken requirements found.
  | [DEPS] Record of what is installed: transitory_data\dependency_snapshots\installed_packages.txt
  | [DEPS] SUCCESS: this .venv has every required package, and they are consistent.
  exit code: 0
  CASE E_QA PASS
DB CHECK PASS: 1 cases, every one as expected
```

## Copied from D:\DELETE_ME\a_p_r_i_r\T053\env_PROD.txt

```text
CASE E_PROD: the PROD's own two environment scripts make its Python
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD\create_venv.bat"
  | [VENV] Making .venv with this Python:
  | Python 3.15.3
  | [VENV] SUCCESS: .venv made beside this file. Next: install_upgrade_dependencies_into_venv.bat
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD\install_upgrade_dependencies_into_venv.bat"
  | [DEPS] Mode UPGRADE. This .venv runs:
  | Python 3.15.3
  | [DEPS] The required packages, written to requirements.txt: numpy scipy selenium threadpoolctl xlsxwriter
  | [DEPS] Upgrading pip in this .venv ...
  | Requirement already satisfied: pip in .\w_PROD\.venv\Lib\site-packages (26.3)
  | Collecting pip
  |   Downloading pip-26.3.1-py3-none-any.whl.metadata (4.6 kB)
  | Downloading pip-26.3.1-py3-none-any.whl (2.0 MB)
  |    ---------------------------------------- 2.0/2.0 MB 58.1 MB/s  0:00:00
  | Installing collected packages: pip
  |   Attempting uninstall: pip
  |     Found existing installation: pip 26.3
  |     Uninstalling pip-26.3:
  |       Successfully uninstalled pip-26.3
  | Successfully installed pip-26.3.1
  | [DEPS] Installing and upgrading the required packages and everything they use ...
  | Collecting numpy
  |   Downloading numpy-2.5.5-cp315-cp315-win_amd64.whl.metadata (6.6 kB)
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
  | Downloading numpy-2.5.5-cp315-cp315-win_amd64.whl (12.7 MB)
  |    ---------------------------------------- 12.7/12.7 MB 58.5 MB/s  0:00:00
  | Downloading scipy-1.18.1-cp315-cp315-win_amd64.whl (37.4 MB)
  |    ---------------------------------------- 37.4/37.4 MB 59.7 MB/s  0:00:00
  | Downloading selenium-4.55.0-py3-none-any.whl (12.3 MB)
  |    ---------------------------------------- 12.3/12.3 MB 66.0 MB/s  0:00:00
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
  | Successfully installed attrs-26.1.0 certifi-2026.11.20 cffi-2.1.1 h11-0.16.0 idna-3.22 numpy-2.5.5 outcome-1.3.0.post0 pycparser-3.12 pysocks-1.7.1 scipy-1.18.1 selenium-4.55.0 sniffio-1.3.1 sortedcontainers-2.4.0 threadpoolctl-3.8.0 trio-0.35.0 trio-websocket-0.12.2 typing_extensions-4.16.0 urllib3-2.8.1 websocket-client-1.9.2 wsproto-1.3.2 xlsxwriter-3.3.7
  | [DEPS] Checking ...
  | No broken requirements found.
  | [DEPS] Record of what is installed: transitory_data\dependency_snapshots\installed_packages.txt
  | [DEPS] SUCCESS: this .venv has every required package, and they are consistent.
  exit code: 0
  CASE E_PROD PASS
DB CHECK PASS: 1 cases, every one as expected
```

## Copied from D:\DELETE_ME\a_p_r_i_r\T053\deliver.txt

```text
CASE D01: the same release again, the trees' settings and Python made: both sets arrive
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\unpacked_043856\RELEASE_3900X_20261225_043856\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA"
  | The release RELEASE_3900X_20261225_043856 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-25 04:40 - the release RELEASE_3900X_20261225_043856 into D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA (stage 1, this PC's own Python)
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261225_043856 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-25 04:40 - the release RELEASE_3900X_20261225_043856 into D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261225_043856 (made on 3900X at 2026-12-25 04:38:56)
  |   target: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA: a fresh folder paused for its environment
  |   infrastructure: 67 files added or replaced, 0 removed. The engine differs: the tree's job makes everything again, in both games.
  |   add: E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   add: E_002/RECUR_MEAN_ALL_V1
  |   add: E_002/RECUR_MEAN_LAST8_V1
  |   add: E_002/RECUR_MEDIAN_ALL_V1
  |   DB, the project's files: 53 files from RELEASE_3900X_20261225_043856: 53 new, 0 replaced, 0 already in place
  |   DB, the owner's files: 1 file from RELEASE_3900X_20261225_043856: 1 new, 0 replaced, 0 already in place; new: my work/2026 notes/prize questions/first look.sql
  |     this tree's record of DB files does not exist yet: it is written afresh, and nothing could be told to be removed
  |   then: no job (a fresh tree): your first ordinary Run_Research.bat fetches each game's whole history.
  |   infrastructure: 67 files added or replaced, 0 removed. The engine differs: the tree's job makes everything again, in both games.
  |   add: E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   add: E_002/RECUR_MEAN_ALL_V1
  |   add: E_002/RECUR_MEAN_LAST8_V1
  |   add: E_002/RECUR_MEDIAN_ALL_V1
  |   DB, the project's files: 53 files from RELEASE_3900X_20261225_043856: 53 new, 0 replaced, 0 already in place
  |   DB, the owner's files: 1 file from RELEASE_3900X_20261225_043856: 1 new, 0 replaced, 0 already in place; new: my work/2026 notes/prize questions/first look.sql
  |     this tree's record of DB files does not exist yet: it is written afresh, and nothing could be told to be removed
  | The installed record names RELEASE_3900X_20261225_043856 and 4 method(s) the tree is authorised to hold.
  | INSTALL COMPLETED. No job: a fresh tree. Next: switch its Scheduled Tasks on when you wish, and run your first ordinary Run_Research.bat (it fetches each game's whole history; its first reports are LAST).
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\unpacked_043856\RELEASE_3900X_20261225_043856\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD"
  | The release RELEASE_3900X_20261225_043856 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-25 04:41 - the release RELEASE_3900X_20261225_043856 into D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD (stage 1, this PC's own Python)
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261225_043856 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-25 04:41 - the release RELEASE_3900X_20261225_043856 into D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261225_043856 (made on 3900X at 2026-12-25 04:38:56)
  |   target: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD: a fresh folder paused for its environment
  |   infrastructure: 67 files added or replaced, 0 removed. The engine differs: the tree's job makes everything again, in both games.
  |   add: E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   add: E_002/RECUR_MEAN_ALL_V1
  |   add: E_002/RECUR_MEAN_LAST8_V1
  |   add: E_002/RECUR_MEDIAN_ALL_V1
  |   DB, the project's files: 53 files from RELEASE_3900X_20261225_043856: 53 new, 0 replaced, 0 already in place
  |   DB, the owner's files: 1 file from RELEASE_3900X_20261225_043856: 1 new, 0 replaced, 0 already in place; new: my work/2026 notes/prize questions/first look.sql
  |     this tree's record of DB files does not exist yet: it is written afresh, and nothing could be told to be removed
  |   then: no job (a fresh tree): your first ordinary Run_Research.bat fetches each game's whole history.
  |   infrastructure: 67 files added or replaced, 0 removed. The engine differs: the tree's job makes everything again, in both games.
  |   add: E_001/FULL_HISTORY_RAW_COUNTS_V1
  |   add: E_002/RECUR_MEAN_ALL_V1
  |   add: E_002/RECUR_MEAN_LAST8_V1
  |   add: E_002/RECUR_MEDIAN_ALL_V1
  |   DB, the project's files: 53 files from RELEASE_3900X_20261225_043856: 53 new, 0 replaced, 0 already in place
  |   DB, the owner's files: 1 file from RELEASE_3900X_20261225_043856: 1 new, 0 replaced, 0 already in place; new: my work/2026 notes/prize questions/first look.sql
  |     this tree's record of DB files does not exist yet: it is written afresh, and nothing could be told to be removed
  | The installed record names RELEASE_3900X_20261225_043856 and 4 method(s) the tree is authorised to hold.
  | INSTALL COMPLETED. No job: a fresh tree. Next: switch its Scheduled Tasks on when you wish, and run your first ordinary Run_Research.bat (it fetches each game's whole history; its first reports are LAST).
  exit code: 0
  CASE D01 PASS
CASE D02: taken off the list: the QA's own copy, edited there, stays, and the record no longer names it
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\Make_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer"
  | MAKE RELEASE - START - 2026-12-25 04:41 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV
  | Release made: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\RELEASE_3900X_20261225_044102.zip
  |   parts: engine 821891e4459b..., updater 643fb965d5b3..., reporting 570792214c17..., root 10511be1b9c3..., installer fe21a4515918...
  |   methods: 4 named, 4 with their software, 0 retired in DEV
  |   DB, the project's software: 53 files, fingerprint c7ac838cfd9e...
  |   DB, the owner's files: none selected
  | Next: unpack it whole into a new short folder outside every tree (in that folder: tar -xf "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\RELEASE_3900X_20261225_044102.zip"), then run Install_Release.bat from the unpacked folder.
  | MAKE RELEASE - END - 2026-12-25 04:41
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\unpacked_044102\RELEASE_3900X_20261225_044102\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA"
  | The release RELEASE_3900X_20261225_044102 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-25 04:41 - the release RELEASE_3900X_20261225_044102 into D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261225_043856; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261225_044102 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-25 04:41 - the release RELEASE_3900X_20261225_044102 into D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA
  |   the tree last applied RELEASE_3900X_20261225_043856; this release is later.
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261225_044102 (made on 3900X at 2026-12-25 04:41:02)
  |   target: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA: an established tree; it last applied RELEASE_3900X_20261225_043856
  |   last draws in the target: POWERBALL 1254, OZLOTTO 1584
  |   software: nothing to install; the tree already holds every approved part the release brings.
  |   DB, the project's files: 53 files from RELEASE_3900X_20261225_044102: 0 new, 0 replaced, 53 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     no longer named: my work/2026 notes/prize questions/first look.sql (the file itself stays)
  |   then: the tree's own research job, without fetching. Calculated again: nothing, unless the job finds owed work.
  | Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\QA\QA_3900X_20261225_044104_before_install.zip
  |   software: nothing to install; the tree already holds every approved part the release brings.
  |   DB, the project's files: 53 files from RELEASE_3900X_20261225_044102: 0 new, 0 replaced, 53 already in place
  |   DB, the owner's files: none in this release (a selection of none)
  |     no longer named: my work/2026 notes/prize questions/first look.sql (the file itself stays)
  | The installed record names RELEASE_3900X_20261225_044102 and 4 method(s) the tree is authorised to hold.
  | Now the tree's own research job (results updater left out: --no-update), under the lock held:
  | RESEARCH JOB - START - 2026-12-25 04:41 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 11948
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 22896 10892)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: processed target draw 1169 (results on file through 1254); so far 25 forecasts and 25 scores written
  | POWERBALL: processed target draw 1194 (results on file through 1254); so far 50 forecasts and 50 scores written
  | POWERBALL: processed target draw 1219 (results on file through 1254); so far 75 forecasts and 75 scores written
  | POWERBALL: processed target draw 1244 (results on file through 1254); so far 100 forecasts and 100 scores written
  | POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 111 calls (mean 0.003 s, longest 0.01 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.005 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.004 s, longest 0.00 s).
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1250).
  | POWERBALL: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: the ordinary LAST reports are being made. If earlier reports were deleted: Run_Reports.bat ALL --game POWERBALL makes every ranking report again; Run_Reports.bat ALL --workbooks --game POWERBALL makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game POWERBALL makes one draw's.
  | POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 2.5 s (longest 1.1 s).
  | POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: processed target draw 1499 (results on file through 1584); so far 25 forecasts and 25 scores written
  | OZLOTTO: processed target draw 1524 (results on file through 1584); so far 50 forecasts and 50 scores written
  | OZLOTTO: processed target draw 1549 (results on file through 1584); so far 75 forecasts and 75 scores written
  | OZLOTTO: processed target draw 1574 (results on file through 1584); so far 100 forecasts and 100 scores written
  | OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 135 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.2 s for 111 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 8 calls (mean 0.003 s, longest 0.00 s).
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1579).
  | OZLOTTO: The record of which reports were asked for (REPORT_INVENTORY.json) is missing, and no earlier reports were found: the ordinary LAST reports are being made. If earlier reports were deleted: Run_Reports.bat ALL --game OZLOTTO makes every ranking report again; Run_Reports.bat ALL --workbooks --game OZLOTTO makes a workbook for every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game OZLOTTO makes one draw's.
  | OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.3 s (longest 0.5 s).
  | OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\QA\QA_3900X_20261225_044115_after_job.zip
  | RESEARCH JOB - END - 2026-12-25 04:41 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 135 forecasts, 131 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 135 forecasts, 131 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1585; no line yet
  | The job finished.
  | INSTALL COMPLETED. The tree's job then ended with exit code 0: clean.
  exit code: 0
  CASE D02 PASS
CASE D03: listed again, in the other spelling: it replaces the QA's copy, recorded once
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\Make_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer"
  | MAKE RELEASE - START - 2026-12-25 04:41 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV
  | Release made: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\RELEASE_3900X_20261225_044116.zip
  |   parts: engine 821891e4459b..., updater 643fb965d5b3..., reporting 570792214c17..., root 10511be1b9c3..., installer fe21a4515918...
  |   methods: 4 named, 4 with their software, 0 retired in DEV
  |   DB, the project's software: 53 files, fingerprint c7ac838cfd9e...
  |   DB, the owner's files: My Work/2026 NOTES/Prize Questions/First Look.SQL
  | Next: unpack it whole into a new short folder outside every tree (in that folder: tar -xf "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\RELEASE_3900X_20261225_044116.zip"), then run Install_Release.bat from the unpacked folder.
  | MAKE RELEASE - END - 2026-12-25 04:41
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\unpacked_044116\RELEASE_3900X_20261225_044116\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA"
  | The release RELEASE_3900X_20261225_044116 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-25 04:41 - the release RELEASE_3900X_20261225_044116 into D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261225_044102; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261225_044116 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-25 04:41 - the release RELEASE_3900X_20261225_044116 into D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA
  |   the tree last applied RELEASE_3900X_20261225_044102; this release is later.
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261225_044116 (made on 3900X at 2026-12-25 04:41:16)
  |   target: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA: an established tree; it last applied RELEASE_3900X_20261225_044102
  |   last draws in the target: POWERBALL 1254, OZLOTTO 1584
  |   software: nothing to install; the tree already holds every approved part the release brings.
  |   DB, the project's files: 53 files from RELEASE_3900X_20261225_044116: 0 new, 0 replaced, 53 already in place
  |   DB, the owner's files: 1 file from RELEASE_3900X_20261225_044116: 0 new, 1 replaced, 0 already in place
  |     replace: My Work/2026 NOTES/Prize Questions/First Look.SQL (this tree's record does not name the file there)
  |   then: the tree's own research job, without fetching. Calculated again: nothing, unless the job finds owed work.
  | Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\QA\QA_3900X_20261225_044118_before_install.zip
  |   software: nothing to install; the tree already holds every approved part the release brings.
  |   DB, the project's files: 53 files from RELEASE_3900X_20261225_044116: 0 new, 0 replaced, 53 already in place
  |   DB, the owner's files: 1 file from RELEASE_3900X_20261225_044116: 0 new, 1 replaced, 0 already in place
  |     replace: My Work/2026 NOTES/Prize Questions/First Look.SQL (this tree's record does not name the file there)
  | The installed record names RELEASE_3900X_20261225_044116 and 4 method(s) the tree is authorised to hold.
  | Now the tree's own research job (results updater left out: --no-update), under the lock held:
  | RESEARCH JOB - START - 2026-12-25 04:41 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 17552
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 11284 16792)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1254).
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1581).
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\QA\QA_3900X_20261225_044123_after_job.zip
  | RESEARCH JOB - END - 2026-12-25 04:41 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1585; no line yet
  | The job finished.
  | INSTALL COMPLETED. The tree's job then ended with exit code 0: clean.
  exit code: 0
  CASE D03 PASS
CASE D04: a file the project no longer supplies, reached through a junction: nothing outside DB is touched
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    mklink /J "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA\DB\extra" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\outside DB"
  | Junction created for D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA\DB\extra <<===>> D:\DELETE_ME\a_p_r_i_r\T053\with spaces\outside DB
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\Make_Installable.bat" DB
  | flagged: the database software (51 files, fingerprint 9f6d77a4d360...)
  |   For information, nothing of it approved: the owner's own list would send now: My Work/2026 NOTES/Prize Questions/First Look.SQL.
  | Done.
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\Make_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer"
  | MAKE RELEASE - START - 2026-12-25 04:41 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV
  | Release made: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\RELEASE_3900X_20261225_044124.zip
  |   parts: engine 821891e4459b..., updater 643fb965d5b3..., reporting 570792214c17..., root 10511be1b9c3..., installer fe21a4515918...
  |   methods: 4 named, 4 with their software, 0 retired in DEV
  |   DB, the project's software: 52 files, fingerprint 9f6d77a4d360...
  |   DB, the owner's files: My Work/2026 NOTES/Prize Questions/First Look.SQL
  | Next: unpack it whole into a new short folder outside every tree (in that folder: tar -xf "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\RELEASE_3900X_20261225_044124.zip"), then run Install_Release.bat from the unpacked folder.
  | MAKE RELEASE - END - 2026-12-25 04:41
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\unpacked_044124\RELEASE_3900X_20261225_044124\Install_Release.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA"
  | The release RELEASE_3900X_20261225_044124 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - START - 2026-12-25 04:41 - the release RELEASE_3900X_20261225_044124 into D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA (stage 1, this PC's own Python)
  |   the tree last applied RELEASE_3900X_20261225_044116; this release is later.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA\.venv\Scripts\python.exe).
  | The release RELEASE_3900X_20261225_044124 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | INSTALL - stage 2 - 2026-12-25 04:41 - the release RELEASE_3900X_20261225_044124 into D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA
  |   the tree last applied RELEASE_3900X_20261225_044116; this release is later.
  | THE PLAN:
  |   source: the release RELEASE_3900X_20261225_044124 (made on 3900X at 2026-12-25 04:41:24)
  |   target: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA: an established tree; it last applied RELEASE_3900X_20261225_044116
  |   last draws in the target: POWERBALL 1254, OZLOTTO 1584
  |   software: nothing to install; the tree already holds every approved part the release brings.
  |   DB, the project's files: 52 files from RELEASE_3900X_20261225_044124: 0 new, 2 replaced, 50 already in place
  |   DB, the owner's files: 1 file from RELEASE_3900X_20261225_044124: 0 new, 0 replaced, 1 already in place
  |     replace: DB_INSTALL_PROJECT.ini
  |     replace: system/I_AM_INSTALLABLE
  |     left alone: extra/old_tool.sql (no longer supplied; what lies there is not an ordinary file)
  |   then: the tree's own research job, without fetching. Calculated again: nothing, unless the job finds owed work.
  | Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\QA\QA_3900X_20261225_044126_before_install.zip
  |   software: nothing to install; the tree already holds every approved part the release brings.
  |   DB, the project's files: 52 files from RELEASE_3900X_20261225_044124: 0 new, 2 replaced, 50 already in place
  |   DB, the owner's files: 1 file from RELEASE_3900X_20261225_044124: 0 new, 0 replaced, 1 already in place
  |     replace: DB_INSTALL_PROJECT.ini
  |     replace: system/I_AM_INSTALLABLE
  |     left alone: extra/old_tool.sql (no longer supplied; what lies there is not an ordinary file)
  | The installed record names RELEASE_3900X_20261225_044124 and 4 method(s) the tree is authorised to hold.
  | Now the tree's own research job (results updater left out: --no-update), under the lock held:
  | RESEARCH JOB - START - 2026-12-25 04:41 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 23596
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 4420 24264)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1251).
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1584).
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\QA\QA_3900X_20261225_044130_after_job.zip
  | RESEARCH JOB - END - 2026-12-25 04:41 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1585; no line yet
  | The job finished.
  | INSTALL COMPLETED. The tree's job then ended with exit code 0: clean.
  exit code: 0
  CASE D04 PASS
CASE D05: the PROD is backed up, and its software copied into the QA
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD\Backup.bat"
  | Backup made of the PROD tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_PROD: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\PROD\PROD_3900X_20261225_044131_on_demand.zip
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\unpacked_044124\RELEASE_3900X_20261225_044124\Copy_From_Backup.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\PROD\PROD_3900X_20261225_044131_on_demand.zip" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA" software --older
  | The release RELEASE_3900X_20261225_044124 passed its own check. This checks the unpacked release against its own list and DEV's approval only: the original ZIP's SHA-256, its paths and its CRCs were not checked by this program.
  | COPY FROM BACKUP - START - 2026-12-25 04:41 - software of D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\PROD\PROD_3900X_20261225_044131_on_demand.zip into D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA (stage 1, this PC's own Python)
  | The backup passed the path-and-CRC check and was unpacked into D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\unpacked_044124\STAGED_PROD_3900X_20261225_044131_on_demand_3fvhq28m\backup (removed when this command ends; no code from it is run).
  |   the tree last applied RELEASE_3900X_20261225_044124; RELEASE_3900X_20261225_043856 is older or of unknown order: accepted with --older.
  |   the tree last applied RELEASE_3900X_20261225_044124; RELEASE_3900X_20261225_043856 is older or of unknown order: accepted with --older.
  |   the DB software of RELEASE_3900X_20261225_043856 may lack definitions archived since.
  | The target's environment is ready: stage 2 runs on its own Python (D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA\.venv\Scripts\python.exe).
  | COPY FROM BACKUP - stage 2 - 2026-12-25 04:41 - software of D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\PROD\PROD_3900X_20261225_044131_on_demand.zip into D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA
  | THE PLAN:
  |   source: a PROD backup, staged at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\unpacked_044124\STAGED_PROD_3900X_20261225_044131_on_demand_3fvhq28m\backup
  |   target: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA: an established tree
  |   last draws: POWERBALL backup 1254, tree 1254; OZLOTTO backup 1584, tree 1584
  |   the tree last applied RELEASE_3900X_20261225_044124; RELEASE_3900X_20261225_043856 is older or of unknown order: accepted with --older.
  |   the tree last applied RELEASE_3900X_20261225_044124; RELEASE_3900X_20261225_043856 is older or of unknown order: accepted with --older.
  |   the DB software of RELEASE_3900X_20261225_043856 may lack definitions archived since.
  |   software: src (the methods with their start and retirement files), the root files and the installed record are replaced by the backup's; one line naming the backup is added to the record (a trusted snapshot, not an approval: DEV's next release has the last word).
  |   calculated again: the stored work is judged by the ordinary checks (the arriving engine is the one the tree's stored work was made with).
  |   then: the tree's own research job, without fetching.
  |   DB, the project's files: 53 files from RELEASE_3900X_20261225_043856: 1 new, 2 replaced, 50 already in place
  |   DB, the owner's files: 1 file from RELEASE_3900X_20261225_043856: 0 new, 1 replaced, 0 already in place
  |     replace: DB_INSTALL_PROJECT.ini
  |     replace: my work/2026 notes/prize questions/first look.sql
  |     replace: system/I_AM_INSTALLABLE
  | Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\QA\QA_3900X_20261225_044133_before_copy_of_software.zip
  | Copied: software.
  |   DB, the project's files: 53 files from RELEASE_3900X_20261225_043856: 1 new, 2 replaced, 50 already in place
  |   DB, the owner's files: 1 file from RELEASE_3900X_20261225_043856: 0 new, 1 replaced, 0 already in place
  |     replace: DB_INSTALL_PROJECT.ini
  |     replace: my work/2026 notes/prize questions/first look.sql
  |     replace: system/I_AM_INSTALLABLE
  | Now the tree's own research job (results updater left out: --no-update), under the lock held:
  | RESEARCH JOB - START - 2026-12-25 04:41 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA
  | About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
  | WARNING W3: POWERBALL: E_001/FULL_HISTORY_RAW_COUNTS_V1: its start differs from the last record (the record: counted from draw 1255, a start draw of 1254; the file now: no start). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING W3: POWERBALL: E_002/RECUR_MEAN_ALL_V1: its start differs from the last record (the record: counted from draw 1255, a start draw of 1254; the file now: no start). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING W3: POWERBALL: E_002/RECUR_MEAN_LAST8_V1: its start differs from the last record (the record: counted from draw 1255, a start draw of 1254; the file now: no start). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING W3: POWERBALL: E_002/RECUR_MEDIAN_ALL_V1: its start differs from the last record (the record: counted from draw 1255, a start draw of 1254; the file now: no start). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING W3: OZLOTTO: E_001/FULL_HISTORY_RAW_COUNTS_V1: its start differs from the last record (the record: counted from draw 1585, a start draw of 1584; the file now: no start). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING W3: OZLOTTO: E_002/RECUR_MEAN_ALL_V1: its start differs from the last record (the record: counted from draw 1585, a start draw of 1584; the file now: no start). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING W3: OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: its start differs from the last record (the record: counted from draw 1585, a start draw of 1584; the file now: no start). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING W3: OZLOTTO: E_002/RECUR_MEDIAN_ALL_V1: its start differs from the last record (the record: counted from draw 1585, a start draw of 1584; the file now: no start). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WORKERS: 2 (from ENVIRONMENT.ini); spread = auto (the default: ENVIRONMENT.ini names none); job process 9176
  | AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
  | REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
  | APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 22692 10016)
  | POWERBALL: results on file through draw 1254; 4 methods in the tree
  | POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1251).
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: results on file through draw 1584; 4 methods in the tree
  | OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 110 tables, 2.5 s (longest 0.05 s, draw 1581).
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1585; no line yet
  | Backup made: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\QA\QA_3900X_20261225_044138_after_job.zip
  | RESEARCH JOB - END - 2026-12-25 04:41 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA
  | POWERBALL: finished. Results on file through draw 1254; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1255; no line yet
  | OZLOTTO: finished. Results on file through draw 1584; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: starts at draw 1585; no line yet
  | WARNING (said again): W3: POWERBALL: E_001/FULL_HISTORY_RAW_COUNTS_V1: its start differs from the last record (the record: counted from draw 1255, a start draw of 1254; the file now: no start). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING (said again): W3: POWERBALL: E_002/RECUR_MEAN_ALL_V1: its start differs from the last record (the record: counted from draw 1255, a start draw of 1254; the file now: no start). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING (said again): W3: POWERBALL: E_002/RECUR_MEAN_LAST8_V1: its start differs from the last record (the record: counted from draw 1255, a start draw of 1254; the file now: no start). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING (said again): W3: POWERBALL: E_002/RECUR_MEDIAN_ALL_V1: its start differs from the last record (the record: counted from draw 1255, a start draw of 1254; the file now: no start). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING (said again): W3: OZLOTTO: E_001/FULL_HISTORY_RAW_COUNTS_V1: its start differs from the last record (the record: counted from draw 1585, a start draw of 1584; the file now: no start). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING (said again): W3: OZLOTTO: E_002/RECUR_MEAN_ALL_V1: its start differs from the last record (the record: counted from draw 1585, a start draw of 1584; the file now: no start). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING (said again): W3: OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: its start differs from the last record (the record: counted from draw 1585, a start draw of 1584; the file now: no start). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | WARNING (said again): W3: OZLOTTO: E_002/RECUR_MEDIAN_ALL_V1: its start differs from the last record (the record: counted from draw 1585, a start draw of 1584; the file now: no start). It is not put back: the files as they now stand govern. If that is not what you meant: Retire_Method.bat or Reinstate_Method.bat in this tree (a retirement made now is a new boundary; the old one does not come back), or your next release from DEV (in DEV itself: the command, and a commit).
  | The job finished.
  | COPY COMPLETED. The tree's job then ended with exit code 0: clean.
  | The backup's extraction D:\DELETE_ME\a_p_r_i_r\T053\with spaces\transfer\unpacked_044124\STAGED_PROD_3900X_20261225_044131_on_demand_3fvhq28m was removed.
  exit code: 0
  CASE D05 PASS
DB CHECK PASS: 5 cases, every one as expected
```

## Copied from D:\DELETE_ME\a_p_r_i_r\T053\work.txt

```text
CASE W01: both games are built
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_BUILD.bat" BOTH
  | DB_BUILD - START - in the DEV tree D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: a new database of POWERBALL and of OZLOTTO, each a new file in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB. No earlier database is touched. Each game takes from seconds to some minutes, by the size of its stored science.
  | POWERBALL: looking at the stored science of this tree.
  | POWERBALL: accepted through draw 1254, with 4 variants. Building DB_POWERBALL_d1254_20261225_044146043.sqlite.
  | 
  | DB_BUILD - POWERBALL - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261225_044146043. The tree: DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV, on the PC 3900X.
  | The game: POWERBALL, through draw 1254, the last accepted draw (results version 1).
  | The database: DB_POWERBALL_d1254_20261225_044146043.sqlite, 2,576,384 bytes, in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4. Time taken: 0.9 seconds.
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
  |   5. the checks during and after loading: passed. (31 check queries, and SQLite's own two, on the complete database
  |       and again on the closed file.)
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
  |   fingerprint 9f6d77a4d36029c6b57bf4bb7fb11bb2cc93adb7a5eebcad526136df31661eb1 over 51 files; DEV's working files as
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
  | OZLOTTO: looking at the stored science of this tree.
  | OZLOTTO: accepted through draw 1584, with 4 variants. Building DB_OZLOTTO_d1584_20261225_044146916.sqlite.
  | 
  | DB_BUILD - OZLOTTO - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261225_044146916. The tree: DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV, on the PC 3900X.
  | The game: OZLOTTO, through draw 1584, the last accepted draw (results version 1).
  | The database: DB_OZLOTTO_d1584_20261225_044146916.sqlite, 2,211,840 bytes, in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4. Time taken: 0.4 seconds.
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
  |   5. the checks during and after loading: passed. (31 check queries, and SQLite's own two, on the complete database
  |       and again on the closed file.)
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
  |   fingerprint 9f6d77a4d36029c6b57bf4bb7fb11bb2cc93adb7a5eebcad526136df31661eb1 over 51 files; DEV's working files as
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
  | POWERBALL: built: DB_POWERBALL_d1254_20261225_044146043.sqlite; its report: DB_POWERBALL_d1254_20261225_044146043.build_report.txt
  | OZLOTTO: built: DB_OZLOTTO_d1584_20261225_044146916.sqlite; its report: DB_OZLOTTO_d1584_20261225_044146916.build_report.txt
  | DB_BUILD - END - every database asked for was built.
  exit code: 0
  CASE W01 PASS
CASE W02: a second build is a second file; the first is byte for byte as it was
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_BUILD.bat" POWERBALL
  | DB_BUILD - START - in the DEV tree D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: a new database of POWERBALL, each a new file in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB. No earlier database is touched. Each game takes from seconds to some minutes, by the size of its stored science.
  | POWERBALL: looking at the stored science of this tree.
  | POWERBALL: accepted through draw 1254, with 4 variants. Building DB_POWERBALL_d1254_20261225_044147810.sqlite.
  | 
  | DB_BUILD - POWERBALL - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261225_044147810. The tree: DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV, on the PC 3900X.
  | The game: POWERBALL, through draw 1254, the last accepted draw (results version 1).
  | The database: DB_POWERBALL_d1254_20261225_044147810.sqlite, 2,576,384 bytes, in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4. Time taken: 0.9 seconds.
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
  |   5. the checks during and after loading: passed. (31 check queries, and SQLite's own two, on the complete database
  |       and again on the closed file.)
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
  |   fingerprint 9f6d77a4d36029c6b57bf4bb7fb11bb2cc93adb7a5eebcad526136df31661eb1 over 51 files; DEV's working files as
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
  | POWERBALL: built: DB_POWERBALL_d1254_20261225_044147810.sqlite; its report: DB_POWERBALL_d1254_20261225_044147810.build_report.txt
  | DB_BUILD - END - every database asked for was built.
  exit code: 0
  CASE W02 PASS
CASE W03: asked by a game's name from another folder, and by a file's name in either case
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_QUERY.bat" POWERBALL "one question.sql"
  | DB_POWERBALL_d1254_20261225_044147810.sqlite   (the latest POWERBALL database in DB, by the stamp in its name; in
  |     D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB)
  |   built 20261225_044147810 in DEV at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL through draw 1254
  |   against this tree now (DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV):
  |     accepted results   matches
  |     science identity   matches
  |     report inventory   matches
  |     reporting part     matches
  |     database software  matches
  | DB_QUERY - START - D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\one question.sql
  | +-------+
  | | draws |
  | +-------+
  | |   112 |
  | +-------+
  | 1 row
  | 1 statement run; nothing in the database was changed.
  | DB_QUERY - END - done.
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_QUERY.bat" DB_POWERBALL_d1254_20261225_044147810.sqlite "one question.sql"
  | DB_POWERBALL_d1254_20261225_044147810.sqlite   (the file you named; in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB)
  |   built 20261225_044147810 in DEV at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL through draw 1254
  |   against this tree now (DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV):
  |     accepted results   matches
  |     science identity   matches
  |     report inventory   matches
  |     reporting part     matches
  |     database software  matches
  | DB_QUERY - START - D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\one question.sql
  | +-------+
  | | draws |
  | +-------+
  | |   112 |
  | +-------+
  | 1 row
  | 1 statement run; nothing in the database was changed.
  | DB_QUERY - END - done.
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_QUERY.bat" db_powerball_d1254_20261225_044147810.sqlite "one question.sql"
  | db_powerball_d1254_20261225_044147810.sqlite   (the file you named; in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB)
  |   built 20261225_044147810 in DEV at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL through draw 1254
  |   against this tree now (DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV):
  |     accepted results   matches
  |     science identity   matches
  |     report inventory   matches
  |     reporting part     matches
  |     database software  matches
  | DB_QUERY - START - D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\one question.sql
  | +-------+
  | | draws |
  | +-------+
  | |   112 |
  | +-------+
  | 1 row
  | 1 statement run; nothing in the database was changed.
  | DB_QUERY - END - done.
  exit code: 0
  CASE W03 PASS
CASE W04: exit codes 2 and 3 reach CMD, and nothing is kept
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_QUERY.bat" "no such file.sqlite" "one question.sql"
  | REFUSED: there is no file D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\no such file.sqlite. Give a database's file name or path, or a game's name (POWERBALL or OZLOTTO) for the latest database of that game in DB. Nothing was made.
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_QUERY.bat" DB_POWERBALL_d1254_20261225_044146043.sqlite faulty.sql
  | DB_POWERBALL_d1254_20261225_044146043.sqlite   (the file you named; in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB)
  |   built 20261225_044146043 in DEV at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL through draw 1254
  |   against this tree now (DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV):
  |     accepted results   matches
  |     science identity   matches
  |     report inventory   matches
  |     reporting part     matches
  |     database software  matches
  | DB_QUERY - START - D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\faulty.sql
  | DB_QUERY - END - NOT DONE: statement 2 (line 2: "SELECT nothing_there FROM nowhere;"): SQLite says "no such table:
  |     nowhere".
  | Nothing of the file was kept: the database is as it was before.
  exit code: 3
  CASE W04 PASS
CASE W05: the owner's own table is made in the file
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_QUERY.bat" DB_POWERBALL_d1254_20261225_044146043.sqlite "my notes.sql"
  | DB_POWERBALL_d1254_20261225_044146043.sqlite   (the file you named; in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB)
  |   built 20261225_044146043 in DEV at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL through draw 1254
  |   against this tree now (DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV):
  |     accepted results   matches
  |     science identity   matches
  |     report inventory   matches
  |     reporting part     matches
  |     database software  matches
  | DB_QUERY - START - D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\my notes.sql
  | 2 statements run whole; rows added, changed or removed: 1; tables, views or other objects made, changed or dropped.
  | DB_QUERY - END - done.
  exit code: 0
  CASE W05 PASS
CASE W06: the reviewer's second case: a CSV held open by another program, work in memory, --save-as and one statement that returns rows: code 4, saved once
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_QUERY.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_POWERBALL_d1254_20261225_044146043.sqlite" "add one.sql" --csv answer.csv --memory --save-as "saved from memory.sqlite"
  | DB_POWERBALL_d1254_20261225_044146043.sqlite   (the file you named; in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB)
  |   built 20261225_044146043 in DEV at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL through draw 1254
  |   against this tree now (DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV):
  |     accepted results   matches
  |     science identity   matches
  |     report inventory   matches
  |     reporting part     matches
  |     database software  matches
  |   in memory: 0.0 GB, within 75 per cent of the installed RAM (32.0 GB)
  | DB_QUERY - START - D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\add one.sql
  | 1 rows for the CSV file
  | 1 statement run whole; rows added, changed or removed: 1.
  | THE ANSWER IS NOT IN D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\answer.csv: it could not be given that name
  |     ([WinError 5] Access is denied: 'D:\\DELETE_ME\\a_p_r_i_r\\T053\\with spaces\\my own
  |     folder\\answer.csv.20261225_044151391.writing' -> 'D:\\DELETE_ME\\a_p_r_i_r\\T053\\with spaces\\my own
  |     folder\\answer.csv'). The answer is whole, in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own
  |     folder\answer.csv.20261225_044151391.writing. What the file changed is in memory still, and is kept only by a save
  |     below.
  | SAVED: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\saved from memory.sqlite, a new file with the whole database in it.
  | DB_QUERY - END - NOT ALL DONE: see above.
  exit code: 4
  CASE W06 PASS
CASE W07: --memory --save puts the work in the file's place; without it nothing is kept
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_QUERY.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_POWERBALL_d1254_20261225_044146043.sqlite" "add one.sql" --memory
  | DB_POWERBALL_d1254_20261225_044146043.sqlite   (the file you named; in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB)
  |   built 20261225_044146043 in DEV at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL through draw 1254
  |   against this tree now (DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV):
  |     accepted results   matches
  |     science identity   matches
  |     report inventory   matches
  |     reporting part     matches
  |     database software  matches
  |   in memory: 0.0 GB, within 75 per cent of the installed RAM (32.0 GB)
  | DB_QUERY - START - D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\add one.sql
  | +------------+
  | | note       |
  | +------------+
  | | the second |
  | +------------+
  | 1 row
  | 1 statement run whole; rows added, changed or removed: 1.
  | The work was done in memory, and what it changed was NOT KEPT: neither --save nor --save-as was given.
  | DB_QUERY - END - done.
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_QUERY.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_POWERBALL_d1254_20261225_044146043.sqlite" "add one.sql" --memory --save
  | DB_POWERBALL_d1254_20261225_044146043.sqlite   (the file you named; in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB)
  |   built 20261225_044146043 in DEV at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL through draw 1254
  |   against this tree now (DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV):
  |     accepted results   matches
  |     science identity   matches
  |     report inventory   matches
  |     reporting part     matches
  |     database software  matches
  |   in memory: 0.0 GB, within 75 per cent of the installed RAM (32.0 GB)
  | DB_QUERY - START - D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\add one.sql
  | +------------+
  | | note       |
  | +------------+
  | | the second |
  | +------------+
  | 1 row
  | 1 statement run whole; rows added, changed or removed: 1.
  | SAVED: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_POWERBALL_d1254_20261225_044146043.sqlite, with the work done in memory.
  | DB_QUERY - END - done.
  exit code: 0
  CASE W07 PASS
CASE W08: --memory --save while another program holds the file: a new file, the original left
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_QUERY.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_POWERBALL_d1254_20261225_044146043.sqlite" "add one.sql" --memory --save
  | DB_POWERBALL_d1254_20261225_044146043.sqlite   (the file you named; in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB)
  |   built 20261225_044146043 in DEV at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL through draw 1254
  |   against this tree now (DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV):
  |     accepted results   matches
  |     science identity   matches
  |     report inventory   matches
  |     reporting part     matches
  |     database software  matches
  |   in memory: 0.0 GB, within 75 per cent of the installed RAM (32.0 GB)
  | DB_QUERY - START - D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\add one.sql
  | +------------+
  | | note       |
  | +------------+
  | | the second |
  | +------------+
  | 1 row
  | 1 statement run whole; rows added, changed or removed: 1.
  | SAVED: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_POWERBALL_d1254_20261225_044152764.sqlite, a NEW file with
  |     the work done in memory.
  |   DB_POWERBALL_d1254_20261225_044146043.sqlite was NOT replaced and is as it was: it could not be replaced ([WinError
  |       5] Access is denied: 'D:\\DELETE_ME\\a_p_r_i_r\\T053\\with
  |       spaces\\w_DEV\\DB\\DB_POWERBALL_SAVING_20261225_044152732.sqlite' -> 'D:\\DELETE_ME\\a_p_r_i_r\\T053\\with
  |       spaces\\w_DEV\\DB\\DB_POWERBALL_d1254_20261225_044146043.sqlite').
  | DB_QUERY - END - done.
  exit code: 0
  CASE W08 PASS
CASE W09: the reviewer's third case: ALL from a database in WAL mode holds a committed row that still lies in the companion file
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_SAVE.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_POWERBALL_d1254_20261225_044147810.sqlite" ALL "a whole copy.sqlite"
  | DB_POWERBALL_d1254_20261225_044147810.sqlite   (the file you named; in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB)
  |   built 20261225_044147810 in DEV at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL through draw 1254
  |   against this tree now (DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV):
  |     accepted results   matches
  |     science identity   matches
  |     report inventory   matches
  |     reporting part     matches
  |     database software  matches
  | DB_SAVE - START - ALL, to D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\a whole copy.sqlite
  | The whole database, your work in it. It keeps the stamp of the build that made its data.
  | DB_SAVE - END - saved: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\a whole copy.sqlite
  exit code: 0
  CASE W09 PASS
CASE W10: the owner's work is carried to a newer build, and the other two saves are made
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_BUILD.bat" POWERBALL
  | DB_BUILD - START - in the DEV tree D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: a new database of POWERBALL, each a new file in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB. No earlier database is touched. Each game takes from seconds to some minutes, by the size of its stored science.
  | POWERBALL: looking at the stored science of this tree.
  | POWERBALL: accepted through draw 1254, with 4 variants. Building DB_POWERBALL_d1254_20261225_044153683.sqlite.
  | 
  | DB_BUILD - POWERBALL - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261225_044153683. The tree: DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV, on the PC 3900X.
  | The game: POWERBALL, through draw 1254, the last accepted draw (results version 1).
  | The database: DB_POWERBALL_d1254_20261225_044153683.sqlite, 2,576,384 bytes, in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4. Time taken: 0.9 seconds.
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
  |   5. the checks during and after loading: passed. (31 check queries, and SQLite's own two, on the complete database
  |       and again on the closed file.)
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
  |   fingerprint 9f6d77a4d36029c6b57bf4bb7fb11bb2cc93adb7a5eebcad526136df31661eb1 over 51 files; DEV's working files as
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
  | POWERBALL: built: DB_POWERBALL_d1254_20261225_044153683.sqlite; its report: DB_POWERBALL_d1254_20261225_044153683.build_report.txt
  | DB_BUILD - END - every database asked for was built.
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_SAVE.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_POWERBALL_d1254_20261225_044146043.sqlite" MINE "my work.sql"
  | DB_POWERBALL_d1254_20261225_044146043.sqlite   (the file you named; in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB)
  |   built 20261225_044146043 in DEV at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL through draw 1254
  |   against this tree now (DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV):
  |     accepted results   matches
  |     science identity   matches
  |     report inventory   matches
  |     reporting part     matches
  |     database software  matches
  | DB_SAVE - START - MINE, to D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\my work.sql
  | Your own work: 1 objects, 2 rows.
  | Tables, which are HISTORY: they hold what they held in that database, whatever build they are put into: my_notes.
  | Not carried: rows you added or changed in supplied tables, any change to a supplied table's or view's own definition,
  |     and the hidden row numbers (rowid) of a table that names no INTEGER PRIMARY KEY.
  | DB_SAVE - END - saved: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\my work.sql
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_QUERY.bat" DB_POWERBALL_d1254_20261225_044153683.sqlite "my work.sql"
  | DB_POWERBALL_d1254_20261225_044153683.sqlite   (the file you named; in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB)
  |   built 20261225_044153683 in DEV at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL through draw 1254
  |   against this tree now (DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV):
  |     accepted results   matches
  |     science identity   matches
  |     report inventory   matches
  |     reporting part     matches
  |     database software  matches
  | DB_QUERY - START - D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\my work.sql
  | 4 statements run whole; rows added, changed or removed: 2; tables, views or other objects made, changed or dropped.
  | DB_QUERY - END - done.
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_SAVE.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_POWERBALL_d1254_20261225_044153683.sqlite" SCHEMA "the schema.sql"
  | DB_POWERBALL_d1254_20261225_044153683.sqlite   (the file you named; in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB)
  |   built 20261225_044153683 in DEV at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL through draw 1254
  |   against this tree now (DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV):
  |     accepted results   matches
  |     science identity   matches
  |     report inventory   matches
  |     reporting part     matches
  |     database software  matches
  | DB_SAVE - START - SCHEMA, to D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\the schema.sql
  | The schema: 39 tables, 0 indexes, 17 views, 0 triggers.
  | DB_SAVE - END - saved: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\the schema.sql
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_SAVE.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_POWERBALL_d1254_20261225_044153683.sqlite" TABLE Draw draws.csv
  | DB_POWERBALL_d1254_20261225_044153683.sqlite   (the file you named; in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB)
  |   built 20261225_044153683 in DEV at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL through draw 1254
  |   against this tree now (DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV):
  |     accepted results   matches
  |     science identity   matches
  |     report inventory   matches
  |     reporting part     matches
  |     database software  matches
  | DB_SAVE - START - TABLE draw, to D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\draws.csv
  | draw: 112 rows, with a line of headings. Text is quoted, numbers are not, and NULL is an empty field.
  | DB_SAVE - END - saved: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\draws.csv
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_SAVE.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_POWERBALL_d1254_20261225_044153683.sqlite" TABLE draw draws.csv
  | DB_POWERBALL_d1254_20261225_044153683.sqlite   (the file you named; in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB)
  |   built 20261225_044153683 in DEV at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL through draw 1254
  |   against this tree now (DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV):
  |     accepted results   matches
  |     science identity   matches
  |     report inventory   matches
  |     reporting part     matches
  |     database software  matches
  | DB_SAVE - START - TABLE draw, to D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\draws.csv
  | REFUSED: D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder\draws.csv is already there, and it is never written
  |     over. Give another name.
  exit code: 2
  CASE W10 PASS
CASE W11: the SQLite shell starts with foreign keys and recursive triggers on, and ends by .quit
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_OPEN.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_POWERBALL_d1254_20261225_044146043.sqlite"
    then typed: SELECT count(*) AS notes, NULL AS no_value FROM my_notes;
    then typed: PRAGMA foreign_keys;
    then typed: PRAGMA recursive_triggers;
    then typed: .quit
  | DB_POWERBALL_d1254_20261225_044146043.sqlite   (the file you named; in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB)
  |   built 20261225_044146043 in DEV at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL through draw 1254
  |   against this tree now (DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV):
  |     accepted results   matches
  |     science identity   matches
  |     report inventory   matches
  |     reporting part     matches
  |     database software  matches
  |   SQLite: 3.55.0 in the shell; 3.53.4 in this tree's Python
  | The SQLite shell starts now on that database. What you change there is changed in the file. Leave it with .quit
  | ????????????????????
  | ? notes ? no_value ?
  | ????????????????????
  | ?     2 ? NULL     ?
  | ????????????????????
  | ????????????????
  | ? foreign_keys ?
  | ????????????????
  | ?            1 ?
  | ????????????????
  | ??????????????????????
  | ? recursive_triggers ?
  | ??????????????????????
  | ?                  1 ?
  | ??????????????????????
  | DB_OPEN - END - the shell has ended (exit code 0).
  exit code: 0
  CASE W11 PASS
CASE W12: example 12: the two SQLite programs called directly, by a BAT
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\examples\12_shell_and_sqldiff.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_POWERBALL_d1254_20261225_044146043.sqlite" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_POWERBALL_d1254_20261225_044153683.sqlite"
  | How many rows differ, table by table (sqldiff --summary):
  | barrel: 0 changes, 0 inserts, 0 deletes, 2 unchanged
  | build: 1 changes, 0 inserts, 0 deletes, 0 unchanged
  | dictionary: 0 changes, 0 inserts, 0 deletes, 1231 unchanged
  | division: 0 changes, 0 inserts, 0 deletes, 9 unchanged
  | draw: 0 changes, 0 inserts, 0 deletes, 112 unchanged
  | drawn_number: 0 changes, 0 inserts, 0 deletes, 888 unchanged
  | event: 0 changes, 0 inserts, 0 deletes, 14 unchanged
  | forecast: 0 changes, 0 inserts, 0 deletes, 135 unchanged
  | forecast_number: 0 changes, 0 inserts, 0 deletes, 7425 unchanged
  | game: 0 changes, 0 inserts, 0 deletes, 1 unchanged
  | hit_rate: 0 changes, 0 inserts, 0 deletes, 112 unchanged
  | main_hit_chance: 0 changes, 0 inserts, 0 deletes, 8 unchanged
  | measure: 0 changes, 0 inserts, 0 deletes, 40 unchanged
  | method_draw_figure: 0 changes, 0 inserts, 0 deletes, 262 unchanged
  | method_ranking: 0 changes, 0 inserts, 0 deletes, 1 unchanged
  | method_result: 0 changes, 0 inserts, 0 deletes, 4 unchanged
  | my_notes: 0 changes, 0 inserts, 0 deletes, 2 unchanged
  | ov1_computed_in: 0 changes, 0 inserts, 0 deletes, 110 unchanged
  | ov1_lambda: 0 changes, 0 inserts, 0 deletes, 12 unchanged
  | ov1_line: 0 changes, 0 inserts, 0 deletes, 110 unchanged
  | ov1_log: 0 changes, 0 inserts, 0 deletes, 660 unchanged
  | ov1_member: 0 changes, 0 inserts, 0 deletes, 131 unchanged
  | ov1_series: 0 changes, 0 inserts, 0 deletes, 2 unchanged
  | ov1_weight: 0 changes, 0 inserts, 0 deletes, 3850 unchanged
  | report_coverage: 0 changes, 0 inserts, 0 deletes, 336 unchanged
  | report_endpoint: 0 changes, 0 inserts, 0 deletes, 112 unchanged
  | report_inventory: 0 changes, 0 inserts, 0 deletes, 1 unchanged
  | report_setting: 0 changes, 0 inserts, 0 deletes, 58 unchanged
  | results_version: 0 changes, 0 inserts, 0 deletes, 1 unchanged
  | scoring: 0 changes, 0 inserts, 0 deletes, 131 unchanged
  | sort: 0 changes, 0 inserts, 0 deletes, 55 unchanged
  | source_file: 0 changes, 0 inserts, 0 deletes, 14 unchanged
  | sqlite_stat1: 0 changes, 0 inserts, 0 deletes, 46 unchanged
  | supplied_object: 0 changes, 0 inserts, 0 deletes, 55 unchanged
  | ticket_number: 0 changes, 0 inserts, 0 deletes, 2160 unchanged
  | ticket_result: 0 changes, 0 inserts, 0 deletes, 262 unchanged
  | track_ranking: 0 changes, 0 inserts, 0 deletes, 1 unchanged
  | track_result: 0 changes, 0 inserts, 0 deletes, 8 unchanged
  | variant: 0 changes, 0 inserts, 0 deletes, 4 unchanged
  | variant_game: 0 changes, 0 inserts, 0 deletes, 8 unchanged
  | 
  | What built each (the shell, one question, then it ends):
  | ?????????????????????????????????????????????????????????
  | ? bld_gam_id ? bld_last_drw_number ?     bld_stamp      ?
  | ?????????????????????????????????????????????????????????
  | ? POWERBALL  ?                1254 ? 20261225_044146043 ?
  | ?????????????????????????????????????????????????????????
  | ?????????????????????????????????????????????????????????
  | ? bld_gam_id ? bld_last_drw_number ?     bld_stamp      ?
  | ?????????????????????????????????????????????????????????
  | ? POWERBALL  ?                1254 ? 20261225_044153683 ?
  | ?????????????????????????????????????????????????????????
  exit code: 0
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\examples\12_shell_and_sqldiff.bat" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_POWERBALL_d1254_20261225_044146043.sqlite" "not there.sqlite"
  | Give two database files that are there: examples\12_shell_and_sqldiff.bat first.sqlite second.sqlite
  exit code: 2
  CASE W12 PASS
CASE W13: a Python script of the owner's, its name with a space, with words and an exit code of its own
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_PYTHON.bat" "my script.py" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV\DB\DB_POWERBALL_d1254_20261225_044146043.sqlite" "two words"
  | DB_POWERBALL_d1254_20261225_044146043.sqlite   (the file you named; in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_DEV\DB)
  |   built 20261225_044146043 in DEV at D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV: POWERBALL through draw 1254
  |   against this tree now (DEV, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV):
  |     accepted results   matches
  |     science identity   matches
  |     report inventory   matches
  |     reporting part     matches
  |     database software  matches
  |   in memory: 0.0 GB, within 75 per cent of the installed RAM (32.0 GB)
  | notes: 2 two words
  exit code: 7
  CASE W13 PASS
CASE W14: a launcher in a folder that is not a tree refuses with code 2
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\not a tree\DB\DB_BUILD.bat" POWERBALL
  | REFUSED: ENVIRONMENT.ini is missing in the folder above this launcher, so that folder is not a tree. 
  | DB_BUILD.bat lies in the DB folder of a tree; write the tree's ENVIRONMENT.ini from ENVIRONMENT.example.ini. 
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\not a tree\DB\DB_QUERY.bat" POWERBALL
  | REFUSED: ENVIRONMENT.ini is missing in the folder above this launcher, so that folder is not a tree. 
  | DB_QUERY.bat lies in the DB folder of a tree; write the tree's ENVIRONMENT.ini from ENVIRONMENT.example.ini. 
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\not a tree\DB\DB_SAVE.bat" POWERBALL
  | REFUSED: ENVIRONMENT.ini is missing in the folder above this launcher, so that folder is not a tree. 
  | DB_SAVE.bat lies in the DB folder of a tree; write the tree's ENVIRONMENT.ini from ENVIRONMENT.example.ini. 
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\not a tree\DB\DB_OPEN.bat" POWERBALL
  | REFUSED: ENVIRONMENT.ini is missing in the folder above this launcher, so that folder is not a tree. 
  | DB_OPEN.bat lies in the DB folder of a tree; write the tree's ENVIRONMENT.ini from ENVIRONMENT.example.ini. 
  exit code: 2
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\not a tree\DB\DB_PYTHON.bat" POWERBALL
  | REFUSED: ENVIRONMENT.ini is missing in the folder above this launcher, so that folder is not a tree. 
  | DB_PYTHON.bat lies in the DB folder of a tree; write the tree's ENVIRONMENT.ini from ENVIRONMENT.example.ini. 
  exit code: 2
  CASE W14 PASS
CASE W15: the QA builds with the software it was sent
  typed in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\my own folder:
    "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA\DB\DB_BUILD.bat" POWERBALL
  | DB_BUILD - START - in the QA tree D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA: a new database of POWERBALL, each a new file in D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA\DB. No earlier database is touched. Each game takes from seconds to some minutes, by the size of its stored science.
  | POWERBALL: looking at the stored science of this tree.
  | POWERBALL: accepted through draw 1254, with 4 variants. Building DB_POWERBALL_d1254_20261225_044158357.sqlite.
  | 
  | DB_BUILD - POWERBALL - A NEW DATABASE WAS BUILT
  | The build's stamp: 20261225_044158357. The tree: QA, D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_QA, on the PC 3900X.
  | The game: POWERBALL, through draw 1254, the last accepted draw (results version 1).
  | The database: DB_POWERBALL_d1254_20261225_044158357.sqlite, 2,576,384 bytes, in D:\DELETE_ME\a_p_r_i_r\T053\with
  |     spaces\w_QA\DB.
  | Definition version 4; loader version 1; SQLite 3.53.4. Time taken: 0.9 seconds.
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
  |   5. the checks during and after loading: passed. (31 check queries, and SQLite's own two, on the complete database
  |       and again on the closed file.)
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
  |   fingerprint c7ac838cfd9e6769b7f56771a172f7a5df6a96a766a60047d1b0ba2e87bdcec4 over 52 files; installed from the
  |       release RELEASE_3900X_20261225_043856, and checked against its record.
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
  | POWERBALL: built: DB_POWERBALL_d1254_20261225_044158357.sqlite; its report: DB_POWERBALL_d1254_20261225_044158357.build_report.txt
  | DB_BUILD - END - every database asked for was built.
  exit code: 0
  CASE W15 PASS
DB CHECK PASS: 15 cases, every one as expected
```
