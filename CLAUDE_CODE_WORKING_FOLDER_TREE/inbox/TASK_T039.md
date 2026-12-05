# TASK_T039 - an experiment: every report made again at 8 workers, against what 4 workers made

**Task ID:** T039. **Date:** 5 December 2026. **Author:** the Claude web chat. **Rulebook v0.10** (step 1 checks),
including section 2A items 2, 5 and 7(b). **Section 2A applies to steps 2 to 7, in TASK_T035's folder
`D:\DELETE_ME\a_p_r_i_r\T035`, used again.**

**Purpose (the owner's request, 5 December).** C05 qualified the build at 4 workers (RAT-150; the reviewer's FINAL
PASS of its real-data part, `344ff3d`). The owner is considering 8 workers on this PC. This **experiment** measures,
on the same scratch tree, how long `Run_Reports.bat ALL --workbooks` takes at 8 workers (17.4 minutes at 4, TASK_T037)
and how hot the processor runs, and proves that **every one of the 18,945 report files it makes is byte for byte the
file 4 workers made** in TASK_T037. It does not qualify 8 workers for the science (no rebuild is made); using 8 in a
real tree would be the owner's separate decision. **What it computes is a rehearsal and a comparison, not a result of
the project.** No program is changed.

**How.** A manifest of the tree as TASK_T037 left it; the scratch tree's settings written in full with `workers = 8`
(every path under `D:\DELETE_ME\`); the reports' run, measured; the settings written back in full with `workers = 4`
(the same bytes as before); then `check-after-all` against that manifest: nothing outside the reports changed, and in
the reports none removed, none added and **none changed** (the two side files apart).

**What it does not do.** As TASK_T037: never the results updater (no research job at all); no lottery website, no
network, no `pip`, no install; DEV's Python only as the interpreter, always `-I -B`, with the working folder, `TMP`,
`TEMP` and every output inside `D:\DELETE_ME\a_p_r_i_r\T035`; nothing written in the real DEV tree; the real QA and
PROD trees and their drives never named; no draw's numbers, forecast or score printed or reported; the runner never
ends a process and never presses Ctrl+C.

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` has been done and this is a
new Claude Code conversation; nothing of the project is running; `D:\DELETE_ME\a_p_r_i_r\T035` is as TASK_T037 left
it. **About 20 to 30 minutes, and NOT unattended: the owner watches the temperatures throughout step 5.**

**The PC's heat (as TASK_T037, T037-O01).** Eight workers no longer fit on one chiplet's six cores, so expect more
heat than at 4 (the cooler's fan on high and the external fan as in TASK_T037). Have the temperature monitor open
before step 5 starts. **Stop at 90 C**, or earlier if anything is unusual. **How to stop (the owner only; the runner
never ends a process or sends Ctrl+C):** tell the runner `STOP`; then in Task Manager, Details, with the column
"Command line", end **one** worker of this job, a `python.exe` whose command line holds `--multiprocessing-fork` and
which is using processor time; **never** the job (`TASK_T035_gate.py child`), the watcher (`TASK_T035_gate.py run`)
or `python.exe` processes wholesale. The job then ends its other workers, keeps what it wrote and releases the lock
(exit code 3). Wait until it has ended and check that none of its processes is left. In imminent danger, shut down
safely. Any STOP or power-off: nothing is rerun, cleaned up or unlocked, and **the settings stay at 8 workers until
the web chat has looked** (step 6 does not run).

**The long step (5).** It may outlast the ten minutes a command may run in the foreground: the runner starts that
same command, unchanged, in the background and waits for it to end. It never ends it and starts nothing else.

## Owner options

- None.

## Paths

| Name | Full path |
|---|---|
| MAIN (the main repository) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python; section 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| GATE (read only; TASK_T035's program, as reviewed) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py` |
| SCRATCH (TASK_T035's folder, used again) | `D:\DELETE_ME\a_p_r_i_r\T035` |
| TREE (TASK_T035's scratch tree, role DEV) | `D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV` |

Run each command in Git Bash exactly as written, starting from MAIN. On anything other than the expected lines and
exit code of a step: STOP (rulebook rule 10), leave the scratch folder exactly as it is, and go to step 8 (the
report). **The exit code of a step is the one its `EXIT` line prints**; a missing `EXIT` line, or a missing expected
line, is a STOP. **A `DIFFERENT`, `FAULTS`, `THE RUN STOPPED` or `STOP:` line at any step is a STOP.** Nothing is run
again.

- **What goes into the report:** every step's command, exit code and whole output, except step 5 (the program's own
  lines, the `EXIT` line and the lines the `grep` shows).

## Steps

**1. The rulebook in force, the repository's state, and the files that must be as reviewed** (as TASK_T037's step 1).
```
grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git rev-parse HEAD
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git rev-parse HEAD:a_p_r_i_r_DEV/src/research/work_pool.py HEAD:a_p_r_i_r_DEV/src/research/ov1_numeric.py HEAD:a_p_r_i_r_DEV/src/updater HEAD:a_p_r_i_r_DEV/src/methods/_common/canonical_encoding.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
git log --oneline -1 -- a_p_r_i_r_DEV
```
Expected: `1`; one commit hash (record it); no output from `git status`; then these six lines, in this order:
`4da129c23233707abe12147dfd49e152d8e5525c`,
`8706e015809c35ed889a70247ad2ac065a509d40`,
`6546fa94a3b0e31b68af227ac94618a83064d6c7`,
`246a8a2db6214fffe3fa10a1793a21c3dc97e560`,
`9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0` (the program, unchanged since TASK_T036) and
`cff66cf905ced8e8ecc011a8b870c1d39ef00b58` (the scratch helper).
Then a line beginning `4dfb80a` (the living system unchanged). Anything else: STOP.

**2. The scratch tree holds no lock, and its settings are as TASK_T035 wrote them (4 workers).**
```
ls "D:/DELETE_ME/a_p_r_i_r/T035/c05_DEV/records"; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T035/c05_DEV/ENVIRONMENT.ini"; echo "EXIT $?"
```
Expected: the records folder's file names, among them `JOB_LOG.jsonl` and **no `TREE.lock`**; `EXIT 0`; then exactly
these twelve lines and `EXIT 0`:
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
A `TREE.lock` line, or other settings: STOP.

**3. DEV's Python, its packages, the processors (8 usable needed) and the free space.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" environment --need-workers 8 --need-gb 10; echo "EXIT $?"
```
Expected: as TASK_T037's step 3, with `at least 8 needed`, ending `ENVIRONMENT PASS` and `EXIT 0`.

**4. A manifest of the tree as TASK_T037 left it** (the reference for step 7; a few minutes).
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" manifest "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\manifest_before_t039.json"; echo "EXIT $?"
```
Expected: `manifest: <n> files, <m> MB, kept in D:\DELETE_ME\a_p_r_i_r\T035\manifest_before_t039.json`;
`MANIFEST MADE`; `EXIT 0`.

**5. (long; the owner watches the temperatures) The settings written in full with `workers = 8`; then every report
made again with a workbook for every scored draw, 8 workers** (a measuring run, as TASK_T037's step 4).
```
printf '%s\r\n' '[environment]' 'role = DEV' 'workers = 8' '[DEV]' 'tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV' 'backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV' '[QA]' 'tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_QA' 'backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\QA' '[PROD]' 'tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_PROD' 'backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\PROD' > "D:/DELETE_ME/a_p_r_i_r/T035/c05_DEV/ENVIRONMENT.ini"; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T035/c05_DEV/ENVIRONMENT.ini"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" space --need-gb 5; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\run_reports.txt" --ipc reports ALL --workbooks; echo "EXIT $?"; grep -E "^(REPORTS - (START|END)|IPC \(|THE |A STOP is a STOP|REFUSED|WARNING)|: reports made: |: seconds: |calculation time|NOT CURRENT|s so far\.|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T035/run_reports.txt"
```
Expected: `EXIT 0`; the twelve settings lines of step 2 with **`workers = 8`** in place of `workers = 4`, and no other
difference (every path under `D:\DELETE_ME\`; if not, STOP); `EXIT 0`; `free space ...`, `SPACE PASS`, `EXIT 0`; `RUN
reports ALL --workbooks: exit code 0; elapsed ...` and `MEMORY ...` (it should show about 8 worker processes); `EXIT
0`; `REPORTS - START - ...`; progress lines (each naming up to 8 draws in flight); for each game a `reports made:`
line, a `seconds:` line and its `calculation time` line; `REPORTS - END - ... - every report asked for is made and
current.`; the two `IPC (...)` lines. A `STOP:` line, an `EXIT` other than 0, another END line (`THE RUN STOPPED`
above all), or a line with `NOT CURRENT`: STOP (and the settings stay at 8: step 6 does not run).

**6. The settings written back in full with `workers = 4`, the same bytes as before.**
```
printf '%s\r\n' '[environment]' 'role = DEV' 'workers = 4' '[DEV]' 'tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV' 'backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\DEV' '[QA]' 'tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_QA' 'backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\QA' '[PROD]' 'tree_root = D:\DELETE_ME\a_p_r_i_r\T035\c05_PROD' 'backup_root = D:\DELETE_ME\a_p_r_i_r\T035\backups\PROD' > "D:/DELETE_ME/a_p_r_i_r/T035/c05_DEV/ENVIRONMENT.ini"; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T035/c05_DEV/ENVIRONMENT.ini"; echo "EXIT $?"
```
Expected: `EXIT 0`; the twelve lines of step 2 exactly (`workers = 4`); `EXIT 0`.

**7. THE COMPARISON: every file of the tree against the manifest of step 4.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T035" && TMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T035\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" check-after-all "D:\DELETE_ME\a_p_r_i_r\T035\c05_DEV" "D:\DELETE_ME\a_p_r_i_r\T035\manifest_before_t039.json"; echo "EXIT $?"
```
Expected: `outside the reports folders: <n> files; changed, removed or added: 0` (the settings file included: step 6
put back its bytes); **`reports folders: <b> files before, <b> after; removed 0; changed (the two side files apart) 0;
added 0, of which not ranking reports 0`** (the same number twice); for each game its `reports:` line with complete
coverage, `missing 0, unexpected 0`, every workbook a whole ZIP file, `NOT CURRENT 0; pending 0; inventory exactly
current: yes`; `file form (RAT-142): <n> files checked; faults 0`; **`AFTER ALL: PASS`**; `EXIT 0`. Anything else:
STOP.

**8. Nothing of the repository was changed by this task, and the report.**
```
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE doc exchange
```
Expected: no output. Then write `outbox\REPORT_T039.md` in the format of `outbox\README.md`, with: the commit of step
1; each step's command, exit code and output as "What goes into the report" says; a short table of step 5's `RUN`,
`MEMORY`, `calculation time` and two `IPC` lines, labelled as in TASK_T037 (the measuring run; worker wall time summed,
not elapsed or CPU time; working sets overstate shared pages), **beside TASK_T037's step 4 figures at 4 workers**
(`elapsed 1041 s (17.4 minutes)`; POWERBALL `449 draws, 3059.8 s`; OZLOTTO `237 draws, 586.9 s`); any temperature,
stop or check of processes the owner tells the runner, under its own heading as the owner's words; and what this task
added to `D:\DELETE_ME\a_p_r_i_r\T035` (`manifest_before_t039.json`, `run_reports.txt` written over), saying that
nothing was removed and whether the settings file holds `workers = 4` at the end. In **Observations**, any `WARNING`
line and any other warning, as printed. No draw's numbers, forecast, score or other figure of a result.

**9. Finish.** Commit the report:
```
"E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\tools\cc_clone.py" commit-report --task T039
```
Then tell the project owner the result line, the report's path, and "please push".
