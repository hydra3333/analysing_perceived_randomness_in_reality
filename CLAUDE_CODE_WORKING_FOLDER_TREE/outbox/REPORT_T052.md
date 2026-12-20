# REPORT_T052 - RAT-188 on Windows: the two BATs checked natively with stand-ins, then DEV's whole suite at a9fc4129

RESULT: PASS

- Task file: inbox/TASK_T052.md at main-repository commit 93fb17223c4116316d922d4a8c58ca0fb1a46f9e
- Run by: Claude Code (local runner), 20 December 2026, 11:41 ACDT (UTC+10:30)
- Owner options used: defaults; the owner's GO started the task, and his reply `READY` at step 8 started the suite
- Machine: Windows 11 Pro 10.0.26300; Python 3.15.3 at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe

## Steps

| Step | What | Exit code | Result line |
|---|---|---|---|
| 1 | The rulebook in force, the repository's state, and the helper and the program as reviewed | (no EXIT line; five read-only commands) | every value exactly as expected |
| 2 | D:\DELETE_ME is an ordinary folder on D:, and T052 is new | 0 | SCRATCH CHECK PASS |
| 3a | The Python borrowed (section 2A item 7(b)) | 0 | Python 3.15.3 |
| 3b | A copy of DEV's committed software | 0 | COPY PASS (725 files) |
| 4 | The stand-in tree, built from the copy | 0 | BUILD PASS |
| 5 | The stand-in tree's settings file | 0 | SETTINGS PASS |
| 6 | The stand-in tree's own Python, by its own create_venv.bat | 0 | [VENV] SUCCESS: .venv made beside this file. |
| 7 | The 25 cases | 0 | BAT CHECK PASS: 25 cases, every one as expected |
| 8 | The owner is ready | (no command) | the reply was READY |
| 9 | DEV's whole test suite on Windows | 0 | TESTS RUN 1633; FAILURES 0; ERRORS 0; SKIPPED 3 |

## Outputs

### Step 1

Command:
```
grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
```
Output:
```
1
```

Command:
```
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
```
Output:
```
```
(no output)

Command:
```
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
```
Output:
```
cff66cf905ced8e8ecc011a8b870c1d39ef00b58
```

Command:
```
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T052_bat_check.py
```
Output:
```
6452123a4f7361297be8c44ff000fe9bb4bbcb14
```

Command:
```
git log --format=%H -1 -- a_p_r_i_r_DEV
```
Output:
```
a9fc4129977418fce0aee0562f961fb8b447d168
```

### Step 2

Command:
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T052"; echo "EXIT $?"
```
Output:
```
real path of the scratch folder: D:\DELETE_ME
folders on the way that are links or junctions: []
task folder: D:\DELETE_ME\a_p_r_i_r\T052 (not there yet)
SCRATCH CHECK PASS
EXIT 0
```

### Step 3 (first command)

Command:
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T052/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T052" && TMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B -c "import sys; print('Python', sys.version.split()[0])"; echo "EXIT $?"
```
Output:
```
Python 3.15.3
EXIT 0
```

### Step 3 (second command)

