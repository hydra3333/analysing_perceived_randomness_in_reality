# REPORT_T042 - worker spreading's Windows qualification on the 3900X: the gate, then real data at 10 placed workers

RESULT: PASS

- Task file: inbox/TASK_T042.md at main-repository commit 0b5ef58f3ecb0c1093ffe6b08270597a1d4c3334
- Run by: Claude Code (local runner), 7 December 2026, 00:38 to 01:20, Cen. Australia Standard Time
- Owner options used: O01 NOT agreed (the owner's GO for this task did not include it; the runner recorded this at
  step 6 and the owner did not correct it). No stop, no shutdown and no temperature was reported by the owner during
  the task.
- Machine: Microsoft Windows 11 Pro 10.0.26300; Python 3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03)
  [MSC v.1951 64 bit (AMD64)] at
  E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe

## Steps

| Step | What | Exit code | Result line |
|---|---|---|---|
| 1 | rulebook v0.10, HEAD, clean status, twelve blobs, DEV's last commit | 0 (all commands) | `1`; `0b5ef58f...`; no status output; twelve blobs as expected; `b133e8d7 Worker spreading (RAT-154): corrections for the reviewer's turn 46, on Opus` |
| 2 | the scratch folder is an ordinary folder on D:, task folder new | 0 | `SCRATCH CHECK PASS` |
| 3 | DEV's Python, packages, 24 of 24 processors, free space | 0 | `ENVIRONMENT PASS` |
| 4 | snapshot of what is read in the real DEV tree; repository blobs kept | 0; 0 | `SNAPSHOT MADE`; 13 lines as expected |
| 5 | copy of DEV's committed software; four full fingerprints | 0; 0 | `COPY PASS`; `IDENTITY: PASS` |
| 6 | the owner is ready | - | the owner replied `READY` |
| 7 | DEV's whole test suite on Windows | 0 | `TESTS RUN 1207; FAILURES 0; ERRORS 0; SKIPPED 0`; `OK` |
| 8 | the named placement tests under the strict harness | 0 | `TESTS RUN 6; FAILURES 0; ERRORS 0; SKIPPED 0`; `STRICT: PASS` |
| 9 | the gate between the parts, by machine | 0 | `GATE A: PASS` |
| 10 | the owner's thermal go | - | the owner replied `THEMAL GO`, then, asked for the exact words, `THERMAL GO` (see Deviations) |
| 11 | the scratch tree seeded from the real DEV tree's stored results | 0 | `SEED PASS` |
| 12 | the settings with the explicit `spread = auto` | 0 | `SETTINGS PASS` |
| 13 | the backup the comparison is made against | 0 | `BACKUP MADE` |
| 14 | the runner tells the owner where the start lines will be | - | said, word for word |
| 15 | the rebuild, both games, 10 placed workers; its start lines by machine | 0; 0 | `The job finished.`; `APPLIED CHECK: PASS` |
| 16 | THE PROOF: the science compared with the old engine's | 0 | `RESULT: SAME` |
| 17 | the reports compared with the stored ones; the manifest | 0; 0 | `REPORTS: SAME`; `MANIFEST MADE` |
| 18 | the owner's thermal go, again | - | the owner replied `THERMAL GO` |
| 19 | space; every report with every workbook at 10 placed workers; its start lines by machine | 0; 0; 0 | `SPACE PASS`; `REPORTS - END - ... every report asked for is made and current.`; `APPLIED CHECK: PASS` |
| 20 | what the reports' run changed; sizes; the real DEV tree; the repository | 0; 0; 0; 0 | `AFTER ALL: PASS`; `SIZES DONE`; `OUTSIDE: UNCHANGED`; no status output |

## Measurements

Copied from the lines printed above and from nowhere else. Memory figures are working sets, which count pages shared
with other processes and so overstate what the processes used together. The sizes of step 20 are an estimate. The
`calculation time` figures are worker wall time summed over the calls where the work ran, not the job's elapsed time
and not CPU time.

| What | This task (10 placed workers) | Earlier, for comparison |
|---|---|---|
| Step 13, the backup before the rebuild | 19017 files; 279 MB; made in 50 s | - |
| Step 15, the rebuild, both games (elapsed) | 872 s (14.5 minutes) | 2003 s at 4 workers (REPORT_T035) |
| Step 15, memory | 12 processes, at most 12 at once; the sum at one moment at most 3621 MB; largest process 600 MB; the PC's available memory at least 11.0 GB; swap 2.4 GB before, at most 2.4 GB during | - |
| Step 15, POWERBALL methods' calculation time (summed) | 24410 calculations, 2981.0 s | - |
| Step 15, POWERBALL OV-1 tables / fair-law walks / ranking reports (summed) | 449 tables 132.2 s and 2 tables 0.6 s; 4 walks 79.0 s; 449 draws 217.6 s | - |
| Step 15, OZLOTTO methods' calculation time (summed) | 10842 calculations, 935.9 s | - |
| Step 15, OZLOTTO OV-1 tables / fair-law walks / ranking reports (summed) | 237 tables 60.0 s and 3 tables 0.9 s; 4 walks 15.0 s; 237 draws 62.3 s | - |
| Step 19, every report with every workbook (elapsed) | 356 s (5.9 minutes) | 1041 s at 4 workers (REPORT_T037); 579 s at 8 unplaced (REPORT_T039) |
| Step 19, memory | 12 processes, at most 12 at once; the sum at one moment at most 6386 MB; largest process 685 MB; the PC's available memory at least 9.0 GB; swap 2.4 GB before, at most 2.4 GB during | - |
| Step 19, IPC sent by the job (this measuring run only) | 708 messages, 64.1 MB in all, the largest 423851 bytes | - |
| Step 19, IPC received by the job (this measuring run only) | 754 messages, 2925.8 MB in all, the largest 8549026 bytes | - |
| Step 19, POWERBALL ranking reports' calculation time (summed) | 449 draws, 2109.1 s | - |
| Step 19, OZLOTTO ranking reports' calculation time (summed) | 237 draws, 457.5 s | - |
| Step 20, sizes (an estimate) | POWERBALL 13482 files, 2321 MB, 449 workbooks, largest workbook 5267522 bytes, largest draw's files together 8545676 bytes; OZLOTTO 5463 files, 601 MB, 237 workbooks, largest workbook 2201610 bytes, largest draw's files together 4425124 bytes | - |

## The owner's words

- Step 6, asked "Part (a) starts: DEV's whole suite, then the strict placement tests. Is HWMonitor logging, with both
  CCDs visible? Reply READY to start.", the owner replied: `READY`
- Step 10, asked "Part (a) passed. Part (b) is the 10-worker rebuild on real data, then all reports: the heaviest load
  of the task. When the processor is back near idle and both CCDs read normally, reply THERMAL GO.", the owner
  replied: `THEMAL GO`. The runner continued nothing, said that the reply was not the exact words and asked for
  `THERMAL GO` or `STOP`. The owner then replied: `THERMAL GO`
- Step 18, asked "The rebuild and its proof passed. Next: every report with every workbook at 10 workers. When the
  processor is back near idle and both CCDs read normally, reply THERMAL GO.", the owner replied: `THERMAL GO`
- No temperature, no stop and no shutdown was reported by the owner at any point. The owner did not say whether he
  kept the HWMonitor log; he commits or sends it himself. The runner copied nothing out of the scratch folder but this
  report.

## What this task created under D:\DELETE_ME\

`D:\DELETE_ME\a_p_r_i_r\T042`, holding `s_DEV`, `q10_DEV`, `backups`, `tmp`, `tmp_suite`, `tmp_strict`, `files.txt`,
`outside_before.json`, `repository.txt`, `identity.txt`, `suite.txt`, `strict.txt`, `run_rebuild.txt`,
`run_reports.txt` and `manifest_after_rebuild.json`. No `gate_errors.txt` was written (no fault was kept). **Nothing
was removed**: the task file says the files stay in the scratch folder and the owner deletes it himself when he
wishes.

## Outputs

### Step 1

Command 1:
```
grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
```
```text
1
```
Exit code 0.

Command 2:
```
git rev-parse HEAD
```
```text
0b5ef58f3ecb0c1093ffe6b08270597a1d4c3334
```
Exit code 0.

Command 3:
```
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
```
No output. Exit code 0.

Command 4 (the twelve paths of the task file, exactly as the task gives them):
```
git rev-parse HEAD:a_p_r_i_r_DEV/src/research/work_pool.py HEAD:a_p_r_i_r_DEV/src/research/tree_lock.py HEAD:a_p_r_i_r_DEV/src/research/processor_layout.py HEAD:a_p_r_i_r_DEV/src/research/research_job.py HEAD:a_p_r_i_r_DEV/src/reporting/report_job.py HEAD:a_p_r_i_r_DEV/src/research/settings.py HEAD:a_p_r_i_r_DEV/src/research/ov1_numeric.py HEAD:a_p_r_i_r_DEV/src/updater HEAD:a_p_r_i_r_DEV/src/methods/_common/canonical_encoding.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T042_gate.py
```
```text
9e03b0a20dcb852bb9c364b5173b3bc55fe86808
f7414ab5adaf7f1556dd4eaa9e216d7e65bdaf60
59374e3385c214e61eeb75114de0c29b2735ab14
ce5db0a886e753f60b6d9cf4b721298034ad7852
4a95499c5e5156ca33daee40679ccc753d1f2ec5
9e60a7396627b27686f66e2aad1154ba4ce0895b
8706e015809c35ed889a70247ad2ac065a509d40
6546fa94a3b0e31b68af227ac94618a83064d6c7
246a8a2db6214fffe3fa10a1793a21c3dc97e560
9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0
cff66cf905ced8e8ecc011a8b870c1d39ef00b58
40cad7c5a9c31e1f98e6a2a7f4fef330642a9a74
```
Exit code 0.

Command 5:
```
git log --oneline -1 -- a_p_r_i_r_DEV
```
```text
b133e8d7 Worker spreading (RAT-154): corrections for the reviewer's turn 46, on Opus
```
Exit code 0.

### Step 2

```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T042"; echo "EXIT $?"
```
```text
real path of the scratch folder: D:\DELETE_ME
folders on the way that are links or junctions: []
task folder: D:\DELETE_ME\a_p_r_i_r\T042 (not there yet)
SCRATCH CHECK PASS
EXIT 0
```

### Step 3

```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T042/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" environment --need-workers 24 --need-gb 15; echo "EXIT $?"
```
```text
3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)]
E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv
processors: 24 (usable by this Python: 24; at least 24 needed)
the suite's worker equality tests will compare 1 worker with [2, 4] (tests/test_research_job_workers.py and test_research_report_workers.py, MORE_WORKERS)
numpy 2.5.5
scipy 1.18.1
xlsxwriter 3.3.4
psutil 7.2.2
physical memory: 31.9 GB; available now 15.1 GB
free space where the scratch folder is (D:\DELETE_ME): 406 GB (at least 15 GB needed)
ENVIRONMENT PASS
EXIT 0
```

### Step 4

Command 1:
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" outside-snapshot "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\outside_before.json"; echo "EXIT $?"
```
```text
the real DEV tree, read only: source_data 19 files; results/research 18526 files; method flags 128; job log present; REPORT_SETTINGS.ini absent
snapshot kept: D:\DELETE_ME\a_p_r_i_r\T042\outside_before.json
SNAPSHOT MADE
EXIT 0
```

