# REPORT_T046 - RAT-158's Windows qualification, A1 and A2: the suite timed; the same science on DEV's real data

RESULT: PASS

- Task file: inbox/TASK_T046.md at main-repository commit 0d220d133249c255fc3ef01d60b54d7820be09db
- Run by: Claude Code (local runner), 8 December 2026, 22:52 to 23:41 CAST (UTC+10:30)
- Owner options used: O01 AGREED, as the owner stated it in the words that started the task ("Do inbox\TASK_T046.md. O01 AGREED")
- Machine: Microsoft Windows [Version 10.0.26300.10075]; Python 3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)] at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe (the real DEV tree's interpreter, borrowed as an interpreter only, always with -I -B; rulebook section 2A item 7(b))
- DEV's last commit: 1948f7b1 (1948f7b1f9e6438e325a95402ba969330086096e)

## What A2 exercised, and what it did not

TASK_T035's program started the job's own entry point, `research.research_job.main`, in a process of its own, with
DEV's borrowed interpreter, and made the reference backup by `research.backup.make_backup`. It did not go through
`Run_Research.bat` or `research_command.py`. So A2 exercised, on Windows and on a copy of DEV's real data: the
science, the placing of the workers, the reader with its shared check of the ledger's last line, the master file of
game definitions as every module loads it, the reports the job makes as its last stage, and the making of a backup.
A2 did not exercise: the launchers; the command program's own start (its check that the tree's own Python runs it,
RAT-157's plain refusal of a faulty definitions file, its lock path); or `Run_Reports.bat` started by itself. This
task claims none of that evidence.

## Steps

| Step | What | Exit code | Result line |
|---|---|---|---|
| 1 | the rulebook in force, the repository's state, the fourteen blobs, DEV's last commit | (no EXIT line; read-only) | `1`; no output from `git status`; the fourteen blobs and `1948f7b1` exactly as the task file gives them |
| 2 | the scratch folder an ordinary folder on D:, this task's folder new | 0 | `SCRATCH CHECK PASS` |
| 3 | DEV's Python, its packages, the processors, memory, free space | 0 | `processors: 24 (usable by this Python: 24; at least 24 needed)`; `ENVIRONMENT PASS` |
| 4 | the snapshot of what is read in the real DEV tree; the blobs kept | 0; 0 | `SNAPSHOT MADE`; fifteen lines in `repository.txt` |
| 5 | the copy of DEV's committed software; its four full fingerprints | 0; 0 | `files listed: 487; copied and read back: 487`, `COPY PASS`; `IDENTITY: PASS` |
| 6 | the owner is ready | - | the owner replied `READY` |
| 7 | DEV's whole test suite on Windows, timed | 0 | `Ran 1253 tests in 1314.260s`; `TESTS RUN 1253; FAILURES 0; ERRORS 0; SKIPPED 0`; `OK` |
| 8 | THE GATE AFTER A1, by machine | 0 | `GATE A: PASS` |
| 9 | the owner's thermal go | - | the owner replied `THERMAL GO` |
| 10 | the scratch tree seeded from the real DEV tree's stored results | 0 | `SEED PASS` (the stored science made by `dd4a3727f37d...`; the software copied `0938c84ea0ed...`) |
| 11 | the settings with the explicit `spread = auto` | 0 | `SETTINGS PASS`; every path under `D:\DELETE_ME` |
| 12 | each game's accepted results put to the shared check of the ledger's last line | 0 | `RESULTS KEPT` |
| 13 | the backup the comparison is made against | 0 | `19017 files; 279 MB; made in 52 s`; `BACKUP MADE` |
| 14 | the rebuild: both games, 10 placed workers, `--no-update`; then the start lines | 0; 0 | `REBUILD: everything`, `The job finished.`; `APPLIED CHECK: PASS` |
| 15 | THE PROOF: the new engine's science against the old engine's | 0 | `RESULT: SAME` |
| 16 | the job's reports against the stored ones; the manifest | 0; 0 | `REPORTS: SAME`; `MANIFEST MADE` |
| 17 | the accepted results and their ledgers after the rebuild | 0 | `against ...: 0 differences []`; `RESULTS: UNCHANGED` |
| 18 | the real DEV tree untouched; the repository untouched | 0; (no EXIT line) | `added 0, removed 0, changed 0`, `OUTSIDE: UNCHANGED`; no output from `git status` |

## The measurements

Copied from the lines printed at steps 7, 13 and 14 and from nowhere else. The `calculation time` figures are worker
wall time summed over the calls where the work ran, not the job's elapsed time and not CPU time.

| What | This task (RAT-158's build, `1948f7b`) | TASK_T042, for comparison |
|---|---|---|
| Step 7, the suite on Windows | `Ran 1253 tests in 1314.260s`; `TESTS RUN 1253; FAILURES 0; ERRORS 0; SKIPPED 0` (none skipped) | 1207 tests in 1232.456 s; `TESTS RUN 1207; FAILURES 0; ERRORS 0; SKIPPED 0` |
| Step 13, the backup before the rebuild | 19017 files; 279 MB; made in 52 s | 19017 files; 279 MB; made in 50 s |
| Step 14, the rebuild at 10 placed workers | `RUN research --game BOTH --no-update: exit code 0; elapsed 913 s (15.2 minutes)` | exit code 0; elapsed 872 s (14.5 minutes) |
| Step 14, memory | 12 processes seen in all, at most 12 at once; the sum at one moment at most 3892 MB; the PC's available memory at least 10.5 GB during the run; swap in use 2.1 GB before, at most 2.1 GB during | 12 processes, at most 12 at once; the sum at one moment at most 3621 MB; available memory at least 11.0 GB; swap 2.4 GB before, at most 2.4 GB during |
| POWERBALL methods' calculation time (summed) | 24410 calculations, 3026.5 s | 24410 calculations, 2981.0 s |
| POWERBALL OV-1 factor tables (summed) | exploratory 449 tables, 133.2 s; prevailing 2 tables, 0.6 s | exploratory 449 tables, 132.2 s; prevailing 2 tables, 0.6 s |
| POWERBALL fair-law walks (summed) | 4 walks, 86.8 s | 4 walks, 79.0 s |
| POWERBALL ranking reports (summed) | 449 draws, 221.1 s | 449 draws, 217.6 s |
| OZLOTTO methods' calculation time (summed) | 10842 calculations, 971.5 s | 10842 calculations, 935.9 s |
| OZLOTTO OV-1 factor tables (summed) | exploratory 237 tables, 62.0 s; prevailing 3 tables, 0.9 s | exploratory 237 tables, 60.0 s; prevailing 3 tables, 0.9 s |
| OZLOTTO fair-law walks (summed) | 4 walks, 17.3 s | 4 walks, 15.0 s |
| OZLOTTO ranking reports (summed) | 237 draws, 68.1 s | 237 draws, 62.3 s |

## The owner's words: temperatures, stops, shutdowns

- Step 6, asked "A1 starts: DEV's whole suite, about 25 minutes. Option O01 is recorded as AGREED. Is HWMonitor
  logging, with both CCDs visible? Reply READY to start." The owner replied, in his words: `READY`
- Step 9, asked "A1 passed. A2 is the 10-worker rebuild on a copy of DEV's real data: the heaviest load of the task.
  When the processor is back near idle and both CCDs read normally, reply THERMAL GO." The owner replied, in his
  words: `THERMAL GO`
- The owner told the runner no temperature figure at any point, and no STOP, no stopped worker and no shutdown of any
  kind. He said nothing to the runner about whether he kept the HWMonitor log; he commits or sends it himself (the
  runner copies nothing out of the scratch folder but this report).

## Outputs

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
0d220d133249c255fc3ef01d60b54d7820be09db
```

```text
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
```

No output. (See Deviations: the runner appended a marker to this one read-only command to see that it printed
nothing; the marker was the only thing printed.)

```text
git rev-parse HEAD:a_p_r_i_r_DEV/src/research/reader.py HEAD:a_p_r_i_r_DEV/src/updater HEAD:a_p_r_i_r_DEV/src/methods/_common/game_profiles.py HEAD:a_p_r_i_r_DEV/src/methods/_common/GAME_DEFINITIONS.json HEAD:a_p_r_i_r_DEV/src/research/research_job.py HEAD:a_p_r_i_r_DEV/src/research_command.py HEAD:a_p_r_i_r_DEV/src/research/work_pool.py HEAD:a_p_r_i_r_DEV/src/reporting HEAD:a_p_r_i_r_DEV/src/research/ov1_numeric.py HEAD:a_p_r_i_r_DEV/src/methods/_common/canonical_encoding.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T042_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T046_gate.py
```

```text
c5f6487a99cf2c0eb9e9ecf2a3bf7e697e67a875
418a236a7b1ae67382e14d7e443ed2b477d86d38
4c3c8eb6b4c02ca507a7c46c6b8c4d7a3e67ec3e
08c48859ad559210847dcccab5c5901d1cdcef1b
e125309b2be07419a5c0392e7db7a57817e5291f
50b56c2674d0d95b96785a8ca694290507dd2f7e
9e03b0a20dcb852bb9c364b5173b3bc55fe86808
5d419d4a713d7d8e0f0e703e78f62f1b2805f4eb
8706e015809c35ed889a70247ad2ac065a509d40
246a8a2db6214fffe3fa10a1793a21c3dc97e560
9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0
cff66cf905ced8e8ecc011a8b870c1d39ef00b58
40cad7c5a9c31e1f98e6a2a7f4fef330642a9a74
66df2a8d53cccbe1a996d97d75798f063c80aba3
```

```text
git log --oneline -1 -- a_p_r_i_r_DEV
```

```text
1948f7b1 Wording only, before phase A (entry 858): the updater's lost-history message; 'none of them accepts' narrowed
```

### Step 2

```text
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T046"; echo "EXIT $?"
```

```text
real path of the scratch folder: D:\DELETE_ME
folders on the way that are links or junctions: []
task folder: D:\DELETE_ME\a_p_r_i_r\T046 (not there yet)
SCRATCH CHECK PASS
EXIT 0
```

### Step 3

```text
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T046/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" environment --need-workers 24 --need-gb 15; echo "EXIT $?"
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
physical memory: 31.9 GB; available now 15.0 GB
free space where the scratch folder is (D:\DELETE_ME): 410 GB (at least 15 GB needed)
ENVIRONMENT PASS
EXIT 0
```

### Step 4

```text
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" outside-snapshot "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\outside_before.json"; echo "EXIT $?"
```

```text
the real DEV tree, read only: source_data 19 files; results/research 18524 files; method flags 128; job log present; REPORT_SETTINGS.ini absent
snapshot kept: D:\DELETE_ME\a_p_r_i_r\T046\outside_before.json
SNAPSHOT MADE
EXIT 0
```

```text
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git rev-parse HEAD:a_p_r_i_r_DEV/src/research/reader.py HEAD:a_p_r_i_r_DEV/src/updater HEAD:a_p_r_i_r_DEV/src/methods/_common/game_profiles.py HEAD:a_p_r_i_r_DEV/src/methods/_common/GAME_DEFINITIONS.json HEAD:a_p_r_i_r_DEV/src/research/research_job.py HEAD:a_p_r_i_r_DEV/src/research_command.py HEAD:a_p_r_i_r_DEV/src/research/work_pool.py HEAD:a_p_r_i_r_DEV/src/reporting HEAD:a_p_r_i_r_DEV/src/research/ov1_numeric.py HEAD:a_p_r_i_r_DEV/src/methods/_common/canonical_encoding.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T042_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T046_gate.py > "D:/DELETE_ME/a_p_r_i_r/T046/repository.txt" && git log --format=%H -1 -- a_p_r_i_r_DEV >> "D:/DELETE_ME/a_p_r_i_r/T046/repository.txt"; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T046/repository.txt"
```

```text
EXIT 0
c5f6487a99cf2c0eb9e9ecf2a3bf7e697e67a875
418a236a7b1ae67382e14d7e443ed2b477d86d38
4c3c8eb6b4c02ca507a7c46c6b8c4d7a3e67ec3e
08c48859ad559210847dcccab5c5901d1cdcef1b
e125309b2be07419a5c0392e7db7a57817e5291f
50b56c2674d0d95b96785a8ca694290507dd2f7e
9e03b0a20dcb852bb9c364b5173b3bc55fe86808
5d419d4a713d7d8e0f0e703e78f62f1b2805f4eb
8706e015809c35ed889a70247ad2ac065a509d40
246a8a2db6214fffe3fa10a1793a21c3dc97e560
9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0
cff66cf905ced8e8ecc011a8b870c1d39ef00b58
40cad7c5a9c31e1f98e6a2a7f4fef330642a9a74
66df2a8d53cccbe1a996d97d75798f063c80aba3
1948f7b1f9e6438e325a95402ba969330086096e
```

### Step 5

```text
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T046/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T046\files.txt" "D:\DELETE_ME\a_p_r_i_r\T046\s_DEV"; echo "EXIT $?"
```

```text
files listed: 487; copied and read back: 487; families kept: all
COPY PASS
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T046_gate.py" identity "D:\DELETE_ME\a_p_r_i_r\T046\s_DEV" > "D:/DELETE_ME/a_p_r_i_r/T046/identity.txt" 2>&1; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T046/identity.txt"
```

```text
EXIT 0
engine: 0938c84ea0eda1aa5fae2a1955928f4384ce65963826f0782b09f6f14de02160 (as expected)
reporting: db980cca4bebc1cadc28de233f90bb82aaaf12498e940268f8b72b9d82ab1cce (as expected)
updater: cfed122a9c444cd415f5478f06a77b54f1d1d49b402d5987f6b702fbd85e1ad6 (as expected)
launchers: f975c9a7b150444e795ac84ae59a253f66477c1d72c340c556c70558f8fdcfad (as expected)
IDENTITY: PASS
```

### Step 6

The runner said, word for word: "A1 starts: DEV's whole suite, about 25 minutes. Option O01 is recorded as AGREED. Is
HWMonitor logging, with both CCDs visible? Reply READY to start." The owner replied: `READY`

### Step 7

```text
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T046\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T046/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|Ran |TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T046/suite.txt"; tail -3 "D:/DELETE_ME/a_p_r_i_r/T046/suite.txt"
```

```text
EXIT 0
Python: E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe; temporary folder: D:\DELETE_ME\a_p_r_i_r\T046\tmp_suite
Ran 1253 tests in 1314.260s
TESTS RUN 1253; FAILURES 0; ERRORS 0; SKIPPED 0

OK
TESTS RUN 1253; FAILURES 0; ERRORS 0; SKIPPED 0
```

No `FAIL:`, `ERROR:` or `SKIPPED:` line was printed.

### Step 8

```text
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T046_gate.py" gate-a "D:\DELETE_ME\a_p_r_i_r\T046"; echo "EXIT $?"
```

```text
repository.txt: 15 lines (want 15); not as reviewed: []
identity.txt: the four fingerprints as expected and IDENTITY: PASS: yes
suite.txt: ['TESTS RUN 1253; FAILURES 0; ERRORS 0; SKIPPED 0']
locks in the task folder: []
GATE A: PASS
EXIT 0
```

### Step 9

The runner said, word for word: "A1 passed. A2 is the 10-worker rebuild on a copy of DEV's real data: the heaviest
load of the task. When the processor is back near idle and both CCDs read normally, reply THERMAL GO." The owner
replied: `THERMAL GO`

### Step 10

```text
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" seed "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\files.txt" "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV" --old-engine dd4a3727f37d --old-reporting db980cca4beb --workers 10; echo "EXIT $?"
```

```text
files listed: 487; copied and read back: 487; families kept: all
COPY PASS
[environment]
role = DEV
workers = 10
[DEV]
tree_root = D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T046\backups\DEV
[QA]
tree_root = D:\DELETE_ME\a_p_r_i_r\T046\q10_QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T046\backups\QA
[PROD]
tree_root = D:\DELETE_ME\a_p_r_i_r\T046\q10_PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T046\backups\PROD
every path above lies under D:\DELETE_ME
source_data: 4 files copied by reading from the real DEV tree (each game's accepted results and their ledger)
results/research: 18524 files copied by reading from the real DEV tree
records/JOB_LOG.jsonl: copied by reading from the real DEV tree (the one file of its records folder copied)
method flags: 128 in the real DEV tree, 128 in the copy; different, missing or unexpected: 0
Python: stored results made with 3.15.2; this Python 3.15.2 (the same)
packages: 88 the same; 0 at another version; 0 not installed now; 0 installed since
engine of the software copied (the new engine): 0938c84ea0ed...; engine the copied results were made with: dd4a3727f37d...
POWERBALL: the stored science, read by the system's own rules: made by the old engine from the accepted results as they are (version 8, through draw 1593); 64 methods' lists and both OV-1 series match its identity (size and SHA-256) and each list was made by its method's files as they are
POWERBALL: the stored reports were made by the reporting part db980cca4beb... in the DEV tree at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV, from this science, with the default report settings, and are current by the system's staleness rule
POWERBALL: reports: ranking reports held for 449 of 449 scored draws (complete coverage: yes; workbooks asked for 0 draws); ranking files expected 13022, on disk 13022; other report files expected 12, on disk 12; missing 0, unexpected 0; workbooks 1, whole ZIP files 1; made_times.csv: 13032 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
OZLOTTO: the stored science, read by the system's own rules: made by the old engine from the accepted results as they are (version 8, through draw 1711); 64 methods' lists and both OV-1 series match its identity (size and SHA-256) and each list was made by its method's files as they are
OZLOTTO: the stored reports were made by the reporting part db980cca4beb... in the DEV tree at E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV, from this science, with the default report settings, and are current by the system's staleness rule
OZLOTTO: reports: ranking reports held for 237 of 237 scored draws (complete coverage: yes; workbooks asked for 0 draws); ranking files expected 5215, on disk 5215; other report files expected 12, on disk 12; missing 0, unexpected 0; workbooks 1, whole ZIP files 1; made_times.csv: 5225 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
SEED PASS
EXIT 0
```

### Step 11

```text
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" settings "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV" --workers 10; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T046/q10_DEV/ENVIRONMENT.ini"
```

```text
[environment]
role = DEV
workers = 10
spread = auto
[DEV]
tree_root = D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T046\backups\DEV
[QA]
tree_root = D:\DELETE_ME\a_p_r_i_r\T046\q10_QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T046\backups\QA
[PROD]
tree_root = D:\DELETE_ME\a_p_r_i_r\T046\q10_PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T046\backups\PROD
13 lines, CRLF, read back the same; every path above lies under D:\DELETE_ME
read by the tree's own settings module: role DEV; workers 10; spread auto; origins ('from ENVIRONMENT.ini', 'from ENVIRONMENT.ini')
SETTINGS PASS
EXIT 0
[environment]
role = DEV
workers = 10
spread = auto
[DEV]
tree_root = D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV
backup_root = D:\DELETE_ME\a_p_r_i_r\T046\backups\DEV
[QA]
tree_root = D:\DELETE_ME\a_p_r_i_r\T046\q10_QA
backup_root = D:\DELETE_ME\a_p_r_i_r\T046\backups\QA
[PROD]
tree_root = D:\DELETE_ME\a_p_r_i_r\T046\q10_PROD
backup_root = D:\DELETE_ME\a_p_r_i_r\T046\backups\PROD
```

### Step 12

```text
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T046_gate.py" results "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\results_before.json"; echo "EXIT $?"
```

```text
POWERBALL: results eb203a2737d59ebdd630d9862b7b4c0848d35b70d068529557bd2b76c4c8dd03 (17511 bytes); ledger 3673c21f41785a79e5cb0bbf0077b1fca630dae374c1788cc8c48f1cbb40e9a4; the ledger's last line names this file (the shared check): version 8, draws 1144 to 1593, 450 draws
OZLOTTO: results 97660cb8cc51a0e657846a5469f0f6adccc4d43b980c70cdc8b22ff0586331c6 (10836 bytes); ledger 2580d1e4d03a133325ae1f48c9b15fd48644dfe6d58d8414083b232a1621b875; the ledger's last line names this file (the shared check): version 8, draws 1474 to 1711, 238 draws
kept: D:\DELETE_ME\a_p_r_i_r\T046\results_before.json
RESULTS KEPT
EXIT 0
```

### Step 13

```text
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" backup "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV"; echo "EXIT $?"
```

```text
backup: D:\DELETE_ME\a_p_r_i_r\T046\backups\DEV\DEV_20261208_232317_before_the_rebuild.zip
19017 files; 279 MB; made in 52 s
BACKUP MADE
EXIT 0
```

The runner then told the owner, word for word: "The rebuild starts now, at 10 workers. Its start lines, with the job's
and every worker's process ID, will be in D:\DELETE_ME\a_p_r_i_r\T046\run_rebuild.txt once the job has started its
workers (usually within a minute or two, but not promised; open the file in Notepad, read-only, to read them). Until
they are there, no worker PID can be matched."

### Step 14

```text
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\run_rebuild.txt" research --game BOTH --no-update; echo "EXIT $?"; grep -E "^(RESEARCH JOB - (START|END)|About to work:|REBUILD: |REBUILT|The job finished|THE |A STOP is a STOP|REFUSED|WARNING|Backup made:)|calculation time|s so far\.|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T046/run_rebuild.txt"
```

```text
RUN research --game BOTH --no-update: exit code 0; elapsed 913 s (15.2 minutes)
MEMORY (working sets, sampled each second; a working set counts pages shared with other processes, so the sum overstates what they used together): 12 processes seen in all, at most 12 at once; the sum at one moment at most 3892 MB; each process at most, largest first: 630, 481, 334, 333, 332, 331, 331, 330, 330, 330, 330, 4 MB; the PC's available memory at least 10.5 GB during the run; swap in use 2.1 GB before, at most 2.1 GB during
EXIT 0
RESEARCH JOB - START - 2026-12-08 23:24 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV
About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)
REBUILD: everything, in both games (128 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
POWERBALL forecasts: 4701 calculated, 4680 delivered; in flight: E_057/DPP_RIVALS_STATIC_V1 draw 1283 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1283 0 s since handed out; E_058/DBB_PILOT_WAVE_ALL_V1 draw 1283 0 s since handed out; E_057/DPP_BALANCE_DYNAMIC_V1 draw 1283 0 s since handed out; E_059/DBB_PILOT_WAVE_W104_V1 draw 1283 0 s since handed out; E_059/DBB_PILOT_WAVE_W52_V1 draw 1283 0 s since handed out; E_061/DBB_LABEL_RING_K1_V1 draw 1283 0 s since handed out; E_061/DBB_LABEL_RING_K3_V1 draw 1283 0 s since handed out; E_001/FULL_HISTORY_RAW_COUNTS_V1 draw 1284 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1283 0 s since handed out; 60 s so far.
POWERBALL forecasts: 8253 calculated, 8221 delivered; in flight: E_003/POLY_LS_W104_D3_V1 draw 1342 0 s since handed out; E_004/POLY_LS_W52_D2_V1 draw 1342 0 s since handed out; E_059/DBB_PILOT_WAVE_W104_V1 draw 1341 0 s since handed out; E_004/POLY_LS_W104_D3_V1 draw 1342 0 s since handed out; E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1342 0 s since handed out; E_003/POLY_MINIMAX_W52_D2_H4_V1 draw 1342 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1341 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1341 0 s since handed out; 120 s so far.
POWERBALL forecasts: 11620 calculated, 11618 delivered; in flight: E_004/POLY_LS_W52_D2_V1 draw 1395 0 s since handed out; E_004/POLY_LS_W52_D3_V1 draw 1395 0 s since handed out; E_004/POLY_MINIMAX_W52_D2_H4_V1 draw 1395 0 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1395 0 s since handed out; E_006/BETA_BERNOULLI_DECAY_149_150_V1 draw 1395 0 s since handed out; E_006/BETA_BERNOULLI_DECAY_74_75_V1 draw 1395 0 s since handed out; E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1395 0 s since handed out; E_006/BETA_BERNOULLI_FULL_MEMORY_V1 draw 1395 0 s since handed out; E_004/POLY_LS_W104_D3_V1 draw 1395 0 s since handed out; E_007/BETA_SHRINK_FULL_C52_V1 draw 1395 0 s since handed out; 180 s so far.
POWERBALL forecasts: 14944 calculated, 14911 delivered; in flight: E_004/POLY_LS_W52_D2_V1 draw 1447 0 s since handed out; E_003/POLY_MINIMAX_W52_D2_H4_V1 draw 1447 0 s since handed out; E_004/POLY_LS_W104_D3_V1 draw 1447 0 s since handed out; E_003/POLY_MINIMAX_W52_D3_H4_V1 draw 1447 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1446 0 s since handed out; E_061/DBB_LABEL_RING_K3_V1 draw 1446 0 s since handed out; E_018/MIX4_W208_C10_V1 draw 1446 0 s since handed out; 240 s so far.
POWERBALL forecasts: 18105 calculated, 18094 delivered; in flight: E_009/EXP_DECAY_37_38_V1 draw 1496 0 s since handed out; E_009/EXP_DECAY_5_6_V1 draw 1496 0 s since handed out; E_017/HAZARD_LOGAGE_SIGN_V1 draw 1496 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1496 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1496 0 s since handed out; E_018/MIX4_W208_C10_V1 draw 1496 0 s since handed out; E_012/REGIME_W1_P3_V1 draw 1496 0 s since handed out; E_012/REGIME_W8_P3_V1 draw 1496 0 s since handed out; E_019/PERIODIC_T2_V1 draw 1496 0 s since handed out; E_019/PERIODIC_T3_V1 draw 1496 0 s since handed out; 300 s so far.
POWERBALL forecasts: 21182 calculated, 21174 delivered; in flight: E_018/MIX4_W208_C10_V1 draw 1544 0 s since handed out; E_019/PERIODIC_T2_V1 draw 1544 0 s since handed out; E_018/MIX4_W104_C10_V1 draw 1544 0 s since handed out; E_019/PERIODIC_T3_V1 draw 1544 0 s since handed out; E_028/SUMMARY_ODD_B3_V1 draw 1544 0 s since handed out; E_019/PERIODIC_T4_V1 draw 1544 0 s since handed out; E_022/TRIGGER_LAG1_C52_V1 draw 1544 0 s since handed out; E_022/TRIGGER_LAGS4_C52_V1 draw 1544 0 s since handed out; E_028/SUMMARY_EDGE_B3_V1 draw 1544 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1544 0 s since handed out; 360 s so far.
POWERBALL forecasts: 24122 calculated, 24105 delivered; in flight: E_018/MIX4_W104_C10_V1 draw 1590 0 s since handed out; E_019/PERIODIC_T4_V1 draw 1590 0 s since handed out; E_012/REGIME_W1_P3_V1 draw 1590 0 s since handed out; E_012/REGIME_W8_P3_V1 draw 1590 0 s since handed out; E_018/MIX4_W208_C10_V1 draw 1590 0 s since handed out; E_009/EXP_DECAY_18_19_V1 draw 1590 0 s since handed out; E_009/EXP_DECAY_37_38_V1 draw 1590 0 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1590 0 s since handed out; E_019/PERIODIC_T3_V1 draw 1590 0 s since handed out; E_018/MIX4_ALL_C10_V1 draw 1590 0 s since handed out; 420 s so far.
POWERBALL: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 24410 calculations (forecasts, NO_FORECASTs and failures), 3026.5 s. Slowest: E_018/MIX4_ALL_C10_V1 263.0 s for 347 calls (mean 0.758 s, longest 0.98 s); E_018/MIX4_W104_C10_V1 261.5 s for 347 calls (mean 0.753 s, longest 0.92 s); E_018/MIX4_W208_C10_V1 184.6 s for 243 calls (mean 0.760 s, longest 1.02 s); E_004/POLY_MINIMAX_W52_D3_H4_V1 176.7 s for 399 calls (mean 0.443 s, longest 0.57 s); E_003/POLY_MINIMAX_W52_D3_H4_V1 168.7 s for 399 calls (mean 0.423 s, longest 0.53 s).
POWERBALL: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 449 tables, 133.2 s (longest 0.43 s, draw 1317); prevailing 2 tables, 0.6 s (longest 0.30 s, draw 1593).
POWERBALL: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 86.8 s (longest 32.9 s).
POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 449 draws, 221.1 s (longest 9.0 s, draw 1593).
OZLOTTO forecasts: 4967 calculated, 4954 delivered; in flight: E_004/POLY_LS_W52_D3_V1 draw 1618 0 s since handed out; E_004/POLY_MINIMAX_W52_D2_H4_V1 draw 1618 0 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1618 0 s since handed out; E_006/BETA_BERNOULLI_DECAY_149_150_V1 draw 1618 0 s since handed out; E_006/BETA_BERNOULLI_DECAY_74_75_V1 draw 1618 0 s since handed out; E_006/BETA_BERNOULLI_FULL_MEMORY_V1 draw 1618 0 s since handed out; E_007/BETA_SHRINK_FULL_C52_V1 draw 1618 0 s since handed out; E_007/BETA_SHRINK_W104_C52_V1 draw 1618 0 s since handed out; E_007/BETA_SHRINK_W52_C52_V1 draw 1618 0 s since handed out; E_008/HIER_PERIODS_P13_V1 draw 1618 0 s since handed out; 60 s so far.
OZLOTTO forecasts: 8634 calculated, 8625 delivered; in flight: E_008/HIER_PERIODS_P13_V1 draw 1678 0 s since handed out; E_004/POLY_MINIMAX_W52_D2_H4_V1 draw 1678 0 s since handed out; E_004/POLY_MINIMAX_W52_D3_H4_V1 draw 1678 0 s since handed out; E_008/HIER_PERIODS_P26_V1 draw 1678 0 s since handed out; E_008/HIER_PERIODS_P52_V1 draw 1678 0 s since handed out; E_009/EXP_DECAY_18_19_V1 draw 1678 0 s since handed out; E_009/EXP_DECAY_37_38_V1 draw 1678 0 s since handed out; E_009/EXP_DECAY_5_6_V1 draw 1678 0 s since handed out; E_010/CONTRAST_S13_L104_V1 draw 1678 0 s since handed out; E_010/CONTRAST_S52_FULL_V1 draw 1678 0 s since handed out; 120 s so far.
OZLOTTO: the methods' calculation time, summed over the calls where they ran (not the job's elapsed time): 10842 calculations (forecasts, NO_FORECASTs and failures), 971.5 s. Slowest: E_018/MIX4_ALL_C10_V1 95.2 s for 135 calls (mean 0.705 s, longest 0.91 s); E_018/MIX4_W104_C10_V1 93.7 s for 135 calls (mean 0.694 s, longest 0.75 s); E_004/POLY_MINIMAX_W52_D3_H4_V1 72.9 s for 187 calls (mean 0.390 s, longest 0.47 s); E_003/POLY_MINIMAX_W52_D3_H4_V1 69.3 s for 187 calls (mean 0.370 s, longest 0.46 s); E_057/DPP_BALANCE_DYNAMIC_V1 63.3 s for 135 calls (mean 0.469 s, longest 0.55 s).
OZLOTTO: the OV-1 factor tables' calculation time, for the tables accepted, summed where they ran (not the job's elapsed time): exploratory 237 tables, 62.0 s (longest 0.38 s, draw 1660); prevailing 3 tables, 0.9 s (longest 0.33 s, draw 1709).
OZLOTTO: the fair-law walks' calculation time, for the walks received, summed where they ran (not the job's elapsed time): 4 walks, 17.3 s (longest 6.3 s).
OZLOTTO: the ranking reports' calculation time, for the draws received, summed where they were made (not the job's elapsed time): 237 draws, 68.1 s (longest 3.8 s, draw 1711).
Backup made: D:\DELETE_ME\a_p_r_i_r\T046\backups\DEV\DEV_20261208_233647_after_job.zip
RESEARCH JOB - END - 2026-12-08 23:39 - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV
REBUILT (said again): everything, in both games (128 stored method results deleted): the engine is not the one these results were made with. A game this job does not work is filled again by the next job that works it.
The job finished.
```

No `WARNING` line, no `still waiting for` line and no `has been with worker` line was printed.

```text
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" check-applied "D:\DELETE_ME\a_p_r_i_r\T046\run_rebuild.txt" --workers 10; echo "EXIT $?"
```

```text
WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process 6772
AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records
REQUESTED: 10 workers on 10 physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED
APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes 18616 29404 15320 2544 17784 14252 8476 28516 30268 27864)
job process: 6772; worker process IDs: 10, positive 10, distinct 10, the job's among them 0
APPLIED CHECK: PASS
EXIT 0
```

### Step 15

```text
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-science "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\backups\DEV"; echo "EXIT $?"
```

```text
COMPARE SCIENCE WITH BACKUP - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV - the backup D:\DELETE_ME\a_p_r_i_r\T046\backups\DEV\DEV_20261208_232317_before_the_rebuild.zip
Read-only: nothing is written. Every field of every record is compared exactly, by type as well as value, except these, each only as its rule says:
  TIME: envelope.time of forecasts and scores: any value. Why: the clock time at which the line was computed: a line made again is made later. Nothing reads it.
  COMPUTED_IN: envelope.computed_in of forecasts and scores: may become this tree's own role and folder. Why: which tree computed the line: a line made again is computed in this tree. A line the backup has from another tree (after Copy_From_PROD data DEV) may become this tree's, never another's.
  RESULTS_FILE: envelope.results_version and envelope.results_sha256 of forecasts and scores: may change from a version the game's version ledger records to the version on file now, never to another. Why: which version of the accepted results file the line was computed with: a line made again is computed with the file as it is now, which is the same file in the backup and the tree (checked first). What a method was given is in its forecast's content (permitted_view_digest, a digest of exactly the earlier draws it saw), and what was scored is in its score's content (the numbers drawn): both are compared exactly, so a change to any draw a line depends on still shows.
  MADE_LATER: envelope.target_result_on_file of forecasts: may change from false to true, never back, and only for a draw whose result is on file now. Why: whether the draw's result was on file when the forecast was made: a forecast made again for a draw whose result has since arrived is made with the result on file. It is bookkeeping about the tree's files, not part of the forecast; the forecast's content, which is all the method computed, is compared.
  AUDIT_SPLIT: audit of prevailing OV-1 series and OV-1 series over all: whole counts, none negative, with the same total; counts may move from before the result to after it, and to this tree's role, never back. Why: an OV-1 line's audit counts its counted forecasts by MADE_LATER and COMPUTED_IN: it moves only as they do. The number counted, and the line's whole content, are compared exactly.