Command:
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T052/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T052" && TMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T052\files.txt" "D:\DELETE_ME\a_p_r_i_r\T052\s_DEV"; echo "EXIT $?"
```
Output:
```
files listed: 725; copied and read back: 725; families kept: all
COPY PASS
EXIT 0
```

### Step 4

Command:
```
cd "D:/DELETE_ME/a_p_r_i_r/T052" && TMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T052_bat_check.py" build "D:\DELETE_ME\a_p_r_i_r\T052\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV"; echo "EXIT $?"
```
Output:
```
Run_Research.bat in the copy of DEV's software: SHA-256 ebf252ec4b6d1aff7bfacaebd542ba9bfb357ca7b24d0bcf549ff4fcdee20e46
Run_Studies.bat in the copy of DEV's software: SHA-256 21cbb573cf4df5d62ad48c51a74ae8718741b585840dc40e2a5100376139b648
create_venv.bat in the copy of DEV's software: SHA-256 2eabc541774d42b04bf93c3da5e06a4aaccf788320113eff9041398ed914a428
copied byte for byte: D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat
copied byte for byte: D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\create_venv.bat
the stand-in job: D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\src\research_command.py
the stand-in studies: S1 (3), S2 (3), S3 (0), S4 (-1), S5 (0), SR (0), SF (3) in D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\stand_in_studies; S6 not made
Run_Studies.bat version MIXED: SHA-256 9d374c30f56007e89616843563b5b22d0386b9444eb93a39234136bff985a501; its list: ['call :study "stand_in_studies\\S1.bat" S1', 'rem call :study "stand_in_studies\\S2.bat" S2', 'call :study "stand_in_studies\\S3.bat" S3', 'call :study "stand_in_studies\\S4.bat" S4', 'call :study "stand_in_studies\\S5.bat" S5', 'call :study "stand_in_studies\\S6.bat" S6']
Run_Studies.bat version CLEAN: SHA-256 c311817e72e8544f47722212d1d479ec9bcfb2b7ee1594c4432dea5195742e57; its list: ['rem call :study "stand_in_studies\\S1.bat" S1', 'call :study "stand_in_studies\\S3.bat" S3', 'call :study "stand_in_studies\\S5.bat" S5']
Run_Studies.bat version NONE: SHA-256 a6d08a9a41f537ba91b263e1606ebb0fef92105b58b5301dfd5b3314d8d1b8ca; its list: ['rem call :study "stand_in_studies\\S1.bat" S1']
Run_Studies.bat version ONE_CLEAN: SHA-256 06dca659b66c3a9807e5d1d9ce26d4fb73cc5f27b2fbb8e1f3cdb74ed48b0ba8; its list: ['call :study "stand_in_studies\\SR.bat" SR']
Run_Studies.bat version ONE_FAILING: SHA-256 398cd9b8a7ddcf6f1269128c9873644d6dc5b9ad9c35891b83845b44d75242b3; its list: ['call :study "stand_in_studies\\SF.bat" SF']
Run_Studies.bat version COMMITTED: SHA-256 21cbb573cf4df5d62ad48c51a74ae8718741b585840dc40e2a5100376139b648; its list: ['call :study "src\\reporting\\studies\\E_068\\Run_Study_E68.bat" E_68 (as committed)']
every version differs from the committed Run_Studies.bat only in its list of studies
BUILD PASS
EXIT 0
```

### Step 5

Command:
```
cd "D:/DELETE_ME/a_p_r_i_r/T052" && TMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" settings "D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV" DEV; echo "EXIT $?"
```
Output:
```
[environment]
role = DEV
[DEV]
tree_root = D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T052\backups\DEV
[QA]
tree_root = D:\DELETE_ME\a_p_r_i_r\T052\bat_QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T052\backups\QA
[PROD]
tree_root = D:\DELETE_ME\a_p_r_i_r\T052\bat_PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T052\backups\PROD
every path above lies under D:\DELETE_ME
SETTINGS PASS
EXIT 0
```

### Step 6

Command:
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T052/tmp_env" "D:/DELETE_ME/a_p_r_i_r/T052/pip_cache" && ( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T052\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T052/bat_DEV/create_venv.bat" > "D:/DELETE_ME/a_p_r_i_r/T052/venv_bat_DEV.txt" 2>&1 ); echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T052/venv_bat_DEV.txt"
```
Output:
```
EXIT 0
[VENV] Making .venv with this Python:
Python 3.15.3
[VENV] SUCCESS: .venv made beside this file. Next: install_upgrade_dependencies_into_venv.bat
```
(`install_upgrade_dependencies_into_venv.bat` was not run.)

### Step 7

Command:
```
cd "D:/DELETE_ME/a_p_r_i_r/T052" && TMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T052_bat_check.py" cases "D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV" > "D:/DELETE_ME/a_p_r_i_r/T052/bat_cases.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE [RS][0-9]+ |BAT CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T052/bat_cases.txt"
```
Output:
```
EXIT 0
  CASE R01 PASS
  CASE R02 PASS
  CASE R03 PASS
  CASE R04 PASS
  CASE R05 PASS
  CASE R06 PASS
  CASE R07 PASS
  CASE R08 PASS
  CASE R09 PASS
  CASE R10 PASS
  CASE R11 PASS
  CASE R12 PASS
  CASE R13 PASS
  CASE R14 PASS
  CASE R15 PASS
  CASE R16 PASS
  CASE R17 PASS
  CASE R18 PASS
  CASE R19 PASS
  CASE R20 PASS
  CASE S01 PASS
  CASE S02 PASS
  CASE S03 PASS
  CASE S04 PASS
  CASE S05 PASS
BAT CHECK PASS: 25 cases, every one as expected
```

### Step 8

No command. The runner said, word for word: "The suite starts: DEV's whole suite on Windows, about 25 to 30 minutes.
Reply READY to start." The owner's reply was `READY`.

### Step 9