Command 2 (the same twelve paths as step 1's command 4, redirected to repository.txt, then DEV's last commit appended):
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git rev-parse HEAD:<the twelve paths of step 1, command 4, in that order> > "D:/DELETE_ME/a_p_r_i_r/T042/repository.txt" && git log --format=%H -1 -- a_p_r_i_r_DEV >> "D:/DELETE_ME/a_p_r_i_r/T042/repository.txt"; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T042/repository.txt"
```
```text
EXIT 0
9e03b0a20dcb852bb9c364b5173b3bc55fe86808
f7414ab5adaf7f1556dd4eaa9e216d7e65bdaf60
59374e3385c214e61eeb75114de0c29b2735ab14
ce5db0a886e753f60b6d9cf4b721298034ad7852
4a95499c5e5156ca33daee40679ccc753d1f2ec5
9e60a7396627b27686f66e2aad1154ba4ce0895b
8706e015809c35ed889a70247ad2ac065a509d40
6546fa94a3b0e31b68af227ac94618a83064d6c7
246a8a2db6214fffe3fa10a1793a21c3dc97e560
9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0
cff66cf905ced8e8ecc011a8b870c1d39ef00b58
40cad7c5a9c31e1f98e6a2a7f4fef330642a9a74
b133e8d75bd1b6c491502dc6c61f03767793482c
```

### Step 5

Command 1:
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T042/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T042\files.txt" "D:\DELETE_ME\a_p_r_i_r\T042\s_DEV"; echo "EXIT $?"
```
```text
files listed: 485; copied and read back: 485; families kept: all
COPY PASS
EXIT 0
```