The engine the stored results were made with: in the backup dd4a3727f37d...; in the tree 0938c84ea0ed....
The Python and packages the last research job recorded (records/JOB_LOG.jsonl; no part of the result): the same in the backup and the tree: Python 3.15.2; PySocks 1.7.1; PyYAML 6.0.4; Pygments 2.21.0; annotated-types 0.8.0; ast_serialize 0.13.1; attrs 26.1.0; beautifulsoup4 4.15.0; blake3 1.0.11; brotli 1.2.1; build 1.6.1; certifi 2026.11.20; cffi 2.1.1; chardet 7.7.0; charset-normalizer 3.5.3; colorama 0.4.6; h11 0.16.0; html5lib 1.1; idna 3.20; inflate64 1.0.4; installer 1.1.0; libcst 1.9.0; librt 0.17.0; markdown-it-py 4.3.0; mdurl 0.1.2; multivolumefile 0.2.3; mypy 2.4.1; mypy_extensions 1.2.0; nab 0.0.31; nab-index 0.0.31; nab-markersets 0.0.31; nab-project 0.0.31; nab-provider 0.0.31; nab-resolver 0.0.31; numpy 2.5.5; outcome 1.3.0.post0; packaging 26.4; pandas 3.1.1; pathspec 1.1.1; pillow 13.0.0; pip 26.3; pip-review 1.3.0; pipdeptree 4.2.16; psutil 7.2.2; py7zr 1.1.4; pyahocorasick 2.3.1; pybcj 1.0.8; pycparser 3.12; pycryptodomex 3.24.2; pydantic 2.14.4; pydantic_core 2.50.5; pydub 0.25.1; pymediainfo 7.0.1; pyppmd 1.3.1; pyproject_hooks 1.3.3; pystray 0.19.5; python-dateutil 4.0.0; python-dotenv 1.2.4; python-utils 4.2.2; pytz 2026.6; pywin32 312; pywin32-ctypes 0.2.3; requests 2.34.2; rich 15.0.0; scipy 1.18.1; selenium 4.54.0; setuptools 84.2.1; six 1.17.0; sniffio 1.3.1; sockets 1.0.0; sortedcontainers 2.4.0; soupsieve 4.1.3; texttable 1.7.3; threadpoolctl 3.8.0; tomli 2.5.0; trio 0.35.0; trio-websocket 0.12.2; truststore 0.10.5; typing-inspection 0.4.5; typing_extensions 4.16.0; tzdata 2026.6; tzlocal 5.4.5; urllib3 2.8.0; wakepy 1.0.0; webencodings 0.6.1; websocket-client 1.9.2; wheel 0.48.0; wsproto 1.3.2; xlsxwriter 3.3.4.
METHODS: 64 in the backup and 64 in the tree; the establishment (IN_PLACE_SINCE) and retirement (I_AM_RETIRED) files of the 64 in both compared byte for byte; missing 0, unexpected 0, changed 0
POWERBALL: the accepted results are the same file in both (version 8, through draw 1593; the version ledger records 8).
POWERBALL: forecasts: 64 lists, 24410 lines in the backup and 24410 in the tree; allowed differences used: COMPUTED_IN 24410, TIME 24410; missing 0, unexpected 0, changed 0
POWERBALL: scores: 64 lists, 24346 lines in the backup and 24346 in the tree; allowed differences used: COMPUTED_IN 24346, TIME 24346; missing 0, unexpected 0, changed 0
POWERBALL: prevailing OV-1 series: 1 lists, 2 lines in the backup and 2 in the tree; allowed differences used: none; missing 0, unexpected 0, changed 0
POWERBALL: OV-1 series over all: 1 lists, 449 lines in the backup and 449 in the tree; allowed differences used: none; missing 0, unexpected 0, changed 0
OZLOTTO: the accepted results are the same file in both (version 8, through draw 1711; the version ledger records 8).
OZLOTTO: forecasts: 64 lists, 10842 lines in the backup and 10842 in the tree; allowed differences used: COMPUTED_IN 10842, TIME 10842; missing 0, unexpected 0, changed 0
OZLOTTO: scores: 64 lists, 10778 lines in the backup and 10778 in the tree; allowed differences used: COMPUTED_IN 10778, TIME 10778; missing 0, unexpected 0, changed 0
OZLOTTO: prevailing OV-1 series: 1 lists, 3 lines in the backup and 3 in the tree; allowed differences used: none; missing 0, unexpected 0, changed 0
OZLOTTO: OV-1 series over all: 1 lists, 237 lines in the backup and 237 in the tree; allowed differences used: none; missing 0, unexpected 0, changed 0
RESULT: SAME: the methods, each one's establishment and retirement, and every forecast, score and OV-1 line of the tree are the same as in the backup, but for the allowed differences listed above.
EXIT 0
```

### Step 16

```text
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-reports "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\backups\DEV"; echo "EXIT $?"
```

```text
the backup compared with: DEV_20261208_232317_before_the_rebuild.zip
POWERBALL: the tree's reports are current by the system's staleness rule: yes
POWERBALL: reports: ranking reports held for 449 of 449 scored draws (complete coverage: yes; workbooks asked for 0 draws); ranking files expected 13022, on disk 13022; other report files expected 12, on disk 12; missing 0, unexpected 0; workbooks 1, whole ZIP files 1; made_times.csv: 13032 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
POWERBALL: coverage the same as the backup's (draws held, complete, workbooks asked for): yes
POWERBALL: forecasts made before their result in the backup and marked made after it by the rebuild (the science comparison's MADE_LATER): 0
POWERBALL: the folder of the tree that made the reports: in the backup E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV; in the tree D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV
POWERBALL: files by name: 13034 in the backup, 13034 in the tree; in the backup only 0; in the tree only 0; not explained 0; against the names the system's rules give: missing 0; not in the backup 0
POWERBALL: RANKING REPORTS: 13022 compared (1 of them workbooks, member by member, 1 column widths set aside, each of a column holding the tree's folder); the same 13022
POWERBALL: companion texts (README, the CSVs' column texts): 4 compared; the same 4
POWERBALL: OV-1 and next-draw print-outs: 6 present in both, not judged
OZLOTTO: the tree's reports are current by the system's staleness rule: yes
OZLOTTO: reports: ranking reports held for 237 of 237 scored draws (complete coverage: yes; workbooks asked for 0 draws); ranking files expected 5215, on disk 5215; other report files expected 12, on disk 12; missing 0, unexpected 0; workbooks 1, whole ZIP files 1; made_times.csv: 5225 files listed, NOT CURRENT 0; pending 0; inventory exactly current: yes
OZLOTTO: coverage the same as the backup's (draws held, complete, workbooks asked for): yes
OZLOTTO: forecasts made before their result in the backup and marked made after it by the rebuild (the science comparison's MADE_LATER): 0
OZLOTTO: the folder of the tree that made the reports: in the backup E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV; in the tree D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV
OZLOTTO: files by name: 5227 in the backup, 5227 in the tree; in the backup only 0; in the tree only 0; not explained 0; against the names the system's rules give: missing 0; not in the backup 0
OZLOTTO: RANKING REPORTS: 5215 compared (1 of them workbooks, member by member, 1 column widths set aside, each of a column holding the tree's folder); the same 5215
OZLOTTO: companion texts (README, the CSVs' column texts): 4 compared; the same 4
OZLOTTO: OV-1 and next-draw print-outs: 6 present in both, not judged
REPORTS: SAME
EXIT 0
```

```text
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" manifest "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\manifest_after_rebuild.json"; echo "EXIT $?"
```

```text
manifest: 19017 files, 1646 MB, kept in D:\DELETE_ME\a_p_r_i_r\T046\manifest_after_rebuild.json
MANIFEST MADE
EXIT 0
```

### Step 17

```text
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T046_gate.py" results "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\results_after.json" --against "D:\DELETE_ME\a_p_r_i_r\T046\results_before.json"; echo "EXIT $?"
```

```text
POWERBALL: results eb203a2737d59ebdd630d9862b7b4c0848d35b70d068529557bd2b76c4c8dd03 (17511 bytes); ledger 3673c21f41785a79e5cb0bbf0077b1fca630dae374c1788cc8c48f1cbb40e9a4; the ledger's last line names this file (the shared check): version 8, draws 1144 to 1593, 450 draws
OZLOTTO: results 97660cb8cc51a0e657846a5469f0f6adccc4d43b980c70cdc8b22ff0586331c6 (10836 bytes); ledger 2580d1e4d03a133325ae1f48c9b15fd48644dfe6d58d8414083b232a1621b875; the ledger's last line names this file (the shared check): version 8, draws 1474 to 1711, 238 draws
kept: D:\DELETE_ME\a_p_r_i_r\T046\results_after.json
against D:\DELETE_ME\a_p_r_i_r\T046\results_before.json: 0 differences []
RESULTS: UNCHANGED
EXIT 0
```

The two game lines are character for character those of step 12.

### Step 18

```text
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" outside-compare "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\outside_before.json"; echo "EXIT $?"
```

```text
the real DEV tree against the snapshot: 18672 files then, 18672 now; added 0, removed 0, changed 0
OUTSIDE: UNCHANGED
EXIT 0
```

```text
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE doc exchange
```

No output.

## What this task created under D:\DELETE_ME

`D:\DELETE_ME\a_p_r_i_r\T046`, holding: `s_DEV`, `q10_DEV`, `backups` (with `backups\DEV` and its two ZIP files,
`DEV_20261208_232317_before_the_rebuild.zip` and `DEV_20261208_233647_after_job.zip`), `tmp`, `tmp_suite`,
`files.txt`, `outside_before.json`, `repository.txt`, `identity.txt`, `suite.txt`, `results_before.json`,
`results_after.json`, `run_rebuild.txt` and `manifest_after_rebuild.json`. No `gate_errors.txt` was made (no fault was
kept). **Nothing was removed:** the runner removes nothing of it, pass or STOP. The owner deletes the folder himself
when the reviewer has read this report. Nothing was copied out of it but this report.

## Clean-up

No task clone was made or needed. Nothing under `D:\DELETE_ME\a_p_r_i_r\T046` was removed, as the task file requires.

## Deviations

- Step 1, the third command (`git status --short --untracked-files=all -- a_p_r_i_r_DEV
  CLAUDE_CODE_WORKING_FOLDER_TREE/inbox`): the runner appended `; echo "---end---"` to that one read-only command, so
  that it could see the command had printed nothing rather than infer it from an empty result. The Git command itself
  was unchanged, and the marker was the only line printed. No other command of the task was changed in any way.
- Nothing else. Every other command was run exactly as the task file gives it, one at a time, in order.

## Observations

- Step 10's environment lines, as printed (the record of which packages the borrowed interpreter has):
  `Python: stored results made with 3.15.2; this Python 3.15.2 (the same)` and
  `packages: 88 the same; 0 at another version; 0 not installed now; 0 installed since`. The environment was
  recorded, and neither the Python version nor any package version differs from the stored results'.
- Steps 7 and 14 (the first command) were started in the background and waited for, as the task file's "The long
  steps (7 and 14)" directs; the command text was unchanged in both. The runner ended no process and pressed Ctrl+C
  at nothing.
- No `WARNING` line was printed by any command of the task, and no other warning.
- The suite ran 1253 tests on Windows with none skipped, 46 more than TASK_T042's 1207; the suite's time on this PC
  is `Ran 1253 tests in 1314.260s`.
- Step 14's rebuild deleted and remade all 128 stored method results (64 methods in each of the two games), so the
  `RESULT: SAME` of step 15 follows a full rebuild, not an absence of work.
- Step 15 used only the allowed differences COMPUTED_IN and TIME; MADE_LATER was used for no line, and step 16
  counted 0 forecasts newly marked made after their result in either game, so `<a>` and `<b>` (the files by name)
  are equal in both games.
- Step 14's `grep` showed progress lines naming methods and draw numbers only. No drawn number, forecast, score or
  other figure of a result appears in this report.
