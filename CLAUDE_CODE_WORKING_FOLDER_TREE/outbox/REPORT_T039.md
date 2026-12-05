# REPORT_T039 - an experiment: every report made again at 8 workers, against what 4 workers made

RESULT: PASS

- Task file: inbox/TASK_T039.md at main-repository commit 40ab083779b81772c683600971c5fdfc9321293d
- Run by: Claude Code (local runner), 5 December 2026, about 17:05 to 17:26 as the PC reports the time (+1030)
- Owner options used: none (the task file gives none)
- Machine: Windows 11 Pro 10.0.26300; Python 3.15.2 at
  E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe
- Every step ran and gave the lines and the exit code the task file expects. The long step (5) was started in the
  background, unchanged, and waited for; the runner ended nothing, pressed no Ctrl+C, and started nothing else of
  the task while it was in flight. The reports' run finished on its own in 9.7 minutes with exit code 0, against
  17.4 minutes at 4 workers in TASK_T037. Step 7's comparison against the manifest of step 4 gives
  `AFTER ALL: PASS`: 18945 report files before and after, removed 0, changed (the two side files apart) 0, added 0,
  and outside the reports folders 744 files with 0 changed, removed or added. The settings file holds `workers = 4`
  at the end (step 6).

## Steps

| Step | What | Exit code | Result line |
|---|---|---|---|
| 1 | The rulebook in force, the repository's state, the reviewed files | 0 (each command) | `1`; all six object hashes as expected; `4dfb80af` |
| 2 | The scratch tree holds no lock; its settings are as TASK_T035 wrote them | 0 | `JOB_LOG.jsonl` listed, no `TREE.lock`; the twelve lines with `workers = 4` |
| 3 | DEV's Python, its packages, the processors (8 needed), the free space | 0 | `ENVIRONMENT PASS` |
| 4 | A manifest of the tree as TASK_T037 left it | 0 | `MANIFEST MADE` (19689 files, 3013 MB) |
| 5a | The settings written in full with `workers = 8` | 0 | the twelve lines with `workers = 8`, every path under `D:\DELETE_ME\` |
| 5b | Free space for the reports' run | 0 | `SPACE PASS` |
| 5c | Every report made again with a workbook for every scored draw, 8 workers | 0 | `REPORTS - END - 2026-12-05 17:23 - every report asked for is made and current.` |
| 6 | The settings written back in full with `workers = 4` | 0 | the twelve lines of step 2 exactly |
| 7 | THE COMPARISON: every file of the tree against the manifest of step 4 | 0 | `AFTER ALL: PASS` |
| 8 | Nothing of the repository was changed by this task | 0 | no output |

## Outputs

### Step 1

Command:

```
grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
```

Output (exit code 0):

```
1
```

Command:

```
git rev-parse HEAD
```

Output (exit code 0):

```
40ab083779b81772c683600971c5fdfc9321293d
```

Command:

```
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
```

Output (exit code 0): no output.

Command:

```
git rev-parse HEAD:a_p_r_i_r_DEV/src/research/work_pool.py HEAD:a_p_r_i_r_DEV/src/research/ov1_numeric.py HEAD:a_p_r_i_r_DEV/src/updater HEAD:a_p_r_i_r_DEV/src/methods/_common/canonical_encoding.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
```

Output (exit code 0):

```
4da129c23233707abe12147dfd49e152d8e5525c
8706e015809c35ed889a70247ad2ac065a509d40
6546fa94a3b0e31b68af227ac94618a83064d6c7
246a8a2db6214fffe3fa10a1793a21c3dc97e560
9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0
cff66cf905ced8e8ecc011a8b870c1d39ef00b58
```

All six are the hashes the task file expects, in that order.

Command:

```
git log --oneline -1 -- a_p_r_i_r_DEV
```

Output (exit code 0):

```
4dfb80af The manual's words for the workers and the file form ratified (RAT-149, entry 694)
```

### Step 2

Command:

```
ls "D:/DELETE_ME/a_p_r_i_r/T035/c05_DEV/records"; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T035/c05_DEV/ENVIRONMENT.ini"; echo "EXIT $?"
```

Output:

```
JOB_LOG.jsonl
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
EXIT 0
```

The records folder holds `JOB_LOG.jsonl` and no `TREE.lock`. The settings are the twelve lines the task file gives,
with `workers = 4`.

### Step 3

Command:

```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" environment --need-workers 8 --need-gb 10; echo "EXIT $?"
```

Output:

```
3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)]
E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv
processors: 24 (usable by this Python: 24; at least 8 needed)
the suite's worker equality tests will compare 1 worker with [2, 4] (tests/test_research_job_workers.py and test_research_report_workers.py, MORE_WORKERS)
numpy 2.5.5
scipy 1.18.1
xlsxwriter 3.3.4
psutil 7.2.2
physical memory: 31.9 GB; available now 20.0 GB
free space where the scratch folder is (D:\DELETE_ME): 406 GB (at least 10 GB needed)
ENVIRONMENT PASS
EXIT 0
```

### Step 4

Command:

```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" manifest "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\manifest_before_t039.json"; echo "EXIT $?"
```

Output:

```
manifest: 19689 files, 3013 MB, kept in D:\DELETE_ME\a_p_r_i_r\T035\manifest_before_t039.json
MANIFEST MADE
EXIT 0
```

### Step 5

Command (the settings written in full with `workers = 8`):

```
printf '%s\r\n' '[environment]' 'role = DEV' 'workers = 8' '[DEV]' 'tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV' 'backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV' '[QA]' 'tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_QA' 'backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\QA' '[PROD]' 'tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_PROD' 'backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\PROD' > "D:/DELETE_ME/a_p_r_i_r/T035/c05_DEV/ENVIRONMENT.ini"; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T035/c05_DEV/ENVIRONMENT.ini"; echo "EXIT $?"
```

Output:

```
EXIT 0
[environment]
role = DEV
workers = 8
[DEV]
tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV
[QA]
tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\QA
[PROD]
tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\PROD
EXIT 0
```

The twelve lines of step 2 with `workers = 8` in place of `workers = 4` and no other difference; every path lies
under `D:\DELETE_ME\`.

Command (the free space):

```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" space --need-gb 5; echo "EXIT $?"
```

Output:

```
free space where the scratch folder is (D:\DELETE_ME): 406 GB (at least 5 GB needed)
SPACE PASS
EXIT 0
```

Command (the measuring run, started in the background unchanged and waited for):

```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\run_reports.txt" --ipc reports ALL --workbooks; echo "EXIT $?"; grep -E "^(REPORTS - (START|END)|IPC \(|THE |A STOP is a STOP|REFUSED|WARNING)|: reports made: |: seconds: |calculation time|NOT CURRENT|s so far\.|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T035/run_reports.txt"
```

Output (the program's own lines, the `EXIT` line and the lines the `grep` shows):

```
RUN reports ALL --workbooks: exit code 0; elapsed 579 s (9.7 minutes)
MEMORY (working sets, sampled each second; a working set counts pages shared with other processes, so the sum overstates what they used together): 10 processes seen in all, at most 10 at once; the sum at one moment at most 5258 MB; each process at most, largest first: 684, 682, 677, 674, 670, 669, 659, 653, 496, 4 MB; the PC's available memory at least 14.2 GB during the run; swap in use 0.7 GB before, at most 0.7 GB during
EXIT 0
REPORTS - START - 2026-12-05 17:13 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV - ALL --workbooks
POWERBALL ranking reports: 147 calculated, 147 of 449 delivered; in flight: draw 1299 0 s since handed out; draw 1298 0 s since handed out; draw 1295 2 s since handed out; draw 1294 4 s since handed out; draw 1293 4 s since handed out; draw 1292 4 s since handed out; draw 1297 0 s since handed out; draw 1296 1 s since handed out; 60 s so far.
POWERBALL ranking reports: 223 calculated, 223 of 449 delivered; in flight: draw 1370 5 s since handed out; draw 1369 6 s since handed out; draw 1375 2 s since handed out; draw 1373 3 s since handed out; draw 1374 2 s since handed out; draw 1372 4 s since handed out; draw 1371 5 s since handed out; draw 1368 6 s since handed out; 120 s so far.
POWERBALL ranking reports: 284 calculated, 284 of 449 delivered; in flight: draw 1432 3 s since handed out; draw 1434 2 s since handed out; draw 1431 6 s since handed out; draw 1429 8 s since handed out; draw 1430 7 s since handed out; draw 1436 1 s since handed out; draw 1433 2 s since handed out; draw 1435 2 s since handed out; 181 s so far.
POWERBALL ranking reports: 335 calculated, 335 of 449 delivered; in flight: draw 1480 9 s since handed out; draw 1481 8 s since handed out; draw 1485 2 s since handed out; draw 1486 1 s since handed out; draw 1487 1 s since handed out; draw 1484 6 s since handed out; draw 1482 7 s since handed out; draw 1483 6 s since handed out; 242 s so far.
POWERBALL ranking reports: 380 calculated, 380 of 449 delivered; in flight: draw 1527 5 s since handed out; draw 1529 3 s since handed out; draw 1525 8 s since handed out; draw 1526 7 s since handed out; draw 1528 4 s since handed out; draw 1532 1 s since handed out; draw 1530 1 s since handed out; draw 1531 1 s since handed out; 302 s so far.
POWERBALL ranking reports: 421 calculated, 421 of 449 delivered; in flight: draw 1567 9 s since handed out; draw 1569 7 s since handed out; draw 1572 4 s since handed out; draw 1566 11 s since handed out; draw 1568 7 s since handed out; draw 1571 5 s since handed out; draw 1570 6 s since handed out; draw 1573 4 s since handed out; 362 s so far.
POWERBALL: reports made: 13470 ranking files written for 449 draws, 13470 removed; 0 other report files written, 0 removed
POWERBALL: seconds: reading 1.5, laws 63.6 (fair-law walks 115.5, summed where they ran), tables 53.8, text 151.4, CSV 107.5, workbooks 2769.1, print-outs 0.3
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the elapsed time): 449 draws, 3070.7 s (longest 13.1 s, draw 1590).
OZLOTTO ranking reports: 193 calculated, 192 of 237 delivered; in flight: draw 1675 0 s since handed out; draw 1670 3 s since handed out; draw 1674 0 s since handed out; draw 1672 1 s since handed out; draw 1671 2 s since handed out; draw 1669 3 s since handed out; draw 1668 3 s since handed out; draw 1673 1 s since handed out; 60 s so far.
OZLOTTO: reports made: 5451 ranking files written for 237 draws, 5451 removed; 0 other report files written, 0 removed
OZLOTTO: seconds: reading 0.6, laws 13.8 (fair-law walks 21.2, summed where they ran), tables 15.0, text 39.3, CSV 32.4, workbooks 537.9, print-outs 0.2
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the elapsed time): 237 draws, 620.0 s (longest 5.4 s, draw 1711).
REPORTS - END - 2026-12-05 17:23 - every report asked for is made and current.
IPC (sent by the job to its workers, as pickled; this measuring run only): 706 messages, 64.1 MB in all, the largest 423851 bytes
IPC (received by the job from its workers, as pickled; this measuring run only): 742 messages, 2925.8 MB in all, the largest 8549027 bytes
```

Each progress line names eight draws in flight. No `STOP:` line, no other END line, no `NOT CURRENT`, no `WARNING`.

### Step 6

Command:

```
printf '%s\r\n' '[environment]' 'role = DEV' 'workers = 4' '[DEV]' 'tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV' 'backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV' '[QA]' 'tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_QA' 'backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\QA' '[PROD]' 'tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_PROD' 'backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\PROD' > "D:/DELETE_ME/a_p_r_i_r/T035/c05_DEV/ENVIRONMENT.ini"; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T035/c05_DEV/ENVIRONMENT.ini"; echo "EXIT $?"
```

Output:

```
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
EXIT 0
```

### Step 7

Command:

```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" check-after-all "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\manifest_before_t039.json"; echo "EXIT $?"
```

Output:

```
outside the reports folders: 744 files; changed, removed or added: 0
reports folders: 18945 files before, 18945 after; removed 0; changed (the two side files apart) 0; added 0, of which not ranking reports 0
POWERBALL: reports: ranking reports held for 449 of 449 scored draws (complete coverage: yes; workbooks asked for 449 draws); ranking files expected 13470, on disk 13470; other report files expected 12, on disk 12; missing 0, unexpected 0; workbooks 449, whole ZIP files 449; made_times.csv: 13480 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
OZLOTTO: reports: ranking reports held for 237 of 237 scored draws (complete coverage: yes; workbooks asked for 237 draws); ranking files expected 5451, on disk 5451; other report files expected 12, on disk 12; missing 0, unexpected 0; workbooks 237, whole ZIP files 237; made_times.csv: 5461 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
file form (RAT-142): 19209 files checked; faults 0
AFTER ALL: PASS
EXIT 0
```

### Step 8

Command:

```
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE doc exchange
```

Output (exit code 0): no output.

## The measurements, beside TASK_T037's step 4 at 4 workers

Of a whole reports run at 8 workers: every report asked for was made and is current (449 POWERBALL draws and 237
OZLOTTO draws, a workbook for every scored draw of each), the same load TASK_T037 measured at 4 workers.

| What | At 8 workers, as printed | At 4 workers (TASK_T037 step 4) | Label |
|---|---|---|---|
| The measuring run | `RUN reports ALL --workbooks: exit code 0; elapsed 579 s (9.7 minutes)` | `elapsed 1041 s (17.4 minutes)` | the measuring run |
| Memory | `10 processes seen in all, at most 10 at once; the sum at one moment at most 5258 MB; each process at most, largest first: 684, 682, 677, 674, 670, 669, 659, 653, 496, 4 MB` | `6 processes seen in all, at most 6 at once; the sum at one moment at most 3017 MB` | memory working sets overstate shared pages |
| The PC during it | `available memory at least 14.2 GB during the run; swap in use 0.7 GB before, at most 0.7 GB during` | `available memory at least 18.0 GB during the run; swap in use 0.0 GB before, at most 0.7 GB during` | the measuring run |
| POWERBALL ranking reports | `449 draws, 3070.7 s (longest 13.1 s, draw 1590)` | `449 draws, 3059.8 s (longest 13.4 s, draw 1592)` | worker wall time summed, not elapsed or CPU time |
| POWERBALL fair-law walks | `fair-law walks 115.5, summed where they ran` (within its `seconds:` line) | `fair-law walks 115.2, summed where they ran` | worker wall time summed, not elapsed or CPU time |
| OZLOTTO ranking reports | `237 draws, 620.0 s (longest 5.4 s, draw 1711)` | `237 draws, 586.9 s (longest 5.2 s, draw 1710)` | worker wall time summed, not elapsed or CPU time |
| OZLOTTO fair-law walks | `fair-law walks 21.2, summed where they ran` (within its `seconds:` line) | `fair-law walks 22.1, summed where they ran` | worker wall time summed, not elapsed or CPU time |
| IPC out | `706 messages, 64.1 MB in all, the largest 423851 bytes` | `702 messages, 64.1 MB in all, the largest 423851 bytes` | the measuring run only |
| IPC in | `742 messages, 2925.8 MB in all, the largest 8549027 bytes` | `718 messages, 2925.8 MB in all, the largest 8549027 bytes` | the measuring run only |

The comparison of the files themselves is step 7: of the 18945 files of the reports folders, 0 were removed, 0
changed (the two side files apart) and 0 added, so every report file the 8-worker run made is byte for byte the
file 4 workers made in TASK_T037.

## What the project owner told the runner about the temperatures

Nothing. The project owner sent the runner no message at any time between starting the task and this report: no
temperature reading, no `STOP`, and so no check of whether any `python.exe` process of the job was left. Step 5's
run ran to its own end with exit code 0, and no process was ended by anyone during it. The runner has therefore no
temperature figure to record.

## What this task added to D:\DELETE_ME\a_p_r_i_r\T035

Added by this task: `manifest_before_t039.json` (step 4). `run_reports.txt` was written over by step 5 (it held
TASK_T037's run). `tmp` was used again for `TMP` and `TEMP`. No `gate_errors.txt` was written (no unexpected fault
was kept). Nothing was removed: the folder keeps everything TASK_T035, TASK_T036 and TASK_T037 left in it
(`backups`, `c05_DEV`, `files.txt`, `files_t036.txt`, `files_t037.txt`, `manifest_after_rebuild.json`,
`run_rebuild.txt`, `s_DEV`, `suite.txt`, `tmp`, `tmp_suite`). The task file asks for no clean-up, and none was done.
At the end the scratch tree's settings file holds `workers = 4` (step 6), and step 7 found it unchanged against the
manifest of step 4, so its bytes are those it held before this task.

## Clean-up

None. The task file asks for no clean-up; this task uses no task clone.

## Deviations

None of the task file's commands. Step 5's long command was started in the background, unchanged, as the task file
provides for. One note on how the report itself was written: the runner's first attempt to write this file through
its shell was refused by the permission settings, so the file was written with the runner's file-writing tool
instead. No command of the task file was refused, and nothing of the task was rerun.

## Observations

- No `WARNING` line was printed at any step, and `run_reports.txt` (17 lines) holds none.
- Step 5's `MEMORY` line counts 10 processes, at most 10 at once, against 6 and at most 6 in TASK_T037: eight
  workers in place of four, with the job and the watcher as before. The eight workers' largest working sets (684 MB
  down to 653 MB) are close to those of the four in TASK_T037 (696, 691, 690, 685 MB), and the sum at one moment
  rose from at most 3017 MB to at most 5258 MB. Available memory stayed at least 14.2 GB (18.0 GB in TASK_T037),
  and swap in use was 0.7 GB before the run and at most 0.7 GB during it.
- Step 5's progress lines each name eight draws in flight. `REPORTS - START` is stamped 17:13 and `REPORTS - END`
  17:23.
- The two games' summed worker time barely moved (POWERBALL 3070.7 s against 3059.8 s; OZLOTTO 620.0 s against
  586.9 s), while the elapsed time of the whole run fell from 1041 s to 579 s. The longest single ranking report of
  each game was a different draw than in TASK_T037.
- Step 4's manifest counts 19689 files, 3013 MB. Step 7 reports 744 files outside the reports folders and 18945 in
  them, and checked the file form of 19209 files with 0 faults.
