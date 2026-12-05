# REPORT_T035 - the proof of the multiprocessing build on the accepted results (C05), in the scratch folder

RESULT: STOP at step 8

- Task file: inbox/TASK_T035.md at main-repository commit 1a62524eb1fc637061aeb743af9622d36a781f5f
- Run by: Claude Code (local runner), 2026-12-05, steps 1 to 8 between 11:26 and 12:08 local time (+10:30)
- Owner options used: defaults (the task file offers none)
- Machine: Microsoft Windows [Version 10.0.26300.10075]; Python 3.15.2 at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe

The STOP: step 8's first command, the project's own comparison of the reports with the backup, printed
`REPORTS: DIFFERENT` and exit code 1. Under the task file ("A `DIFFERENT`, `FAULTS` or `STOP:` line at any step is a
STOP like any other: nothing is run again, and the folder is kept so that the web chat can ask for what it holds")
and rulebook rule 10, nothing further of the task was run: step 8's second command (the manifest) and steps 9, 10,
11 and 12 were not started, and no diagnostic rebuild was made. The scratch folder is left exactly as it stood.

Step 7, THE PROOF of the science, had already passed: `RESULT: SAME`.

## Steps

| Step | What | Exit code | Result line |
|---|---|---|---|
| 1 | the rulebook in force, the repository's state, the six reviewed blobs | 0 | `1`; commit 1a62524eb1fc637061aeb743af9622d36a781f5f; no `git status` output; all six hashes as expected |
| 2 | `D:\DELETE_ME` is an ordinary folder on D:, this task's folder is new | 0 | `SCRATCH CHECK PASS` |
| 3 | folders, DEV's Python, packages, processors, memory, free space | 0 | `ENVIRONMENT PASS` |
| 4 | the scratch tree seeded, and the copy proved a genuine whole reference | 0 | `COPY PASS`; `SEED PASS` |
| 5 | the backup the comparison is made against | 0 | `BACKUP MADE` |
| 6 | (long) the rebuild: research job, both games, 4 workers | 0 | `The job finished.` |
| 7 | THE PROOF: the new engine's science at 4 workers against the old engine's | 0 | `RESULT: SAME` |
| 8 | the rebuild's reports against the stored ones | 1 | `REPORTS: DIFFERENT` - STOP |
| 8 (second command) | the manifest | - | not run (the STOP) |
| 9 | (long) every report made again with all workbooks, 4 workers | - | not run (the STOP) |
| 10 | what the reports' run changed, and the sizes | - | not run (the STOP) |
| 11 | (long) DEV's whole test suite on Windows | - | not run (the STOP) |
| 12 | nothing of the repository changed | - | not run (the task file sends a STOP straight to step 13) |

## Outputs

### Step 1

Commands:

```
grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git rev-parse HEAD
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git rev-parse HEAD:a_p_r_i_r_DEV/src/research/work_pool.py HEAD:a_p_r_i_r_DEV/src/research/ov1_numeric.py HEAD:a_p_r_i_r_DEV/src/updater HEAD:a_p_r_i_r_DEV/src/methods/_common/canonical_encoding.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
```

(each run from MAIN, `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality`)

Output:

```
1
1a62524eb1fc637061aeb743af9622d36a781f5f
4da129c23233707abe12147dfd49e152d8e5525c
8706e015809c35ed889a70247ad2ac065a509d40
6546fa94a3b0e31b68af227ac94618a83064d6c7
246a8a2db6214fffe3fa10a1793a21c3dc97e560
c2b95ef36d276267aa9ae2a2f16cc7010c4d2921
cff66cf905ced8e8ecc011a8b870c1d39ef00b58
```

`git status` printed nothing. The six hashes are, in order, exactly the six the task file expects.

### Step 2

```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T035"; echo "EXIT $?"
```

```
real path of the scratch folder: D:\DELETE_ME
folders on the way that are links or junctions: []
task folder: D:\DELETE_ME\a_p_r_i_r\T035 (not there yet)
SCRATCH CHECK PASS
EXIT 0
```

(The `EXIT 0` line is the runner's `echo "EXIT $?"`; the task file's step 2 gives the command without that `echo`
and expects exit code 0, which is what was returned. See Deviations.)

### Step 3

```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T035/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" environment --need-workers 4 --need-gb 10; echo "EXIT $?"
```

```
3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)]
E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv
processors: 24 (usable by this Python: 24; at least 4 needed)
the suite's worker equality tests will compare 1 worker with [2, 4] (tests/test_research_job_workers.py and test_research_report_workers.py, MORE_WORKERS)
numpy 2.5.5
scipy 1.18.1
xlsxwriter 3.3.4
psutil 7.2.2
physical memory: 31.9 GB; available now 15.9 GB
free space where the scratch folder is (D:\DELETE_ME): 410 GB (at least 10 GB needed)
ENVIRONMENT PASS
EXIT 0
```

### Step 4

```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T035/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" seed "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\files.txt" "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" --old-engine 7010d3cec419 --old-reporting a421106cd98c --workers 4; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T035/c05_DEV/ENVIRONMENT.ini"
```

```
files listed: 475; copied and read back: 475; families kept: all
COPY PASS
[environment]
role = DEV
workers = 4
[DEV]
tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV
[QA]
tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\QA
[PROD]
tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\PROD
every path above lies under D:\DELETE_ME
source_data: 4 files copied by reading from the real DEV tree (each game's accepted results and their ledger)
results/research: 18526 files copied by reading from the real DEV tree
records/JOB_LOG.jsonl: copied by reading from the real DEV tree (the one file of its records folder copied)
method flags: 128 in the real DEV tree, 128 in the copy; different, missing or unexpected: 0
Python: stored results made with 3.15.2; this Python 3.15.2 (the same)
packages: 88 the same; 0 at another version; 0 not installed now; 0 installed since
engine of the software copied (the new engine): b23b038261ae...; engine the copied results were made with: 7010d3cec419...
POWERBALL: the stored science, read by the system's own rules: made by the old engine from the accepted results as they are (version 8, through draw 1593); 64 methods' lists and both OV-1 series match its identity (size and SHA-256) and each list was made by its method's files as they are
POWERBALL: the stored reports were made by the reporting part a421106cd98c... in the DEV tree at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV, from this science, with the default report settings, and are current by the system's staleness rule
POWERBALL: reports: ranking reports held for 449 of 449 scored draws (complete coverage: yes; workbooks asked for 0 draws); ranking files expected 13022, on disk 13022; other report files expected 12, on disk 12; missing 0, unexpected 0; workbooks 1, whole ZIP files 1; made_times.csv: 13032 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
OZLOTTO: the stored science, read by the system's own rules: made by the old engine from the accepted results as they are (version 8, through draw 1711); 64 methods' lists and both OV-1 series match its identity (size and SHA-256) and each list was made by its method's files as they are
OZLOTTO: the stored reports were made by the reporting part a421106cd98c... in the DEV tree at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV, from this science, with the default report settings, and are current by the system's staleness rule
OZLOTTO: reports: ranking reports held for 237 of 237 scored draws (complete coverage: yes; workbooks asked for 0 draws); ranking files expected 5215, on disk 5215; other report files expected 14, on disk 14; missing 0, unexpected 0; workbooks 1, whole ZIP files 1; made_times.csv: 5227 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
SEED PASS
EXIT 0
[environment]
role = DEV
workers = 4
[DEV]
tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV
[QA]
tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\QA
[PROD]
tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\PROD
```

Every path in the settings file lies under `D:\DELETE_ME\`. The settings file holds those twelve lines and no others.

### Step 5

```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" backup "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV"; echo "EXIT $?"
```

```
backup: D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV\DEV_20261205_113258_before_the_rebuild.zip
19007 files; 279 MB; made in 51 s
BACKUP MADE
EXIT 0
```

### Step 6

The command is the one the task file gives, unchanged, started in the background by the runner and waited for (the
task file's "The long steps (6, 9 and 11)"). It was never interrupted; no process was ended and no Ctrl+C was
pressed.

```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\run_rebuild.txt" research --game BOTH --no-update; echo "EXIT $?"; grep -E "^(RESEARCH JOB - (START|END)|About to work|REBUILD|REBUILT|Backup made|The job finished|THE JOB STOPPED|A STOP is a STOP|REFUSED|WARNING)|calculation time|s so far\.|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T035/run_rebuild.txt"
```

The program's own lines, the `EXIT` line, and the lines the `grep` shows (the rest of the job's output stays in
`run_rebuild.txt` in the scratch folder):

```
RUN research --game BOTH --no-update: exit code 0; elapsed 2003 s (33.4 minutes)
MEMORY (working sets, sampled each second; a working set counts pages shared with other processes, so the sum overstates what they used together): 6 processes seen in all, at most 6 at once; the sum at one moment at most 1880 MB; each process at most, largest first: 584, 484, 340, 334, 332, 4 MB; the PC's available memory at least 13.2 GB during the run; swap in use 1.4 GB before, at most 1.4 GB during
EXIT 0
RESEARCH JOB - START - 2026-12-05 11:34 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
REBUILD: everything, in both games (128 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
POWERBALL forecasts: 2685 calculated, 2670 delivered; in flight: E_018/MIX4_W104_C10_V1 draw 1250 0 s since handed out; 60 s so far.
POWERBALL forecasts: 4131 calculated, 4115 delivered; in flight: none; 120 s so far.
POWERBALL forecasts: 5548 calculated, 5537 delivered; in flight: E_041/CTW_D12_V1 draw 1297 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1297 0 s since handed out; E_045/ANALOG_E2_K3_V1 draw 1297 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1297 0 s since handed out; 180 s so far.
POWERBALL forecasts: 6962 calculated, 6962 delivered; in flight: E_061/DBB_LABEL_RING_K1_V1 draw 1320 0 s since handed out; E_059/DBB_PILOT_WAVE_W52_V1 draw 1320 0 s since handed out; E_058/DBB_PILOT_WAVE_ALL_V1 draw 1320 0 s since handed out; E_059/DBB_PILOT_WAVE_W104_V1 draw 1320 0 s since handed out; 240 s so far.
POWERBALL forecasts: 8315 calculated, 8311 delivered; in flight: E_003/POLY_LS_W104_D3_V1 draw 1343 0 s since handed out; E_003/POLY_LS_W52_D3_V1 draw 1343 0 s since handed out; E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1343 0 s since handed out; E_003/POLY_MINIMAX_W52_D2_H4_V1 draw 1343 0 s since handed out; 300 s so far.
POWERBALL forecasts: 9686 calculated, 9685 delivered; in flight: E_061/DBB_LABEL_RING_K1_V1 draw 1364 0 s since handed out; E_058/DBB_PILOT_WAVE_ALL_V1 draw 1364 0 s since handed out; E_061/DBB_LABEL_RING_K3_V1 draw 1364 0 s since handed out; E_059/DBB_PILOT_WAVE_W52_V1 draw 1364 0 s since handed out; 360 s so far.
POWERBALL forecasts: 10918 calculated, 10915 delivered; in flight: E_004/POLY_LS_W104_D3_V1 draw 1384 0 s since handed out; E_004/POLY_MINIMAX_W52_D2_H4_V1 draw 1384 0 s since handed out; E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1384 0 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1384 0 s since handed out; 420 s so far.
POWERBALL forecasts: 12116 calculated, 12115 delivered; in flight: E_059/DBB_PILOT_WAVE_W104_V1 draw 1402 0 s since handed out; E_057/DPP_BALANCE_DYNAMIC_V1 draw 1402 0 s since handed out; E_059/DBB_PILOT_WAVE_W52_V1 draw 1402 0 s since handed out; E_058/DBB_PILOT_WAVE_ALL_V1 draw 1402 0 s since handed out; 480 s so far.
POWERBALL forecasts: 13269 calculated, 13267 delivered; in flight: E_059/DBB_PILOT_WAVE_W104_V1 draw 1420 0 s since handed out; E_061/DBB_LABEL_RING_K1_V1 draw 1420 0 s since handed out; E_059/DBB_PILOT_WAVE_W52_V1 draw 1420 0 s since handed out; E_058/DBB_PILOT_WAVE_ALL_V1 draw 1420 0 s since handed out; 540 s so far.
POWERBALL forecasts: 14409 calculated, 14398 delivered; in flight: E_018/MIX4_ALL_C10_V1 draw 1438 0 s since handed out; E_018/MIX4_W208_C10_V1 draw 1438 0 s since handed out; E_041/CTW_D8_V1 draw 1438 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1438 0 s since handed out; 600 s so far.
POWERBALL forecasts: 15561 calculated, 15550 delivered; in flight: E_018/MIX4_W208_C10_V1 draw 1456 1 s since handed out; E_041/CTW_D8_V1 draw 1456 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1456 1 s since handed out; E_018/MIX4_W104_C10_V1 draw 1456 1 s since handed out; 661 s so far.
POWERBALL forecasts: 16649 calculated, 16638 delivered; in flight: E_018/MIX4_W104_C10_V1 draw 1473 1 s since handed out; E_041/CTW_D8_V1 draw 1473 0 s since handed out; E_041/CTW_D12_V1 draw 1473 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1473 1 s since handed out; 721 s so far.
POWERBALL forecasts: 17799 calculated, 17790 delivered; in flight: E_018/MIX4_W208_C10_V1 draw 1491 0 s since handed out; E_031/ORDER_PREV_V1 draw 1491 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1491 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1491 0 s since handed out; 781 s so far.
POWERBALL forecasts: 18931 calculated, 18923 delivered; in flight: E_010/CONTRAST_S13_L104_V1 draw 1509 0 s since handed out; E_009/EXP_DECAY_37_38_V1 draw 1509 0 s since handed out; E_009/EXP_DECAY_5_6_V1 draw 1509 0 s since handed out; E_009/EXP_DECAY_18_19_V1 draw 1509 0 s since handed out; 841 s so far.
POWERBALL forecasts: 20038 calculated, 20030 delivered; in flight: E_018/MIX4_W104_C10_V1 draw 1526 0 s since handed out; E_018/MIX4_W208_C10_V1 draw 1526 0 s since handed out; E_031/ORDER_LAST_V1 draw 1526 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1526 0 s since handed out; 901 s so far.
POWERBALL forecasts: 21021 calculated, 21014 delivered; in flight: E_003/POLY_LS_W104_D3_V1 draw 1542 0 s since handed out; E_059/DBB_PILOT_WAVE_W104_V1 draw 1541 0 s since handed out; E_003/POLY_LS_W52_D2_V1 draw 1542 0 s since handed out; E_061/DBB_LABEL_RING_K3_V1 draw 1541 0 s since handed out; 961 s so far.
POWERBALL forecasts: 22106 calculated, 22101 delivered; in flight: E_002/RECUR_MEDIAN_ALL_V1 draw 1559 0 s since handed out; E_059/DBB_PILOT_WAVE_W104_V1 draw 1558 0 s since handed out; E_061/DBB_LABEL_RING_K3_V1 draw 1558 0 s since handed out; E_058/DBB_PILOT_WAVE_ALL_V1 draw 1558 0 s since handed out; 1021 s so far.
POWERBALL forecasts: 23186 calculated, 23179 delivered; in flight: E_057/DPP_BALANCE_DYNAMIC_V1 draw 1575 0 s since handed out; E_057/DPP_RIVALS_STATIC_V1 draw 1575 0 s since handed out; E_058/DBB_PILOT_WAVE_ALL_V1 draw 1575 0 s since handed out; E_041/CTW_D8_V1 draw 1575 0 s since handed out; 1081 s so far.
POWERBALL forecasts: 24144 calculated, 24139 delivered; in flight: E_048/XMAP_E2_C52_V1 draw 1590 0 s since handed out; E_057/DPP_BALANCE_DYNAMIC_V1 draw 1590 0 s since handed out; E_041/CTW_D12_V1 draw 1590 0 s since handed out; E_041/CTW_D8_V1 draw 1590 0 s since handed out; 1141 s so far.
POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 24410 calculations (forecasts, NO_FORECASTs and failures), 4104.0 s. Slowest: E_018/MIX4_ALL_C10_V1 347.6 s for 347 calls (mean 1.002 s, longest 1.25 s); E_018/MIX4_W104_C10_V1 343.3 s for 347 calls (mean 0.989 s, longest 1.24 s); E_018/MIX4_W208_C10_V1 260.2 s for 243 calls (mean 1.071 s, longest 1.24 s); E_003/POLY_MINIMAX_W52_D3_H4_V1 241.8 s for 399 calls (mean 0.606 s, longest 0.83 s); E_004/POLY_MINIMAX_W52_D3_H4_V1 209.5 s for 399 calls (mean 0.525 s, longest 0.74 s).
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 449 tables, 171.3 s (longest 0.65 s, draw 1559); prevailing 2 tables, 0.6 s (longest 0.29 s, draw 1593).
POWERBALL ranking reports: 263 calculated, 261 of 449 delivered; in flight: draw 1410 0 s since handed out; draw 1411 0 s since handed out; draw 1409 0 s since handed out; draw 1406 0 s since handed out; 60 s so far.
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 113.5 s (longest 38.3 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 449 draws, 313.8 s (longest 8.8 s, draw 1593).
OZLOTTO forecasts: 2807 calculated, 2792 delivered; in flight: E_018/MIX4_W104_C10_V1 draw 1582 0 s since handed out; 60 s so far.
OZLOTTO forecasts: 4388 calculated, 4378 delivered; in flight: E_018/MIX4_ALL_C10_V1 draw 1608 0 s since handed out; E_041/CTW_D8_V1 draw 1608 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1608 0 s since handed out; E_041/CTW_D12_V1 draw 1608 0 s since handed out; 120 s so far.
OZLOTTO forecasts: 5857 calculated, 5842 delivered; in flight: E_018/MIX4_ALL_C10_V1 draw 1632 1 s since handed out; 180 s so far.
OZLOTTO forecasts: 7296 calculated, 7281 delivered; in flight: E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1656 0 s since handed out; 240 s so far.
OZLOTTO forecasts: 8723 calculated, 8709 delivered; in flight: E_018/MIX4_W104_C10_V1 draw 1679 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1679 0 s since handed out; 300 s so far.
OZLOTTO forecasts: 10148 calculated, 10146 delivered; in flight: E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1702 0 s since handed out; E_003/POLY_MINIMAX_W52_D2_H4_V1 draw 1702 0 s since handed out; E_004/POLY_LS_W104_D3_V1 draw 1702 0 s since handed out; E_004/POLY_LS_W52_D3_V1 draw 1702 0 s since handed out; 360 s so far.
OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 10842 calculations (forecasts, NO_FORECASTs and failures), 1270.4 s. Slowest: E_018/MIX4_ALL_C10_V1 124.4 s for 135 calls (mean 0.922 s, longest 1.14 s); E_018/MIX4_W104_C10_V1 122.2 s for 135 calls (mean 0.905 s, longest 1.12 s); E_003/POLY_MINIMAX_W52_D3_H4_V1 99.9 s for 187 calls (mean 0.534 s, longest 0.74 s); E_004/POLY_MINIMAX_W52_D3_H4_V1 84.1 s for 187 calls (mean 0.450 s, longest 0.63 s); E_057/DPP_BALANCE_DYNAMIC_V1 81.6 s for 135 calls (mean 0.605 s, longest 0.76 s).
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 237 tables, 86.2 s (longest 0.57 s, draw 1692); prevailing 3 tables, 1.3 s (longest 0.50 s, draw 1711).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 27.3 s (longest 8.7 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 237 draws, 86.6 s (longest 3.8 s, draw 1711).
Backup made: D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV\DEV_20261205_120442_after_job.zip
RESEARCH JOB - END - 2026-12-05 12:07 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV
REBUILT (said again): everything, in both games (128 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
The job finished.
```

No `WARNING`, `THE JOB STOPPED`, `A STOP is a STOP` or `REFUSED` line was printed. No line the `grep` showed was
left out of this report.

### Step 7

```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-science "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV"; echo "EXIT $?"
```

```
COMPARE SCIENCE WITH BACKUP - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV - the backup D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV\DEV_20261205_113258_before_the_rebuild.zip
Read-only: nothing is written. Every field of every record is compared exactly, by type as well as value, except these, each only as its rule says:
  TIME: envelope.time of forecasts and scores: any value. Why: the clock time at which the line was computed: a line made again is made later. Nothing reads it.
  COMPUTED_IN: envelope.computed_in of forecasts and scores: may become this tree's own role and folder. Why: which tree computed the line: a line made again is computed in this tree. A line the backup has from another tree (after Copy_From_PROD data DEV) may become this tree's, never another's.
  RESULTS_FILE: envelope.results_version and envelope.results_sha256 of forecasts and scores: may change from a version the game's version ledger records to the version on file now, never to another. Why: which version of the accepted results file the line was computed with: a line made again is computed with the file as it is now, which is the same file in the backup and the tree (checked first). What a method was given is in its forecast's content (permitted_view_digest, a digest of exactly the earlier draws it saw), and what was scored is in its score's content (the numbers drawn): both are compared exactly, so a change to any draw a line depends on still shows.
  MADE_LATER: envelope.target_result_on_file of forecasts: may change from false to true, never back, and only for a draw whose result is on file now. Why: whether the draw's result was on file when the forecast was made: a forecast made again for a draw whose result has since arrived is made with the result on file. It is bookkeeping about the tree's files, not part of the forecast; the forecast's content, which is all the method computed, is compared.
  AUDIT_SPLIT: audit of prevailing OV-1 series and OV-1 series over all: whole counts, none negative, with the same total; counts may move from before the result to after it, and to this tree's role, never back. Why: an OV-1 line's audit counts its counted forecasts by MADE_LATER and COMPUTED_IN: it moves only as they do. The number counted, and the line's whole content, are compared exactly.
The engine the stored results were made with: in the backup 7010d3cec419...; in the tree b23b038261ae....
The Python and packages the last research job recorded (records/JOB_LOG.jsonl; no part of the result): the same in the backup and the tree: Python 3.15.2; PySocks 1.7.1; PyYAML 6.0.4; Pygments 2.21.0; annotated-types 0.8.0; ast_serialize 0.13.1; attrs 26.1.0; beautifulsoup4 4.15.0; blake3 1.0.11; brotli 1.2.1; build 1.6.1; certifi 2026.11.20; cffi 2.1.1; chardet 7.7.0; charset-normalizer 3.5.3; colorama 0.4.6; h11 0.16.0; html5lib 1.1; idna 3.20; inflate64 1.0.4; installer 1.1.0; libcst 1.9.0; librt 0.17.0; markdown-it-py 4.3.0; mdurl 0.1.2; multivolumefile 0.2.3; mypy 2.4.1; mypy_extensions 1.2.0; nab 0.0.31; nab-index 0.0.31; nab-markersets 0.0.31; nab-project 0.0.31; nab-provider 0.0.31; nab-resolver 0.0.31; numpy 2.5.5; outcome 1.3.0.post0; packaging 26.4; pandas 3.1.1; pathspec 1.1.1; pillow 13.0.0; pip 26.3; pip-review 1.3.0; pipdeptree 4.2.16; psutil 7.2.2; py7zr 1.1.4; pyahocorasick 2.3.1; pybcj 1.0.8; pycparser 3.12; pycryptodomex 3.24.2; pydantic 2.14.4; pydantic_core 2.50.5; pydub 0.25.1; pymediainfo 7.0.1; pyppmd 1.3.1; pyproject_hooks 1.3.3; pystray 0.19.5; python-dateutil 4.0.0; python-dotenv 1.2.4; python-utils 4.2.2; pytz 2026.6; pywin32 312; pywin32-ctypes 0.2.3; requests 2.34.2; rich 15.0.0; scipy 1.18.1; selenium 4.54.0; setuptools 84.2.1; six 1.17.0; sniffio 1.3.1; sockets 1.0.0; sortedcontainers 2.4.0; soupsieve 4.1.3; texttable 1.7.3; threadpoolctl 3.8.0; tomli 2.5.0; trio 0.35.0; trio-websocket 0.12.2; truststore 0.10.5; typing-inspection 0.4.5; typing_extensions 4.16.0; tzdata 2026.6; tzlocal 5.4.5; urllib3 2.8.0; wakepy 1.0.0; webencodings 0.6.1; websocket-client 1.9.2; wheel 0.48.0; wsproto 1.3.2; xlsxwriter 3.3.4.
METHODS: 64 in the backup and 64 in the tree; the establishment (IN_PLACE_SINCE) and retirement (I_AM_RETIRED) files of the 64 in both compared byte for byte; missing 0, unexpected 0, changed 0
POWERBALL: the accepted results are the same file in both (version 8, through draw 1593; the version ledger records 8).
POWERBALL: forecasts: 64 lists, 24410 lines in the backup and 24410 in the tree; allowed differences used: COMPUTED_IN 24410, RESULTS_FILE 24410, TIME 24410; missing 0, unexpected 0, changed 0
POWERBALL: scores: 64 lists, 24346 lines in the backup and 24346 in the tree; allowed differences used: COMPUTED_IN 24346, RESULTS_FILE 24346, TIME 24346; missing 0, unexpected 0, changed 0
POWERBALL: prevailing OV-1 series: 1 lists, 2 lines in the backup and 2 in the tree; allowed differences used: AUDIT_SPLIT 2; missing 0, unexpected 0, changed 0
POWERBALL: OV-1 series over all: 1 lists, 449 lines in the backup and 449 in the tree; allowed differences used: AUDIT_SPLIT 449; missing 0, unexpected 0, changed 0
OZLOTTO: the accepted results are the same file in both (version 8, through draw 1711; the version ledger records 8).
OZLOTTO: forecasts: 64 lists, 10842 lines in the backup and 10842 in the tree; allowed differences used: COMPUTED_IN 10842, MADE_LATER 53, RESULTS_FILE 10842, TIME 10842; missing 0, unexpected 0, changed 0
OZLOTTO: scores: 64 lists, 10778 lines in the backup and 10778 in the tree; allowed differences used: COMPUTED_IN 10778, RESULTS_FILE 10778, TIME 10778; missing 0, unexpected 0, changed 0
OZLOTTO: prevailing OV-1 series: 1 lists, 3 lines in the backup and 3 in the tree; allowed differences used: AUDIT_SPLIT 3; missing 0, unexpected 0, changed 0
OZLOTTO: OV-1 series over all: 1 lists, 237 lines in the backup and 237 in the tree; allowed differences used: AUDIT_SPLIT 237; missing 0, unexpected 0, changed 0
RESULT: SAME: the methods, each one's establishment and retirement, and every forecast, score and OV-1 line of the tree are the same as in the backup, but for the allowed differences listed above.
EXIT 0
```

### Step 8 (first command: the reports against the stored ones) - THE STOP

```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-reports "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV"; echo "EXIT $?"
```

```
the backup compared with: DEV_20261205_113258_before_the_rebuild.zip
POWERBALL: the tree's reports are current by the system's staleness rule: yes
POWERBALL: reports: ranking reports held for 449 of 449 scored draws (complete coverage: yes; workbooks asked for 0 draws); ranking files expected 13022, on disk 13022; other report files expected 12, on disk 12; missing 0, unexpected 0; workbooks 1, whole ZIP files 1; made_times.csv: 13032 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
POWERBALL: coverage the same as the backup's (draws held, complete, workbooks asked for): yes
POWERBALL: the folder of the tree that made the reports: in the backup E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV; in the tree D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV
POWERBALL: files by name: 13034 in the backup, 13034 in the tree; missing in the tree 0; not in the backup 0
POWERBALL: RANKING REPORTS: 13022 compared (1 of them workbooks, member by member, 1 column widths set aside, each of a column holding the tree's folder); the same 13022
POWERBALL: companion texts (README, the CSVs' column texts): 4 compared; the same 4
POWERBALL: OV-1 and next-draw print-outs: 6 present in both, not judged
OZLOTTO: the tree's reports are current by the system's staleness rule: yes
OZLOTTO: reports: ranking reports held for 237 of 237 scored draws (complete coverage: yes; workbooks asked for 0 draws); ranking files expected 5215, on disk 5215; other report files expected 12, on disk 12; missing 0, unexpected 0; workbooks 1, whole ZIP files 1; made_times.csv: 5225 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
OZLOTTO: coverage the same as the backup's (draws held, complete, workbooks asked for): yes
OZLOTTO: the folder of the tree that made the reports: in the backup E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV; in the tree D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV
OZLOTTO: files by name: 5229 in the backup, 5227 in the tree; missing in the tree 2; not in the backup 0
  next/next_draw_OZLOTTO_d01711.csv (missing in the tree)
  next/next_draw_OZLOTTO_d01711.txt (missing in the tree)
OZLOTTO: RANKING REPORTS: 5215 compared (1 of them workbooks, member by member, 0 column widths set aside, each of a column holding the tree's folder); the same 5199
OZLOTTO: companion texts (README, the CSVs' column texts): 4 compared; the same 4
OZLOTTO: OV-1 and next-draw print-outs: 6 present in both, not judged
  rankings/d01711/rank_OZLOTTO_d01711.csv (different)
  rankings/d01711/rank_OZLOTTO_d01711.xlsx (different)
  rankings/d01711/rank_OZLOTTO_d01711_MR0_prizes_by_division_best_division_first.txt (different)
  rankings/d01711/rank_OZLOTTO_d01711_MR12_Z_main_hit_information_against_luck.txt (different)
  rankings/d01711/rank_OZLOTTO_d01711_MR16_M3_Z_draws_with_3_or_more_main_hits_against_luck.txt (different)
  rankings/d01711/rank_OZLOTTO_d01711_MR1_RAW_prize_rarity_a_draw.txt (different)
  rankings/d01711/rank_OZLOTTO_d01711_MR1_T_the_owners_top_division_score_a_draw.txt (different)
  rankings/d01711/rank_OZLOTTO_d01711_MR1_Z_prize_rarity_against_luck.txt (different)
  rankings/d01711/rank_OZLOTTO_d01711_MR4_ANY_Z_prizes_of_any_division_against_luck.txt (different)
  rankings/d01711/rank_OZLOTTO_d01711_MR4_B_2_3_Z_division_2_or_3_against_luck.txt (different)
REPORTS: DIFFERENT
EXIT 1
```

The task file's step 8 expects a last line `REPORTS: SAME` and exit code 0, and says that `REPORTS: DIFFERENT`
(`EXIT 1`) is a STOP. The run stopped here.

### Step 8 (second command), and steps 9, 10, 11 and 12

Not run, under the STOP.

## Measurements

Copied from the lines printed above and from nowhere else, each labelled as the line labels it. Steps 9 and 10 did
not run, so the measuring run's `RUN` and `MEMORY` lines, its two `IPC` lines and the sizes are not in this report.

| Step | As the line labels it | Value |
|---|---|---|
| 5 | `made in` (the backup before the rebuild; 19007 files; 279 MB) | 51 s |
| 6 | `RUN research --game BOTH --no-update: exit code 0; elapsed` (the rebuild, the unmodified software, 4 workers) | 2003 s (33.4 minutes) |
| 6 | `MEMORY (working sets, sampled each second ...)`: processes seen in all / at most at once | 6 / 6 |
| 6 | `MEMORY ...`: the sum at one moment at most | 1880 MB |
| 6 | `MEMORY ...`: each process at most, largest first | 584, 484, 340, 334, 332, 4 MB |
| 6 | `MEMORY ...`: the PC's available memory at least, during the run | 13.2 GB |
| 6 | `MEMORY ...`: swap in use before / at most during | 1.4 GB / 1.4 GB |
| 6 | POWERBALL `the methods' calculation time, summed over the calls where they ran (not the job's elapsed time)` | 24410 calculations, 4104.0 s |
| 6 | POWERBALL `the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran` | exploratory 449 tables, 171.3 s; prevailing 2 tables, 0.6 s |
| 6 | POWERBALL `the fair-law walks' calculation time, for the walks received, summed where they ran` | 4 walks, 113.5 s (longest 38.3 s) |
| 6 | POWERBALL `the ranking reports' calculation time, for the draws received, summed where they were made` | 449 draws, 313.8 s |
| 6 | OZLOTTO `the methods' calculation time, summed over the calls where they ran (not the job's elapsed time)` | 10842 calculations, 1270.4 s |
| 6 | OZLOTTO `the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran` | exploratory 237 tables, 86.2 s; prevailing 3 tables, 1.3 s |
| 6 | OZLOTTO `the fair-law walks' calculation time, for the walks received, summed where they ran` | 4 walks, 27.3 s (longest 8.7 s) |
| 6 | OZLOTTO `the ranking reports' calculation time, for the draws received, summed where they were made` | 237 draws, 86.6 s |

As the task file requires these to be said:

- The `calculation time` figures are the time each phase's tasks took, summed where they ran (worker wall time),
  which is neither the job's elapsed time nor CPU time, nor what one process would take.
- The memory figures are working sets, which count shared pages: their sum overstates what the processes used
  together. (`psutil 7.2.2` was installed, so they were measured.)

## The folder this task created under D:\DELETE_ME

`D:\DELETE_ME\a_p_r_i_r\T035`, holding `c05_DEV`, `backups` (with `DEV_20261205_113258_before_the_rebuild.zip` and
`DEV_20261205_120442_after_job.zip`), `tmp`, `files.txt` and `run_rebuild.txt`.

It was NOT removed. The task file says the files stay there and the owner deletes the folder himself when he wishes
(the permission settings refuse `rm`), and rulebook section 2A item 9 requires that on a STOP the folder be left
exactly as it is, so that the web chat can ask for what it holds. Nothing was run again, nothing was undone, and no
lock was removed.

Not created, the STOP having come first: `s_DEV`, `tmp_suite`, `run_reports.txt`, `manifest_after_rebuild.json`,
`suite.txt`. No `gate_errors.txt` was written: no `STOP: an unexpected fault: ...` line was printed, the STOP being
the comparison tool's own judgement printed as its result.

## Clean-up

None. See "The folder this task created under D:\DELETE_ME" above.

## Deviations

- Step 2's command was run with `; echo "EXIT $?"` appended. Step 2 is the only step whose command the task file
  gives without that `echo`, and it expects "exit code 0" rather than an `EXIT` line; the exit code returned was 0,
  as expected. Nothing else was added to, removed from or reordered in any command.
- Step 6 was started in the background and waited for, as the task file's "The long steps (6, 9 and 11)" directs.
  The command itself was unchanged.
- Step 8's second command (the manifest) and steps 9, 10, 11 and 12 were not run, and no diagnostic rebuild was
  made: the STOP at step 8. The task file sends a STOP to step 13 (the report), which is why step 12 was not run
  either.
- The report file was written with the runner's file-writing tool rather than a shell heredoc: the permission
  settings refused the shell command that would have written it. The file's place and contents are unaffected.

## Observations

- Step 4 printed no environment difference: `Python: stored results made with 3.15.2; this Python 3.15.2 (the
  same)` and `packages: 88 the same; 0 at another version; 0 not installed now; 0 installed since`. The environment
  was recorded, so there is no NOT RECORDED note and no `DIFFERENT` on either line.
- No `WARNING` line was printed by any step, and no other warning by any step.
- Step 3 printed `the suite's worker equality tests will compare 1 worker with [2, 4]`, naming `[2, 4]` as the task
  file requires. The suite itself (step 11) was not run.
- No line shown by step 6's `grep` was left out of this report: none held a draw's numbers, forecast or score. The
  draw numbers in step 6's and step 8's lines are labels (which draw a task or a file belongs to), as the task file
  permits.
- The files step 8 named are listed in its output above exactly as printed. All of them belong to one draw,
  `d01711`, which is OZLOTTO's latest draw on file (step 4: "through draw 1711"); the two files missing in the tree
  are that draw's `next_draw` print-outs. POWERBALL compared equal throughout: 13022 of 13022 ranking reports the
  same, 13034 files by name in both, missing 0, not in the backup 0.
- Step 8's lines above `REPORTS: DIFFERENT` also record, for both games: `the tree's reports are current by the
  system's staleness rule: yes`, `coverage the same as the backup's (draws held, complete, workbooks asked for):
  yes`, `missing 0, unexpected 0`, `NOT CURRENT 0`, `pending 0`, and `inventory exactly current: yes`.
- Step 7, run before step 8, printed `RESULT: SAME` for the science of both games, with `missing 0, unexpected 0,
  changed 0` on each of its ten per-game lines.