Command 2:
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" identity "D:\DELETE_ME\a_p_r_i_r\T042\s_DEV" > "D:/DELETE_ME/a_p_r_i_r/T042/identity.txt" 2>&1; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T042/identity.txt"
```
```text
EXIT 0
engine: dd4a3727f37d790e832ff4a3d2376c46366438355df859c7efc4936c3a86a6d7 (as expected)
reporting: db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce (as expected)
updater: 69f204cea1c2cdf1ac81c94e12d6737db74cc86158e36dbe810bde5635a6512c (as expected)
launchers: d509ec38322be50a0a7ae2c9a61cdb7528f1def87a0c2fc3045711198d630871 (as expected)
IDENTITY: PASS
```

### Step 6

The runner said, word for word: "Part (a) starts: DEV's whole suite, then the strict placement tests. Is HWMonitor
logging, with both CCDs visible? Reply READY to start." The owner replied `READY`.

### Step 7

```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T042\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T042/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|Ran |TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T042/suite.txt"; tail -3 "D:/DELETE_ME/a_p_r_i_r/T042/suite.txt"
```
The command outlasts the ten minutes a foreground command may run: it was started unchanged in the background and
waited for, and nothing else of the task was started while it ran. It ran for about 21 minutes.
```text
EXIT 0
Python: E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe; temporary folder: D:\DELETE_ME\a_p_r_i_r\T042\tmp_suite
Ran 1207 tests in 1232.456s
TESTS RUN 1207; FAILURES 0; ERRORS 0; SKIPPED 0

