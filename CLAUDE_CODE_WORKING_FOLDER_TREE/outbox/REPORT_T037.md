# REPORT_T037 - C05: TASK_T036's step 5 run again (the owner watching the PC's temperatures), then steps 6 to 8

RESULT: PASS

- Task file: inbox/TASK_T037.md at main-repository commit b481d44527475505f928654ae26a052d083b10ff
- Run by: Claude Code (local runner), 5 December 2026, about 15:40 to 16:27 as the PC reports the time (+1030)
- Owner options used: none (the task file gives none)
- Machine: Windows 11 Pro 10.0.26300; Python 3.15.2 at
  E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe
- Every step ran and gave the lines and the exit code the task file expects. The two long steps (4 and 6) were
  started in the background, unchanged, and waited for; the runner ended nothing, pressed no Ctrl+C, and started
  nothing else of the task while either was in flight. Step 4's run, which was stopped in TASK_T036 after 5.3
  minutes, this time finished on its own in 17.4 minutes with exit code 0.

## Steps

| Step | What | Exit code | Result line |
|---|---|---|---|
| 1 | The rulebook in force, the repository's state, the reviewed files | 0 (each command) | `1`; all six object hashes as expected; `4dfb80af` |
| 2 | The scratch tree holds no lock | 0 | `JOB_LOG.jsonl` listed, no `TREE.lock` |
| 3 | DEV's Python, its packages, the processors, the free space | 0 | `ENVIRONMENT PASS` |
| 4a | Free space for the reports' run | 0 | `SPACE PASS` |
| 4b | Every report again with a workbook for every scored draw, 4 workers | 0 | `REPORTS - END - 2026-12-05 16:02 - every report asked for is made and current.` |
| 5a | What the reports' runs changed, against the manifest kept at TASK_T036's step 4 | 0 | `AFTER ALL: PASS` |
| 5b | The sizes | 0 | `SIZES DONE` |
| 6a | A second copy of DEV's software for the suite | 0 | `COPY PASS` |
| 6b | DEV's whole test suite on Windows | 0 | `TESTS RUN 1148; FAILURES 0; ERRORS 0; SKIPPED 0`; `OK` |
| 7 | Nothing of the repository was changed by this task | 0 | no output |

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
b481d44527475505f928654ae26a052d083b10ff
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
ls "D:/DELETE_ME/a_p_r_i_r/T035/c05_DEV/records"; echo "EXIT $?"
```

Output:

```
JOB_LOG.jsonl
EXIT 0
```

### Step 3

Command:

```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" environment --need-workers 4 --need-gb 10; echo "EXIT $?"
```

Output:

```
3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)]
E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv
processors: 24 (usable by this Python: 24; at least 4 needed)
the suite's worker equality tests will compare 1 worker with [2, 4] (tests/test_research_job_workers.py and test_research_report_workers.py, MORE_WORKERS)
numpy 2.5.5
scipy 1.18.1
xlsxwriter 3.3.4
psutil 7.2.2
physical memory: 31.9 GB; available now 21.1 GB
free space where the scratch folder is (D:\DELETE_ME): 407 GB (at least 10 GB needed)
ENVIRONMENT PASS
EXIT 0
```

### Step 4

Command:

```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" space --need-gb 5; echo "EXIT $?"
```

Output:

```
free space where the scratch folder is (D:\DELETE_ME): 407 GB (at least 5 GB needed)
SPACE PASS
EXIT 0
```

Command (started in the background, unchanged, as the task file's paragraph on the long steps directs):

```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\run_reports.txt" --ipc reports ALL --workbooks; echo "EXIT $?"; grep -E "^(REPORTS - (START|END)|IPC \(|THE |A STOP is a STOP|REFUSED|WARNING)|: reports made: |: seconds: |calculation time|NOT CURRENT|s so far\.|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T035/run_reports.txt"
```

Output (the program's own lines, the `EXIT` line and the lines the `grep` shows):

```
RUN reports ALL --workbooks: exit code 0; elapsed 1041 s (17.4 minutes)
MEMORY (working sets, sampled each second; a working set counts pages shared with other processes, so the sum overstates what they used together): 6 processes seen in all, at most 6 at once; the sum at one moment at most 3017 MB; each process at most, largest first: 696, 691, 690, 685, 498, 4 MB; the PC's available memory at least 18.0 GB during the run; swap in use 0.0 GB before, at most 0.7 GB during
EXIT 0
REPORTS - START - 2026-12-05 15:45 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV - ALL --workbooks
POWERBALL ranking reports: 103 calculated, 103 of 449 delivered; in flight: draw 1248 2 s since handed out; draw 1250 2 s since handed out; draw 1249 2 s since handed out; draw 1251 1 s since handed out; 60 s so far.
POWERBALL ranking reports: 156 calculated, 155 of 449 delivered; in flight: draw 1304 0 s since handed out; draw 1301 4 s since handed out; draw 1302 2 s since handed out; draw 1303 0 s since handed out; 120 s so far.
POWERBALL ranking reports: 196 calculated, 196 of 449 delivered; in flight: draw 1343 2 s since handed out; draw 1341 5 s since handed out; draw 1342 5 s since handed out; draw 1344 2 s since handed out; 180 s so far.
POWERBALL ranking reports: 231 calculated, 231 of 449 delivered; in flight: draw 1379 2 s since handed out; draw 1377 3 s since handed out; draw 1378 3 s since handed out; draw 1376 6 s since handed out; 241 s so far.
POWERBALL ranking reports: 261 calculated, 261 of 449 delivered; in flight: draw 1406 7 s since handed out; draw 1408 1 s since handed out; draw 1407 7 s since handed out; draw 1409 1 s since handed out; 301 s so far.
POWERBALL ranking reports: 288 calculated, 287 of 449 delivered; in flight: draw 1436 0 s since handed out; draw 1433 8 s since handed out; draw 1435 6 s since handed out; draw 1434 7 s since handed out; 361 s so far.
POWERBALL ranking reports: 315 calculated, 315 of 449 delivered; in flight: draw 1460 7 s since handed out; draw 1461 2 s since handed out; draw 1463 1 s since handed out; draw 1462 1 s since handed out; 422 s so far.
POWERBALL ranking reports: 338 calculated, 338 of 449 delivered; in flight: draw 1486 1 s since handed out; draw 1485 5 s since handed out; draw 1484 9 s since handed out; draw 1483 9 s since handed out; 483 s so far.
POWERBALL ranking reports: 361 calculated, 361 of 449 delivered; in flight: draw 1506 9 s since handed out; draw 1509 2 s since handed out; draw 1507 5 s since handed out; draw 1508 3 s since handed out; 543 s so far.
POWERBALL ranking reports: 383 calculated, 383 of 449 delivered; in flight: draw 1530 5 s since handed out; draw 1529 6 s since handed out; draw 1531 1 s since handed out; draw 1528 7 s since handed out; 603 s so far.
POWERBALL ranking reports: 403 calculated, 403 of 449 delivered; in flight: draw 1548 7 s since handed out; draw 1550 6 s since handed out; draw 1551 4 s since handed out; draw 1549 7 s since handed out; 664 s so far.
POWERBALL ranking reports: 426 calculated, 426 of 449 delivered; in flight: draw 1572 3 s since handed out; draw 1573 3 s since handed out; draw 1571 8 s since handed out; draw 1574 2 s since handed out; 724 s so far.
POWERBALL ranking reports: 446 calculated, 446 of 449 delivered; in flight: draw 1592 8 s since handed out; draw 1593 5 s since handed out; draw 1591 10 s since handed out; 784 s so far.
POWERBALL: reports made: 13470 ranking files written for 449 draws, 8490 removed; 0 other report files written, 0 removed
POWERBALL: seconds: reading 4.0, laws 64.8 (fair-law walks 115.2, summed where they ran), tables 51.1, text 151.7, CSV 102.8, workbooks 2764.9, print-outs 0.4
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the elapsed time): 449 draws, 3059.8 s (longest 13.4 s, draw 1592).
OZLOTTO ranking reports: 140 calculated, 140 of 237 delivered; in flight: draw 1616 2 s since handed out; draw 1615 2 s since handed out; draw 1618 1 s since handed out; draw 1617 1 s since handed out; 60 s so far.
OZLOTTO ranking reports: 205 calculated, 205 of 237 delivered; in flight: draw 1680 3 s since handed out; draw 1683 1 s since handed out; draw 1682 1 s since handed out; draw 1681 2 s since handed out; 120 s so far.
OZLOTTO: reports made: 5451 ranking files written for 237 draws, 5215 removed; 0 other report files written, 0 removed
OZLOTTO: seconds: reading 1.5, laws 13.9 (fair-law walks 22.1, summed where they ran), tables 12.8, text 37.1, CSV 29.0, workbooks 512.5, print-outs 0.2
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the elapsed time): 237 draws, 586.9 s (longest 5.2 s, draw 1710).
REPORTS - END - 2026-12-05 16:02 - every report asked for is made and current.
IPC (sent by the job to its workers, as pickled; this measuring run only): 702 messages, 64.1 MB in all, the largest 423851 bytes
IPC (received by the job from its workers, as pickled; this measuring run only): 718 messages, 2925.8 MB in all, the largest 8549027 bytes
```

### Step 5

Command:

```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" check-after-all "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\manifest_after_rebuild.json"; echo "EXIT $?"
```

Output:

```
outside the reports folders: 744 files; changed, removed or added: 0
reports folders: 18261 files before, 18945 after; removed 0; changed (the two side files apart) 0; added 684, of which not ranking reports 0
POWERBALL: reports: ranking reports held for 449 of 449 scored draws (complete coverage: yes; workbooks asked for 449 draws); ranking files expected 13470, on disk 13470; other report files expected 12, on disk 12; missing 0, unexpected 0; workbooks 449, whole ZIP files 449; made_times.csv: 13480 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
OZLOTTO: reports: ranking reports held for 237 of 237 scored draws (complete coverage: yes; workbooks asked for 237 draws); ranking files expected 5451, on disk 5451; other report files expected 12, on disk 12; missing 0, unexpected 0; workbooks 237, whole ZIP files 237; made_times.csv: 5461 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
file form (RAT-142): 19209 files checked; faults 0
AFTER ALL: PASS
EXIT 0
```

Command:

```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" sizes "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV"; echo "EXIT $?"
```

Output:

```
POWERBALL: reports: 13482 files, 2321 MB; draws with ranking reports: 449; workbooks: 449, the largest 5267523 bytes; the largest draw's files together (an estimate of the largest reply for one draw): 8545677 bytes (d01593)
OZLOTTO: reports: 5463 files, 601 MB; draws with ranking reports: 237; workbooks: 237, the largest 2201637 bytes; the largest draw's files together (an estimate of the largest reply for one draw): 4425122 bytes (d01710)
SIZES DONE
EXIT 0
```

### Step 6

Command:

```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T035/files_t037.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T035\files_t037.txt" "D:\DELETE_ME\a_p_r_i_r\T035\s_DEV"; echo "EXIT $?"
```

Output:

```
files listed: 475; copied and read back: 475; families kept: all
COPY PASS
EXIT 0
```

Command (started in the background, unchanged, as the task file's paragraph on the long steps directs):

```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T035\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T035/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T035/suite.txt"; tail -3 "D:/DELETE_ME/a_p_r_i_r/T035/suite.txt"
```

Output (the `EXIT` line and the lines the `grep` and the `tail` show):

```
EXIT 0
Python: E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe; temporary folder: D:\DELETE_ME\a_p_r_i_r\T035\tmp_suite
TESTS RUN 1148; FAILURES 0; ERRORS 0; SKIPPED 0

