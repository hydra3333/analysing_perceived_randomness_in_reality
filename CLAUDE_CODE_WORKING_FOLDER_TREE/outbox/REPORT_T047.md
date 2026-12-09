# REPORT_T047 - RAT-158's Windows qualification, A3 and A4: the tree commands in scratch trees; the two trees for phase C

RESULT: PASS

- Task file: inbox/TASK_T047.md at main-repository commit 6db8f0dfad5a1edd90ddfeb1591df78a840aad2c
- Run by: Claude Code (local runner), 9 December 2026, 11:33 to 12:07 ACDT (UTC+10:30)
- Owner options used: defaults (the task file offers none)
- Machine: Windows 11 Pro 10.0.26300; Python 3.15.2 at
  E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe
  (the real DEV tree's, as the interpreter only, always with -I -B; rulebook v0.10 section 5)

Every step from 1 to 61 ran in order and gave what the task file expects. The fault planted on purpose at steps 39,
46 and 47 was shown each time and shown gone after the manual's remedy; the refusal planted on purpose at step 43
printed its REFUSED line and EXIT 2, which that step names as its PASS. No STOP line of any kind was printed at any
other step. Every research job, a tree's own or one a command started, printed
`About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)`. The results updater was never run in any
form. No lottery website was contacted; the only network use was the seven environment scripts' package downloads.
Nothing was written in the real DEV tree or in the repository (this report apart).

## Steps

| Step | What | Exit code | Result line |
|---|---|---|---|
| 1 | Rulebook v0.10, HEAD, git status, four blob hashes, DEV's last commit | 0 (read-only Git) | all five values as given |
| 2 | The scratch folder is an ordinary folder on D: | 0 | SCRATCH CHECK PASS |
| 3 | The working folders; DEV's Python, processors, free space | 0; 0 | ENVIRONMENT PASS |
| 4 | The real DEV tree's file details snapshotted | 0 | SNAPSHOT MADE |
| 5 | The scratch DEV tree copied; its four fingerprints | 0; 0; 0 | COPY PASS; IDENTITY: PASS |
| 6 | The scratch DEV tree's settings, written and checked | 0; 0 | SETTINGS PASS; SETTINGS CHECK: PASS |
| 7 | (long) The scratch DEV tree's own Python | 0; 0; 0; 0 | [DEPS] SUCCESS; ENVIRONMENT RECORDED |
| 8 | Invented results for both games | 0 | INVENTED RESULTS WRITTEN |
| 9 | The scratch DEV tree's first research job | 0 | The job finished. |
| 10 | Make_Installable ALL INFRA | 0 | Done. |
| 11 | Create_Tree QA; its settings checked | 0; 0 | The QA tree is created.; SETTINGS CHECK: PASS |
| 12 | (long) The QA tree's own Python | 0; 0; 0; 0 | [DEPS] SUCCESS; ENVIRONMENT RECORDED |
| 13 | The QA tree's first research job | 0 | The job finished. |
| 14 | Create_Tree PROD; its settings checked | 0; 0 | The PROD tree is created.; SETTINGS CHECK: PASS |
| 15 | (long) The PROD tree's own Python | 0; 0; 0; 0 | [DEPS] SUCCESS; ENVIRONMENT RECORDED |
| 16 | The PROD tree's first research job | 0 | The job finished. |
| 17 | M1 changed in DEV, and flagged | 0; 0 | EDIT PLANTED; Done. |
| 18 | Install QA --show | 0 | --show: nothing was changed. |
| 19 | Install QA; then no lock | 0; 0 | Install finished: ...; NO LOCK: PASS |
| 20 | Install QA again | 0 | Nothing to install: ... |
| 21 | M2 changed and not flagged again; Install PROD --show | 0; 0 | NOT INSTALLED: E_001/...; --show: nothing was changed. |
| 22 | Five more invented draws in PROD; its job | 0; 0 | INVENTED RESULTS WRITTEN; The job finished. |
| 23 | QA and PROD snapshotted; they differ | 0; 0; 0 | SNAPSHOT KEPT x2; COMPARE: AS EXPECTED |
| 24 | Copy_From_PROD software QA | 0 | Copy finished: ... |
| 25 | After it: three comparisons; no lock | 0 x6 | COMPARE: AS EXPECTED x3; NO LOCK: PASS |
| 26 | QA differs in data and science; Copy_From_PROD data QA | 0; 0 | COMPARE: AS EXPECTED; Copy finished: ... |
| 27 | After it: three comparisons; no lock | 0 x6 | COMPARE: AS EXPECTED x3; NO LOCK: PASS |
| 28 | Install QA again; three more invented draws in QA; its job | 0; 0; 0 | Install finished: ...; INVENTED RESULTS WRITTEN; The job finished. |
| 29 | QA differs in three parts; Copy_From_PROD both QA | 0; 0; 0 | COMPARE: AS EXPECTED; Copy finished: ... |
| 30 | After it: three comparisons; no lock | 0 x6 | COMPARE: AS EXPECTED x3; NO LOCK: PASS |
| 31 | DEV differs in accepted results; Copy_From_PROD data DEV | 0; 0; 0 | COMPARE: AS EXPECTED; Copy finished: ... |
| 32 | After it: three comparisons; no lock | 0 x6 | COMPARE: AS EXPECTED x3; NO LOCK: PASS |
| 33 | MR's lines in the three trees kept; Retire.bat | 0 x4 | METHOD FILES KEPT x3; Retired: E_002/RECUR_MEAN_LAST8_V1 ... |
| 34 | Each tree's flag; Retire.bat changed no line | 0 x6 | METHOD FILES KEPT x3; FLAG CHECK: PASS x3 |
| 35 | Each tree's job applies the retirement | 0; 0; 0 | The job finished. x3 |
| 36 | Nothing earlier changed; the next draw's forecast dropped | 0 x6 | METHOD FILES KEPT x3; RETIREMENT CHECK: PASS x3 |
| 37 | PROD's next draw; MR makes nothing for it; the job's backup | 0 x5 | RETIREMENT CHECK: PASS; SNAPSHOT KEPT |
| 38 | Backup.bat in QA; its name kept; QA snapshotted | 0; 0; 0 | QA_20261209_115135_on_demand.zip; SNAPSHOT KEPT |
| 39 | (fault planted) QA's POWERBALL ledger cut short; the fault shown | 0; 0 | LEDGER CUT SHORT; PAIRS: AS EXPECTED |
| 40 | The manual's remedy for QA; the pair accepted again | 0 x8 | PAIRS: AS EXPECTED; COMPARE: AS EXPECTED x2; NO LOCK: PASS |
| 41 | Restore QA from the backup of step 38 | 0 | Restored: the QA tree ... |
| 42 | The folders; the restored tree's settings and content | 0 x4 | SETTINGS CHECK: PASS; COMPARE: AS EXPECTED |
| 43 | (refusal planted) Nothing runs in the tree set aside | 2 | REFUSED: ... role ... (the PASS of this step) |
| 44 | (long) The restored QA tree's own Python | 0; 0; 0; 0 | [DEPS] SUCCESS; ENVIRONMENT RECORDED |
| 45 | The restored QA tree's job, and its pairs | 0; 0 | The job finished.; PAIRS: AS EXPECTED |
| 46 | (fault planted) DEV's OZLOTTO ledger cut short; the remedy for DEV | 0 x12 | PAIRS: AS EXPECTED x2; COMPARE: AS EXPECTED x3; NO LOCK: PASS |
| 47 | (fault planted) PROD's POWERBALL ledger cut short; a backup; the newest after-job backup | 0 x4 | PAIRS: AS EXPECTED; PROD_20261209_115113_after_job.zip (the name step 37 recorded) |
| 48 | Restore PROD from that backup; its settings and content | 0 x4 | Restored: the PROD tree ...; SETTINGS CHECK: PASS; COMPARE: AS EXPECTED |
| 49 | (long) The restored PROD tree's own Python | 0; 0; 0; 0 | [DEPS] SUCCESS; ENVIRONMENT RECORDED |
| 50 | The restored PROD tree's job, and its pairs | 0; 0 | The job finished.; PAIRS: AS EXPECTED |
| 51 | Who_Uses | 0 | 3 of 4 methods use "_shared/recurrence_gaps_v1.py". |
| 52 | diagnose.py once, by the scratch DEV tree's own Python | 0 | INTERFACE CHECK PASS (not a proof of the science) |
| 53 | No lock anywhere in A3 | 0 | NO LOCK: PASS |
| 54 | A4's "empty" set: software, fingerprints, settings | 0 x4 | COPY PASS; IDENTITY: PASS; SETTINGS CHECK: PASS |
| 55 | (long) The "empty" set's own Python | 0; 0; 0; 0 | [DEPS] SUCCESS; ENVIRONMENT RECORDED |
| 56 | The "empty" set holds no history | 0 | FRESH CHECK: PASS |
| 57 | The "behind" set: software, fingerprints, settings | 0 x4 | COPY PASS; IDENTITY: PASS; SETTINGS CHECK: PASS |
| 58 | (long) The "behind" set's own Python | 0; 0; 0; 0 | [DEPS] SUCCESS; ENVIRONMENT RECORDED |
| 59 | The cut at the last draw dated before 2026-06-01 | 0 | CUT: PASS |
| 60 | The two sets' contents; both pairs accepted; no lock | 0 x4 | FRESH CHECK: PASS x2; PAIRS: AS EXPECTED; NO LOCK: PASS |
| 61 | The real DEV tree untouched; the repository untouched | 0; 0 (read-only Git) | OUTSIDE: UNCHANGED; no output from git status |

## Outputs

In the commands below, `DPY` stands for
`E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe`
(always run with `-I -B`), `INBOX` for
`E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox`,
`MAIN` for `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality`, `T` for
`D:\DELETE_ME\a_p_r_i_r\T047`, and `TMPSET` for
`TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp'`. Nothing else is shortened; every
other character of every command and of every output is as it was run and as it was printed.

### Step 1

```text
grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
```

```text
1
```

```text
git rev-parse HEAD
```

```text
6db8f0dfad5a1edd90ddfeb1591df78a840aad2c
```

```text
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
```

No output. (See Deviations: the runner appended `; echo "---end---"` to this one read-only command to see that it
printed nothing; the marker was the only thing printed.)

```text
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T042_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T047_gate.py
```

```text
cff66cf905ced8e8ecc011a8b870c1d39ef00b58
9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0
40cad7c5a9c31e1f98e6a2a7f4fef330642a9a74
1df05728a3fe5f39a9010a6ad4a49ac4a9356c58
```

```text
git log --format=%H -1 -- a_p_r_i_r_DEV
```

```text
14bfffffdc347361dab6af91c64ce9a090227033
```

All five values are exactly as the task file gives them.

### Step 2

```text
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "DPY" -I -B "INBOX\REHEARSAL_HELPER.py" check-scratch "T"; echo "EXIT $?"
```

```text
real path of the scratch folder: D:\DELETE_ME
folders on the way that are links or junctions: []
task folder: D:\DELETE_ME\a_p_r_i_r\T047 (not there yet)
SCRATCH CHECK PASS
EXIT 0
```

### Step 3

```text
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T047/tmp" "D:/DELETE_ME/a_p_r_i_r/T047/tmp_env" "D:/DELETE_ME/a_p_r_i_r/T047/pip_cache" "D:/DELETE_ME/a_p_r_i_r/T047/kept" "D:/DELETE_ME/a_p_r_i_r/T047/A3" "D:/DELETE_ME/a_p_r_i_r/T047/C_empty" "D:/DELETE_ME/a_p_r_i_r/T047/C_behind"; echo "EXIT $?"
```

```text
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T035_gate.py" environment --need-workers 2 --need-gb 10; echo "EXIT $?"
```

```text
3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)]
E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv
processors: 24 (usable by this Python: 24; at least 2 needed)
the suite's worker equality tests will compare 1 worker with [2, 4] (tests/test_research_job_workers.py and test_research_report_workers.py, MORE_WORKERS)
numpy 2.5.5
scipy 1.18.1
xlsxwriter 3.3.4
psutil 7.2.2
physical memory: 31.9 GB; available now 21.0 GB
free space where the scratch folder is (D:\DELETE_ME): 410 GB (at least 10 GB needed)
ENVIRONMENT PASS
EXIT 0
```

### Step 4

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T042_gate.py" outside-snapshot "MAIN\a_p_r_i_r_DEV" "T\kept\outside_before.json"; echo "EXIT $?"
```

```text
the real DEV tree, read only: source_data 19 files; results/research 18524 files; method flags 128; job log present; REPORT_SETTINGS.ini absent
snapshot kept: D:\DELETE_ME\a_p_r_i_r\T047\kept\outside_before.json
SNAPSHOT MADE
EXIT 0
```

### Step 5

```text
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T047/kept/files.txt"; echo "EXIT $?"
```

```text
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\REHEARSAL_HELPER.py" copy-dev "MAIN" "T\kept\files.txt" "T\A3\s_DEV" --families E_001,E_002; echo "EXIT $?"
```

```text
files listed: 487; copied and read back: 181; families kept: ['E_001', 'E_002']
COPY PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" identity "T\A3\s_DEV"; echo "EXIT $?"
```

```text
engine: 0938c84ea0eda1aa5fae2a1955928f4384ce65963826f0782b09f6f14de02160 (as expected)
reporting: db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce (as expected)
updater: cfed122a9c444cd415f5478f06a77b54f1d1d49b402d5987f6b702fbd85e1ad6 (as expected)
launchers: 107a2541816a74ae19f22edc73db0b5643d4853eb83c0e9a28eacd06c405c626 (as expected)
IDENTITY: PASS
EXIT 0
```

### Step 6

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\REHEARSAL_HELPER.py" settings "T\A3\s_DEV" DEV; echo "EXIT $?"
```

```text
[environment]
role = DEV
[DEV]
tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\DEV
[QA]
tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA
[PROD]
tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\PROD
every path above lies under D:\DELETE_ME
SETTINGS PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" settings "T\A3\s_DEV" DEV; echo "EXIT $?"
```

```text
role = DEV
[DEV] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV
[DEV] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\DEV
[QA] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
[QA] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA
[PROD] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD
[PROD] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\PROD
every path above lies under D:\DELETE_ME
SETTINGS CHECK: PASS
EXIT 0
```

### Step 7 (long)

The second script outlasted the ten minutes a foreground command may run, so the runner started that same command,
unchanged, in the background and waited for it to end, as the task file's "The long steps" paragraph directs. The same
was done at steps 12, 15, 44, 49, 55 and 58. The whole logs stay in `kept\`; only what `tail` and `grep` show is
reported.

```text
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/create_venv.bat" > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_DEV_1.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_DEV_1.txt"
```

```text
EXIT 0
Attempting to activate Python Virtual environment ...
Python Virtual environment is active.
```

```text
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/install_upgrade_dependencies_into_venv.bat" INSTALL > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_DEV_2.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_DEV_2.txt"
```

```text
EXIT 0
[DEPS] Generated environment snapshot: transitory_data\dependency_snapshots\environment_18181_13410.txt
[DEPS] SUCCESS. All direct requirements installed; research compatibility tests remain required.
```

```text
grep -n -i -E "warn|error" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_DEV_1.txt" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_DEV_2.txt"; rc=$?; if [ "$rc" -eq 1 ]; then echo "no line with warn or error"; rc=0; fi; echo "EXIT $rc"
```

```text
D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_DEV_2.txt:535:[DEPS] WARNING: package versions changed. Re-run compatibility checks before research.
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV\.venv\Scripts\python.exe" -I -B "INBOX\TASK_T047_gate.py" packages "T\A3\s_DEV"; echo "EXIT $?"
```

```text
Python 3.15.2 at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV\.venv
distributions: 88; SHA-256 of their sorted name==version list 662b262156c23c44038dce0ce5bd532339adf0f621ead760a3a4545a77c02554
numpy 2.5.5; scipy 1.18.1; pandas 3.1.2; xlsxwriter 3.3.5; psutil 7.2.2; pywin32 312
the environment script's package list: environment_18181_13410.txt, SHA-256 3f4018cccd2f43480b7cd8e456be33ec054ae6215aa3e1857198765bccf128f3
ENVIRONMENT RECORDED
EXIT 0
```

### Step 8

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV\.venv\Scripts\python.exe" -I -B "INBOX\REHEARSAL_HELPER.py" invented "T\A3\s_DEV" 115; echo "EXIT $?"
```

```text
POWERBALL: invented results through draw 1259
OZLOTTO: invented results through draw 1589
INVENTED RESULTS WRITTEN
EXIT 0
```

### Step 9

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Run_Research.bat" --no-update; echo "EXIT $?"
```

```text
RESEARCH JOB - START - 2026-12-09 11:37 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 16448
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 5960 13708)
POWERBALL: results on file through draw 1259; 4 methods in the tree
POWERBALL: processed target draw 1169 (results on file through 1259); so far 25 forecasts and 25 scores written
POWERBALL: processed target draw 1194 (results on file through 1259); so far 50 forecasts and 50 scores written
POWERBALL: processed target draw 1219 (results on file through 1259); so far 75 forecasts and 75 scores written
POWERBALL: processed target draw 1244 (results on file through 1259); so far 100 forecasts and 100 scores written
POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 155 calculations (forecasts, NO_FORECASTs and failures), 0.5 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 116 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.1 s for 13 calls (mean 0.005 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.1 s for 13 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 13 calls (mean 0.004 s, longest 0.00 s).
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 115 tables, 2.9 s (longest 0.06 s, draw 1256).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.9 s (longest 0.8 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1259).
POWERBALL: finished. Results on file through draw 1259; written: 155 forecasts, 151 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1592; no line yet
OZLOTTO: results on file through draw 1589; 4 methods in the tree
OZLOTTO: processed target draw 1499 (results on file through 1589); so far 25 forecasts and 25 scores written
OZLOTTO: processed target draw 1524 (results on file through 1589); so far 50 forecasts and 50 scores written
OZLOTTO: processed target draw 1549 (results on file through 1589); so far 75 forecasts and 75 scores written
OZLOTTO: processed target draw 1574 (results on file through 1589); so far 100 forecasts and 100 scores written
OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 155 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 116 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 13 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 13 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 13 calls (mean 0.003 s, longest 0.00 s).
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 115 tables, 2.9 s (longest 0.06 s, draw 1589).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.2 s (longest 0.5 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1589).
OZLOTTO: finished. Results on file through draw 1589; written: 155 forecasts, 151 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1709; no line yet
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\DEV\DEV_20261209_113744_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:37 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV
POWERBALL: finished. Results on file through draw 1259; written: 155 forecasts, 151 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1592; no line yet
OZLOTTO: finished. Results on file through draw 1589; written: 155 forecasts, 151 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1709; no line yet
The job finished.
EXIT 0
```

### Step 10

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Make_Installable.bat" ALL INFRA; echo "EXIT $?"
```

```text
already flagged, unchanged: E_001/FULL_HISTORY_RAW_COUNTS_V1 (fingerprint b86315c8ce9e...)
already flagged, unchanged: E_002/RECUR_MEAN_ALL_V1 (fingerprint 6214b45fbcab...)
already flagged, unchanged: E_002/RECUR_MEAN_LAST8_V1 (fingerprint 4a9cec6cb75c...)
already flagged, unchanged: E_002/RECUR_MEDIAN_ALL_V1 (fingerprint 6be9053a6c02...)
flagged: the infrastructure (engine 0938c84ea0ed..., updater cfed122a9c44..., launchers 107a2541816a...)
Done.
EXIT 0
```

### Step 11

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Create_Tree.bat" QA; echo "EXIT $?"
```

```text
CREATE the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA, from DEV (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV):
  copied: the infrastructure and 4 methods (76 files), and DEV's accepted results (4 files). The settings file was written last.
The QA tree is created. It has no Python environment and no results of its own yet. Next, in D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA: run create_venv.bat, then install_upgrade_dependencies_into_venv.bat, then Run_Research.bat --no-update (its first job computes everything, which takes a while).
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" settings "T\A3\s_QA" QA; echo "EXIT $?"
```

```text
role = QA
[DEV] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV
[DEV] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\DEV
[QA] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
[QA] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA
[PROD] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD
[PROD] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\PROD
every path above lies under D:\DELETE_ME
SETTINGS CHECK: PASS
EXIT 0
```

### Step 12 (long)

```text
( unset VIRTUAL_ENV; TMP='...\tmp_env' TEMP='...\tmp_env' PIP_CACHE_DIR='...\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/create_venv.bat" > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_1.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_1.txt"
```

```text
EXIT 0
Attempting to activate Python Virtual environment ...
Python Virtual environment is active.
```

```text
( unset VIRTUAL_ENV; TMP='...\tmp_env' TEMP='...\tmp_env' PIP_CACHE_DIR='...\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/install_upgrade_dependencies_into_venv.bat" INSTALL > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_2.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_2.txt"
```

```text
EXIT 0
[DEPS] Generated environment snapshot: transitory_data\dependency_snapshots\environment_18951_26897.txt
[DEPS] SUCCESS. All direct requirements installed; research compatibility tests remain required.
```

```text
grep -n -i -E "warn|error" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_1.txt" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_2.txt"; rc=$?; if [ "$rc" -eq 1 ]; then echo "no line with warn or error"; rc=0; fi; echo "EXIT $rc"
```

```text
D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_2.txt:472:[DEPS] WARNING: package versions changed. Re-run compatibility checks before research.
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA\.venv\Scripts\python.exe" -I -B "INBOX\TASK_T047_gate.py" packages "T\A3\s_QA"; echo "EXIT $?"
```

```text
Python 3.15.2 at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA\.venv
distributions: 88; SHA-256 of their sorted name==version list 662b262156c23c44038dce0ce5bd532339adf0f621ead760a3a4545a77c02554
numpy 2.5.5; scipy 1.18.1; pandas 3.1.2; xlsxwriter 3.3.5; psutil 7.2.2; pywin32 312
the environment script's package list: environment_18951_26897.txt, SHA-256 a301da34d12166922d1f6870a791bd158167dc8c7434ed993788ac4eaf49ad44
ENVIRONMENT RECORDED
EXIT 0
```

### Step 13

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/Run_Research.bat" --no-update; echo "EXIT $?"
```

```text
RESEARCH JOB - START - 2026-12-09 11:40 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 8832
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 4228 16052)
POWERBALL: results on file through draw 1259; 4 methods in the tree
POWERBALL: processed target draw 1169 (results on file through 1259); so far 25 forecasts and 25 scores written
POWERBALL: processed target draw 1194 (results on file through 1259); so far 50 forecasts and 50 scores written
POWERBALL: processed target draw 1219 (results on file through 1259); so far 75 forecasts and 75 scores written
POWERBALL: processed target draw 1244 (results on file through 1259); so far 100 forecasts and 100 scores written
POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 155 calculations (forecasts, NO_FORECASTs and failures), 0.5 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 116 calls (mean 0.003 s, longest 0.01 s); E_002/RECUR_MEAN_LAST8_V1 0.1 s for 13 calls (mean 0.005 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.1 s for 13 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 13 calls (mean 0.004 s, longest 0.00 s).
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 115 tables, 2.8 s (longest 0.06 s, draw 1251).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 2.1 s (longest 0.9 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1259).
POWERBALL: finished. Results on file through draw 1259; written: 155 forecasts, 151 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1260; no line yet
OZLOTTO: results on file through draw 1589; 4 methods in the tree
OZLOTTO: processed target draw 1499 (results on file through 1589); so far 25 forecasts and 25 scores written
OZLOTTO: processed target draw 1524 (results on file through 1589); so far 50 forecasts and 50 scores written
OZLOTTO: processed target draw 1549 (results on file through 1589); so far 75 forecasts and 75 scores written
OZLOTTO: processed target draw 1574 (results on file through 1589); so far 100 forecasts and 100 scores written
OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 155 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 116 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 13 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 13 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 13 calls (mean 0.003 s, longest 0.00 s).
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 115 tables, 2.8 s (longest 0.06 s, draw 1589).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.2 s (longest 0.5 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1589).
OZLOTTO: finished. Results on file through draw 1589; written: 155 forecasts, 151 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1590; no line yet
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_114036_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:40 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
POWERBALL: finished. Results on file through draw 1259; written: 155 forecasts, 151 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1260; no line yet
OZLOTTO: finished. Results on file through draw 1589; written: 155 forecasts, 151 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1590; no line yet
The job finished.
EXIT 0
```

### Step 14

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Create_Tree.bat" PROD; echo "EXIT $?"
```

```text
CREATE the PROD tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD, from DEV (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV):
  copied: the infrastructure and 4 methods (76 files), and DEV's accepted results (4 files). The settings file was written last.
The PROD tree is created. It has no Python environment and no results of its own yet. Next, in D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD: run create_venv.bat, then install_upgrade_dependencies_into_venv.bat, then Run_Research.bat --no-update (its first job computes everything, which takes a while).
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" settings "T\A3\s_PROD" PROD; echo "EXIT $?"
```

```text
role = PROD
[DEV] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV
[DEV] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\DEV
[QA] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
[QA] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA
[PROD] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD
[PROD] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\PROD
every path above lies under D:\DELETE_ME
SETTINGS CHECK: PASS
EXIT 0
```

### Step 15 (long)

```text
( unset VIRTUAL_ENV; TMP='...\tmp_env' TEMP='...\tmp_env' PIP_CACHE_DIR='...\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/create_venv.bat" > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_1.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_1.txt"
```

```text
EXIT 0
Attempting to activate Python Virtual environment ...
Python Virtual environment is active.
```

```text
( unset VIRTUAL_ENV; TMP='...\tmp_env' TEMP='...\tmp_env' PIP_CACHE_DIR='...\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/install_upgrade_dependencies_into_venv.bat" INSTALL > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_2.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_2.txt"
```

```text
EXIT 0
[DEPS] Generated environment snapshot: transitory_data\dependency_snapshots\environment_19493_8893.txt
[DEPS] SUCCESS. All direct requirements installed; research compatibility tests remain required.
```

```text
grep -n -i -E "warn|error" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_1.txt" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_2.txt"; rc=$?; if [ "$rc" -eq 1 ]; then echo "no line with warn or error"; rc=0; fi; echo "EXIT $rc"
```

```text
D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_2.txt:472:[DEPS] WARNING: package versions changed. Re-run compatibility checks before research.
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD\.venv\Scripts\python.exe" -I -B "INBOX\TASK_T047_gate.py" packages "T\A3\s_PROD"; echo "EXIT $?"
```

```text
Python 3.15.2 at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD\.venv
distributions: 88; SHA-256 of their sorted name==version list 662b262156c23c44038dce0ce5bd532339adf0f621ead760a3a4545a77c02554
numpy 2.5.5; scipy 1.18.1; pandas 3.1.2; xlsxwriter 3.3.5; psutil 7.2.2; pywin32 312
the environment script's package list: environment_19493_8893.txt, SHA-256 8ba3bee1041c9e3fd015bc00689ed2d25e9a3cdb290b3ae0f6cf74e79551c29c
ENVIRONMENT RECORDED
EXIT 0
```

### Step 16

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/Run_Research.bat" --no-update; echo "EXIT $?"
```

```text
RESEARCH JOB - START - 2026-12-09 11:43 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 19696
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 20624 3368)
POWERBALL: results on file through draw 1259; 4 methods in the tree
POWERBALL: processed target draw 1169 (results on file through 1259); so far 25 forecasts and 25 scores written
POWERBALL: processed target draw 1194 (results on file through 1259); so far 50 forecasts and 50 scores written
POWERBALL: processed target draw 1219 (results on file through 1259); so far 75 forecasts and 75 scores written
POWERBALL: processed target draw 1244 (results on file through 1259); so far 100 forecasts and 100 scores written
POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 155 calculations (forecasts, NO_FORECASTs and failures), 0.5 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 116 calls (mean 0.003 s, longest 0.01 s); E_002/RECUR_MEAN_LAST8_V1 0.1 s for 13 calls (mean 0.005 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.1 s for 13 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 13 calls (mean 0.004 s, longest 0.00 s).
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 115 tables, 2.9 s (longest 0.06 s, draw 1249).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.4 s (longest 0.6 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1259).
POWERBALL: finished. Results on file through draw 1259; written: 155 forecasts, 151 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1260; no line yet
OZLOTTO: results on file through draw 1589; 4 methods in the tree
OZLOTTO: processed target draw 1499 (results on file through 1589); so far 25 forecasts and 25 scores written
OZLOTTO: processed target draw 1524 (results on file through 1589); so far 50 forecasts and 50 scores written
OZLOTTO: processed target draw 1549 (results on file through 1589); so far 75 forecasts and 75 scores written
OZLOTTO: processed target draw 1574 (results on file through 1589); so far 100 forecasts and 100 scores written
OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 155 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 116 calls (mean 0.002 s, longest 0.01 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 13 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 13 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 13 calls (mean 0.003 s, longest 0.00 s).
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 115 tables, 2.9 s (longest 0.06 s, draw 1589).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 0.9 s (longest 0.4 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1589).
OZLOTTO: finished. Results on file through draw 1589; written: 155 forecasts, 151 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1590; no line yet
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\PROD\PROD_20261209_114316_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:43 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD
POWERBALL: finished. Results on file through draw 1259; written: 155 forecasts, 151 scores, 2 series files, 39 report files. prevailing OV-1: starts at draw 1260; no line yet
OZLOTTO: finished. Results on file through draw 1589; written: 155 forecasts, 151 scores, 2 series files, 32 report files. prevailing OV-1: starts at draw 1590; no line yet
The job finished.
EXIT 0
```

### Step 17

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\REHEARSAL_HELPER.py" plant-edit "T\A3\s_DEV\src\methods\E_002\RECUR_MEDIAN_ALL_V1\method.py"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV\src\methods\E_002\RECUR_MEDIAN_ALL_V1\method.py: SHA-256 27328fb40573707d... -> 608894810fdd4737...
EDIT PLANTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Make_Installable.bat" E_002/RECUR_MEDIAN_ALL_V1; echo "EXIT $?"
```

```text
flagged: E_002/RECUR_MEDIAN_ALL_V1 (fingerprint 2d3fa40f8cbb...)
Done.
EXIT 0
```

### Step 18

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Install.bat" QA --show; echo "EXIT $?"
```

```text
INSTALL from DEV (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV) into the QA tree (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA):
  replace: E_002/RECUR_MEDIAN_ALL_V1 (its results in the QA tree are made again)
--show: nothing was changed.
EXIT 0
```

### Step 19

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Install.bat" QA; echo "EXIT $?"
```

```text
INSTALL from DEV (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV) into the QA tree (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA):
  replace: E_002/RECUR_MEDIAN_ALL_V1 (its results in the QA tree are made again)
Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_114335_before_install.zip
Installed into the QA tree: 0 infrastructure files, 1 methods.
Now the QA tree's own research job (results updater left out), under the lock held:
RESEARCH JOB - START - 2026-12-09 11:43 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 17412
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 21676 21276)
REBUILD: POWERBALL: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
POWERBALL: results on file through draw 1259; 4 methods in the tree
POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 13 calculations (forecasts, NO_FORECASTs and failures), 0.1 s. Slowest: E_002/RECUR_MEDIAN_ALL_V1 0.1 s for 13 calls (mean 0.004 s, longest 0.01 s).
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 115 tables, 2.9 s (longest 0.06 s, draw 1254).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.8 s (longest 0.8 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1259).
POWERBALL: finished. Results on file through draw 1259; written: 13 forecasts, 12 scores, 0 series files, 30 report files. prevailing OV-1: starts at draw 1260; no line yet
REBUILD: OZLOTTO: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
OZLOTTO: results on file through draw 1589; 4 methods in the tree
OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 13 calculations (forecasts, NO_FORECASTs and failures), 0.0 s. Slowest: E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 13 calls (mean 0.003 s, longest 0.00 s).
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 115 tables, 2.9 s (longest 0.06 s, draw 1589).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.2 s (longest 0.5 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1589).
OZLOTTO: finished. Results on file through draw 1589; written: 13 forecasts, 12 scores, 0 series files, 23 report files. prevailing OV-1: starts at draw 1590; no line yet
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_114343_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:43 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
POWERBALL: finished. Results on file through draw 1259; written: 13 forecasts, 12 scores, 0 series files, 30 report files. prevailing OV-1: starts at draw 1260; no line yet
OZLOTTO: finished. Results on file through draw 1589; written: 13 forecasts, 12 scores, 0 series files, 23 report files. prevailing OV-1: starts at draw 1590; no line yet
REBUILT (said again): POWERBALL: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
REBUILT (said again): OZLOTTO: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
The job finished.
Install finished: the QA tree has the software and its results are up to date with it.
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" no-lock "T\A3"; echo "EXIT $?"
```

```text
locks in D:\DELETE_ME\a_p_r_i_r\T047\A3: []
NO LOCK: PASS
EXIT 0
```

### Step 20

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Install.bat" QA; echo "EXIT $?"
```

```text
INSTALL from DEV (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV) into the QA tree (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA):
  Nothing to install: the QA tree already has every part that is flagged in DEV.
EXIT 0
```

### Step 21

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\REHEARSAL_HELPER.py" plant-edit "T\A3\s_DEV\src\methods\E_001\FULL_HISTORY_RAW_COUNTS_V1\method.py"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV\src\methods\E_001\FULL_HISTORY_RAW_COUNTS_V1\method.py: SHA-256 a5fb2075c5e78933... -> d20ee53688cfc1f7...
EDIT PLANTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Install.bat" PROD --show; echo "EXIT $?"
```

```text
INSTALL from DEV (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV) into the PROD tree (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD):
  replace: E_002/RECUR_MEDIAN_ALL_V1 (its results in the PROD tree are made again)
  NOT INSTALLED: E_001/FULL_HISTORY_RAW_COUNTS_V1: in DEV it is flagged, but its flag is older than its files; Make_Installable.bat makes the flag.
--show: nothing was changed.
EXIT 0
```

Nothing was installed into PROD in this task.

### Step 22

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" invented "T\A3\s_DEV" "T\A3\s_PROD" 120; echo "EXIT $?"
```

```text
POWERBALL: invented results through draw 1264
OZLOTTO: invented results through draw 1594
INVENTED RESULTS WRITTEN
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/Run_Research.bat" --no-update; echo "EXIT $?"
```

```text
RESEARCH JOB - START - 2026-12-09 11:44 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 10624
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 22160 21024)
POWERBALL: results on file through draw 1264; 4 methods in the tree
POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 20 calculations (forecasts, NO_FORECASTs and failures), 0.1 s. Slowest: E_002/RECUR_MEAN_ALL_V1 0.0 s for 5 calls (mean 0.005 s, longest 0.01 s); E_001/FULL_HISTORY_RAW_COUNTS_V1 0.0 s for 5 calls (mean 0.004 s, longest 0.01 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 5 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 5 calls (mean 0.004 s, longest 0.00 s).
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.2 s (longest 0.06 s, draw 1260); prevailing 5 tables, 0.3 s (longest 0.06 s, draw 1260).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 2.0 s (longest 0.9 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 5 draws, 0.6 s (longest 0.3 s, draw 1264).
POWERBALL: finished. Results on file through draw 1264; written: 20 forecasts, 20 scores, 2 series files, 154 report files. prevailing OV-1: lines for draws 1260 to 1264; score (numerical lower bound) 0.960123136607; reference line 40: not reached
OZLOTTO: results on file through draw 1594; 4 methods in the tree
OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 20 calculations (forecasts, NO_FORECASTs and failures), 0.1 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.0 s for 5 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 5 calls (mean 0.004 s, longest 0.01 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 5 calls (mean 0.003 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 5 calls (mean 0.003 s, longest 0.00 s).
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.2 s (longest 0.06 s, draw 1589); prevailing 5 tables, 0.3 s (longest 0.06 s, draw 1590).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.3 s (longest 0.5 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 5 draws, 0.4 s (longest 0.2 s, draw 1594).
OZLOTTO: finished. Results on file through draw 1594; written: 20 forecasts, 20 scores, 2 series files, 119 report files. prevailing OV-1: lines for draws 1590 to 1594; score (numerical lower bound) 0.962403651521; reference line 40: not reached
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\PROD\PROD_20261209_114421_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:44 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD
POWERBALL: finished. Results on file through draw 1264; written: 20 forecasts, 20 scores, 2 series files, 154 report files. prevailing OV-1: lines for draws 1260 to 1264; score (numerical lower bound) 0.960123136607; reference line 40: not reached
OZLOTTO: finished. Results on file through draw 1594; written: 20 forecasts, 20 scores, 2 series files, 119 report files. prevailing OV-1: lines for draws 1590 to 1594; score (numerical lower bound) 0.962403651521; reference line 40: not reached
The job finished.
EXIT 0
```

### Step 23

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_QA" "T\kept\qa0.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA: software 76; flags 4; installable 0; source_data 4; science 23; reports 77; settings 1; records 1; other 3; lock absent; own Python yes
SNAPSHOT KEPT: qa0.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_PROD" "T\kept\prod0.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD: software 76; flags 4; installable 0; source_data 4; science 23; reports 336; settings 1; records 1; other 3; lock absent; own Python yes
SNAPSHOT KEPT: prod0.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\qa0.json" "T\kept\prod0.json" software,source_data --expect differs; echo "EXIT $?"
```

```text
software: differs (1 paths, the first: ['src/methods/E_002/RECUR_MEDIAN_ALL_V1/method.py']) (76 and 76 files)
source_data: differs (4 paths, the first: ['source_data/OZLOTTO_results_master.csv', 'source_data/OZLOTTO_results_master_ledger.csv', 'source_data/POWERBALL_results_master.csv']) (4 and 4 files)
qa0.json and prod0.json: every part named expected to be differs
COMPARE: AS EXPECTED
EXIT 0
```

### Step 24

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Copy_From_PROD.bat" software QA; echo "EXIT $?"
```

```text
COPY FROM PROD (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD) into the QA tree (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA): software.
Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_114442_before_copy_from_PROD.zip
  software: the QA tree's src folder and launchers are now PROD's.
Now the QA tree's own research job (results updater left out), under the lock held:
RESEARCH JOB - START - 2026-12-09 11:44 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 10752
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 5536 16416)
REBUILD: POWERBALL: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
POWERBALL: results on file through draw 1259; 4 methods in the tree
POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 13 calculations (forecasts, NO_FORECASTs and failures), 0.1 s. Slowest: E_002/RECUR_MEDIAN_ALL_V1 0.1 s for 13 calls (mean 0.004 s, longest 0.01 s).
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 115 tables, 3.0 s (longest 0.06 s, draw 1252).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.4 s (longest 0.6 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1259).
POWERBALL: finished. Results on file through draw 1259; written: 13 forecasts, 12 scores, 0 series files, 30 report files. prevailing OV-1: starts at draw 1260; no line yet
REBUILD: OZLOTTO: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
OZLOTTO: results on file through draw 1589; 4 methods in the tree
OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 13 calculations (forecasts, NO_FORECASTs and failures), 0.0 s. Slowest: E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 13 calls (mean 0.003 s, longest 0.00 s).
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 115 tables, 2.8 s (longest 0.06 s, draw 1589).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.0 s (longest 0.4 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1589).
OZLOTTO: finished. Results on file through draw 1589; written: 13 forecasts, 12 scores, 0 series files, 23 report files. prevailing OV-1: starts at draw 1590; no line yet
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_114450_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:44 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
POWERBALL: finished. Results on file through draw 1259; written: 13 forecasts, 12 scores, 0 series files, 30 report files. prevailing OV-1: starts at draw 1260; no line yet
OZLOTTO: finished. Results on file through draw 1589; written: 13 forecasts, 12 scores, 0 series files, 23 report files. prevailing OV-1: starts at draw 1590; no line yet
REBUILT (said again): POWERBALL: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
REBUILT (said again): OZLOTTO: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
The job finished.
Copy finished: the QA tree's results are up to date with what it now holds.
EXIT 0
```

### Step 25

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_QA" "T\kept\qa1.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA: software 76; flags 4; installable 0; source_data 4; science 23; reports 77; settings 1; records 1; other 3; lock absent; own Python yes
SNAPSHOT KEPT: qa1.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_PROD" "T\kept\prod1.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD: software 76; flags 4; installable 0; source_data 4; science 23; reports 336; settings 1; records 1; other 3; lock absent; own Python yes
SNAPSHOT KEPT: prod1.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\qa1.json" "T\kept\prod1.json" software,flags --expect same; echo "EXIT $?"
```

```text
software: same (76 and 76 files)
flags: same (4 and 4 files)
qa1.json and prod1.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\qa0.json" "T\kept\qa1.json" source_data,settings --expect same; echo "EXIT $?"
```

```text
source_data: same (4 and 4 files)
settings: same (1 and 1 files)
qa0.json and qa1.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\prod0.json" "T\kept\prod1.json" software,flags,installable,source_data,science,reports,settings,records,other --expect same; echo "EXIT $?"
```

```text
software: same (76 and 76 files)
flags: same (4 and 4 files)
installable: same (0 and 0 files)
source_data: same (4 and 4 files)
science: same (23 and 23 files)
reports: same (336 and 336 files)
settings: same (1 and 1 files)
records: same (1 and 1 files)
other: same (3 and 3 files)
prod0.json and prod1.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" no-lock "T\A3"; echo "EXIT $?"
```

```text
locks in D:\DELETE_ME\a_p_r_i_r\T047\A3: []
NO LOCK: PASS
EXIT 0
```

### Step 26

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\qa1.json" "T\kept\prod1.json" source_data,science --expect differs; echo "EXIT $?"
```

```text
source_data: differs (4 paths, the first: ['source_data/OZLOTTO_results_master.csv', 'source_data/OZLOTTO_results_master_ledger.csv', 'source_data/POWERBALL_results_master.csv']) (4 and 4 files)
science: differs (22 paths, the first: ['results/research/OZLOTTO/SCIENCE_IDENTITY.json', 'results/research/OZLOTTO/ov1/exploratory.jsonl', 'results/research/OZLOTTO/ov1/prevailing.jsonl']) (23 and 23 files)
qa1.json and prod1.json: every part named expected to be differs
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Copy_From_PROD.bat" data QA; echo "EXIT $?"
```

```text
COPY FROM PROD (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD) into the QA tree (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA): data.
Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_114530_before_copy_from_PROD.zip
  data: 4 files of accepted results and 359 files of computed results are now PROD's.
Now the QA tree's own research job (results updater left out), under the lock held:
RESEARCH JOB - START - 2026-12-09 11:45 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 14136
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 20520 11032)
POWERBALL: results on file through draw 1264; 4 methods in the tree
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.2 s (longest 0.06 s, draw 1264); prevailing 5 tables, 0.3 s (longest 0.06 s, draw 1260).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 2.0 s (longest 0.8 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 6 draws, 0.7 s (longest 0.3 s, draw 1264).
POWERBALL: finished. Results on file through draw 1264; written: 0 forecasts, 0 scores, 0 series files, 183 report files. prevailing OV-1: lines for draws 1260 to 1264; score (numerical lower bound) 0.960123136607; reference line 40: not reached
OZLOTTO: results on file through draw 1594; 4 methods in the tree
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.3 s (longest 0.06 s, draw 1589); prevailing 5 tables, 0.3 s (longest 0.06 s, draw 1590).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.0 s (longest 0.4 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 6 draws, 0.5 s (longest 0.2 s, draw 1594).
OZLOTTO: finished. Results on file through draw 1594; written: 0 forecasts, 0 scores, 0 series files, 141 report files. prevailing OV-1: lines for draws 1590 to 1594; score (numerical lower bound) 0.962403651521; reference line 40: not reached
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_114539_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:45 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
POWERBALL: finished. Results on file through draw 1264; written: 0 forecasts, 0 scores, 0 series files, 183 report files. prevailing OV-1: lines for draws 1260 to 1264; score (numerical lower bound) 0.960123136607; reference line 40: not reached
OZLOTTO: finished. Results on file through draw 1594; written: 0 forecasts, 0 scores, 0 series files, 141 report files. prevailing OV-1: lines for draws 1590 to 1594; score (numerical lower bound) 0.962403651521; reference line 40: not reached
The job finished.
Copy finished: the QA tree's results are up to date with what it now holds.
EXIT 0
```

### Step 27

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_QA" "T\kept\qa2.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA: software 76; flags 4; installable 0; source_data 4; science 23; reports 336; settings 1; records 1; other 3; lock absent; own Python yes
SNAPSHOT KEPT: qa2.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_PROD" "T\kept\prod2.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD: software 76; flags 4; installable 0; source_data 4; science 23; reports 336; settings 1; records 1; other 3; lock absent; own Python yes
SNAPSHOT KEPT: prod2.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\qa2.json" "T\kept\prod2.json" source_data,science --expect same; echo "EXIT $?"
```

```text
source_data: same (4 and 4 files)
science: same (23 and 23 files)
qa2.json and prod2.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\qa1.json" "T\kept\qa2.json" software,flags,settings --expect same; echo "EXIT $?"
```

```text
software: same (76 and 76 files)
flags: same (4 and 4 files)
settings: same (1 and 1 files)
qa1.json and qa2.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\prod1.json" "T\kept\prod2.json" software,flags,installable,source_data,science,reports,settings,records,other --expect same; echo "EXIT $?"
```

```text
software: same (76 and 76 files)
flags: same (4 and 4 files)
installable: same (0 and 0 files)
source_data: same (4 and 4 files)
science: same (23 and 23 files)
reports: same (336 and 336 files)
settings: same (1 and 1 files)
records: same (1 and 1 files)
other: same (3 and 3 files)
prod1.json and prod2.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" no-lock "T\A3"; echo "EXIT $?"
```

```text
locks in D:\DELETE_ME\a_p_r_i_r\T047\A3: []
NO LOCK: PASS
EXIT 0
```

### Step 28

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Install.bat" QA; echo "EXIT $?"
```

```text
INSTALL from DEV (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV) into the QA tree (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA):
  replace: E_002/RECUR_MEDIAN_ALL_V1 (its results in the QA tree are made again)
  NOT INSTALLED: E_001/FULL_HISTORY_RAW_COUNTS_V1: in DEV it is flagged, but its flag is older than its files; Make_Installable.bat makes the flag.
Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_114617_before_install.zip
Installed into the QA tree: 0 infrastructure files, 1 methods.
Now the QA tree's own research job (results updater left out), under the lock held:
RESEARCH JOB - START - 2026-12-09 11:46 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 6300
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 11096 2140)
REBUILD: POWERBALL: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
POWERBALL: results on file through draw 1264; 4 methods in the tree
POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 18 calculations (forecasts, NO_FORECASTs and failures), 0.1 s. Slowest: E_002/RECUR_MEDIAN_ALL_V1 0.1 s for 18 calls (mean 0.004 s, longest 0.01 s).
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.2 s (longest 0.06 s, draw 1263); prevailing 5 tables, 0.2 s (longest 0.05 s, draw 1260).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 2.2 s (longest 1.0 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 6 draws, 0.7 s (longest 0.3 s, draw 1264).
POWERBALL: finished. Results on file through draw 1264; written: 18 forecasts, 17 scores, 2 series files, 183 report files. prevailing OV-1: lines for draws 1260 to 1264; score (numerical lower bound) 0.958032927714; reference line 40: not reached
REBUILD: OZLOTTO: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
OZLOTTO: results on file through draw 1594; 4 methods in the tree
OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 18 calculations (forecasts, NO_FORECASTs and failures), 0.1 s. Slowest: E_002/RECUR_MEDIAN_ALL_V1 0.1 s for 18 calls (mean 0.003 s, longest 0.00 s).
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.2 s (longest 0.06 s, draw 1590); prevailing 5 tables, 0.2 s (longest 0.04 s, draw 1590).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.3 s (longest 0.5 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 6 draws, 0.5 s (longest 0.2 s, draw 1594).
OZLOTTO: finished. Results on file through draw 1594; written: 18 forecasts, 17 scores, 2 series files, 141 report files. prevailing OV-1: lines for draws 1590 to 1594; score (numerical lower bound) 0.978831945980; reference line 40: not reached
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_114626_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:46 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
POWERBALL: finished. Results on file through draw 1264; written: 18 forecasts, 17 scores, 2 series files, 183 report files. prevailing OV-1: lines for draws 1260 to 1264; score (numerical lower bound) 0.958032927714; reference line 40: not reached
OZLOTTO: finished. Results on file through draw 1594; written: 18 forecasts, 17 scores, 2 series files, 141 report files. prevailing OV-1: lines for draws 1590 to 1594; score (numerical lower bound) 0.978831945980; reference line 40: not reached
REBUILT (said again): POWERBALL: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
REBUILT (said again): OZLOTTO: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
The job finished.
Install finished: the QA tree has the software and its results are up to date with it.
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" invented "T\A3\s_DEV" "T\A3\s_QA" 123; echo "EXIT $?"
```

```text
POWERBALL: invented results through draw 1267
OZLOTTO: invented results through draw 1597
INVENTED RESULTS WRITTEN
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/Run_Research.bat" --no-update; echo "EXIT $?"
```

```text
RESEARCH JOB - START - 2026-12-09 11:46 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 3068
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 22312 6276)
POWERBALL: results on file through draw 1267; 4 methods in the tree
POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 12 calculations (forecasts, NO_FORECASTs and failures), 0.1 s. Slowest: E_002/RECUR_MEAN_ALL_V1 0.0 s for 3 calls (mean 0.006 s, longest 0.01 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 3 calls (mean 0.005 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 3 calls (mean 0.004 s, longest 0.00 s); E_001/FULL_HISTORY_RAW_COUNTS_V1 0.0 s for 3 calls (mean 0.004 s, longest 0.00 s).
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 123 tables, 3.3 s (longest 0.06 s, draw 1267); prevailing 8 tables, 0.4 s (longest 0.06 s, draw 1267).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.6 s (longest 0.7 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 3 draws, 0.4 s (longest 0.3 s, draw 1267).
POWERBALL: finished. Results on file through draw 1267; written: 12 forecasts, 12 scores, 2 series files, 98 report files. prevailing OV-1: lines for draws 1260 to 1267; score (numerical lower bound) 0.940908754506; reference line 40: not reached
OZLOTTO: results on file through draw 1597; 4 methods in the tree
OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 12 calculations (forecasts, NO_FORECASTs and failures), 0.0 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.0 s for 3 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 3 calls (mean 0.004 s, longest 0.01 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 3 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_LAST8_V1 0.0 s for 3 calls (mean 0.003 s, longest 0.00 s).
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 123 tables, 3.4 s (longest 0.06 s, draw 1589); prevailing 8 tables, 0.4 s (longest 0.06 s, draw 1595).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.1 s (longest 0.4 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 3 draws, 0.3 s (longest 0.2 s, draw 1597).
OZLOTTO: finished. Results on file through draw 1597; written: 12 forecasts, 12 scores, 2 series files, 77 report files. prevailing OV-1: lines for draws 1590 to 1597; score (numerical lower bound) 0.949126361120; reference line 40: not reached
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_114646_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:46 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
POWERBALL: finished. Results on file through draw 1267; written: 12 forecasts, 12 scores, 2 series files, 98 report files. prevailing OV-1: lines for draws 1260 to 1267; score (numerical lower bound) 0.940908754506; reference line 40: not reached
OZLOTTO: finished. Results on file through draw 1597; written: 12 forecasts, 12 scores, 2 series files, 77 report files. prevailing OV-1: lines for draws 1590 to 1597; score (numerical lower bound) 0.949126361120; reference line 40: not reached
The job finished.
EXIT 0
```

### Step 29

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_QA" "T\kept\qa3.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA: software 76; flags 4; installable 0; source_data 4; science 23; reports 493; settings 1; records 1; other 3; lock absent; own Python yes
SNAPSHOT KEPT: qa3.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\qa3.json" "T\kept\prod2.json" software,source_data,science --expect differs; echo "EXIT $?"
```

```text
software: differs (1 paths, the first: ['src/methods/E_002/RECUR_MEDIAN_ALL_V1/method.py']) (76 and 76 files)
source_data: differs (4 paths, the first: ['source_data/OZLOTTO_results_master.csv', 'source_data/OZLOTTO_results_master_ledger.csv', 'source_data/POWERBALL_results_master.csv']) (4 and 4 files)
science: differs (22 paths, the first: ['results/research/OZLOTTO/SCIENCE_IDENTITY.json', 'results/research/OZLOTTO/ov1/exploratory.jsonl', 'results/research/OZLOTTO/ov1/prevailing.jsonl']) (23 and 23 files)
qa3.json and prod2.json: every part named expected to be differs
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Copy_From_PROD.bat" both QA; echo "EXIT $?"
```

```text
COPY FROM PROD (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD) into the QA tree (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA): both.
Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_114702_before_copy_from_PROD.zip
  software: the QA tree's src folder and launchers are now PROD's.
  data: 4 files of accepted results and 359 files of computed results are now PROD's.
Now the QA tree's own research job (results updater left out), under the lock held:
RESEARCH JOB - START - 2026-12-09 11:47 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 10196
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 15092 14828)
POWERBALL: results on file through draw 1264; 4 methods in the tree
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.2 s (longest 0.06 s, draw 1263); prevailing 5 tables, 0.3 s (longest 0.06 s, draw 1260).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.6 s (longest 0.7 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 6 draws, 0.7 s (longest 0.3 s, draw 1264).
POWERBALL: finished. Results on file through draw 1264; written: 0 forecasts, 0 scores, 0 series files, 183 report files. prevailing OV-1: lines for draws 1260 to 1264; score (numerical lower bound) 0.960123136607; reference line 40: not reached
OZLOTTO: results on file through draw 1594; 4 methods in the tree
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.2 s (longest 0.06 s, draw 1589); prevailing 5 tables, 0.3 s (longest 0.06 s, draw 1590).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.1 s (longest 0.4 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 6 draws, 0.5 s (longest 0.2 s, draw 1594).
OZLOTTO: finished. Results on file through draw 1594; written: 0 forecasts, 0 scores, 0 series files, 141 report files. prevailing OV-1: lines for draws 1590 to 1594; score (numerical lower bound) 0.962403651521; reference line 40: not reached
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_114712_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:47 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
POWERBALL: finished. Results on file through draw 1264; written: 0 forecasts, 0 scores, 0 series files, 183 report files. prevailing OV-1: lines for draws 1260 to 1264; score (numerical lower bound) 0.960123136607; reference line 40: not reached
OZLOTTO: finished. Results on file through draw 1594; written: 0 forecasts, 0 scores, 0 series files, 141 report files. prevailing OV-1: lines for draws 1590 to 1594; score (numerical lower bound) 0.962403651521; reference line 40: not reached
The job finished.
Copy finished: the QA tree's results are up to date with what it now holds.
EXIT 0
```

### Step 30

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_QA" "T\kept\qa4.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA: software 76; flags 4; installable 0; source_data 4; science 23; reports 336; settings 1; records 1; other 3; lock absent; own Python yes
SNAPSHOT KEPT: qa4.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_PROD" "T\kept\prod3.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD: software 76; flags 4; installable 0; source_data 4; science 23; reports 336; settings 1; records 1; other 3; lock absent; own Python yes
SNAPSHOT KEPT: prod3.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\qa4.json" "T\kept\prod3.json" software,flags,source_data,science --expect same; echo "EXIT $?"
```

```text
software: same (76 and 76 files)
flags: same (4 and 4 files)
source_data: same (4 and 4 files)
science: same (23 and 23 files)
qa4.json and prod3.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\qa3.json" "T\kept\qa4.json" settings --expect same; echo "EXIT $?"
```

```text
settings: same (1 and 1 files)
qa3.json and qa4.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\prod2.json" "T\kept\prod3.json" software,flags,installable,source_data,science,reports,settings,records,other --expect same; echo "EXIT $?"
```

```text
software: same (76 and 76 files)
flags: same (4 and 4 files)
installable: same (0 and 0 files)
source_data: same (4 and 4 files)
science: same (23 and 23 files)
reports: same (336 and 336 files)
settings: same (1 and 1 files)
records: same (1 and 1 files)
other: same (3 and 3 files)
prod2.json and prod3.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" no-lock "T\A3"; echo "EXIT $?"   [after step 30]
```

```text
locks in D:\DELETE_ME\a_p_r_i_r\T047\A3: []
NO LOCK: PASS
EXIT 0
```

### Step 31

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_DEV" "T\kept\dev0.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV: software 79; flags 4; installable 5; source_data 4; science 23; reports 77; settings 1; records 1; other 96; lock absent; own Python yes
SNAPSHOT KEPT: dev0.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\dev0.json" "T\kept\prod3.json" source_data --expect differs; echo "EXIT $?"
```

```text
source_data: differs (4 paths, the first: ['source_data/OZLOTTO_results_master.csv', 'source_data/OZLOTTO_results_master_ledger.csv', 'source_data/POWERBALL_results_master.csv']) (4 and 4 files)
dev0.json and prod3.json: every part named expected to be differs
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Copy_From_PROD.bat" data DEV; echo "EXIT $?"
```

```text
COPY FROM PROD (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD) into the DEV tree (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV): data.
Backup made of the DEV tree: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\DEV\DEV_20261209_114759_before_copy_from_PROD.zip
  data: 4 files of accepted results and 359 files of computed results are now PROD's.
Now the DEV tree's own research job (results updater left out), under the lock held:
RESEARCH JOB - START - 2026-12-09 11:48 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 19664
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 4232 19444)
REBUILD: POWERBALL: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
REBUILD: POWERBALL: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
POWERBALL: results on file through draw 1264; 4 methods in the tree
POWERBALL: processed target draw 1169 (results on file through 1264); so far 25 forecasts and 25 scores written
POWERBALL: processed target draw 1194 (results on file through 1264); so far 50 forecasts and 50 scores written
POWERBALL: processed target draw 1219 (results on file through 1264); so far 75 forecasts and 75 scores written
POWERBALL: processed target draw 1244 (results on file through 1264); so far 100 forecasts and 100 scores written
POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 139 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 121 calls (mean 0.003 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.1 s for 18 calls (mean 0.005 s, longest 0.01 s).
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.2 s (longest 0.06 s, draw 1260).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.5 s (longest 0.6 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 6 draws, 0.7 s (longest 0.3 s, draw 1264).
POWERBALL: finished. Results on file through draw 1264; written: 139 forecasts, 137 scores, 2 series files, 183 report files. prevailing OV-1: starts at draw 1265; no line yet
REBUILD: OZLOTTO: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
REBUILD: OZLOTTO: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
OZLOTTO: results on file through draw 1594; 4 methods in the tree
OZLOTTO: processed target draw 1499 (results on file through 1594); so far 25 forecasts and 25 scores written
OZLOTTO: processed target draw 1524 (results on file through 1594); so far 50 forecasts and 50 scores written
OZLOTTO: processed target draw 1549 (results on file through 1594); so far 75 forecasts and 75 scores written
OZLOTTO: processed target draw 1574 (results on file through 1594); so far 100 forecasts and 100 scores written
OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 139 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 121 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.1 s for 18 calls (mean 0.003 s, longest 0.00 s).
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.2 s (longest 0.06 s, draw 1589).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.0 s (longest 0.4 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 6 draws, 0.5 s (longest 0.2 s, draw 1594).
OZLOTTO: finished. Results on file through draw 1594; written: 139 forecasts, 137 scores, 2 series files, 141 report files. prevailing OV-1: starts at draw 1595; no line yet
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\DEV\DEV_20261209_114808_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:48 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV
POWERBALL: finished. Results on file through draw 1264; written: 139 forecasts, 137 scores, 2 series files, 183 report files. prevailing OV-1: starts at draw 1265; no line yet
OZLOTTO: finished. Results on file through draw 1594; written: 139 forecasts, 137 scores, 2 series files, 141 report files. prevailing OV-1: starts at draw 1595; no line yet
REBUILT (said again): POWERBALL: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
REBUILT (said again): POWERBALL: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
REBUILT (said again): OZLOTTO: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
REBUILT (said again): OZLOTTO: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
The job finished.
Copy finished: the DEV tree's results are up to date with what it now holds.
EXIT 0
```

### Step 32

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_DEV" "T\kept\dev1.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV: software 79; flags 4; installable 5; source_data 4; science 23; reports 336; settings 1; records 1; other 96; lock absent; own Python yes
SNAPSHOT KEPT: dev1.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_PROD" "T\kept\prod4.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD: software 76; flags 4; installable 0; source_data 4; science 23; reports 336; settings 1; records 1; other 3; lock absent; own Python yes
SNAPSHOT KEPT: prod4.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\dev1.json" "T\kept\prod4.json" source_data --expect same; echo "EXIT $?"
```

```text
source_data: same (4 and 4 files)
dev1.json and prod4.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\dev0.json" "T\kept\dev1.json" software,installable,settings,other --expect same; echo "EXIT $?"
```

```text
software: same (79 and 79 files)
installable: same (5 and 5 files)
settings: same (1 and 1 files)
other: same (96 and 96 files)
dev0.json and dev1.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\prod3.json" "T\kept\prod4.json" software,flags,installable,source_data,science,reports,settings,records,other --expect same; echo "EXIT $?"
```

```text
software: same (76 and 76 files)
flags: same (4 and 4 files)
installable: same (0 and 0 files)
source_data: same (4 and 4 files)
science: same (23 and 23 files)
reports: same (336 and 336 files)
settings: same (1 and 1 files)
records: same (1 and 1 files)
other: same (3 and 3 files)
prod3.json and prod4.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" no-lock "T\A3"; echo "EXIT $?"
```

```text
locks in D:\DELETE_ME\a_p_r_i_r\T047\A3: []
NO LOCK: PASS
EXIT 0
```

### Step 33

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" method-files "T\A3\s_DEV" E_002/RECUR_MEAN_LAST8_V1 "T\kept\mr_DEV_0.json"; echo "EXIT $?"
```

```text
POWERBALL: E_002/RECUR_MEAN_LAST8_V1: 19 forecast lines, 18 score lines; last draw on file 1264; not retired
OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: 19 forecast lines, 18 score lines; last draw on file 1594; not retired
METHOD FILES KEPT: mr_DEV_0.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" method-files "T\A3\s_QA" E_002/RECUR_MEAN_LAST8_V1 "T\kept\mr_QA_0.json"; echo "EXIT $?"
```

```text
POWERBALL: E_002/RECUR_MEAN_LAST8_V1: 19 forecast lines, 18 score lines; last draw on file 1264; not retired
OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: 19 forecast lines, 18 score lines; last draw on file 1594; not retired
METHOD FILES KEPT: mr_QA_0.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" method-files "T\A3\s_PROD" E_002/RECUR_MEAN_LAST8_V1 "T\kept\mr_PROD_0.json"; echo "EXIT $?"
```

```text
POWERBALL: E_002/RECUR_MEAN_LAST8_V1: 19 forecast lines, 18 score lines; last draw on file 1264; not retired
OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: 19 forecast lines, 18 score lines; last draw on file 1594; not retired
METHOD FILES KEPT: mr_PROD_0.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Retire.bat" E_002/RECUR_MEAN_LAST8_V1 rehearsal of a retirement; echo "EXIT $?"
```

```text
Backup made of the DEV tree: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\DEV\DEV_20261209_114905_before_retire.zip
Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_114905_before_retire.zip
Backup made of the PROD tree: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\PROD\PROD_20261209_114905_before_retire.zip
  DEV: E_002/RECUR_MEAN_LAST8_V1 is retired from POWERBALL draw 1265, OZLOTTO draw 1595. That tree's next research job drops what it had from there on and remakes the reports.
  QA: E_002/RECUR_MEAN_LAST8_V1 is retired from POWERBALL draw 1265, OZLOTTO draw 1595. That tree's next research job drops what it had from there on and remakes the reports.
  PROD: E_002/RECUR_MEAN_LAST8_V1 is retired from POWERBALL draw 1265, OZLOTTO draw 1595. That tree's next research job drops what it had from there on and remakes the reports.
Retired: E_002/RECUR_MEAN_LAST8_V1 (rehearsal of a retirement). In DEV the file I_AM_RETIRED beside the method is kept in Git: commit it. Deleting the file in a tree brings the method back there.
EXIT 0
```

### Step 34

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" method-files "T\A3\s_DEV" E_002/RECUR_MEAN_LAST8_V1 "T\kept\mr_DEV_1.json"; echo "EXIT $?"
```

```text
POWERBALL: E_002/RECUR_MEAN_LAST8_V1: 19 forecast lines, 18 score lines; last draw on file 1264; retired from draw 1265
OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: 19 forecast lines, 18 score lines; last draw on file 1594; retired from draw 1595
METHOD FILES KEPT: mr_DEV_1.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" method-files "T\A3\s_QA" E_002/RECUR_MEAN_LAST8_V1 "T\kept\mr_QA_1.json"; echo "EXIT $?"
```

```text
POWERBALL: E_002/RECUR_MEAN_LAST8_V1: 19 forecast lines, 18 score lines; last draw on file 1264; retired from draw 1265
OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: 19 forecast lines, 18 score lines; last draw on file 1594; retired from draw 1595
METHOD FILES KEPT: mr_QA_1.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" method-files "T\A3\s_PROD" E_002/RECUR_MEAN_LAST8_V1 "T\kept\mr_PROD_1.json"; echo "EXIT $?"
```

```text
POWERBALL: E_002/RECUR_MEAN_LAST8_V1: 19 forecast lines, 18 score lines; last draw on file 1264; retired from draw 1265
OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: 19 forecast lines, 18 score lines; last draw on file 1594; retired from draw 1595
METHOD FILES KEPT: mr_PROD_1.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" flagged "T\kept\mr_DEV_0.json" "T\kept\mr_DEV_1.json"; echo "EXIT $?"
```

```text
POWERBALL: last draw on file 1264; retired from draw 1265 (want 1265); forecast and score lines unchanged: yes
OZLOTTO: last draw on file 1594; retired from draw 1595 (want 1595); forecast and score lines unchanged: yes
FLAG CHECK: PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" flagged "T\kept\mr_QA_0.json" "T\kept\mr_QA_1.json"; echo "EXIT $?"
```

```text
POWERBALL: last draw on file 1264; retired from draw 1265 (want 1265); forecast and score lines unchanged: yes
OZLOTTO: last draw on file 1594; retired from draw 1595 (want 1595); forecast and score lines unchanged: yes
FLAG CHECK: PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" flagged "T\kept\mr_PROD_0.json" "T\kept\mr_PROD_1.json"; echo "EXIT $?"
```

```text
POWERBALL: last draw on file 1264; retired from draw 1265 (want 1265); forecast and score lines unchanged: yes
OZLOTTO: last draw on file 1594; retired from draw 1595 (want 1595); forecast and score lines unchanged: yes
FLAG CHECK: PASS
EXIT 0
```

### Step 35

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Run_Research.bat" --no-update; echo "EXIT $?"
```

```text
RESEARCH JOB - START - 2026-12-09 11:49 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 2620
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 7228 13760)
REBUILD: POWERBALL: E_002/RECUR_MEAN_LAST8_V1: retired from draw 1265: 1 forecasts and 0 scores for that draw or later dropped
POWERBALL: results on file through draw 1264; 4 methods in the tree
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.2 s (longest 0.06 s, draw 1263).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.5 s (longest 0.6 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 6 draws, 0.7 s (longest 0.3 s, draw 1264).
POWERBALL: finished. Results on file through draw 1264; written: 0 forecasts, 0 scores, 0 series files, 177 report files. prevailing OV-1: starts at draw 1265; no line yet
REBUILD: OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: retired from draw 1595: 1 forecasts and 0 scores for that draw or later dropped
OZLOTTO: results on file through draw 1594; 4 methods in the tree
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.2 s (longest 0.06 s, draw 1589).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.1 s (longest 0.4 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 6 draws, 0.5 s (longest 0.2 s, draw 1594).
OZLOTTO: finished. Results on file through draw 1594; written: 0 forecasts, 0 scores, 0 series files, 135 report files. prevailing OV-1: starts at draw 1595; no line yet
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\DEV\DEV_20261209_114952_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:49 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV
POWERBALL: finished. Results on file through draw 1264; written: 0 forecasts, 0 scores, 0 series files, 177 report files. prevailing OV-1: starts at draw 1265; no line yet
OZLOTTO: finished. Results on file through draw 1594; written: 0 forecasts, 0 scores, 0 series files, 135 report files. prevailing OV-1: starts at draw 1595; no line yet
REBUILT (said again): POWERBALL: E_002/RECUR_MEAN_LAST8_V1: retired from draw 1265: 1 forecasts and 0 scores for that draw or later dropped
REBUILT (said again): OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: retired from draw 1595: 1 forecasts and 0 scores for that draw or later dropped
The job finished.
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/Run_Research.bat" --no-update; echo "EXIT $?"
```

```text
RESEARCH JOB - START - 2026-12-09 11:49 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 20004
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 8352 12880)
REBUILD: POWERBALL: E_002/RECUR_MEAN_LAST8_V1: retired from draw 1265: 1 forecasts and 0 scores for that draw or later dropped
POWERBALL: results on file through draw 1264; 4 methods in the tree
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.2 s (longest 0.07 s, draw 1255); prevailing 5 tables, 0.3 s (longest 0.06 s, draw 1260).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.5 s (longest 0.6 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 6 draws, 0.7 s (longest 0.3 s, draw 1264).
POWERBALL: finished. Results on file through draw 1264; written: 0 forecasts, 0 scores, 0 series files, 177 report files. prevailing OV-1: lines for draws 1260 to 1264; score (numerical lower bound) 0.960123136607; reference line 40: not reached
REBUILD: OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: retired from draw 1595: 1 forecasts and 0 scores for that draw or later dropped
OZLOTTO: results on file through draw 1594; 4 methods in the tree
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.2 s (longest 0.06 s, draw 1589); prevailing 5 tables, 0.3 s (longest 0.06 s, draw 1590).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.0 s (longest 0.4 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 6 draws, 0.5 s (longest 0.2 s, draw 1594).
OZLOTTO: finished. Results on file through draw 1594; written: 0 forecasts, 0 scores, 0 series files, 135 report files. prevailing OV-1: lines for draws 1590 to 1594; score (numerical lower bound) 0.962403651521; reference line 40: not reached
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_115006_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:50 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
POWERBALL: finished. Results on file through draw 1264; written: 0 forecasts, 0 scores, 0 series files, 177 report files. prevailing OV-1: lines for draws 1260 to 1264; score (numerical lower bound) 0.960123136607; reference line 40: not reached
OZLOTTO: finished. Results on file through draw 1594; written: 0 forecasts, 0 scores, 0 series files, 135 report files. prevailing OV-1: lines for draws 1590 to 1594; score (numerical lower bound) 0.962403651521; reference line 40: not reached
REBUILT (said again): POWERBALL: E_002/RECUR_MEAN_LAST8_V1: retired from draw 1265: 1 forecasts and 0 scores for that draw or later dropped
REBUILT (said again): OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: retired from draw 1595: 1 forecasts and 0 scores for that draw or later dropped
The job finished.
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/Run_Research.bat" --no-update; echo "EXIT $?"
```

```text
RESEARCH JOB - START - 2026-12-09 11:50 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 14932
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 21648 21276)
REBUILD: POWERBALL: E_002/RECUR_MEAN_LAST8_V1: retired from draw 1265: 1 forecasts and 0 scores for that draw or later dropped
POWERBALL: results on file through draw 1264; 4 methods in the tree
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.2 s (longest 0.06 s, draw 1256); prevailing 5 tables, 0.3 s (longest 0.06 s, draw 1260).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.5 s (longest 0.6 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 6 draws, 0.7 s (longest 0.3 s, draw 1264).
POWERBALL: finished. Results on file through draw 1264; written: 0 forecasts, 0 scores, 0 series files, 177 report files. prevailing OV-1: lines for draws 1260 to 1264; score (numerical lower bound) 0.960123136607; reference line 40: not reached
REBUILD: OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: retired from draw 1595: 1 forecasts and 0 scores for that draw or later dropped
OZLOTTO: results on file through draw 1594; 4 methods in the tree
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.2 s (longest 0.06 s, draw 1589); prevailing 5 tables, 0.3 s (longest 0.06 s, draw 1590).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.0 s (longest 0.4 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 6 draws, 0.5 s (longest 0.2 s, draw 1594).
OZLOTTO: finished. Results on file through draw 1594; written: 0 forecasts, 0 scores, 0 series files, 135 report files. prevailing OV-1: lines for draws 1590 to 1594; score (numerical lower bound) 0.962403651521; reference line 40: not reached
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\PROD\PROD_20261209_115020_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:50 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD
POWERBALL: finished. Results on file through draw 1264; written: 0 forecasts, 0 scores, 0 series files, 177 report files. prevailing OV-1: lines for draws 1260 to 1264; score (numerical lower bound) 0.960123136607; reference line 40: not reached
OZLOTTO: finished. Results on file through draw 1594; written: 0 forecasts, 0 scores, 0 series files, 135 report files. prevailing OV-1: lines for draws 1590 to 1594; score (numerical lower bound) 0.962403651521; reference line 40: not reached
REBUILT (said again): POWERBALL: E_002/RECUR_MEAN_LAST8_V1: retired from draw 1265: 1 forecasts and 0 scores for that draw or later dropped
REBUILT (said again): OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: retired from draw 1595: 1 forecasts and 0 scores for that draw or later dropped
The job finished.
EXIT 0
```

### Step 36

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" method-files "T\A3\s_DEV" E_002/RECUR_MEAN_LAST8_V1 "T\kept\mr_DEV_2.json"; echo "EXIT $?"
```

```text
POWERBALL: E_002/RECUR_MEAN_LAST8_V1: 18 forecast lines, 18 score lines; last draw on file 1264; retired from draw 1265
OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: 18 forecast lines, 18 score lines; last draw on file 1594; retired from draw 1595
METHOD FILES KEPT: mr_DEV_2.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" retired "T\kept\mr_DEV_1.json" "T\kept\mr_DEV_2.json" 1; echo "EXIT $?"
```

```text
POWERBALL: forecast lines 19 -> 18 (want 18, the first lines as they were); score lines 18 -> 18 (want them as they were); retired from draw 1265
OZLOTTO: forecast lines 19 -> 18 (want 18, the first lines as they were); score lines 18 -> 18 (want them as they were); retired from draw 1595
RETIREMENT CHECK: PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" method-files "T\A3\s_QA" E_002/RECUR_MEAN_LAST8_V1 "T\kept\mr_QA_2.json"; echo "EXIT $?"
```

```text
POWERBALL: E_002/RECUR_MEAN_LAST8_V1: 18 forecast lines, 18 score lines; last draw on file 1264; retired from draw 1265
OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: 18 forecast lines, 18 score lines; last draw on file 1594; retired from draw 1595
METHOD FILES KEPT: mr_QA_2.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" retired "T\kept\mr_QA_1.json" "T\kept\mr_QA_2.json" 1; echo "EXIT $?"
```

```text
POWERBALL: forecast lines 19 -> 18 (want 18, the first lines as they were); score lines 18 -> 18 (want them as they were); retired from draw 1265
OZLOTTO: forecast lines 19 -> 18 (want 18, the first lines as they were); score lines 18 -> 18 (want them as they were); retired from draw 1595
RETIREMENT CHECK: PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" method-files "T\A3\s_PROD" E_002/RECUR_MEAN_LAST8_V1 "T\kept\mr_PROD_2.json"; echo "EXIT $?"
```

```text
POWERBALL: E_002/RECUR_MEAN_LAST8_V1: 18 forecast lines, 18 score lines; last draw on file 1264; retired from draw 1265
OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: 18 forecast lines, 18 score lines; last draw on file 1594; retired from draw 1595
METHOD FILES KEPT: mr_PROD_2.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" retired "T\kept\mr_PROD_1.json" "T\kept\mr_PROD_2.json" 1; echo "EXIT $?"
```

```text
POWERBALL: forecast lines 19 -> 18 (want 18, the first lines as they were); score lines 18 -> 18 (want them as they were); retired from draw 1265
OZLOTTO: forecast lines 19 -> 18 (want 18, the first lines as they were); score lines 18 -> 18 (want them as they were); retired from draw 1595
RETIREMENT CHECK: PASS
EXIT 0
```

### Step 37

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" invented "T\A3\s_DEV" "T\A3\s_PROD" 121; echo "EXIT $?"
```

```text
POWERBALL: invented results through draw 1265
OZLOTTO: invented results through draw 1595
INVENTED RESULTS WRITTEN
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/Run_Research.bat" --no-update; echo "EXIT $?"
```

```text
RESEARCH JOB - START - 2026-12-09 11:51 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 11652
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 20280 19696)
POWERBALL: results on file through draw 1265; 4 methods in the tree
POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 3 calculations (forecasts, NO_FORECASTs and failures), 0.0 s. Slowest: E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 1 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 1 calls (mean 0.004 s, longest 0.00 s); E_001/FULL_HISTORY_RAW_COUNTS_V1 0.0 s for 1 calls (mean 0.004 s, longest 0.00 s).
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 121 tables, 3.2 s (longest 0.06 s, draw 1264); prevailing 6 tables, 0.3 s (longest 0.06 s, draw 1260).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.5 s (longest 0.6 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.3 s (longest 0.3 s, draw 1265).
POWERBALL: finished. Results on file through draw 1265; written: 3 forecasts, 3 scores, 2 series files, 40 report files. prevailing OV-1: lines for draws 1260 to 1265; score (numerical lower bound) 0.950385021707; reference line 40: not reached
OZLOTTO: results on file through draw 1595; 4 methods in the tree
OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 3 calculations (forecasts, NO_FORECASTs and failures), 0.0 s. Slowest: E_002/RECUR_MEDIAN_ALL_V1 0.0 s for 1 calls (mean 0.004 s, longest 0.00 s); E_001/FULL_HISTORY_RAW_COUNTS_V1 0.0 s for 1 calls (mean 0.004 s, longest 0.00 s); E_002/RECUR_MEAN_ALL_V1 0.0 s for 1 calls (mean 0.003 s, longest 0.00 s).
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 121 tables, 3.2 s (longest 0.06 s, draw 1589); prevailing 6 tables, 0.3 s (longest 0.06 s, draw 1590).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.0 s (longest 0.4 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 1 draws, 0.2 s (longest 0.2 s, draw 1595).
OZLOTTO: finished. Results on file through draw 1595; written: 3 forecasts, 3 scores, 2 series files, 33 report files. prevailing OV-1: lines for draws 1590 to 1595; score (numerical lower bound) 0.959308235946; reference line 40: not reached
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\PROD\PROD_20261209_115113_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:51 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD
POWERBALL: finished. Results on file through draw 1265; written: 3 forecasts, 3 scores, 2 series files, 40 report files. prevailing OV-1: lines for draws 1260 to 1265; score (numerical lower bound) 0.950385021707; reference line 40: not reached
OZLOTTO: finished. Results on file through draw 1595; written: 3 forecasts, 3 scores, 2 series files, 33 report files. prevailing OV-1: lines for draws 1590 to 1595; score (numerical lower bound) 0.959308235946; reference line 40: not reached
The job finished.
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" method-files "T\A3\s_PROD" E_002/RECUR_MEAN_LAST8_V1 "T\kept\mr_PROD_3.json"; echo "EXIT $?"
```

```text
POWERBALL: E_002/RECUR_MEAN_LAST8_V1: 18 forecast lines, 18 score lines; last draw on file 1265; retired from draw 1265
OZLOTTO: E_002/RECUR_MEAN_LAST8_V1: 18 forecast lines, 18 score lines; last draw on file 1595; retired from draw 1595
METHOD FILES KEPT: mr_PROD_3.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" retired "T\kept\mr_PROD_2.json" "T\kept\mr_PROD_3.json" 0; echo "EXIT $?"
```

```text
POWERBALL: forecast lines 18 -> 18 (want 18, the first lines as they were); score lines 18 -> 18 (want them as they were); retired from draw 1265
OZLOTTO: forecast lines 18 -> 18 (want 18, the first lines as they were); score lines 18 -> 18 (want them as they were); retired from draw 1595
RETIREMENT CHECK: PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_PROD" "T\kept\prodJ.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD: software 76; flags 5; installable 0; source_data 4; science 23; reports 391; settings 1; records 1; other 3; lock absent; own Python yes
SNAPSHOT KEPT: prodJ.json
EXIT 0
```

### Step 38

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/Backup.bat"; echo "EXIT $?"
```

```text
Backup made of the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_115135_on_demand.zip
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" newest "T\A3\backups\QA" _on_demand.zip > "D:/DELETE_ME/a_p_r_i_r/T047/kept/qa_backup.txt"; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T047/kept/qa_backup.txt"
```

```text
EXIT 0
QA_20261209_115135_on_demand.zip
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_QA" "T\kept\qaB.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA: software 76; flags 5; installable 0; source_data 4; science 23; reports 336; settings 1; records 1; other 3; lock absent; own Python yes
SNAPSHOT KEPT: qaB.json
EXIT 0
```

### Step 39 (the fault planted on purpose)

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" cut-ledger "T\A3\s_QA" POWERBALL; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA\source_data\POWERBALL_results_master_ledger.csv: 520 bytes, SHA-256 74d7a2ad3bce... -> 348 bytes, SHA-256 aec4c733f355... (the last line cut to its first half, its line end gone)
LEDGER CUT SHORT
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" pairs "T\A3\s_QA" --fault POWERBALL; echo "EXIT $?"
```

```text
POWERBALL: its ledger's last line is at fault: it does not end with a complete line (its last line is cut short, or lacks its line ending)
OZLOTTO: accepted (version 1, draws 1474 to 1594, 121 draws, SHA-256 7d369973e21f...)
expected: POWERBALL at fault, the other accepted
PAIRS: AS EXPECTED
EXIT 0
```

### Step 40

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/Backup.bat"; echo "EXIT $?"
```

```text
Backup made of the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_115202_on_demand.zip
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Copy_From_PROD.bat" data QA; echo "EXIT $?"
```

```text
COPY FROM PROD (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD) into the QA tree (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA): data.
Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_115207_before_copy_from_PROD.zip
  data: 4 files of accepted results and 414 files of computed results are now PROD's.
Now the QA tree's own research job (results updater left out), under the lock held:
RESEARCH JOB - START - 2026-12-09 11:52 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 19416
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 22100 20004)
POWERBALL: results on file through draw 1265; 4 methods in the tree
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 121 tables, 3.2 s (longest 0.07 s, draw 1259); prevailing 6 tables, 0.3 s (longest 0.06 s, draw 1260).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.5 s (longest 0.7 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 7 draws, 0.8 s (longest 0.3 s, draw 1265).
POWERBALL: finished. Results on file through draw 1265; written: 0 forecasts, 0 scores, 0 series files, 214 report files. prevailing OV-1: lines for draws 1260 to 1265; score (numerical lower bound) 0.950385021707; reference line 40: not reached
OZLOTTO: results on file through draw 1595; 4 methods in the tree
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 121 tables, 3.3 s (longest 0.06 s, draw 1589); prevailing 6 tables, 0.3 s (longest 0.06 s, draw 1590).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.1 s (longest 0.4 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 7 draws, 0.5 s (longest 0.2 s, draw 1595).
OZLOTTO: finished. Results on file through draw 1595; written: 0 forecasts, 0 scores, 0 series files, 165 report files. prevailing OV-1: lines for draws 1590 to 1595; score (numerical lower bound) 0.959308235946; reference line 40: not reached
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_115216_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:52 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
POWERBALL: finished. Results on file through draw 1265; written: 0 forecasts, 0 scores, 0 series files, 214 report files. prevailing OV-1: lines for draws 1260 to 1265; score (numerical lower bound) 0.950385021707; reference line 40: not reached
OZLOTTO: finished. Results on file through draw 1595; written: 0 forecasts, 0 scores, 0 series files, 165 report files. prevailing OV-1: lines for draws 1590 to 1595; score (numerical lower bound) 0.959308235946; reference line 40: not reached
The job finished.
Copy finished: the QA tree's results are up to date with what it now holds.
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" pairs "T\A3\s_QA"; echo "EXIT $?"
```

```text
POWERBALL: accepted (version 1, draws 1144 to 1265, 122 draws, SHA-256 36b9829201b8...)
OZLOTTO: accepted (version 1, draws 1474 to 1595, 122 draws, SHA-256 98fba1ee3ed6...)
expected: both accepted
PAIRS: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_QA" "T\kept\qaF.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA: software 76; flags 5; installable 0; source_data 4; science 23; reports 391; settings 1; records 1; other 3; lock absent; own Python yes
SNAPSHOT KEPT: qaF.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\qaF.json" "T\kept\prodJ.json" source_data,science --expect same; echo "EXIT $?"
```

```text
source_data: same (4 and 4 files)
science: same (23 and 23 files)
qaF.json and prodJ.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_PROD" "T\kept\prod5.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD: software 76; flags 5; installable 0; source_data 4; science 23; reports 391; settings 1; records 1; other 3; lock absent; own Python yes
SNAPSHOT KEPT: prod5.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\prodJ.json" "T\kept\prod5.json" software,flags,installable,source_data,science,reports,settings,records,other --expect same; echo "EXIT $?"
```

```text
software: same (76 and 76 files)
flags: same (5 and 5 files)
installable: same (0 and 0 files)
source_data: same (4 and 4 files)
science: same (23 and 23 files)
reports: same (391 and 391 files)
settings: same (1 and 1 files)
records: same (1 and 1 files)
other: same (3 and 3 files)
prodJ.json and prod5.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" no-lock "T\A3"; echo "EXIT $?"
```

```text
locks in D:\DELETE_ME\a_p_r_i_r\T047\A3: []
NO LOCK: PASS
EXIT 0
```

### Step 41

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Restore.bat" QA "$(tr -d '\r\n' < "D:/DELETE_ME/a_p_r_i_r/T047/kept/qa_backup.txt")"; echo "EXIT $?"
```

```text
RESTORE the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA from D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_115135_on_demand.zip:
Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_115255_before_restore.zip
  unpacked: 449 files into a fresh folder.
  the tree as it was is kept at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA_set_aside_20261209_115255. Nothing can run in it; delete it by hand when it is no longer wanted.
Restored: the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA is now as the backup holds it. It has no Python environment: in that folder run create_venv.bat, then install_upgrade_dependencies_into_venv.bat, then Run_Research.bat --no-update.
EXIT 0
```

### Step 42

```text
ls "D:/DELETE_ME/a_p_r_i_r/T047/A3"; echo "EXIT $?"
```

```text
backups
s_DEV
s_PROD
s_QA
s_QA_set_aside_20261209_115255
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" settings "T\A3\s_QA" QA; echo "EXIT $?"
```

```text
role = QA
[DEV] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV
[DEV] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\DEV
[QA] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
[QA] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA
[PROD] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD
[PROD] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\PROD
every path above lies under D:\DELETE_ME
SETTINGS CHECK: PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_QA" "T\kept\qaR.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA: software 76; flags 5; installable 0; source_data 4; science 23; reports 336; settings 1; records 1; other 3; lock absent; own Python no
SNAPSHOT KEPT: qaR.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\qaB.json" "T\kept\qaR.json" software,flags,installable,source_data,science,reports,settings,records,other --expect same; echo "EXIT $?"
```

```text
software: same (76 and 76 files)
flags: same (5 and 5 files)
installable: same (0 and 0 files)
source_data: same (4 and 4 files)
science: same (23 and 23 files)
reports: same (336 and 336 files)
settings: same (1 and 1 files)
records: same (1 and 1 files)
other: same (3 and 3 files)
qaB.json and qaR.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

### Step 43 (the refusal planted on purpose; the refusal is this step's PASS)

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "$(ls -d D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA_set_aside_*)/Run_Research.bat" --no-update; echo "EXIT $?"
```

```text
REFUSED: D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA_set_aside_20261209_115255\ENVIRONMENT.ini [environment] role: the file says QA, but the folder it lies in is named "s_QA_set_aside_20261209_115255", which does not end with QA. This folder is not the tree its file says: nothing is done here. (A tree that was copied or renamed, or a settings file from another tree, is refused.)
EXIT 2
```

### Step 44 (long)

```text
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/create_venv.bat" > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_restored_1.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_restored_1.txt"
```

```text
EXIT 0
Attempting to activate Python Virtual environment ...
Python Virtual environment is active.
```

```text
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/install_upgrade_dependencies_into_venv.bat" INSTALL > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_restored_2.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_restored_2.txt"
```

```text
EXIT 0
[DEPS] Generated environment snapshot: transitory_data\dependency_snapshots\environment_21966_18973.txt
[DEPS] SUCCESS. All direct requirements installed; research compatibility tests remain required.
```

```text
grep -n -i -E "warn|error" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_restored_1.txt" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_restored_2.txt"; rc=$?; if [ "$rc" -eq 1 ]; then echo "no line with warn or error"; rc=0; fi; echo "EXIT $rc"
```

```text
D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_QA_restored_2.txt:472:[DEPS] WARNING: package versions changed. Re-run compatibility checks before research.
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA\.venv\Scripts\python.exe" -I -B "INBOX\TASK_T047_gate.py" packages "T\A3\s_QA"; echo "EXIT $?"
```

```text
Python 3.15.2 at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA\.venv
distributions: 88; SHA-256 of their sorted name==version list 662b262156c23c44038dce0ce5bd532339adf0f621ead760a3a4545a77c02554
numpy 2.5.5; scipy 1.18.1; pandas 3.1.2; xlsxwriter 3.3.5; psutil 7.2.2; pywin32 312
the environment script's package list: environment_21966_18973.txt, SHA-256 a301da34d12166922d1f6870a791bd158167dc8c7434ed993788ac4eaf49ad44
ENVIRONMENT RECORDED
EXIT 0
```

### Step 45

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_QA/Run_Research.bat" --no-update; echo "EXIT $?"
```

```text
RESEARCH JOB - START - 2026-12-09 11:55 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 12752
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 3184 15948)
POWERBALL: results on file through draw 1264; 4 methods in the tree
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.2 s (longest 0.06 s, draw 1260); prevailing 5 tables, 0.3 s (longest 0.06 s, draw 1260).
POWERBALL: finished. Results on file through draw 1264; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: lines for draws 1260 to 1264; score (numerical lower bound) 0.960123136607; reference line 40: not reached
OZLOTTO: results on file through draw 1594; 4 methods in the tree
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 120 tables, 3.2 s (longest 0.06 s, draw 1589); prevailing 5 tables, 0.3 s (longest 0.06 s, draw 1590).
OZLOTTO: finished. Results on file through draw 1594; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: lines for draws 1590 to 1594; score (numerical lower bound) 0.962403651521; reference line 40: not reached
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA\QA_20261209_115559_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:55 - the QA tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
POWERBALL: finished. Results on file through draw 1264; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: lines for draws 1260 to 1264; score (numerical lower bound) 0.960123136607; reference line 40: not reached
OZLOTTO: finished. Results on file through draw 1594; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: lines for draws 1590 to 1594; score (numerical lower bound) 0.962403651521; reference line 40: not reached
The job finished.
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" pairs "T\A3\s_QA"; echo "EXIT $?"
```

```text
POWERBALL: accepted (version 1, draws 1144 to 1264, 121 draws, SHA-256 3f6d76921d39...)
OZLOTTO: accepted (version 1, draws 1474 to 1594, 121 draws, SHA-256 7d369973e21f...)
expected: both accepted
PAIRS: AS EXPECTED
EXIT 0
```

### Step 46 (the fault planted on purpose)

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_DEV" "T\kept\dev2.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV: software 79; flags 5; installable 5; source_data 4; science 23; reports 336; settings 1; records 1; other 96; lock absent; own Python yes
SNAPSHOT KEPT: dev2.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" cut-ledger "T\A3\s_DEV" OZLOTTO; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV\source_data\OZLOTTO_results_master_ledger.csv: 518 bytes, SHA-256 bde0c7017a73... -> 347 bytes, SHA-256 f3df64df5631... (the last line cut to its first half, its line end gone)
LEDGER CUT SHORT
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" pairs "T\A3\s_DEV" --fault OZLOTTO; echo "EXIT $?"
```

```text
POWERBALL: accepted (version 1, draws 1144 to 1264, 121 draws, SHA-256 3f6d76921d39...)
OZLOTTO: its ledger's last line is at fault: it does not end with a complete line (its last line is cut short, or lacks its line ending)
expected: OZLOTTO at fault, the other accepted
PAIRS: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Backup.bat"; echo "EXIT $?"
```

```text
Backup made of the DEV tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\DEV\DEV_20261209_115625_on_demand.zip
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Copy_From_PROD.bat" data DEV; echo "EXIT $?"
```

```text
COPY FROM PROD (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD) into the DEV tree (D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV): data.
Backup made of the DEV tree: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\DEV\DEV_20261209_115630_before_copy_from_PROD.zip
  data: 4 files of accepted results and 414 files of computed results are now PROD's.
Now the DEV tree's own research job (results updater left out), under the lock held:
RESEARCH JOB - START - 2026-12-09 11:56 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 3180
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 3948 19076)
REBUILD: POWERBALL: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
REBUILD: POWERBALL: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
POWERBALL: results on file through draw 1265; 4 methods in the tree
POWERBALL: processed target draw 1169 (results on file through 1265); so far 25 forecasts and 25 scores written
POWERBALL: processed target draw 1194 (results on file through 1265); so far 50 forecasts and 50 scores written
POWERBALL: processed target draw 1219 (results on file through 1265); so far 75 forecasts and 75 scores written
POWERBALL: processed target draw 1244 (results on file through 1265); so far 100 forecasts and 100 scores written
POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 141 calculations (forecasts, NO_FORECASTs and failures), 0.4 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 122 calls (mean 0.003 s, longest 0.01 s); E_002/RECUR_MEDIAN_ALL_V1 0.1 s for 19 calls (mean 0.005 s, longest 0.01 s).
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 121 tables, 3.2 s (longest 0.06 s, draw 1264); prevailing 1 tables, 0.0 s (longest 0.03 s, draw 1265).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 2.0 s (longest 0.9 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 7 draws, 0.8 s (longest 0.3 s, draw 1265).
POWERBALL: finished. Results on file through draw 1265; written: 141 forecasts, 139 scores, 2 series files, 214 report files. prevailing OV-1: lines for draws 1265 to 1265; score (numerical lower bound) 0.991324680052; reference line 40: not reached
REBUILD: OZLOTTO: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
REBUILD: OZLOTTO: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
OZLOTTO: results on file through draw 1595; 4 methods in the tree
OZLOTTO: processed target draw 1499 (results on file through 1595); so far 25 forecasts and 25 scores written
OZLOTTO: processed target draw 1524 (results on file through 1595); so far 50 forecasts and 50 scores written
OZLOTTO: processed target draw 1549 (results on file through 1595); so far 75 forecasts and 75 scores written
OZLOTTO: processed target draw 1574 (results on file through 1595); so far 100 forecasts and 100 scores written
OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 141 calculations (forecasts, NO_FORECASTs and failures), 0.3 s. Slowest: E_001/FULL_HISTORY_RAW_COUNTS_V1 0.3 s for 122 calls (mean 0.002 s, longest 0.00 s); E_002/RECUR_MEDIAN_ALL_V1 0.1 s for 19 calls (mean 0.003 s, longest 0.00 s).
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 121 tables, 3.3 s (longest 0.06 s, draw 1589); prevailing 1 tables, 0.0 s (longest 0.03 s, draw 1595).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 1.3 s (longest 0.5 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 7 draws, 0.5 s (longest 0.2 s, draw 1595).
OZLOTTO: finished. Results on file through draw 1595; written: 141 forecasts, 139 scores, 2 series files, 165 report files. prevailing OV-1: lines for draws 1595 to 1595; score (numerical lower bound) 0.991322222615; reference line 40: not reached
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\DEV\DEV_20261209_115640_after_job.zip
RESEARCH JOB - END - 2026-12-09 11:56 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV
POWERBALL: finished. Results on file through draw 1265; written: 141 forecasts, 139 scores, 2 series files, 214 report files. prevailing OV-1: lines for draws 1265 to 1265; score (numerical lower bound) 0.991324680052; reference line 40: not reached
OZLOTTO: finished. Results on file through draw 1595; written: 141 forecasts, 139 scores, 2 series files, 165 report files. prevailing OV-1: lines for draws 1595 to 1595; score (numerical lower bound) 0.991322222615; reference line 40: not reached
REBUILT (said again): POWERBALL: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
REBUILT (said again): POWERBALL: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
REBUILT (said again): OZLOTTO: E_001/FULL_HISTORY_RAW_COUNTS_V1: its stored results were made by other files than the method has now
REBUILT (said again): OZLOTTO: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now
The job finished.
Copy finished: the DEV tree's results are up to date with what it now holds.
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" pairs "T\A3\s_DEV"; echo "EXIT $?"
```

```text
POWERBALL: accepted (version 1, draws 1144 to 1265, 122 draws, SHA-256 36b9829201b8...)
OZLOTTO: accepted (version 1, draws 1474 to 1595, 122 draws, SHA-256 98fba1ee3ed6...)
expected: both accepted
PAIRS: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_DEV" "T\kept\dev3.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV: software 79; flags 5; installable 5; source_data 4; science 23; reports 391; settings 1; records 1; other 96; lock absent; own Python yes
SNAPSHOT KEPT: dev3.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\dev2.json" "T\kept\dev3.json" software,installable,settings,other --expect same; echo "EXIT $?"
```

```text
software: same (79 and 79 files)
installable: same (5 and 5 files)
settings: same (1 and 1 files)
other: same (96 and 96 files)
dev2.json and dev3.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\dev3.json" "T\kept\prodJ.json" source_data --expect same; echo "EXIT $?"
```

```text
source_data: same (4 and 4 files)
dev3.json and prodJ.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_PROD" "T\kept\prod6.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD: software 76; flags 5; installable 0; source_data 4; science 23; reports 391; settings 1; records 1; other 3; lock absent; own Python yes
SNAPSHOT KEPT: prod6.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\prodJ.json" "T\kept\prod6.json" software,flags,installable,source_data,science,reports,settings,records,other --expect same; echo "EXIT $?"
```

```text
software: same (76 and 76 files)
flags: same (5 and 5 files)
installable: same (0 and 0 files)
source_data: same (4 and 4 files)
science: same (23 and 23 files)
reports: same (391 and 391 files)
settings: same (1 and 1 files)
records: same (1 and 1 files)
other: same (3 and 3 files)
prodJ.json and prod6.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" no-lock "T\A3"; echo "EXIT $?"
```

```text
locks in D:\DELETE_ME\a_p_r_i_r\T047\A3: []
NO LOCK: PASS
EXIT 0
```

### Step 47 (the fault planted on purpose)

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" cut-ledger "T\A3\s_PROD" POWERBALL; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD\source_data\POWERBALL_results_master_ledger.csv: 520 bytes, SHA-256 3701b03722f7... -> 348 bytes, SHA-256 964be5f05dbf... (the last line cut to its first half, its line end gone)
LEDGER CUT SHORT
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" pairs "T\A3\s_PROD" --fault POWERBALL; echo "EXIT $?"
```

```text
POWERBALL: its ledger's last line is at fault: it does not end with a complete line (its last line is cut short, or lacks its line ending)
OZLOTTO: accepted (version 1, draws 1474 to 1595, 122 draws, SHA-256 98fba1ee3ed6...)
expected: POWERBALL at fault, the other accepted
PAIRS: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/Backup.bat"; echo "EXIT $?"
```

```text
Backup made of the PROD tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\PROD\PROD_20261209_115732_on_demand.zip
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" newest "T\A3\backups\PROD" _after_job.zip > "D:/DELETE_ME/a_p_r_i_r/T047/kept/prod_backup.txt"; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T047/kept/prod_backup.txt"
```

```text
EXIT 0
PROD_20261209_115113_after_job.zip
```

That is the name the job of step 37 printed.

### Step 48

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Restore.bat" PROD "$(tr -d '\r\n' < "D:/DELETE_ME/a_p_r_i_r/T047/kept/prod_backup.txt")"; echo "EXIT $?"
```

```text
RESTORE the PROD tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD from D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\PROD\PROD_20261209_115113_after_job.zip:
Backup made of the PROD tree: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\PROD\PROD_20261209_115743_before_restore.zip
  unpacked: 504 files into a fresh folder.
  the tree as it was is kept at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD_set_aside_20261209_115743. Nothing can run in it; delete it by hand when it is no longer wanted.
Restored: the PROD tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD is now as the backup holds it. It has no Python environment: in that folder run create_venv.bat, then install_upgrade_dependencies_into_venv.bat, then Run_Research.bat --no-update.
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" settings "T\A3\s_PROD" PROD; echo "EXIT $?"
```

```text
role = PROD
[DEV] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV
[DEV] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\DEV
[QA] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_QA
[QA] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\QA
[PROD] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD
[PROD] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\PROD
every path above lies under D:\DELETE_ME
SETTINGS CHECK: PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" snapshot "T\A3\s_PROD" "T\kept\prodR.json"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD: software 76; flags 5; installable 0; source_data 4; science 23; reports 391; settings 1; records 1; other 3; lock absent; own Python no
SNAPSHOT KEPT: prodR.json
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" compare "T\kept\prodJ.json" "T\kept\prodR.json" software,flags,installable,source_data,science,reports,settings,records,other --expect same; echo "EXIT $?"
```

```text
software: same (76 and 76 files)
flags: same (5 and 5 files)
installable: same (0 and 0 files)
source_data: same (4 and 4 files)
science: same (23 and 23 files)
reports: same (391 and 391 files)
settings: same (1 and 1 files)
records: same (1 and 1 files)
other: same (3 and 3 files)
prodJ.json and prodR.json: every part named expected to be same
COMPARE: AS EXPECTED
EXIT 0
```

### Step 49 (long)

```text
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/create_venv.bat" > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_restored_1.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_restored_1.txt"
```

```text
EXIT 0
Attempting to activate Python Virtual environment ...
Python Virtual environment is active.
```

```text
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/install_upgrade_dependencies_into_venv.bat" INSTALL > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_restored_2.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_restored_2.txt"
```

```text
EXIT 0
[DEPS] Generated environment snapshot: transitory_data\dependency_snapshots\environment_22873_25142.txt
[DEPS] SUCCESS. All direct requirements installed; research compatibility tests remain required.
```

```text
grep -n -i -E "warn|error" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_restored_1.txt" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_restored_2.txt"; rc=$?; if [ "$rc" -eq 1 ]; then echo "no line with warn or error"; rc=0; fi; echo "EXIT $rc"
```

```text
D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_A3_PROD_restored_2.txt:472:[DEPS] WARNING: package versions changed. Re-run compatibility checks before research.
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD\.venv\Scripts\python.exe" -I -B "INBOX\TASK_T047_gate.py" packages "T\A3\s_PROD"; echo "EXIT $?"
```

```text
Python 3.15.2 at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD\.venv
distributions: 88; SHA-256 of their sorted name==version list 662b262156c23c44038dce0ce5bd532339adf0f621ead760a3a4545a77c02554
numpy 2.5.5; scipy 1.18.1; pandas 3.1.2; xlsxwriter 3.3.5; psutil 7.2.2; pywin32 312
the environment script's package list: environment_22873_25142.txt, SHA-256 8ba3bee1041c9e3fd015bc00689ed2d25e9a3cdb290b3ae0f6cf74e79551c29c
ENVIRONMENT RECORDED
EXIT 0
```

### Step 50

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_PROD/Run_Research.bat" --no-update; echo "EXIT $?"
```

```text
RESEARCH JOB - START - 2026-12-09 12:00 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
WORKERS: 2 (the default: ENVIRONMENT.ini names none); spread = auto (the default: ENVIRONMENT.ini names none); job process 3960
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 2 workers on 2 physical cores: cores 0 6; per cache group 1 0 1 0; no die records; the split by die is UNVERIFIED
APPLIED: 2 of 2 workers VERIFIED on their planned cores (processes 10752 13772)
POWERBALL: results on file through draw 1265; 4 methods in the tree
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 121 tables, 3.1 s (longest 0.06 s, draw 1260); prevailing 6 tables, 0.3 s (longest 0.06 s, draw 1260).
POWERBALL: finished. Results on file through draw 1265; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: lines for draws 1260 to 1265; score (numerical lower bound) 0.950385021707; reference line 40: not reached
OZLOTTO: results on file through draw 1595; 4 methods in the tree
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 121 tables, 3.1 s (longest 0.06 s, draw 1589); prevailing 6 tables, 0.3 s (longest 0.06 s, draw 1590).
OZLOTTO: finished. Results on file through draw 1595; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: lines for draws 1590 to 1595; score (numerical lower bound) 0.959308235946; reference line 40: not reached
Backup made: D:\DELETE_ME\a_p_r_i_r\T047\A3\backups\PROD\PROD_20261209_120030_after_job.zip
RESEARCH JOB - END - 2026-12-09 12:00 - the PROD tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_PROD
POWERBALL: finished. Results on file through draw 1265; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: lines for draws 1260 to 1265; score (numerical lower bound) 0.950385021707; reference line 40: not reached
OZLOTTO: finished. Results on file through draw 1595; written: 0 forecasts, 0 scores, 0 series files, 0 report files. prevailing OV-1: lines for draws 1590 to 1595; score (numerical lower bound) 0.959308235946; reference line 40: not reached
The job finished.
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" pairs "T\A3\s_PROD"; echo "EXIT $?"
```

```text
POWERBALL: accepted (version 1, draws 1144 to 1265, 122 draws, SHA-256 36b9829201b8...)
OZLOTTO: accepted (version 1, draws 1474 to 1595, 122 draws, SHA-256 98fba1ee3ed6...)
expected: both accepted
PAIRS: AS EXPECTED
EXIT 0
```

### Step 51

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV/Who_Uses.bat" _shared/recurrence_gaps_v1.py; echo "EXIT $?"
```

```text
E_002/RECUR_MEAN_ALL_V1    uses _shared/recurrence_gaps_v1.py
E_002/RECUR_MEAN_LAST8_V1    uses _shared/recurrence_gaps_v1.py
E_002/RECUR_MEDIAN_ALL_V1    uses _shared/recurrence_gaps_v1.py
3 of 4 methods use "_shared/recurrence_gaps_v1.py". A change to a helper changes the fingerprint of every method that uses it: each is rebuilt.
EXIT 0
```

### Step 52

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047/A3/s_DEV" && TMPSET "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV\.venv\Scripts\python.exe" -I -B "D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV\method_template\diagnose.py" E_002/RECUR_MEAN_ALL_V1; echo "EXIT $?"
```

```text
METHOD TEMPLATE DIAGNOSTIC - START - E_002/RECUR_MEAN_ALL_V1 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T047\A3\s_DEV; Python 3.15.2. Invented draws only; nothing is written to DEV; the updater never runs.
Working in a temporary folder, removed at the end: D:\DELETE_ME\a_p_r_i_r\T047\tmp\method_check_h0823jp4
E_002/RECUR_MEAN_ALL_V1: 6 declared files, no mark of the demonstration; outside helpers _shared.recurrence_gaps_v1
E_002/RECUR_MEAN_ALL_V1: scope: the current common interface (scores for every number, an optional probability vector, the UNORDERED_SET view, deterministic) in POWERBALL, OZLOTTO; its science and any other capability are not checked here
POWERBALL E_002/RECUR_MEAN_ALL_V1 target 1248 (minimum 104): FORECAST; compute -> readout -> verify; probability {'MAIN': 'NONE', 'POWERBALL': 'NONE'}
POWERBALL E_002/RECUR_MEAN_ALL_V1: the same when asked again and when later draws change; one score altered: verify() refused
POWERBALL E_002/RECUR_MEAN_ALL_V1 target 1247, one draw short of its minimum: NO_FORECAST INSUFFICIENT_HISTORY (reported, not judged: its specification decides)
OZLOTTO E_002/RECUR_MEAN_ALL_V1 target 1578 (minimum 104): FORECAST; compute -> readout -> verify; probability {'MAIN': 'NONE'}
OZLOTTO E_002/RECUR_MEAN_ALL_V1: the same when asked again and when later draws change; one score altered: verify() refused
OZLOTTO E_002/RECUR_MEAN_ALL_V1 target 1577, one draw short of its minimum: NO_FORECAST INSUFFICIENT_HISTORY (reported, not judged: its specification decides)
METHOD TEMPLATE DIAGNOSTIC - END - E_002/RECUR_MEAN_ALL_V1: INTERFACE CHECK PASS (not a proof of the science).
EXIT 0
```

### Step 53

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" no-lock "T\A3"; echo "EXIT $?"
```

```text
locks in D:\DELETE_ME\a_p_r_i_r\T047\A3: []
NO LOCK: PASS
EXIT 0
```

### Step 54

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\REHEARSAL_HELPER.py" copy-dev "MAIN" "T\kept\files.txt" "T\C_empty\c_DEV"; echo "EXIT $?"
```

```text
files listed: 487; copied and read back: 487; families kept: all
COPY PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" identity "T\C_empty\c_DEV"; echo "EXIT $?"
```

```text
engine: 0938c84ea0eda1aa5fae2a1955928f4384ce65963826f0782b09f6f14de02160 (as expected)
reporting: db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce (as expected)
updater: cfed122a9c444cd415f5478f06a77b54f1d1d49b402d5987f6b702fbd85e1ad6 (as expected)
launchers: 107a2541816a74ae19f22edc73db0b5643d4853eb83c0e9a28eacd06c405c626 (as expected)
IDENTITY: PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\REHEARSAL_HELPER.py" settings "T\C_empty\c_DEV" DEV; echo "EXIT $?"
```

```text
[environment]
role = DEV
[DEV]
tree_root = D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T047\C_empty\backups\DEV
[QA]
tree_root = D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T047\C_empty\backups\QA
[PROD]
tree_root = D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T047\C_empty\backups\PROD
every path above lies under D:\DELETE_ME
SETTINGS PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" settings "T\C_empty\c_DEV" DEV; echo "EXIT $?"
```

```text
role = DEV
[DEV] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV
[DEV] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\C_empty\backups\DEV
[QA] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_QA
[QA] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\C_empty\backups\QA
[PROD] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_PROD
[PROD] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\C_empty\backups\PROD
every path above lies under D:\DELETE_ME
SETTINGS CHECK: PASS
EXIT 0
```

### Step 55 (long)

```text
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/C_empty/c_DEV/create_venv.bat" > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_empty_1.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_empty_1.txt"
```

```text
EXIT 0
Attempting to activate Python Virtual environment ...
Python Virtual environment is active.
```

```text
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/C_empty/c_DEV/install_upgrade_dependencies_into_venv.bat" INSTALL > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_empty_2.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_empty_2.txt"
```

```text
EXIT 0
[DEPS] Generated environment snapshot: transitory_data\dependency_snapshots\environment_23536_11612.txt
[DEPS] SUCCESS. All direct requirements installed; research compatibility tests remain required.
```

```text
grep -n -i -E "warn|error" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_empty_1.txt" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_empty_2.txt"; rc=$?; if [ "$rc" -eq 1 ]; then echo "no line with warn or error"; rc=0; fi; echo "EXIT $rc"
```

```text
D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_empty_2.txt:472:[DEPS] WARNING: package versions changed. Re-run compatibility checks before research.
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV\.venv\Scripts\python.exe" -I -B "INBOX\TASK_T047_gate.py" packages "T\C_empty\c_DEV"; echo "EXIT $?"
```

```text
Python 3.15.2 at D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV\.venv
distributions: 88; SHA-256 of their sorted name==version list 662b262156c23c44038dce0ce5bd532339adf0f621ead760a3a4545a77c02554
numpy 2.5.5; scipy 1.18.1; pandas 3.1.2; xlsxwriter 3.3.5; psutil 7.2.2; pywin32 312
the environment script's package list: environment_23536_11612.txt, SHA-256 898f537a108b94983f8aaec850d480a11e2fa6af45ef028fbed7448024b64ab5
ENVIRONMENT RECORDED
EXIT 0
```

### Step 56

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" fresh "T\C_empty\c_DEV"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV: settings file present; own Python yes; source_data absent; results absent; records absent
FRESH CHECK: PASS
EXIT 0
```

### Step 57

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\REHEARSAL_HELPER.py" copy-dev "MAIN" "T\kept\files.txt" "T\C_behind\c_DEV"; echo "EXIT $?"
```

```text
files listed: 487; copied and read back: 487; families kept: all
COPY PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" identity "T\C_behind\c_DEV"; echo "EXIT $?"
```

```text
engine: 0938c84ea0eda1aa5fae2a1955928f4384ce65963826f0782b09f6f14de02160 (as expected)
reporting: db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce (as expected)
updater: cfed122a9c444cd415f5478f06a77b54f1d1d49b402d5987f6b702fbd85e1ad6 (as expected)
launchers: 107a2541816a74ae19f22edc73db0b5643d4853eb83c0e9a28eacd06c405c626 (as expected)
IDENTITY: PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\REHEARSAL_HELPER.py" settings "T\C_behind\c_DEV" DEV; echo "EXIT $?"
```

```text
[environment]
role = DEV
[DEV]
tree_root = D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T047\C_behind\backups\DEV
[QA]
tree_root = D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T047\C_behind\backups\QA
[PROD]
tree_root = D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T047\C_behind\backups\PROD
every path above lies under D:\DELETE_ME
SETTINGS PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" settings "T\C_behind\c_DEV" DEV; echo "EXIT $?"
```

```text
role = DEV
[DEV] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV
[DEV] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\C_behind\backups\DEV
[QA] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_QA
[QA] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\C_behind\backups\QA
[PROD] tree_root = D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_PROD
[PROD] backup_root = D:\DELETE_ME\a_p_r_i_r\T047\C_behind\backups\PROD
every path above lies under D:\DELETE_ME
SETTINGS CHECK: PASS
EXIT 0
```

### Step 58 (long)

```text
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/C_behind/c_DEV/create_venv.bat" > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_behind_1.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_behind_1.txt"
```

```text
EXIT 0
Attempting to activate Python Virtual environment ...
Python Virtual environment is active.
```

```text
( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T047\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T047\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T047/C_behind/c_DEV/install_upgrade_dependencies_into_venv.bat" INSTALL > "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_behind_2.txt" 2>&1 ); echo "EXIT $?"; tail -n 2 "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_behind_2.txt"
```

```text
EXIT 0
[DEPS] Generated environment snapshot: transitory_data\dependency_snapshots\environment_24085_15104.txt
[DEPS] SUCCESS. All direct requirements installed; research compatibility tests remain required.
```

```text
grep -n -i -E "warn|error" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_behind_1.txt" "D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_behind_2.txt"; rc=$?; if [ "$rc" -eq 1 ]; then echo "no line with warn or error"; rc=0; fi; echo "EXIT $rc"
```

```text
D:/DELETE_ME/a_p_r_i_r/T047/kept/venv_C_behind_2.txt:472:[DEPS] WARNING: package versions changed. Re-run compatibility checks before research.
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV\.venv\Scripts\python.exe" -I -B "INBOX\TASK_T047_gate.py" packages "T\C_behind\c_DEV"; echo "EXIT $?"
```

```text
Python 3.15.2 at D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV\.venv
distributions: 88; SHA-256 of their sorted name==version list 662b262156c23c44038dce0ce5bd532339adf0f621ead760a3a4545a77c02554
numpy 2.5.5; scipy 1.18.1; pandas 3.1.2; xlsxwriter 3.3.5; psutil 7.2.2; pywin32 312
the environment script's package list: environment_24085_15104.txt, SHA-256 e7dfe8b5fd10a01a9bb62b44df2f1f639548b58d407f2ff47af5f4946fbe96b5
ENVIRONMENT RECORDED
EXIT 0
```

### Step 59

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" cut "MAIN\a_p_r_i_r_DEV" "T\C_behind\c_DEV" 2026-06-01; echo "EXIT $?"
```

```text
this PC's date 2026-12-09; the usual start 2026-07-01 (the first day of the month 5 months back); the cut: the last draw dated before 2026-06-01
POWERBALL: DEV's accepted results: draws 1144 to 1593, 450 draws, version 8, SHA-256 eb203a2737d59ebdd630d9862b7b4c0848d35b70d068529557bd2b76c4c8dd03; its ledger's SHA-256 3673c21f41785a79e5cb0bbf0077b1fca630dae374c1788cc8c48f1cbb40e9a4
POWERBALL: the cut file: draws 1144 to 1567, 424 draws, the last dated 2026-05-28; 26 of DEV's draws left out, the first of them dated 2026-06-04; SHA-256 0ab708c6857bbf7dd3aaff81c6e8b5099af0b3d6911f119011b6683d7ec9e1d7
POWERBALL:   read back as written: yes
POWERBALL:   exactly the first lines of DEV's file: yes
POWERBALL:   some draws kept and some left out (0 < kept < all): yes
POWERBALL:   every draw kept dated before 2026-06-01: yes
POWERBALL:   every draw left out dated on or after 2026-06-01: yes
POWERBALL:   the draws kept run upward by one from the game's first draw: yes
POWERBALL:   its last draw dated before the usual start 2026-07-01: yes
POWERBALL: the test ledger: one INIT line, written 2026-12-09T01:36:44+00:00, version 1, draws 1144 to 1567, 424 draws; its note: MADE BY TASK_T047 FOR THE CATCH-UP TEST OF PHASE C; NOT WRITTEN BY THE RESULTS UPDATER; SHA-256 of the ledger 2a685144e2505a41f1ef44e932a732ec3041262d99cb5b484ed90da7920cd3eb
POWERBALL: the tree's own reader accepts the pair: draws 1144 to 1567, version 1, SHA-256 0ab708c6857b...
OZLOTTO: DEV's accepted results: draws 1474 to 1711, 238 draws, version 8, SHA-256 97660cb8cc51a0e657846a5469f0f6adccc4d43b980c70cdc8b22ff0586331c6; its ledger's SHA-256 2580d1e4d03a133325ae1f48c9b15fd48644dfe6d58d8414083b232a1621b875
OZLOTTO: the cut file: draws 1474 to 1684, 211 draws, the last dated 2026-05-26; 27 of DEV's draws left out, the first of them dated 2026-06-02; SHA-256 e2a044e009d0082a71c2f9b09062bff88722cf9c93964785108200aae3301fa0
OZLOTTO:   read back as written: yes
OZLOTTO:   exactly the first lines of DEV's file: yes
OZLOTTO:   some draws kept and some left out (0 < kept < all): yes
OZLOTTO:   every draw kept dated before 2026-06-01: yes
OZLOTTO:   every draw left out dated on or after 2026-06-01: yes
OZLOTTO:   the draws kept run upward by one from the game's first draw: yes
OZLOTTO:   its last draw dated before the usual start 2026-07-01: yes
OZLOTTO: the test ledger: one INIT line, written 2026-12-09T01:36:44+00:00, version 1, draws 1474 to 1684, 211 draws; its note: MADE BY TASK_T047 FOR THE CATCH-UP TEST OF PHASE C; NOT WRITTEN BY THE RESULTS UPDATER; SHA-256 of the ledger 8113bd4746a7598c31d9769948ccbc358ae49db834f09cdf9d59845fd3292d1c
OZLOTTO: the tree's own reader accepts the pair: draws 1474 to 1684, version 1, SHA-256 e2a044e009d0...
CUT: PASS
EXIT 0
```

The four SHA-256 values of the real DEV tree's two pairs are those REPORT_T046 step 12 recorded, and the two cut
files' SHA-256 values are those of the cloud trial of 8 December 2026.

### Step 60

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" fresh "T\C_behind\c_DEV" --results; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\C_behind\c_DEV: settings file present; own Python yes; source_data ['OZLOTTO_results_master.csv', 'OZLOTTO_results_master_ledger.csv', 'POWERBALL_results_master.csv', 'POWERBALL_results_master_ledger.csv']; results absent; records absent
FRESH CHECK: PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" pairs "T\C_behind\c_DEV"; echo "EXIT $?"
```

```text
POWERBALL: accepted (version 1, draws 1144 to 1567, 424 draws, SHA-256 0ab708c6857b...)
OZLOTTO: accepted (version 1, draws 1474 to 1684, 211 draws, SHA-256 e2a044e009d0...)
expected: both accepted
PAIRS: AS EXPECTED
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" fresh "T\C_empty\c_DEV"; echo "EXIT $?"
```

```text
D:\DELETE_ME\a_p_r_i_r\T047\C_empty\c_DEV: settings file present; own Python yes; source_data absent; results absent; records absent
FRESH CHECK: PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T047_gate.py" no-lock "T"; echo "EXIT $?"
```

```text
locks in D:\DELETE_ME\a_p_r_i_r\T047: []
NO LOCK: PASS
EXIT 0
```

### Step 61

```text
cd "D:/DELETE_ME/a_p_r_i_r/T047" && TMPSET "DPY" -I -B "INBOX\TASK_T042_gate.py" outside-compare "MAIN\a_p_r_i_r_DEV" "T\kept\outside_before.json"; echo "EXIT $?"
```

```text
the real DEV tree against the snapshot: 18672 files then, 18672 now; added 0, removed 0, changed 0
OUTSIDE: UNCHANGED
EXIT 0
```

```text
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE doc exchange
```

No output. (See Deviations: the runner appended `; echo "---end---"` to this one read-only command to see that it
printed nothing; the marker was the only thing printed.)

## Clean-up

The task file says to leave everything in place (its clean-up step says the runner removes nothing of this task's
folders, whether it passes or stops), so nothing was removed. What this task created under `D:\DELETE_ME\`, all of it
still there, as `ls` showed at the end:

```text
D:\DELETE_ME\a_p_r_i_r\T047\
  A3\
    backups\DEV, backups\PROD, backups\QA
    s_DEV
    s_PROD
    s_PROD_set_aside_20261209_115743   (set aside by the restore of step 48)
    s_QA
    s_QA_set_aside_20261209_115255     (set aside by the restore of step 41)
  C_behind\c_DEV                       (for phase C)
  C_empty\c_DEV                        (for phase C)
  kept\                                (the snapshots, method files, logs and lists the steps kept: 49 files)
  pip_cache\
  tmp\
  tmp_env\
```

No `gate_errors.txt` was made (`ls` of it: `No such file or directory`). As the task file's step 62 says: `C_empty`,
`C_behind` and `kept` (the cut's evidence, the environments' logs and records) stay until phase C is done and its
evidence reviewed; only `A3` (with `tmp`, `tmp_env` and `pip_cache`) may be deleted by the project owner once the
reviewer has read this report. Nothing of the scratch folder was copied into a real tree or anywhere else; the only
thing taken out of `D:\DELETE_ME\` is the text quoted in this report.

## Deviations

1. **Two read-only `git status` commands were given a marker.** At steps 1 and 61 the task file expects no output. To
   see that nothing was printed (rather than that the command had not run), the runner appended `; echo "---end---"`
   to each. Each printed `---end---` and nothing else. No other command was changed in any way.
2. **The seven long environment installs were started in the background.** Each
   `install_upgrade_dependencies_into_venv.bat INSTALL` command outlasted the ten minutes a foreground command may run.
   As the task file's "The long steps" paragraph directs, each was started unchanged, detached, and waited for; nothing
   else of the task ran while one was running. Steps 7, 12, 15, 44, 49, 55 and 58.
3. **The commands and outputs above are abbreviated only as the legend at the head of the Outputs section says**
   (`DPY`, `INBOX`, `MAIN`, `T`, `TMPSET`). Every other character is as it was run and as it was printed.

## Observations

Plain facts, no judgement.

1. **The one warning line of each environment.** The `grep` of steps 7, 12, 15, 44, 49, 55 and 58 found exactly one
   line in each environment's pair of logs, always in the second log (the install), always the same words:

```text
[DEPS] WARNING: package versions changed. Re-run compatibility checks before research.
```

   Its line number was 535 in `venv_A3_DEV_2.txt` and 472 in each of `venv_A3_QA_2.txt`, `venv_A3_PROD_2.txt`,
   `venv_A3_QA_restored_2.txt`, `venv_A3_PROD_restored_2.txt`, `venv_C_empty_2.txt` and `venv_C_behind_2.txt`. Each of
   those installs ended `[DEPS] SUCCESS.` and `EXIT 0`.

2. **The Python and package lines of step 3** (the runner's interpreter, the real DEV tree's, read only):

```text
3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)]
E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv
numpy 2.5.5
scipy 1.18.1
xlsxwriter 3.3.4
psutil 7.2.2
```

   (Its `xlsxwriter` is 3.3.4; every scratch environment built today holds 3.3.5.)

3. **The seven environments were alike in what the gate records.** Each: Python 3.15.2; 88 distributions; SHA-256 of
   the sorted `name==version` list `662b262156c23c44038dce0ce5bd532339adf0f621ead760a3a4545a77c02554`; numpy 2.5.5,
   scipy 1.18.1, pandas 3.1.2, xlsxwriter 3.3.5, psutil 7.2.2, pywin32 312. Each environment script wrote its own
   package list, so the seven file names differ; the SHA-256 values are as printed, two of them twice over (the
   restored QA tree's equal to the QA tree's of step 12, the restored PROD tree's equal to the PROD tree's of
   step 15):

| Environment | the environment script's package list | its SHA-256 |
|---|---|---|
| A3 s_DEV | environment_18181_13410.txt | 3f4018cccd2f43480b7cd8e456be33ec054ae6215aa3e1857198765bccf128f3 |
| A3 s_QA | environment_18951_26897.txt | a301da34d12166922d1f6870a791bd158167dc8c7434ed993788ac4eaf49ad44 |
| A3 s_PROD | environment_19493_8893.txt | 8ba3bee1041c9e3fd015bc00689ed2d25e9a3cdb290b3ae0f6cf74e79551c29c |
| A3 s_QA, restored (step 44) | environment_21966_18973.txt | a301da34d12166922d1f6870a791bd158167dc8c7434ed993788ac4eaf49ad44 |
| A3 s_PROD, restored (step 49) | environment_22873_25142.txt | 8ba3bee1041c9e3fd015bc00689ed2d25e9a3cdb290b3ae0f6cf74e79551c29c |
| C_empty c_DEV | environment_23536_11612.txt | 898f537a108b94983f8aaec850d480a11e2fa6af45ef028fbed7448024b64ab5 |
| C_behind c_DEV | environment_24085_15104.txt | e7dfe8b5fd10a01a9bb62b44df2f1f639548b58d407f2ff47af5f4946fbe96b5 |

   These environments hold whatever package versions were current on 9 December 2026; nothing about them is claimed of
   the owner's own environments.

4. **The restores left two folders set aside, as their own last lines say:**
   `A3\s_QA_set_aside_20261209_115255` (step 41) and `A3\s_PROD_set_aside_20261209_115743` (step 48). Nothing was run
   in either afterwards, except the refusal step 43 expects.