OK
TESTS RUN 1207; FAILURES 0; ERRORS 0; SKIPPED 0
```
No `FAIL:`, `ERROR:` or `SKIPPED:` line was printed.

### Step 8

```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp_strict' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp_strict' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" strict-tests "D:\DELETE_ME\a_p_r_i_r\T042\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\tmp_strict" > "D:/DELETE_ME/a_p_r_i_r/T042/strict.txt" 2>&1; echo "EXIT $?"; grep -E "^(STRICT|Python:|TEST |research job equality|reports equality|every worker|TESTS RUN|NOT SHOWN|STOP)" "D:/DELETE_ME/a_p_r_i_r/T042/strict.txt"
```
Started unchanged in the background and waited for, as step 7.
```text
EXIT 0
STRICT HARNESS (TASK_T042_gate.py, not the test sources): research_fixtures.assert_applied wrapped so that every count above one must be VERIFIED; Workers.run counted for the phase "masks"; this process only
Python: E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe; temporary folder: D:\DELETE_ME\a_p_r_i_r\T042\tmp_strict
TEST test_research_job_workers.JobWithWorkersTests.test_one_two_and_four_workers_write_the_same: PASS
TEST test_research_job_workers.JobWithWorkersTests.test_eight_and_ten_placed_workers_write_the_same: PASS
TEST test_research_report_workers.ReportsWithWorkersTests.test_one_two_and_four_workers_write_the_same_and_say_the_same: PASS
TEST test_research_report_workers.ReportsWithWorkersTests.test_eight_and_ten_placed_workers_write_the_same_and_say_the_same: PASS
TEST test_research_worker_placement.WindowsPlacement.test_every_worker_reads_its_own_planned_core: PASS
TEST test_research_worker_placement.WindowsPlacement.test_a_small_pool_regression_placed: PASS
research job equality, 1 worker(s): 6 run(s) asserted; every APPLIED line "APPLIED: inline: no worker processes": yes
research job equality, 2 worker(s): 3 run(s) asserted; every APPLIED line "APPLIED: 2 of 2 workers VERIFIED on their planned cores": yes
research job equality, 4 worker(s): 3 run(s) asserted; every APPLIED line "APPLIED: 4 of 4 workers VERIFIED on their planned cores": yes
research job equality, 8 worker(s): 3 run(s) asserted; every APPLIED line "APPLIED: 8 of 8 workers VERIFIED on their planned cores": yes
research job equality, 10 worker(s): 3 run(s) asserted; every APPLIED line "APPLIED: 10 of 10 workers VERIFIED on their planned cores": yes
reports equality, 1 worker(s): 2 run(s) asserted; every APPLIED line "APPLIED: inline: no worker processes": yes
reports equality, 2 worker(s): 2 run(s) asserted; every APPLIED line "APPLIED: 2 of 2 workers VERIFIED on their planned cores": yes
reports equality, 4 worker(s): 2 run(s) asserted; every APPLIED line "APPLIED: 4 of 4 workers VERIFIED on their planned cores": yes
reports equality, 8 worker(s): 2 run(s) asserted; every APPLIED line "APPLIED: 8 of 8 workers VERIFIED on their planned cores": yes
reports equality, 10 worker(s): 2 run(s) asserted; every APPLIED line "APPLIED: 10 of 10 workers VERIFIED on their planned cores": yes
every worker's own core, 4 workers: subtest passed; mask rounds run 2 of 2: yes
every worker's own core, 10 workers: subtest passed; mask rounds run 2 of 2: yes
TESTS RUN 6; FAILURES 0; ERRORS 0; SKIPPED 0
STRICT: PASS
```

### Step 9

```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" gate-a "D:\DELETE_ME\a_p_r_i_r\T042"; echo "EXIT $?"
```
```text
repository.txt: 13 lines (want 13); not as reviewed: []
identity.txt: the four fingerprints as expected and IDENTITY: PASS: yes
suite.txt: ['TESTS RUN 1207; FAILURES 0; ERRORS 0; SKIPPED 0']
strict.txt: 19 lines of evidence each exactly once, STRICT: PASS last: yes
locks in the task folder: []
GATE A: PASS
EXIT 0
```

### Step 10

The runner said, word for word: "Part (a) passed. Part (b) is the 10-worker rebuild on real data, then all reports:
the heaviest load of the task. When the processor is back near idle and both CCDs read normally, reply THERMAL GO."
The owner replied `THEMAL GO`. The runner started nothing, said that the reply was not the exact words of the step,
and asked for `THERMAL GO` or `STOP`; the owner then replied `THERMAL GO` (see Deviations).

### Step 11

```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" seed "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\files.txt" "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" --old-engine 7010d3cec419 --old-reporting a421106cd98c --workers 10; echo "EXIT $?"
```
```text
files listed: 485; copied and read back: 485; families kept: all
COPY PASS
[environment]
role = DEV
workers = 10
[DEV]
tree_root = D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T042\backups\DEV
[QA]
tree_root = D:\DELETE_ME\a_p_r_i_r\T042\q10_QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T042\backups\QA
[PROD]
tree_root = D:\DELETE_ME\a_p_r_i_r\T042\q10_PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T042\backups\PROD
every path above lies under D:\DELETE_ME
source_data: 4 files copied by reading from the real DEV tree (each game's accepted results and their ledger)
results/research: 18526 files copied by reading from the real DEV tree
records/JOB_LOG.jsonl: copied by reading from the real DEV tree (the one file of its records folder copied)
method flags: 128 in the real DEV tree, 128 in the copy; different, missing or unexpected: 0
Python: stored results made with 3.15.2; this Python 3.15.2 (the same)
packages: 88 the same; 0 at another version; 0 not installed now; 0 installed since
engine of the software copied (the new engine): dd4a3727f37d...; engine the copied results were made with: 7010d3cec419...
POWERBALL: the stored science, read by the system's own rules: made by the old engine from the accepted results as they are (version 8, through draw 1593); 64 methods' lists and both OV-1 series match its identity (size and SHA-256) and each list was made by its method's files as they are
POWERBALL: the stored reports were made by the reporting part a421106cd98c... in the DEV tree at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV, from this science, with the default report settings, and are current by the system's staleness rule
POWERBALL: reports: ranking reports held for 449 of 449 scored draws (complete coverage: yes; workbooks asked for 0 draws); ranking files expected 13022, on disk 13022; other report files expected 12, on disk 12; missing 0, unexpected 0; workbooks 1, whole ZIP files 1; made_times.csv: 13032 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
OZLOTTO: the stored science, read by the system's own rules: made by the old engine from the accepted results as they are (version 8, through draw 1711); 64 methods' lists and both OV-1 series match its identity (size and SHA-256) and each list was made by its method's files as they are
OZLOTTO: the stored reports were made by the reporting part a421106cd98c... in the DEV tree at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV, from this science, with the default report settings, and are current by the system's staleness rule
OZLOTTO: reports: ranking reports held for 237 of 237 scored draws (complete coverage: yes; workbooks asked for 0 draws); ranking files expected 5215, on disk 5215; other report files expected 14, on disk 14; missing 0, unexpected 0; workbooks 1, whole ZIP files 1; made_times.csv: 5227 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
SEED PASS
EXIT 0
```

### Step 12

```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" settings "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" --workers 10; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T042/q10_DEV/ENVIRONMENT.ini"
```
```text
[environment]
role = DEV
workers = 10
spread = auto
[DEV]
tree_root = D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T042\backups\DEV
[QA]
tree_root = D:\DELETE_ME\a_p_r_i_r\T042\q10_QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T042\backups\QA
[PROD]
tree_root = D:\DELETE_ME\a_p_r_i_r\T042\q10_PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T042\backups\PROD
13 lines, CRLF, read back the same; every path above lies under D:\DELETE_ME
read by the tree's own settings module: role DEV; workers 10; spread auto; origins ('from ENVIRONMENT.ini', 'from ENVIRONMENT.ini')
SETTINGS PASS
EXIT 0
[environment]
role = DEV
workers = 10
spread = auto
[DEV]
tree_root = D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T042\backups\DEV
[QA]
tree_root = D:\DELETE_ME\a_p_r_i_r\T042\q10_QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T042\backups\QA
[PROD]
tree_root = D:\DELETE_ME\a_p_r_i_r\T042\q10_PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T042\backups\PROD
```

### Step 13

```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" backup "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV"; echo "EXIT $?"
```
```text
backup: D:\DELETE_ME\a_p_r_i_r\T042\backups\DEV\DEV_20261207_005114_before_the_rebuild.zip
19017 files; 279 MB; made in 50 s
BACKUP MADE
EXIT 0
```

### Step 14

The runner said, word for word: "The rebuild starts now, at 10 workers. Its start lines, with the job's and every
worker's process ID, will be in D:\DELETE_ME\a_p_r_i_r\T042\run_rebuild.txt once the job has started its workers
(usually within a minute or two, but not promised; open the file in Notepad, read-only, to read them). Until they are
there, no worker PID can be matched." and went on at once.

### Step 15

Command 1 (the lines the `grep` shows and the `EXIT` line, as "What goes into the report" says):
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\run_rebuild.txt" research --game BOTH --no-update; echo "EXIT $?"; grep -E "^(RESEARCH JOB - (START|END)|About to work:|REBUILD: |REBUILT|The job finished|THE |A STOP is a STOP|REFUSED|WARNING|Backup made:)|calculation time|s so far\.|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T042/run_rebuild.txt"
```
Started unchanged in the background and waited for; it ran about 15 minutes.
```text
RUN research --game BOTH --no-update: exit code 0; elapsed 872 s (14.5 minutes)
MEMORY (working sets, sampled each second; a working set counts pages shared with other processes, so the sum overstates what they used together): 12 processes seen in all, at most 12 at once; the sum at one moment at most 3621 MB; each process at most, largest first: 600, 484, 333, 333, 333, 333, 333, 333, 333, 332, 331, 4 MB; the PC's available memory at least 11.0 GB during the run; swap in use 2.4 GB before, at most 2.4 GB during
EXIT 0
RESEARCH JOB - START - 2026-12-07 00:52 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
REBUILD: everything, in both games (128 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
POWERBALL forecasts: 4771 calculated, 4744 delivered; in flight: E_003/POLY_MINIMAX_W52_D2_H4_V1 draw 1285 0 s since handed out; E_058/DBB_PILOT_WAVE_ALL_V1 draw 1284 0 s since handed out; E_059/DBB_PILOT_WAVE_W104_V1 draw 1284 0 s since handed out; E_003/POLY_LS_W104_D3_V1 draw 1285 0 s since handed out; E_059/DBB_PILOT_WAVE_W52_V1 draw 1284 0 s since handed out; E_003/POLY_LS_W52_D3_V1 draw 1285 0 s since handed out; E_061/DBB_LABEL_RING_K3_V1 draw 1284 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1284 0 s since handed out; E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1285 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1284 0 s since handed out; 60 s so far.
POWERBALL forecasts: 8431 calculated, 8404 delivered; in flight: E_018/MIX4_W104_C10_V1 draw 1344 0 s since handed out; E_061/DBB_LABEL_RING_K3_V1 draw 1344 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1344 0 s since handed out; E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1345 0 s since handed out; E_058/DBB_PILOT_WAVE_ALL_V1 draw 1344 0 s since handed out; E_003/POLY_LS_W104_D3_V1 draw 1345 0 s since handed out; E_059/DBB_PILOT_WAVE_W104_V1 draw 1344 0 s since handed out; E_059/DBB_PILOT_WAVE_W52_V1 draw 1344 0 s since handed out; E_003/POLY_MINIMAX_W52_D2_H4_V1 draw 1345 0 s since handed out; E_003/POLY_LS_W52_D3_V1 draw 1345 0 s since handed out; 120 s so far.
POWERBALL forecasts: 11875 calculated, 11866 delivered; in flight: E_003/POLY_MINIMAX_W52_D2_H4_V1 draw 1399 0 s since handed out; E_004/POLY_LS_W52_D2_V1 draw 1399 0 s since handed out; E_004/POLY_LS_W52_D3_V1 draw 1399 0 s since handed out; E_004/POLY_MINIMAX_W52_D2_H4_V1 draw 1399 0 s since handed out; E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1399 0 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1399 0 s since handed out; E_004/POLY_LS_W104_D3_V1 draw 1399 0 s since handed out; E_006/BETA_BERNOULLI_DECAY_149_150_V1 draw 1399 0 s since handed out; E_006/BETA_BERNOULLI_DECAY_74_75_V1 draw 1399 0 s since handed out; E_006/BETA_BERNOULLI_FULL_MEMORY_V1 draw 1399 0 s since handed out; 180 s so far.
POWERBALL forecasts: 15241 calculated, 15216 delivered; in flight: E_046/SMAP_E2_GLOBAL_V1 draw 1451 0 s since handed out; E_046/SMAP_E2_LOCAL_V1 draw 1451 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1451 0 s since handed out; E_028/SUMMARY_SUM_B3_V1 draw 1451 0 s since handed out; E_048/XMAP_E2_C52_V1 draw 1451 0 s since handed out; E_041/CTW_D8_V1 draw 1451 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1451 0 s since handed out; E_041/CTW_D12_V1 draw 1451 0 s since handed out; E_048/XMAP_E3_C52_V1 draw 1451 0 s since handed out; E_018/MIX4_W208_C10_V1 draw 1451 0 s since handed out; 240 s so far.
POWERBALL forecasts: 18447 calculated, 18430 delivered; in flight: E_059/DBB_PILOT_WAVE_W104_V1 draw 1501 0 s since handed out; E_018/MIX4_W208_C10_V1 draw 1501 0 s since handed out; E_041/CTW_D8_V1 draw 1501 0 s since handed out; E_041/CTW_D12_V1 draw 1501 0 s since handed out; E_059/DBB_PILOT_WAVE_W52_V1 draw 1501 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1501 0 s since handed out; E_057/DPP_BALANCE_DYNAMIC_V1 draw 1501 0 s since handed out; E_061/DBB_LABEL_RING_K1_V1 draw 1501 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1501 0 s since handed out; E_058/DBB_PILOT_WAVE_ALL_V1 draw 1501 0 s since handed out; 300 s so far.
POWERBALL forecasts: 21594 calculated, 21566 delivered; in flight: E_061/DBB_LABEL_RING_K3_V1 draw 1550 0 s since handed out; E_018/MIX4_W208_C10_V1 draw 1550 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1550 0 s since handed out; E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1551 0 s since handed out; E_059/DBB_PILOT_WAVE_W104_V1 draw 1550 0 s since handed out; E_003/POLY_LS_W52_D2_V1 draw 1551 0 s since handed out; E_003/POLY_MINIMAX_W52_D2_H4_V1 draw 1551 0 s since handed out; E_059/DBB_PILOT_WAVE_W52_V1 draw 1550 0 s since handed out; E_003/POLY_LS_W104_D3_V1 draw 1551 0 s since handed out; E_003/POLY_LS_W52_D3_V1 draw 1551 0 s since handed out; 360 s so far.
POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 24410 calculations (forecasts, NO_FORECASTs and failures), 2981.0 s. Slowest: E_018/MIX4_W104_C10_V1 257.7 s for 347 calls (mean 0.743 s, longest 0.99 s); E_018/MIX4_ALL_C10_V1 257.4 s for 347 calls (mean 0.742 s, longest 0.92 s); E_018/MIX4_W208_C10_V1 180.2 s for 243 calls (mean 0.742 s, longest 0.91 s); E_004/POLY_MINIMAX_W52_D3_H4_V1 171.5 s for 399 calls (mean 0.430 s, longest 0.64 s); E_003/POLY_MINIMAX_W52_D3_H4_V1 167.3 s for 399 calls (mean 0.419 s, longest 0.67 s).
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 449 tables, 132.2 s (longest 0.42 s, draw 1317); prevailing 2 tables, 0.6 s (longest 0.29 s, draw 1593).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 79.0 s (longest 29.6 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 449 draws, 217.6 s (longest 8.5 s, draw 1593).
OZLOTTO forecasts: 5206 calculated, 5171 delivered; in flight: E_018/MIX4_ALL_C10_V1 draw 1621 0 s since handed out; E_003/POLY_MINIMAX_W52_D2_H4_V1 draw 1622 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1621 0 s since handed out; E_004/POLY_LS_W104_D3_V1 draw 1622 0 s since handed out; E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1622 0 s since handed out; 60 s so far.
OZLOTTO forecasts: 9237 calculated, 9214 delivered; in flight: E_061/DBB_LABEL_RING_K3_V1 draw 1687 0 s since handed out; E_059/DBB_PILOT_WAVE_W104_V1 draw 1687 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1687 0 s since handed out; E_059/DBB_PILOT_WAVE_W52_V1 draw 1687 0 s since handed out; E_057/DPP_BALANCE_DYNAMIC_V1 draw 1687 0 s since handed out; E_057/DPP_RIVALS_STATIC_V1 draw 1687 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1687 0 s since handed out; E_003/POLY_INTERP_W52_D4_H4_V1 draw 1688 0 s since handed out; E_002/RECUR_MEDIAN_ALL_V1 draw 1688 0 s since handed out; E_018/MIX4_W208_C10_V1 draw 1687 0 s since handed out; 120 s so far.
OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 10842 calculations (forecasts, NO_FORECASTs and failures), 935.9 s. Slowest: E_018/MIX4_ALL_C10_V1 92.2 s for 135 calls (mean 0.683 s, longest 0.71 s); E_018/MIX4_W104_C10_V1 90.9 s for 135 calls (mean 0.674 s, longest 0.71 s); E_004/POLY_MINIMAX_W52_D3_H4_V1 67.1 s for 187 calls (mean 0.359 s, longest 0.41 s); E_003/POLY_MINIMAX_W52_D3_H4_V1 67.0 s for 187 calls (mean 0.358 s, longest 0.40 s); E_057/DPP_BALANCE_DYNAMIC_V1 61.8 s for 135 calls (mean 0.458 s, longest 0.52 s).
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 237 tables, 60.0 s (longest 0.37 s, draw 1579); prevailing 3 tables, 0.9 s (longest 0.33 s, draw 1711).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 15.0 s (longest 5.4 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 237 draws, 62.3 s (longest 3.6 s, draw 1711).
Backup made: D:\DELETE_ME\a_p_r_i_r\T042\backups\DEV\DEV_20261207_010415_after_job.zip
RESEARCH JOB - END - 2026-12-07 01:06 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV
REBUILT (said again): everything, in both games (128 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
The job finished.
```
No `WARNING`, `THE RUN STOPPED`, `THE JOB STOPPED`, `REFUSED` or `A STOP is a STOP` line was printed.

Command 2:
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" check-applied "D:\DELETE_ME\a_p_r_i_r\T042\run_rebuild.txt" --workers 10; echo "EXIT $?"
```
```text
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 4608
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 3604 24776 9816 15444 10348 22588 22624 15592 19104 18668)
job process: 4608; worker process IDs: 10, positive 10, distinct 10, the job's among them 0
APPLIED CHECK: PASS
EXIT 0
```

### Step 16

```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-science "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\backups\DEV"; echo "EXIT $?"
```
```text
COMPARE SCIENCE WITH BACKUP - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV - the backup D:\DELETE_ME\a_p_r_i_r\T042\backups\DEV\DEV_20261207_005114_before_the_rebuild.zip
Read-only: nothing is written. Every field of every record is compared exactly, by type as well as value, except these, each only as its rule says:
  TIME: envelope.time of forecasts and scores: any value. Why: the clock time at which the line was computed: a line made again is made later. Nothing reads it.
  COMPUTED_IN: envelope.computed_in of forecasts and scores: may become this tree's own role and folder. Why: which tree computed the line: a line made again is computed in this tree. A line the backup has from another tree (after Copy_From_PROD data DEV) may become this tree's, never another's.
  RESULTS_FILE: envelope.results_version and envelope.results_sha256 of forecasts and scores: may change from a version the game's version ledger records to the version on file now, never to another. Why: which version of the accepted results file the line was computed with: a line made again is computed with the file as it is now, which is the same file in the backup and the tree (checked first). What a method was given is in its forecast's content (permitted_view_digest, a digest of exactly the earlier draws it saw), and what was scored is in its score's content (the numbers drawn): both are compared exactly, so a change to any draw a line depends on still shows.
  MADE_LATER: envelope.target_result_on_file of forecasts: may change from false to true, never back, and only for a draw whose result is on file now. Why: whether the draw's result was on file when the forecast was made: a forecast made again for a draw whose result has since arrived is made with the result on file. It is bookkeeping about the tree's files, not part of the forecast; the forecast's content, which is all the method computed, is compared.
  AUDIT_SPLIT: audit of prevailing OV-1 series and OV-1 series over all: whole counts, none negative, with the same total; counts may move from before the result to after it, and to this tree's role, never back. Why: an OV-1 line's audit counts its counted forecasts by MADE_LATER and COMPUTED_IN: it moves only as they do. The number counted, and the line's whole content, are compared exactly.