OK
TESTS RUN 1148; FAILURES 0; ERRORS 0; SKIPPED 0
```

No `SKIPPED:` line was printed (the count is 0), so no test of the workers was skipped.

### Step 7

Command:

```
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE doc exchange
```

Output (exit code 0): no output.

## The measurements

Of a whole reports run this time: every report asked for was made and is current (449 POWERBALL draws and 237
OZLOTTO draws, a workbook for every scored draw of each), so unlike TASK_T036's stopped run these are the
measurements of the whole load.

| What | As printed | Label |
|---|---|---|
| The measuring run | `RUN reports ALL --workbooks: exit code 0; elapsed 1041 s (17.4 minutes)` | the measuring run |
| Memory | `6 processes seen in all, at most 6 at once; the sum at one moment at most 3017 MB; each process at most, largest first: 696, 691, 690, 685, 498, 4 MB` | memory working sets overstate shared pages |
| The PC during it | `available memory at least 18.0 GB during the run; swap in use 0.0 GB before, at most 0.7 GB during` | the measuring run |
| POWERBALL ranking reports | `449 draws, 3059.8 s (longest 13.4 s, draw 1592)` | worker wall time summed, not elapsed or CPU time |
| POWERBALL fair-law walks | `fair-law walks 115.2, summed where they ran` (within its `seconds:` line) | worker wall time summed, not elapsed or CPU time |
| OZLOTTO ranking reports | `237 draws, 586.9 s (longest 5.2 s, draw 1710)` | worker wall time summed, not elapsed or CPU time |
| OZLOTTO fair-law walks | `fair-law walks 22.1, summed where they ran` (within its `seconds:` line) | worker wall time summed, not elapsed or CPU time |
| IPC out | `702 messages, 64.1 MB in all, the largest 423851 bytes` | the measuring run only |
| IPC in | `718 messages, 2925.8 MB in all, the largest 8549027 bytes` | the measuring run only |
| POWERBALL largest reply for one draw | `8545677 bytes (d01593)` (largest workbook `5267523 bytes`) | an estimate of the largest reply for one draw |
| OZLOTTO largest reply for one draw | `4425122 bytes (d01710)` (largest workbook `2201637 bytes`) | an estimate of the largest reply for one draw |

## What the project owner told the runner about the temperatures

Nothing. The project owner sent the runner no message at any time between starting the task and this report: no
temperature reading, no `STOP`, and so no check of whether any `python.exe` process of the job was left. Both long
steps (4 and 6) ran to their own end with exit code 0, and no process was ended by anyone during either. The runner
has therefore no temperature figure to record.

## What this task added to D:\DELETE_ME\a_p_r_i_r\T035

Added by this task: `files_t037.txt`, `s_DEV`, `tmp_suite`, `suite.txt`. `run_reports.txt` was written over by step
4 (it held TASK_T036's stopped run). No `gate_errors.txt` was written (no unexpected fault was kept). The folders
`tmp`, `backups` and `c05_DEV` and the files `files.txt`, `files_t036.txt`, `manifest_after_rebuild.json` and
`run_rebuild.txt` were there before this task; `tmp` was used by this task's commands for their temporary files.
Nothing was removed. The scratch tree `c05_DEV` was changed only by step 4's own run.

## Clean-up

None. The task file does not ask for any, and says the project owner deletes `D:\DELETE_ME\a_p_r_i_r\T035` himself
when he wishes.

## Deviations

None. Every step was run in order, exactly as the task file writes it, and nothing else was run.

## Observations

- No `WARNING` line was printed at any step, and no other warning was seen. A case-insensitive search for `warn` in
  both `run_reports.txt` and `suite.txt` finds 0 lines in each.
- Step 4 printed one `calculation time` line per game, for the ranking reports. Each game's fair-law walk time
  appears inside its own `seconds:` line (`fair-law walks 115.2, summed where they ran` and `fair-law walks 22.1,
  summed where they ran`) rather than as a separate `calculation time` line, as it did in TASK_T036's stopped run,
  where no `seconds:` line was reached.
- Step 4's elapsed time was 1041 s against the 319 s at which TASK_T036's run of the same command was stopped. Its
  `MEMORY` line counts the same 6 processes, at most 6 at once; the largest working sets are higher than
  TASK_T036's (696 MB against 538 MB), and the run reached the workbook work for every scored draw, which
  TASK_T036's did not.
- The shell's own exit status for step 4's and step 6's whole command lines was 0; each step's exit code is the one
  its `EXIT` line prints, which is 0 in both.
- Step 5's `reports folders` line reports 684 files added since the manifest kept at TASK_T036's step 4, of which
  not ranking reports 0, and 0 removed and 0 changed; the `ranking files expected` counts rose with the workbooks
  asked for every scored draw (POWERBALL 13470, OZLOTTO 5451).
- Step 6's suite skipped nothing (`SKIPPED 0`), where the task file allows a non-zero count; the count in the
  cloud named by the task file, 1148 tests run, is the count this run printed.
