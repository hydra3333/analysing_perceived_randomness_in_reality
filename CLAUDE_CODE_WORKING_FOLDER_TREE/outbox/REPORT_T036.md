# REPORT_T036 - C05 continued from TASK_T035's step 8, in the same scratch folder

RESULT: STOP at step 5

- Task file: inbox/TASK_T036.md at main-repository commit afd1160a5baf422ba9b16bded6e05f0966f88bfc
- Run by: Claude Code (local runner), 5 December 2026, about 13:45 to 13:57 as the PC reports the time (+1030)
- Owner options used: none (the task file gives none)
- Machine: Windows 11 Pro 10.0.26300; Python 3.15.2 at
  E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe
- Two things stopped this task, and both are recorded below: the project owner typed `STOP` while step 5's command
  was running in the background, and step 5's command then ended on its own with its `EXIT` line printing 3 and an
  END line reading `THE RUN STOPPED`. Steps 6 to 9 were not run. Nothing was run again, reset, undone or cleaned up.

## Steps

| Step | What | Exit code | Result line |
|---|---|---|---|
| 1 | The rulebook in force, the repository's state, the reviewed files | 0 (each command) | `1`; all six object hashes as expected; `4dfb80af` |
| 2 | The scratch tree as the rebuild left it, no lock, committed software | 0 | `RESUME CHECK PASS` |
| 3 | DEV's Python, its packages, the processors, the free space | 0 | `ENVIRONMENT PASS` |
| 4a | The corrected comparison of the reports (TASK_T035's step 8) | 0 | `REPORTS: SAME` |
| 4b | A manifest of the tree as it now stands | 0 | `MANIFEST MADE` |
| 5a | Free space for the reports' run | 0 | `SPACE PASS` |
| 5b | Every report again with a workbook for every scored draw, 4 workers | 3 | `THE RUN STOPPED: its worker processes failed` - STOP |
| 6 | Not run (STOP at step 5) | - | - |
| 7 | Not run (STOP at step 5) | - | - |
| 8 | Not run (STOP at step 5) | - | - |
| 9 | The runner ran nothing in steps 1 to 5 but the commands the task file gives | - | confirmed |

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
afd1160a5baf422ba9b16bded6e05f0966f88bfc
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
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T035/files_t036.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" resume-check "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T035\files_t036.txt" "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV"; echo "EXIT $?"
```

Output:

```
real path of the scratch folder: D:\DELETE_ME; folders on the way that are links or junctions: []
the tree's lock file: none
the tree against its job's own backup DEV_20261205_120442_after_job.zip: 19005 files in the backup, 19005 in the tree; changed 0, gone 0, new 0
the tree's software against the repository's committed software: 475 files listed; different or missing 0
RESUME CHECK PASS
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
physical memory: 31.9 GB; available now 20.5 GB
free space where the scratch folder is (D:\DELETE_ME): 407 GB (at least 10 GB needed)
ENVIRONMENT PASS
EXIT 0
```

### Step 4

Command:

```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-reports "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV"; echo "EXIT $?"
```

Output:

```
the backup compared with: DEV_20261205_113258_before_the_rebuild.zip
POWERBALL: the tree's reports are current by the system's staleness rule: yes
POWERBALL: reports: ranking reports held for 449 of 449 scored draws (complete coverage: yes; workbooks asked for 0 draws); ranking files expected 13022, on disk 13022; other report files expected 12, on disk 12; missing 0, unexpected 0; workbooks 1, whole ZIP files 1; made_times.csv: 13032 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
POWERBALL: coverage the same as the backup's (draws held, complete, workbooks asked for): yes
POWERBALL: forecasts made before their result in the backup and marked made after it by the rebuild (the science comparison's MADE_LATER): 0
POWERBALL: the folder of the tree that made the reports: in the backup E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV; in the tree D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV
POWERBALL: files by name: 13034 in the backup, 13034 in the tree; in the backup only 0; in the tree only 0; not explained 0; against the names the system's rules give: missing 0; not in the backup 0
POWERBALL: RANKING REPORTS: 13022 compared (1 of them workbooks, member by member, 1 column widths set aside, each of a column holding the tree's folder); the same 13022
POWERBALL: companion texts (README, the CSVs' column texts): 4 compared; the same 4
POWERBALL: OV-1 and next-draw print-outs: 6 present in both, not judged
OZLOTTO: the tree's reports are current by the system's staleness rule: yes
OZLOTTO: reports: ranking reports held for 237 of 237 scored draws (complete coverage: yes; workbooks asked for 0 draws); ranking files expected 5215, on disk 5215; other report files expected 12, on disk 12; missing 0, unexpected 0; workbooks 1, whole ZIP files 1; made_times.csv: 5225 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
OZLOTTO: coverage the same as the backup's (draws held, complete, workbooks asked for): yes
OZLOTTO: forecasts made before their result in the backup and marked made after it by the rebuild (the science comparison's MADE_LATER): 53, of 53 methods, for draws 1711; ranking reports that count them: those of 1 draws (1711)
OZLOTTO: the report maker run in this process on the records as they are gives the files on disk for those draws, byte for byte: 23 of 23
OZLOTTO: with those 53 marks put back (in memory only), the system's own report maker made the reports of 1 draws again: 23 files
OZLOTTO: the folder of the tree that made the reports: in the backup E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV; in the tree D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV
OZLOTTO: files by name: 5229 in the backup, 5227 in the tree; in the backup only 2 (each the next-draw print-out of a draw whose forecasts the rebuild marked made after its result); in the tree only 0; not explained 0; against the names the system's rules give with the marks put back: missing 0; not in the backup 0
OZLOTTO: RANKING REPORTS: 5215 compared (1 of them workbooks, member by member, 1 column widths set aside, each of a column holding the tree's folder); the same 5215 (23 of them compared as made again with the marks put back; 16 of those are other bytes on disk, by the marks alone)
OZLOTTO: companion texts (README, the CSVs' column texts): 4 compared; the same 4
OZLOTTO: OV-1 and next-draw print-outs: 6 present in both, not judged
REPORTS: SAME
EXIT 0
```

Command:

```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" manifest "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\manifest_after_rebuild.json"; echo "EXIT $?"
```

Output:

```
manifest: 19005 files, 1644 MB, kept in D:\DELETE_ME\a_p_r_i_r\T035\manifest_after_rebuild.json
MANIFEST MADE
EXIT 0
```

### Step 5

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
RUN reports ALL --workbooks: exit code 3; elapsed 319 s (5.3 minutes)
MEMORY (working sets, sampled each second; a working set counts pages shared with other processes, so the sum overstates what they used together): 6 processes seen in all, at most 6 at once; the sum at one moment at most 2503 MB; each process at most, largest first: 538, 537, 535, 519, 495, 4 MB; the PC's available memory at least 17.9 GB during the run; swap in use 0.7 GB before, at most 0.7 GB during
EXIT 3
REPORTS - START - 2026-12-05 13:51 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV - ALL --workbooks
POWERBALL ranking reports: 131 calculated, 130 of 449 delivered; in flight: draw 1278 0 s since handed out; draw 1276 1 s since handed out; draw 1279 0 s since handed out; draw 1277 0 s since handed out; 60 s so far.
POWERBALL ranking reports: 196 calculated, 196 of 449 delivered; in flight: draw 1341 3 s since handed out; draw 1344 1 s since handed out; draw 1343 2 s since handed out; draw 1342 3 s since handed out; 120 s so far.
POWERBALL ranking reports: 242 calculated, 242 of 449 delivered; in flight: draw 1389 0 s since handed out; draw 1388 2 s since handed out; draw 1387 5 s since handed out; draw 1390 0 s since handed out; 180 s so far.
POWERBALL ranking reports: 277 calculated, 276 of 449 delivered; in flight: draw 1422 6 s since handed out; draw 1424 1 s since handed out; draw 1423 4 s since handed out; draw 1425 0 s since handed out; 241 s so far.
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the elapsed time): 4 walks, 109.4 s (longest 37.5 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the elapsed time): 283 draws, 940.2 s (longest 8.1 s, draw 1426).
REPORTS - END - 2026-12-05 13:56 - THE RUN STOPPED: its worker processes failed: worker 1 ended without being told to stop while it held draw 1430 (POWERBALL ranking reports); exit code 1: it ended or was ended from outside. No more reports were made; every report already written stands, and the draws being made stay pending; the workers have ended. Run the same command again.
IPC (sent by the job to its workers, as pickled; this measuring run only): 292 messages, 27.3 MB in all, the largest 423851 bytes
IPC (received by the job from its workers, as pickled; this measuring run only): 295 messages, 1122.2 MB in all, the largest 6623759 bytes
```

STOP at this step: the `EXIT` line prints 3 (not 0), and the END line reads `THE RUN STOPPED`. The program's closing
words `Run the same command again.` were not acted on: nothing was run again (rulebook rule 10).

### Steps 6 to 9

Not run. The task file directs that on a STOP the runner leaves the scratch folder exactly as it is and goes to the
report. Step 9's confirmation is given: in steps 1 to 5 the runner ran only the commands the task file gives, and
nothing else.

## The measurements

Of an incomplete run: step 5's run stopped after 319 s with 276 of 449 POWERBALL draws delivered and no OZLOTTO work
begun, so these are not the measurements of a whole reports run. Step 6 was not run, so there is no estimate of the
largest reply for one draw from this task.

| What | As printed | Label |
|---|---|---|
| The measuring run | `RUN reports ALL --workbooks: exit code 3; elapsed 319 s (5.3 minutes)` | the measuring run; it stopped before it finished |
| Memory | `6 processes seen in all, at most 6 at once; the sum at one moment at most 2503 MB; each process at most, largest first: 538, 537, 535, 519, 495, 4 MB` | memory working sets overstate shared pages |
| The PC during it | `available memory at least 17.9 GB during the run; swap in use 0.7 GB before, at most 0.7 GB during` | the measuring run |
| Fair-law walks | `4 walks, 109.4 s (longest 37.5 s)` | worker wall time summed, not elapsed or CPU time |
| Ranking reports | `283 draws, 940.2 s (longest 8.1 s, draw 1426)` | worker wall time summed, not elapsed or CPU time |
| IPC out | `292 messages, 27.3 MB in all, the largest 423851 bytes` | the measuring run only |
| IPC in | `295 messages, 1122.2 MB in all, the largest 6623759 bytes` | the measuring run only |

## What this task added to D:\DELETE_ME\a_p_r_i_r\T035

Added by this task: `files_t036.txt`, `manifest_after_rebuild.json`, `run_reports.txt`. No `gate_errors.txt` was
written (no unexpected fault was kept). `s_DEV`, `tmp_suite` and `suite.txt` were not created, because step 7 was not
run. The folder `tmp` was there before this task, from TASK_T035, and this task's commands used it for their
temporary files. Nothing was removed. The scratch tree `c05_DEV` was changed only by step 5's own run, which wrote
the reports it made before it stopped.

## Clean-up

None. The task file requires the scratch folder to be left exactly as it is on a STOP, and it is. The project owner
deletes `D:\DELETE_ME\a_p_r_i_r\T035` himself when he wishes.

## Deviations

- The project owner typed `STOP` while step 5's command was running in the background. The runner started nothing
  further from that moment. It did not end the running process and did not press Ctrl+C (rulebook section 2A item 6
  forbids both), so step 5's command ran on and ended by itself.
- Step 5's command then ended with its `EXIT` line printing 3 and an END line reading `THE RUN STOPPED`, which is a
  STOP by the task file's own rule for that step, whatever the owner's instruction.
- Steps 6, 7 and 8 were not run, in consequence of the STOP. Step 8's check that nothing of the repository was
  changed was therefore not made by this task. (Step 1's `git status` of `a_p_r_i_r_DEV` and
  `CLAUDE_CODE_WORKING_FOLDER_TREE/inbox` printed nothing at the start of the task, and the runner wrote nothing
  outside `CLAUDE_CODE_WORKING_FOLDER_TREE\outbox` and `D:\DELETE_ME\a_p_r_i_r\T035`.)
- Nothing was run again, retried, reset or undone.

## Observations

- No `WARNING` line was printed at any step, and no other warning was seen.
- Step 5's END line names the fault as printed: `worker 1 ended without being told to stop while it held draw 1430
  (POWERBALL ranking reports); exit code 1: it ended or was ended from outside.` The runner did not end that worker
  and ran nothing else while the command was in flight.
- The owner's `STOP` reached the runner while step 5's command was running; the command's END line is timed
  `2026-12-05 13:56`.
- The shell's own exit status for step 5's whole command line was 0, because the line ends with the `grep`. The
  step's exit code is the one its `EXIT` line prints, which is 3.
- Step 4's POWERBALL and OZLOTTO `reports:` lines each print `workbooks asked for 0 draws` and `workbooks 1`, as at
  the end of TASK_T035; step 5, which would have asked for a workbook for every scored draw, did not finish.