The engine the stored results were made with: in the backup 7010d3cec419...; in the tree dd4a3727f37d....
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

### Step 17

Command 1:
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-reports "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\backups\DEV"; echo "EXIT $?"
```
```text
the backup compared with: DEV_20261207_005114_before_the_rebuild.zip
POWERBALL: the tree's reports are current by the system's staleness rule: yes
POWERBALL: reports: ranking reports held for 449 of 449 scored draws (complete coverage: yes; workbooks asked for 0 draws); ranking files expected 13022, on disk 13022; other report files expected 12, on disk 12; missing 0, unexpected 0; workbooks 1, whole ZIP files 1; made_times.csv: 13032 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
POWERBALL: coverage the same as the backup's (draws held, complete, workbooks asked for): yes
POWERBALL: forecasts made before their result in the backup and marked made after it by the rebuild (the science comparison's MADE_LATER): 0
POWERBALL: the folder of the tree that made the reports: in the backup E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV; in the tree D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV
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
OZLOTTO: the folder of the tree that made the reports: in the backup E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV; in the tree D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV
OZLOTTO: files by name: 5229 in the backup, 5227 in the tree; in the backup only 2 (each the next-draw print-out of a draw whose forecasts the rebuild marked made after its result); in the tree only 0; not explained 0; against the names the system's rules give with the marks put back: missing 0; not in the backup 0
OZLOTTO: RANKING REPORTS: 5215 compared (1 of them workbooks, member by member, 1 column widths set aside, each of a column holding the tree's folder); the same 5215 (23 of them compared as made again with the marks put back; 16 of those are other bytes on disk, by the marks alone)
OZLOTTO: companion texts (README, the CSVs' column texts): 4 compared; the same 4
OZLOTTO: OV-1 and next-draw print-outs: 6 present in both, not judged
REPORTS: SAME
EXIT 0
```

Command 2:
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" manifest "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\manifest_after_rebuild.json"; echo "EXIT $?"
```
```text
manifest: 19015 files, 1645 MB, kept in D:\DELETE_ME\a_p_r_i_r\T042\manifest_after_rebuild.json
MANIFEST MADE
EXIT 0
```

### Step 18

The runner said, word for word: "The rebuild and its proof passed. Next: every report with every workbook at 10
workers. When the processor is back near idle and both CCDs read normally, reply THERMAL GO." The owner replied
`THERMAL GO`. The runner then said, word for word: "Its start lines will be in
D:\DELETE_ME\a_p_r_i_r\T042\run_reports.txt once the job has started its workers (usually within a minute or two, but
not promised). Until they are there, no worker PID can be matched."

### Step 19

Command 1:
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" space --need-gb 5; echo "EXIT $?"
```
```text
free space where the scratch folder is (D:\DELETE_ME): 404 GB (at least 5 GB needed)
SPACE PASS
EXIT 0
```

Command 2 (the lines the `grep` shows and the `EXIT` line):
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\run_reports.txt" --ipc reports ALL --workbooks; echo "EXIT $?"; grep -E "^(REPORTS - (START|END)|IPC \(|THE |A STOP is a STOP|REFUSED|WARNING)|: reports made: |: seconds: |calculation time|NOT CURRENT|s so far\.|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T042/run_reports.txt"
```
Started unchanged in the background and waited for; it ran about 6 minutes.
```text
RUN reports ALL --workbooks: exit code 0; elapsed 356 s (5.9 minutes)
MEMORY (working sets, sampled each second; a working set counts pages shared with other processes, so the sum overstates what they used together): 12 processes seen in all, at most 12 at once; the sum at one moment at most 6386 MB; each process at most, largest first: 685, 682, 679, 666, 662, 655, 644, 634, 628, 627, 501, 4 MB; the PC's available memory at least 9.0 GB during the run; swap in use 2.4 GB before, at most 2.4 GB during
EXIT 0
REPORTS - START - 2026-12-07 01:11 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV - ALL --workbooks
POWERBALL ranking reports: 201 calculated, 199 of 449 delivered; in flight: draw 1350 1 s since handed out; draw 1347 3 s since handed out; draw 1354 0 s since handed out; draw 1349 2 s since handed out; draw 1346 3 s since handed out; draw 1348 2 s since handed out; draw 1355 0 s since handed out; draw 1353 0 s since handed out; draw 1351 0 s since handed out; draw 1352 0 s since handed out; 60 s so far.
POWERBALL ranking reports: 308 calculated, 308 of 449 delivered; in flight: draw 1462 1 s since handed out; draw 1456 5 s since handed out; draw 1455 5 s since handed out; draw 1459 3 s since handed out; draw 1453 6 s since handed out; draw 1458 4 s since handed out; draw 1457 4 s since handed out; draw 1454 5 s since handed out; draw 1460 1 s since handed out; draw 1461 1 s since handed out; 120 s so far.
POWERBALL ranking reports: 393 calculated, 391 of 449 delivered; in flight: draw 1542 2 s since handed out; draw 1546 0 s since handed out; draw 1545 0 s since handed out; draw 1538 7 s since handed out; draw 1543 2 s since handed out; draw 1544 0 s since handed out; draw 1539 6 s since handed out; draw 1547 0 s since handed out; draw 1541 4 s since handed out; draw 1540 4 s since handed out; 180 s so far.
POWERBALL: reports made: 13470 ranking files written for 449 draws, 13022 removed; 0 other report files written, 0 removed
POWERBALL: seconds: reading 1.5, laws 52.1 (fair-law walks 76.7, summed where they ran), tables 38.0, text 104.6, CSV 72.1, workbooks 1905.0, print-outs 0.3
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the elapsed time): 449 draws, 2109.1 s (longest 9.3 s, draw 1579).
OZLOTTO: reports made: 5451 ranking files written for 237 draws, 5215 removed; 0 other report files written, 0 removed
OZLOTTO: seconds: reading 0.6, laws 11.7 (fair-law walks 15.6, summed where they ran), tables 10.9, text 29.4, CSV 23.9, workbooks 397.4, print-outs 0.2
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the elapsed time): 237 draws, 457.5 s (longest 4.4 s, draw 1707).
REPORTS - END - 2026-12-07 01:17 - every report asked for is made and current.
IPC (sent by the job to its workers, as pickled; this measuring run only): 708 messages, 64.1 MB in all, the largest 423851 bytes
IPC (received by the job from its workers, as pickled; this measuring run only): 754 messages, 2925.8 MB in all, the largest 8549026 bytes
```
No `NOT CURRENT`, `WARNING`, `THE RUN STOPPED`, `THE JOB STOPPED`, `REFUSED` or `A STOP is a STOP` line was printed.

Command 3:
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" check-applied "D:\DELETE_ME\a_p_r_i_r\T042\run_reports.txt" --workers 10; echo "EXIT $?"
```
```text
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 20136
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 17856 19680 3940 2272 16412 10116 22564 13188 10020 23584)
job process: 20136; worker process IDs: 10, positive 10, distinct 10, the job's among them 0
APPLIED CHECK: PASS
EXIT 0
```

### Step 20

Command 1:
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" check-after-all "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\manifest_after_rebuild.json"; echo "EXIT $?"
```
```text
outside the reports folders: 754 files; changed, removed or added: 0
reports folders: 18261 files before, 18945 after; removed 0; changed (the two side files apart) 0; added 684, of which not ranking reports 0
POWERBALL: reports: ranking reports held for 449 of 449 scored draws (complete coverage: yes; workbooks asked for 449 draws); ranking files expected 13470, on disk 13470; other report files expected 12, on disk 12; missing 0, unexpected 0; workbooks 449, whole ZIP files 449; made_times.csv: 13480 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
OZLOTTO: reports: ranking reports held for 237 of 237 scored draws (complete coverage: yes; workbooks asked for 237 draws); ranking files expected 5451, on disk 5451; other report files expected 12, on disk 12; missing 0, unexpected 0; workbooks 237, whole ZIP files 237; made_times.csv: 5461 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
file form (RAT-142): 19209 files checked; faults 0
AFTER ALL: PASS
EXIT 0
```

Command 2:
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" sizes "D:\DELETE_ME\a_p_r_i_r\T042\q10_DEV"; echo "EXIT $?"
```
```text
POWERBALL: reports: 13482 files, 2321 MB; draws with ranking reports: 449; workbooks: 449, the largest 5267522 bytes; the largest draw's files together (an estimate of the largest reply for one draw): 8545676 bytes (d01593)
OZLOTTO: reports: 5463 files, 601 MB; draws with ranking reports: 237; workbooks: 237, the largest 2201610 bytes; the largest draw's files together (an estimate of the largest reply for one draw): 4425124 bytes (d01710)
SIZES DONE
EXIT 0
```

Command 3:
```
cd "D:/DELETE_ME/a_p_r_i_r/T042" && TMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T042\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" outside-compare "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T042\outside_before.json"; echo "EXIT $?"
```
```text
the real DEV tree against the snapshot: 18674 files then, 18674 now; added 0, removed 0, changed 0
OUTSIDE: UNCHANGED
EXIT 0
```

Command 4:
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE doc exchange
```
No output. Exit code 0.

## Clean-up

None. The task file does not ask for clean-up: the files stay in the scratch folder and the owner deletes
`D:\DELETE_ME\a_p_r_i_r\T042` himself when he wishes. No task clone was made (this task uses none).

## Deviations

At step 10 the owner's first reply was `THEMAL GO`, not the step's exact words `THERMAL GO`. The step says that only
`THERMAL GO` continues and anything else is a STOP. The runner did neither at once: it started nothing, said that the
reply was not the exact words, and asked the owner for `THERMAL GO` or `STOP` (rulebook section 6: ask rather than
guess). The owner then replied `THERMAL GO`, and the task went on from step 11 with nothing skipped, reordered or
added.

Also recorded, as the task file provides for its long steps: steps 7, 8, 15, 19 (command 2), and also steps 11, 13,
16, 17 (both commands) and 20 (command 1), were each started unchanged in the background and waited for, because they
outlast the ten minutes a foreground command may run in this shell. No command was ended, no Ctrl+C was pressed, and
nothing else of the task was started while one ran.

## Observations

- No `WARNING` line and no other warning was printed by any command of the task.
- Step 11 had no note to make: the Python of the stored results and this Python are the same (3.15.2), 88 packages the
  same, 0 at another version, 0 not installed now, 0 installed since; the environment was recorded.
- The rebuild's progress lines and the reports' progress lines name methods and draw numbers (identifiers of draws).
  They hold no draw's outcome, forecast or score, and none is reported here.
- Part (b)'s figures are a rehearsal and a comparison, not a result of the project.