Command:
```
cd "D:/DELETE_ME/a_p_r_i_r/T052" && TMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T052\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T052\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T052/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|Ran |OK|FAILED|TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T052/suite.txt"
```
Output:
```
EXIT 0
Python: E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe; temporary folder: D:\DELETE_ME\a_p_r_i_r\T052\tmp_suite
Ran 1633 tests in 1420.797s
OK (skipped=3)
TESTS RUN 1633; FAILURES 0; ERRORS 0; SKIPPED 3
SKIPPED: test_research_method_status.RetireTest.test_a_file_that_cannot_be_reached_stops: needs a file that cannot be read (POSIX, not root)
SKIPPED: test_research_study_E_068.TheProgramRefuses.test_a_linked_output_folder_or_log_is_refused_on_the_console_only: this machine cannot make a symbolic link to a file
SKIPPED: test_research_study_E_068.TheProgramRefuses.test_a_linked_report_name_planned_or_earlier_is_refused_for_the_game_and_not_followed: this machine cannot make a symbolic link to a file
```
No `FAIL:` block and no `ERROR:` block was printed. The three skips are the three the task file names, and no other.
The suite's time on this PC: `Ran 1633 tests in 1420.797s`.

## Copied from D:\DELETE_ME\a_p_r_i_r\T052\bat_cases.txt

