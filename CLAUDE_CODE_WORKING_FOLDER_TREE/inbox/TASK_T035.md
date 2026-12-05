# TASK_T035 - the proof of the multiprocessing build on the accepted results (C05), in the scratch folder

**Task ID:** T035. **Version:** r2: r1 corrected for the reviewer's C05-T01 to T04
(`exchange/ChatGPT_Multiprocessing_C05_T035_Review_v0_1_20261205.md`), then for R01 of its focused
recheck (`exchange/ChatGPT_Multiprocessing_C05_T035_Focused_Recheck_v0_1_20261205.md`: the inventory checked
exactly). **Date:** 5 December 2026. **Author:** the
Claude web chat. **Rulebook v0.10** (step 1 checks), including section 2A items 3 (real results and DEV's job log
may be used in the scratch folder), 5 and 7(b) (DEV's Python as the interpreter only). **Section 2A applies to steps
2 to 11, in the new folder `D:\DELETE_ME\a_p_r_i_r\T035`.**

**Purpose.** The multiprocessing build (RAT-140, slices S1 to S6, all passed by the reviewer on reading) has not yet
made one real result. This task is its proof, as the project owner decided it (decision log entry 695, RAT-150,
accepted by the reviewer): **one whole rebuild on the accepted results by the new engine at 4 workers**, in a scratch
tree that starts from the real DEV tree's stored results (made by the engine the trees run now, `7010d3cec419`),
then compared with those results record by record by the project's own tool. Before it, the copy is proved to be a
genuine, whole reference. After it: the reports against the stored ones; all reports with all workbooks made again
at 4 workers, proved to have changed nothing but added coverage; the sizes; and DEV's whole test suite on Windows
(which runs the same calculations at 1, 2 and 4 workers on invented results). The two long runs are timed and
watched for memory. **What the scratch run computes is a rehearsal and a comparison, not a result of the project.**
A `SAME` proves the compared scientific contents equal at 4 workers; it says nothing of a speed-up against a matched
old run, nor of equality at other worker counts on real results.

**What it does not do.** Never the results updater: both jobs are started with `--no-update` in force (the program
refuses a research job without it). No lottery website, no network at all, no `pip`, no install, no environment
built: DEV's Python is used only as the interpreter, always `-I -B`, with the working folder, `TMP`, `TEMP` and every
output inside `D:\DELETE_ME\a_p_r_i_r\T035`. This is the rulebook's path for scratch work; **it is not a proof of
the launchers** (TASK_T036). Nothing is written in the real DEV tree: its `source_data` (each game's accepted
results and their ledger), its `results\research` and its job log `records\JOB_LOG.jsonl` are copied **by reading**
(never its lock or any other record), and its `ENVIRONMENT.ini` is not read. The real QA and PROD trees and their
drives are never named. No draw's numbers, forecast or score is printed by any step or put in the report: the steps
print counts, timings, names, draw numbers as labels, and check lines. The worker processes are started and ended
only by the jobs themselves (their own workers, RAT-141); the runner never ends a process and never presses Ctrl+C.
The real launchers (`.bat`), a scratch Python environment, the owner's own Ctrl+C on a real job and a workbook held
open in Excel are **not** in this task: they are TASK_T036's, written after this task's timings are known.

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` has been done and this is a
new Claude Code conversation; **nothing of the project is running** (no job, report or backup in any tree); **no
research job has been run in DEV since the pull** (DEV's stored results must still be the old engine's: step 4
checks it and stops otherwise); DEV has no `REPORT_SETTINGS.ini` of its own (step 4 checks); drive D: has at least
10 GB free (step 3 checks). **Perhaps 1.5 to 2.5 hours, all of it unattended** (the rebuild perhaps half an hour to an
hour; all reports with all workbooks perhaps as long again; the suite about 15 minutes). These times are estimates,
not promises: nothing here has run on real results before. Four workers are four processes; the libraries they
use may run more threads, so more than four processors may be busy, for a long time.

**The PC's heat (the owner, not the runner).** This PC has switched itself off before under long, heavy load.
**For the first half hour of step 6, watch the temperatures**, and stop the task if the PC behaves unusually: by
closing the runner's window or telling it to stop, which is a STOP of the task. If the PC switches itself off at any
point: the task has STOPPED. After the restart nothing is run again, nothing is cleaned up, and no lock is removed
(the scratch tree may hold one): tell the web chat, which will ask for what the scratch folder holds. Running at
fewer workers instead is the owner's decision, and it changes what the proof qualifies; the web chat then rewrites
this task.

**The long steps (6, 9 and 11).** Each outlasts the ten minutes a command may run in the foreground: the runner
starts that same command, unchanged, in the background and waits for it to end, however long it takes. It never ends
it, never presses Ctrl+C and starts nothing else of this task while it runs.

## Owner options

- None.

## Paths

| Name | Full path |
|---|---|
| MAIN (the main repository) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python; section 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| HELPER (read only) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py` |
| GATE (read only; this task's program) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py` |
| SCRATCH (this task's folder, new) | `D:\DELETE_ME\a_p_r_i_r\T035` |
| TREE (the scratch tree, role DEV, 4 workers) | `D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV` |
| BACKUPS (the scratch tree's backup folder) | `D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV` |
| SOFT (a second copy of DEV's software, for the suite) | `D:\DELETE_ME\a_p_r_i_r\T035\s_DEV` |

Run each command in Git Bash exactly as written, starting from MAIN. On anything other than the expected lines and
exit code of a step: STOP (rulebook rule 10), leave the scratch folder exactly as it is, and go to step 13 (the
report). **The exit code of a step is the one its `EXIT` line prints** (the program's own, taken before any `grep`
or `cat`); a missing `EXIT` line, or a missing expected line, is a STOP. **A `DIFFERENT`, `FAULTS` or `STOP:` line at
any step is a STOP like any other:** nothing is run again, and the folder is kept so that the web chat can ask for
what it holds. No diagnostic rebuild is made without the owner's separate word.

- **What goes into the report:** every step's command, exit code and whole output, except steps 6 and 9 (the
  program's own lines, the `EXIT` line and the lines the `grep` shows; never the rest of the job's output) and step
  11 (the lines its `grep` and `tail` show). A `STOP: an unexpected fault: ...` line is reported as printed; the
  account it names (`gate_errors.txt`) stays in the scratch folder. The files under the scratch folder stay there;
  the owner deletes the folder himself when he wishes (the permission settings refuse `rm`, so this task does not
  clean up).

## Steps

**1. The rulebook in force, the repository's state, and the files that must be as reviewed.**
```
grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git rev-parse HEAD
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git rev-parse HEAD:a_p_r_i_r_DEV/src/research/work_pool.py HEAD:a_p_r_i_r_DEV/src/research/ov1_numeric.py HEAD:a_p_r_i_r_DEV/src/updater HEAD:a_p_r_i_r_DEV/src/methods/_common/canonical_encoding.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
```
Expected: `1`; one commit hash (record it); no output from `git status` (nothing changed, nothing untracked, in the
living system or the inbox); then these six lines, in this order:
`4da129c23233707abe12147dfd49e152d8e5525c` (the worker mechanism, as it passed its Windows gate in TASK_T033 and
TASK_T034), `8706e015809c35ed889a70247ad2ac065a509d40` (OV-1's arithmetic),
`6546fa94a3b0e31b68af227ac94618a83064d6c7` (the updater's folder, unchanged), `246a8a2db6214fffe3fa10a1793a21c3dc97e560`
(the canonical encoding), `c2b95ef36d276267aa9ae2a2f16cc7010c4d2921` (this task's program, as reviewed) and
`cff66cf905ced8e8ecc011a8b870c1d39ef00b58` (the scratch helper). Anything else: STOP.

**2. The scratch folder is an ordinary folder on D:, and this task's folder is new.**
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T035"
```
Expected: `SCRATCH CHECK PASS`; exit code 0.

**3. The folders, DEV's Python, its packages, this PC's processors and memory, and the free space.**
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T035/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" environment --need-workers 4 --need-gb 10; echo "EXIT $?"
```
Expected: a Python version; `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv`;
`processors: <n> (usable by this Python: <u>; at least 4 needed)`; a line saying which worker counts the suite's
equality tests will compare (it must name `[2, 4]`); `numpy <version>`, `scipy <version>`, `xlsxwriter <version>`,
`psutil <version>`; `physical memory: ...`; `free space ...: <g> GB (at least 10 GB needed)`; `ENVIRONMENT PASS`;
`EXIT 0`. Record them as printed. If `psutil: not installed` is printed, that is **not** a STOP: carry on, and say
in Observations that the memory was not measured (no figure of memory goes into the report then). Fewer than 4
usable processors, or less than 10 GB free (a `STOP:` line): STOP.

**4. The scratch tree, and the proof that what it copies is a genuine, whole reference.** It copies DEV's committed
software, writes a settings file with `workers = 4`, and copies by reading the real DEV tree's accepted results,
`results\research` and job log. Then, by the system's own rules: the method flags of the copy are DEV's on disk;
the stored science was made by the engine `7010d3cec419` from the accepted results as they are, each method's lists
by its files as they are, and matches its identity (every list and both OV-1 series, by size and SHA-256); the
stored reports were made by the reporting part `a421106cd98c` from that science, with the default report settings,
are current by the system's staleness rule, and are exactly the files the system's rules give for the draws they
hold (none missing, none unexpected, every workbook a whole ZIP, `made_times.csv` listing every file as current),
and their inventory is exactly what the system would note for them now (the reporting part and the DEV tree's
folder the only two things taken from the inventory itself).
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T035/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" seed "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\files.txt" "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" --old-engine 7010d3cec419 --old-reporting a421106cd98c --workers 4; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T035/c05_DEV/ENVIRONMENT.ini"
```
Expected, in this order: `files listed: 475; copied and read back: 475; families kept: all` (475 at
the commit this task was written for; another number is fine if both numbers on the line are the same) and
`COPY PASS`; the settings file's lines, which are these and no others:
```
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
then `every path above lies under D:\DELETE_ME`; `source_data: 4 files copied by reading ...`;
`results/research: <n> files copied by reading ...`; `records/JOB_LOG.jsonl: copied by reading ...` (or `... the real
DEV tree has none`); `method flags: <n> in the real DEV tree, <n> in the copy; different, missing or unexpected: 0`;
the environment lines (`Python: stored results made with <v>; this Python <v> (...)` and `packages: ...`, or one
line saying that the environment the stored results were made with is NOT RECORDED); `engine of the software copied
(the new engine): <12 characters>...; engine the copied results were made with: 7010d3cec419...`; for each of
POWERBALL and OZLOTTO three lines (`...: the stored science, read by the system's own rules: ...`, `...: the stored
reports were made by the reporting part a421106cd98c... in the DEV tree at <its folder> ...`, and `...: reports:
ranking reports held for <h> of <s> scored draws ...; missing 0, unexpected 0; ...; NOT CURRENT 0; pending 0;
inventory exactly current: yes`);
`SEED PASS`; `EXIT 0`; then the same twelve settings lines again, from the file itself (`cat`).
**Every path in the settings file lies under `D:\DELETE_ME\`** (rulebook section 2A item 5): if one does not, STOP.
A line beginning `STOP:`: STOP, and the line goes into the report as printed.
**Not a STOP, but said in Observations:** the environment NOT RECORDED, or a Python or package version different
from the stored results' (a `DIFFERENT` on the `Python:` line, or a version change on the `packages:` line). A
difference found later could then come from that, not only from the workers.

**5. The backup the comparison is made against: the scratch tree as it stands, before anything is made again** (as
`Backup.bat` makes one; a few minutes).
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" backup "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV"; echo "EXIT $?"
```
Expected: `backup: D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV\DEV_<date>_<time>_before_the_rebuild.zip`; a line
`<n> files; <m> MB; made in <s> s`; `BACKUP MADE`; `EXIT 0`.

**6. (long) The rebuild: the scratch tree's research job, both games, 4 workers, the software unmodified.** The
software copied is not the engine the copied results were made with, so the job deletes every stored result and
makes it again, as each real tree's first job after the install will.
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\run_rebuild.txt" research --game BOTH --no-update; echo "EXIT $?"; grep -E "^(RESEARCH JOB - (START|END)|About to work|REBUILD|REBUILT|Backup made|The job finished|THE JOB STOPPED|A STOP is a STOP|REFUSED|WARNING)|calculation time|s so far\.|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T035/run_rebuild.txt"
```
Expected: first the program's two lines, `RUN research --game BOTH --no-update: exit code 0; elapsed <s> s (<m>
minutes)` and `MEMORY (working sets, ...): ...`; `EXIT 0`; then, from the job's output:
`RESEARCH JOB - START - ... - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV`; a line beginning
`About to work:` that names both games and says `--no-update`; **one line beginning `REBUILD: everything`**; a
progress line about once a minute (`...: <n> calculated, ... delivered; in flight: ...; <s> s so far.`); for each
game its `calculation time` lines (the methods, the OV-1 factor tables, the fair-law walks, the ranking reports);
`Backup made: D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV\DEV_<date>_<time>_after_job.zip`; `RESEARCH JOB - END - ...`;
a line beginning `REBUILT (said again)`; `The job finished.`
An `EXIT` other than 0, no `REBUILD: everything` line, no `The job finished.`, or a line beginning `THE JOB STOPPED`,
`A STOP is a STOP` or `REFUSED`: STOP. A `WARNING` line is not a STOP: it is recorded as printed and repeated in
Observations.

**7. THE PROOF: the science the new engine made at 4 workers against the science the old engine made** (the project's
own tool, `deploy\compare_science_with_backup.py`; it prints no draw's numbers, forecast or score).
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-science "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV"; echo "EXIT $?"
```
Expected: the tool's whole output, whose last line begins **`RESULT: SAME`**; `EXIT 0`. `RESULT: DIFFERENT`
(`EXIT 1`) or a refusal (`EXIT 2`): STOP; the whole output goes into the report. (Its `SAME` allows only the
differences it lists, each saying when and where a record was made; it proves the contents, not the same
provenance.)

**8. The reports the rebuild's job made against the stored ones; then a manifest of the tree as it now stands.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-reports "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" manifest "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\manifest_after_rebuild.json"; echo "EXIT $?"
```
Expected: `the backup compared with: DEV_<date>_<time>_before_the_rebuild.zip`; for each game: `...: the tree's
reports are current by the system's staleness rule: yes`; its `...: reports: ...; missing 0, unexpected 0; ...;
NOT CURRENT 0; pending 0; inventory exactly current: yes` line; `...: coverage the same as the backup's (...):
yes`; the two folders; `...: files by
name: <n> in the backup, <n> in the tree; missing in the tree 0; not in the backup 0`; `...: RANKING REPORTS: <n>
compared (<w> of them workbooks, member by member, <c> column widths set aside, each of a column holding the tree's
folder); the same <n>` (both numbers equal); `...: companion texts (...): <n> compared; the same <n>` (equal);
`...: OV-1 and next-draw print-outs: <n> present in both, not judged`; last **`REPORTS: SAME`**; `EXIT 0`. Then
`manifest: <n> files, <m> MB, kept in D:\DELETE_ME\a_p_r_i_r\T035\manifest_after_rebuild.json`; `MANIFEST MADE`;
`EXIT 0`. `REPORTS: DIFFERENT` (`EXIT 1`), `NOT COMPARED` or a `STOP:` line (`EXIT 2`): STOP.
(The column widths set aside are only those of a workbook's columns that hold the tree's folder, whose width is
fitted to it; every other width, cell and member is compared.)

**9. (long) Every report made again with a workbook for every scored draw, 4 workers** (`Run_Reports.bat ALL
--workbooks`, as its program; a measuring run: the bytes the job sends its workers and receives from them are
counted in this run only).
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" space --need-gb 5; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\run_reports.txt" --ipc reports ALL --workbooks; echo "EXIT $?"; grep -E "^(REPORTS - (START|END)|IPC \(|THE |A STOP is a STOP|REFUSED|WARNING)|: reports made: |: seconds: |calculation time|NOT CURRENT|s so far\.|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T035/run_reports.txt"
```
Expected: `free space ...: <g> GB (at least 5 GB needed)`, `SPACE PASS`, `EXIT 0`; then the program's two lines,
`RUN reports ALL --workbooks: exit code 0; elapsed ...` and `MEMORY ...`; `EXIT 0`; then `REPORTS - START - ...`;
any progress lines; for each game a `reports made:` line, a `seconds:` line and its `calculation time` line or
lines; `REPORTS - END - ... - every report asked for is made and current.`; two lines beginning `IPC (sent by the
job to its workers` and `IPC (received by the job from its workers`.
A `STOP:` line, an `EXIT` other than 0, an END line that does not say `every report asked for is made and current`,
or a line with `NOT CURRENT`: STOP.

**10. What the reports' run changed, against the manifest of step 8, and the sizes.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" check-after-all "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\manifest_after_rebuild.json"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" sizes "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV"; echo "EXIT $?"
```
Expected: `outside the reports folders: <n> files; changed, removed or added: 0` (the software, the method flags,
the accepted results and their ledger, the science and its identity, the job log: untouched by the reports' run);
`reports folders: <b> files before, <a> after; removed 0; changed (the two side files apart) 0; added <k>, of which
not ranking reports 0`; for each game its `...: reports: ranking reports held for <s> of <s> scored draws (complete
coverage: yes; workbooks asked for <s> draws); ...; missing 0, unexpected 0; workbooks <s>, whole ZIP files <s>;
...; NOT CURRENT 0; pending 0; inventory exactly current: yes`; `file form (RAT-142): <n> files checked;
faults 0`; **`AFTER ALL: PASS`**; `EXIT 0`.
Then for each game a line `...: reports: <n> files, <m> MB; ...; the largest draw's files together (an estimate of
the largest reply for one draw): <b> bytes (<draw>)`; `SIZES DONE`; `EXIT 0`. `AFTER ALL: FAULTS` or anything
else: STOP.

**11. (long) DEV's whole test suite on Windows**, on a second copy of DEV's committed software that holds no results
(about 15 minutes; its temporary trees in its own folder).
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T035\files.txt" "D:\DELETE_ME\a_p_r_i_r\T035\s_DEV"; echo "EXIT $?"
```
Expected: `files listed: 475; copied and read back: 475; families kept: all` (as step 4), `COPY PASS`;
`EXIT 0`. Then:
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T035\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T035/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T035/suite.txt"; tail -3 "D:/DELETE_ME/a_p_r_i_r/T035/suite.txt"
```
Expected: `EXIT 0`; `Python: ...`; `TESTS RUN <n>; FAILURES 0; ERRORS 0; SKIPPED <k>` (n was 1148 in the cloud for
this commit; record it as printed); any `SKIPPED:` lines (recorded as printed, with the reason each gives); among the
last three lines, `OK` (or `OK (skipped=<k>)`) and the `TESTS RUN` line again.
Any failure or error: STOP, and also put every block of `suite.txt` that begins `FAIL:` or `ERROR:`, up to its next
line of `-` characters, in the report. **A `SKIPPED:` line that names a test of the workers** (its name holds
`worker`, `pool` or `job_workers`): STOP, since the 4-worker equality tests run for the first time here.

**12. Nothing of the repository was changed by this task** (the living system, the runner's folder, the documents).
```
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE doc exchange
```
Expected: no output. Anything: STOP (and the lines go into the report).

**13. The report.** Write `outbox\REPORT_T035.md` in the format of `outbox\README.md`, with: the commit of step 1;
each step's command, exit code and output as "What goes into the report" says above; and a short table of the
measurements, copied from the lines printed and from nowhere else, each labelled as the line labels it:
- step 5's `made in`;
- step 6's `RUN` line (the rebuild's elapsed time, the unmodified software) and its `MEMORY` line;
- step 6's `calculation time` lines: **the time each phase's tasks took, summed where they ran (worker wall
  time), which is neither the job's elapsed time nor CPU time, nor what one process would take**;
- step 9's `RUN` and `MEMORY` lines (the measuring run) and its two `IPC` lines: **what the job pickled for its
  workers and what it unpickled from them, in that run only**;
- step 10's sizes: **an estimate of the largest reply for one draw, not a measurement of it**;
- the memory figures are working sets, which count shared pages: **their sum overstates what the processes used
  together**; no figure of memory if psutil was not installed.
At the end, the folder this task created under `D:\DELETE_ME\` (`D:\DELETE_ME\a_p_r_i_r\T035`, with `c05_DEV`,
`s_DEV`, `backups`, `tmp`, `tmp_suite`, `files.txt`, `run_rebuild.txt`, `run_reports.txt`,
`manifest_after_rebuild.json`, `suite.txt`, and `gate_errors.txt` if a fault was kept), saying that it was not
removed. In **Observations**, any `WARNING` line and any other warning printed by any step, as printed, and the
environment notes of step 4 if any. No draw's numbers, forecast, score or other figure of a result goes into the
report; if a line the `grep` of step 6 or step 9 shows seems to hold one, leave that line out and say in
Observations that a line was left out and why.

**14. Finish.** Commit the report:
```
"E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\tools\cc_clone.py" commit-report --task T035
```
Then tell the project owner the result line, the report's path, and "please push".