```
CASE R01: no other words; the job ends 0: the studies run
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update"
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=0
  | STAND-IN JOB: words ['research', '--no-update']; exit code 0
  | STUDIES - START - the studies of this tree, one after another.
  | STAND-IN STUDY SR: ran; ending with exit code 0
  | STUDIES - END - every study switched on ended cleanly.
  exit code: 0
  CASE R01 PASS
CASE R02: help as -h: the studies are skipped
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update -h"
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=0
  | STAND-IN JOB: words ['research', '--no-update', '-h']; exit code 0
  | The studies were skipped: help was asked for, so no research job ran.
  exit code: 0
  CASE R02 PASS
CASE R03: help as -hh: the studies are skipped
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update -hh"
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=0
  | STAND-IN JOB: words ['research', '--no-update', '-hh']; exit code 0
  | The studies were skipped: help was asked for, so no research job ran.
  exit code: 0
  CASE R03 PASS
CASE R04: help as --h: the studies are skipped
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update --h"
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=0
  | STAND-IN JOB: words ['research', '--no-update', '--h']; exit code 0
  | The studies were skipped: help was asked for, so no research job ran.
  exit code: 0
  CASE R04 PASS
CASE R05: help as --he: the studies are skipped
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update --he"
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=0
  | STAND-IN JOB: words ['research', '--no-update', '--he']; exit code 0
  | The studies were skipped: help was asked for, so no research job ran.
  exit code: 0
  CASE R05 PASS
CASE R06: help as --hel: the studies are skipped
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update --hel"
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=0
  | STAND-IN JOB: words ['research', '--no-update', '--hel']; exit code 0
  | The studies were skipped: help was asked for, so no research job ran.
  exit code: 0
  CASE R06 PASS
CASE R07: help as --help: the studies are skipped
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update --help"
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=0
  | STAND-IN JOB: words ['research', '--no-update', '--help']; exit code 0
  | The studies were skipped: help was asked for, so no research job ran.
  exit code: 0
  CASE R07 PASS
CASE R08: help first, before --no-update
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --help --no-update"
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=0
  | STAND-IN JOB: words ['research', '--help', '--no-update']; exit code 0
  | The studies were skipped: help was asked for, so no research job ran.
  exit code: 0
  CASE R08 PASS
CASE R09: an empty word, then help: the studies are skipped (R188-C02)
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update "" --help"
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=0
  | STAND-IN JOB: words ['research', '--no-update', '', '--help']; exit code 0
  | The studies were skipped: help was asked for, so no research job ran.
  exit code: 0
  CASE R09 PASS
CASE R10: --rebuild, an empty word, then help: the studies are skipped (R188-C02)
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update --rebuild "" --help"
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=0
  | STAND-IN JOB: words ['research', '--no-update', '--rebuild', '', '--help']; exit code 0
  | The studies were skipped: help was asked for, so no research job ran.
  exit code: 0
  CASE R10 PASS
CASE R11: one game: the studies run
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update --game POWERBALL"
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=0
  | STAND-IN JOB: words ['research', '--no-update', '--game', 'POWERBALL']; exit code 0
  | STUDIES - START - the studies of this tree, one after another.
  | STAND-IN STUDY SR: ran; ending with exit code 0
  | STUDIES - END - every study switched on ended cleanly.
  exit code: 0
  CASE R11 PASS
CASE R12: a rebuild word: the studies run
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update --rebuild E_001/E_001_V1"
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=0
  | STAND-IN JOB: words ['research', '--no-update', '--rebuild', 'E_001/E_001_V1']; exit code 0
  | STUDIES - START - the studies of this tree, one after another.
  | STAND-IN STUDY SR: ran; ending with exit code 0
  | STUDIES - END - every study switched on ended cleanly.
  exit code: 0
  CASE R12 PASS
CASE R13: rebuild everything, one game: the studies run
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update --rebuild-all --game OZLOTTO"
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=0
  | STAND-IN JOB: words ['research', '--no-update', '--rebuild-all', '--game', 'OZLOTTO']; exit code 0
  | STUDIES - START - the studies of this tree, one after another.
  | STAND-IN STUDY SR: ran; ending with exit code 0
  | STUDIES - END - every study switched on ended cleanly.
  exit code: 0
  CASE R13 PASS
CASE R14: an empty word last, no help: the studies run
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update --game BOTH """
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=0
  | STAND-IN JOB: words ['research', '--no-update', '--game', 'BOTH', '']; exit code 0
  | STUDIES - START - the studies of this tree, one after another.
  | STAND-IN STUDY SR: ran; ending with exit code 0
  | STUDIES - END - every study switched on ended cleanly.
  exit code: 0
  CASE R14 PASS
CASE R15: the job ends 1: the studies are skipped, the exit code is 1
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update"
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=1
  | STAND-IN JOB: words ['research', '--no-update']; exit code 1
  | The studies were skipped: the research job did not end cleanly (exit code 1). They run after the next clean job, or with Run_Studies.bat.
  exit code: 1
  CASE R15 PASS
CASE R16: the job ends 1 with help typed: skipped as not clean, before any word is read
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update --help"
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=1
  | STAND-IN JOB: words ['research', '--no-update', '--help']; exit code 1
  | The studies were skipped: the research job did not end cleanly (exit code 1). They run after the next clean job, or with Run_Studies.bat.
  exit code: 1
  CASE R16 PASS
CASE R17: the job ends 2 (as argparse does for a wrong word): skipped, the exit code is 2
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update --not-a-word"
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=2
  | STAND-IN JOB: words ['research', '--no-update', '--not-a-word']; exit code 2
  | The studies were skipped: the research job did not end cleanly (exit code 2). They run after the next clean job, or with Run_Studies.bat.
  exit code: 2
  CASE R17 PASS
CASE R18: the job ends 1 while a variable ERRORLEVEL=0 is set: still skipped, the exit code 1 (R188-C03)
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update"
  Run_Studies.bat in place: ONE_CLEAN; T052_JOB_EXIT=1; ERRORLEVEL=0
  | STAND-IN JOB: words ['research', '--no-update']; exit code 1
  | The studies were skipped: the research job did not end cleanly (exit code 1). They run after the next clean job, or with Run_Studies.bat.
  exit code: 1
  CASE R18 PASS
CASE R19: a study fails: its warning, and the exit code is still the job's 0
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update"
  Run_Studies.bat in place: ONE_FAILING; T052_JOB_EXIT=0
  | STAND-IN JOB: words ['research', '--no-update']; exit code 0
  | STUDIES - START - the studies of this tree, one after another.
  | STAND-IN STUDY SF: ran; ending with exit code 3
  | WARNING: study SF did not end cleanly (exit code 3); its lines above say why.
  | STUDIES - END - not every study ended cleanly (see the WARNING line above for each one).
  exit code: 0
  CASE R19 PASS
CASE R20: Run_Studies.bat missing: its warning, the exit code the job's 0
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Research.bat" --no-update"
  Run_Studies.bat in place: none; T052_JOB_EXIT=0
  | STAND-IN JOB: words ['research', '--no-update']; exit code 0
  | WARNING: Run_Studies.bat is missing beside this launcher, so the studies did not run. Install the release again.
  exit code: 0
  CASE R20 PASS
CASE S01: a study failing with 3, a switched-off study after it, a clean one, one ending -1, a clean one, a missing one: two warnings for the failures, one for the missing, no other line; exit code 1
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Studies.bat""
  Run_Studies.bat in place: MIXED; T052_JOB_EXIT=0
  | STUDIES - START - the studies of this tree, one after another.
  | STAND-IN STUDY S1: ran; ending with exit code 3
  | WARNING: study S1 did not end cleanly (exit code 3); its lines above say why.
  | STAND-IN STUDY S3: ran; ending with exit code 0
  | STAND-IN STUDY S4: ran; ending with exit code -1
  | WARNING: study S4 did not end cleanly (exit code -1); its lines above say why.
  | STAND-IN STUDY S5: ran; ending with exit code 0
  | WARNING: study S6 could not start: "D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\stand_in_studies\S6.bat" is missing. Install the release again (in DEV: from Git).
  | STUDIES - END - not every study ended cleanly (see the WARNING line above for each one).
  exit code: 1
  CASE S01 PASS
CASE S02: as S01 while a variable ERRORLEVEL=0 is set: the same lines and code (R188-C03)
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Studies.bat""
  Run_Studies.bat in place: MIXED; T052_JOB_EXIT=0; ERRORLEVEL=0
  | STUDIES - START - the studies of this tree, one after another.
  | STAND-IN STUDY S1: ran; ending with exit code 3
  | WARNING: study S1 did not end cleanly (exit code 3); its lines above say why.
  | STAND-IN STUDY S3: ran; ending with exit code 0
  | STAND-IN STUDY S4: ran; ending with exit code -1
  | WARNING: study S4 did not end cleanly (exit code -1); its lines above say why.
  | STAND-IN STUDY S5: ran; ending with exit code 0
  | WARNING: study S6 could not start: "D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\stand_in_studies\S6.bat" is missing. Install the release again (in DEV: from Git).
  | STUDIES - END - not every study ended cleanly (see the WARNING line above for each one).
  exit code: 1
  CASE S02 PASS
CASE S03: every study switched on clean, a failing one switched off: exit code 0
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Studies.bat""
  Run_Studies.bat in place: CLEAN; T052_JOB_EXIT=0
  | STUDIES - START - the studies of this tree, one after another.
  | STAND-IN STUDY S3: ran; ending with exit code 0
  | STAND-IN STUDY S5: ran; ending with exit code 0
  | STUDIES - END - every study switched on ended cleanly.
  exit code: 0
  CASE S03 PASS
CASE S04: no study switched on: exit code 0
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Studies.bat""
  Run_Studies.bat in place: NONE; T052_JOB_EXIT=0
  | STUDIES - START - the studies of this tree, one after another.
  | STUDIES - END - every study switched on ended cleanly.
  exit code: 0
  CASE S04 PASS
CASE S05: the committed Run_Studies.bat itself, unchanged, in a tree without E_68's BAT: its warning, exit code 1
  command: cmd.exe /d /s /c ""D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\Run_Studies.bat""
  Run_Studies.bat in place: COMMITTED; T052_JOB_EXIT=0
  | STUDIES - START - the studies of this tree, one after another.
  | WARNING: study E_68 could not start: "D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV\src\reporting\studies\E_068\Run_Study_E68.bat" is missing. Install the release again (in DEV: from Git).
  | STUDIES - END - not every study ended cleanly (see the WARNING line above for each one).
  exit code: 1
  CASE S05 PASS
BAT CHECK PASS: 25 cases, every one as expected
```

## Folders created under D:\DELETE_ME\

The task file says nothing is cleaned up: the owner deletes `D:\DELETE_ME\a_p_r_i_r\T052` himself when the reviewer
has read the report. None of the following was removed.

- `D:\DELETE_ME\a_p_r_i_r` - not removed
- `D:\DELETE_ME\a_p_r_i_r\T052` - not removed
- `D:\DELETE_ME\a_p_r_i_r\T052\tmp` - not removed
- `D:\DELETE_ME\a_p_r_i_r\T052\s_DEV` (the copy of DEV's committed software, 725 files) - not removed
- `D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV` (the stand-in tree, with its `.venv` and `stand_in_studies`) - not removed
- `D:\DELETE_ME\a_p_r_i_r\T052\tmp_env` - not removed
- `D:\DELETE_ME\a_p_r_i_r\T052\pip_cache` - not removed
- `D:\DELETE_ME\a_p_r_i_r\T052\tmp_suite` - not removed

Files made there by the steps: `files.txt`, `venv_bat_DEV.txt`, `bat_cases.txt`, `suite.txt`. No folder named
`backups` was made (only `bat_DEV` was built; step 5's settings file names the three roles' roots but nothing created
them).

## Clean-up

None, as the task file requires.

## Deviations

None. Step 9 was started in the background, unchanged, as the task file provides for a command that may outlast the
ten minutes a foreground command may run; the runner waited for it to end, ended nothing and started nothing else
meanwhile.

## Observations

- Step 3's first command printed `Python 3.15.3`, the version the task file expects; step 6's `create_venv.bat`
  printed the same version for the stand-in tree's own `.venv`.
- Step 9 took 1420.797 s by the suite's own count (TASK_T051's 1333 tests took 1221 s on this PC).
- The suite printed no warning outside the lines shown above.
- `install_upgrade_dependencies_into_venv.bat` was not run, and no `pip` command was run.
