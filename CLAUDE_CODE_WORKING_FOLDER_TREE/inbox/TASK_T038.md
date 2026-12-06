# TASK_T038 - part A: the real launchers in scratch trees with their own environments, under a non-ASCII folder

**Task ID:** T038 (part A). **Version:** r0, for the reviewer's task review. **Date:** 7 December 2026. **Author:** the
Claude web chat (on Opus). **Rulebook v0.10** (step 1 checks). **Section 2A applies to steps 2 to 22, in the new
folder `D:\DELETE_ME\a_p_r_i_r\T038`.**

**Purpose.** RAT-154 section 8.3 item 4 (T038), as the owner narrowed it (decision log entries 777 and 778: no live
Ctrl+C and no live Excel check; both paths proof-read instead, turns 55 to 57, entry 780) and as the reviewer agreed
its shape (turn 56 section 4): on the final build (`b133e8d`), **the runner alone, with invented results**, shows on
Windows: the real launchers (`Run_Research.bat`, `Run_Reports.bat`, `Install.bat`, and `Make_Installable.bat`,
`Create_Tree.bat`) of two scratch trees, each with **its own `.venv`** built by its own two environment scripts, in a
folder whose name is **not ASCII** (`Prüfung`); each of the three main launchers' two refusals; **CMD's own
redirection** of standard output and standard error into separate files, checked **as bytes**; the start lines at
**`workers = 10`, `spread = auto`** (both written in each tree's settings, entry 768) through the real launchers; and
**an install whose child job runs under the lock the install holds** (a real change installed, 10 placed workers,
the lock gone at the end). Invented results only: nothing here is science, and nothing is compared with a real tree.

**What it does not do.** Never the results updater (every research job is started with `--no-update`, the install's
child job too). No real data, no Ctrl+C, no Excel, no run at 4 or 8 workers, no i5, nothing of T042 repeated. No
network except the package downloads of the two trees' own environment scripts (rulebook 2A item 7). The runner never
runs `pip` or an activation script itself, never ends a process, never presses Ctrl+C. Nothing is written outside
`D:\DELETE_ME\a_p_r_i_r\T038` except this task's report.

**How the non-ASCII folder is used.** The runner never types it. This task's program makes it from its code points
(`P r U+00FC f u n g`) and writes one wrapper, `D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd` (ASCII only), which finds
the one folder `Pr*fung` beside it and runs **the one command its first word names** (the table below), with CMD's
own `>` and `2>` into `out\<case>_stdout.txt` and `out\<case>_stderr.txt`, and keeps the exit code in
`out\<case>_exit.txt`; it refuses a case that has run before. The launchers themselves find their tree by `%~dp0`,
so the non-ASCII name reaches them as Windows gives it.

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` has been done and this is a
new Claude Code conversation in VS Code; nothing of the project is running; drive D: has at least 5 GB free. **About
30 to 45 minutes, mostly the two environments' package downloads; it may run unattended** (every job is a few
seconds on invented results; no heat concern, no owner reply is needed).

## Owner options

- None.

## Paths

| Name | Full path |
|---|---|
| MAIN | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python, as the interpreter only; 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| HELPER (read only) | `...\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py` |
| GATE38 (read only; this task's program) | `...\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py` |
| SCRATCH (this task's folder, new) | `D:\DELETE_ME\a_p_r_i_r\T038` |
| The non-ASCII folder (made at step 5) | `D:\DELETE_ME\a_p_r_i_r\T038\Prüfung` |
| DEV and QA (the scratch trees, role DEV and QA) | `...\T038\Prüfung\s38_DEV`, `...\T038\Prüfung\s38_QA` (`s38_PROD` named in the settings, never made) |
| BACKUPS | `...\T038\Prüfung\backups\DEV`, `...\QA`, `...\PROD` |

**The wrapper's cases** (each a command named with its arguments, rulebook 7(c); `<T>` is the non-ASCII folder):

| Case | Command (run with CMD's redirection by launch.cmd) |
|---|---|
| r1, r2, r3 | `<T>\s38_DEV\Run_Research.bat --no-update` |
| p1, p2, p3 | `<T>\s38_DEV\Run_Reports.bat LAST` |
| i1, i2, i3s | `<T>\s38_DEV\Install.bat QA --show` |
| venv_dev_1, venv_dev_2 | `<T>\s38_DEV\create_venv.bat`; `<T>\s38_DEV\install_upgrade_dependencies_into_venv.bat INSTALL` |
| info_dev, info_qa | the tree's own `.venv\Scripts\python.exe -I -B -c "..."`: its prefix (escaped to ASCII), version and package count |
| invented | `<T>\s38_DEV\.venv\Scripts\python.exe -I -B HELPER invented <T>\s38_DEV 115` |
| m1 | `<T>\s38_DEV\Make_Installable.bat ALL INFRA` |
| c1 | `<T>\s38_DEV\Create_Tree.bat QA` |
| venv_qa_1, venv_qa_2 | the same two environment scripts of `<T>\s38_QA` |
| q1 | `<T>\s38_QA\Run_Research.bat --no-update` |
| m2 | `<T>\s38_DEV\Make_Installable.bat E_002/RECUR_MEDIAN_ALL_V1` |
| i3 | `<T>\s38_DEV\Install.bat QA` |

For every case the wrapper also sets, for that command alone, `TMP` and `TEMP` to `...\T038\tmp`, `PIP_CACHE_DIR` to
`...\T038\pip_cache`, and clears `VIRTUAL_ENV` (as TASK_T029 and T030 did).

Run each command in Git Bash exactly as written, starting from MAIN. **A step with more than one command:** run them
one at a time, in order, and check each one's exit code and expected lines before the next; if one is not as
expected, the step's later commands are not run. On anything other than the expected lines and exit code: STOP
(rulebook rule 10), leave the scratch folder exactly as it is, and go to step 22 (the report). **These lines are a STOP
at any step:** a line beginning `STOP:` or `NOT SHOWN:`; the lines `OUTPUT CHECK: FAIL`, `INSTALL CHECK: FAIL`,
`APPLIED CHECK: FAIL`; a `REFUSED` line at any step but 7 and 9. The long steps (10 and 16) may outlast the ten minutes
a command may run in the foreground: the runner starts the same command, unchanged, in the background and waits for
it to end; the same for any other command that runs long. Nothing is run again.

- **What goes into the report:** every step's command, exit code and output as printed, except steps 10 and 16 (the
  lines `tail` shows). The files stay in the scratch folder; the owner deletes it himself when he wishes.

## Steps

**1. The rulebook, the repository's state.**
```
grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git rev-parse HEAD
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git log --oneline -1 -- a_p_r_i_r_DEV
```
Expected: `1`; one commit hash (record it); no output from `git status`; a line beginning `b133e8d`.

**2. The scratch folder is an ordinary folder on D:, and this task's folder is new.**
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"
```
Expected: `SCRATCH CHECK PASS`; `EXIT 0`.

**3. This task's folder.**
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T038"; echo "EXIT $?"
```
Expected: `EXIT 0`.

**4. The files that must be as reviewed, kept and checked by machine.** Two commands, one at a time.
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git rev-parse HEAD:a_p_r_i_r_DEV/Run_Research.bat HEAD:a_p_r_i_r_DEV/Run_Reports.bat HEAD:a_p_r_i_r_DEV/Install.bat HEAD:a_p_r_i_r_DEV/Make_Installable.bat HEAD:a_p_r_i_r_DEV/Create_Tree.bat HEAD:a_p_r_i_r_DEV/create_venv.bat HEAD:a_p_r_i_r_DEV/install_upgrade_dependencies_into_venv.bat HEAD:a_p_r_i_r_DEV/src/research_command.py HEAD:a_p_r_i_r_DEV/deploy/dev_command.py HEAD:a_p_r_i_r_DEV/src/research/work_pool.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T042_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T038_gate.py > "D:/DELETE_ME/a_p_r_i_r/T038/repository.txt" && git log --format=%H -1 -- a_p_r_i_r_DEV >> "D:/DELETE_ME/a_p_r_i_r/T038/repository.txt"; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/repository.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" repository "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"
```
Expected: `EXIT 0` and fourteen lines (the thirteen blobs, the last `4a78df2a7a2b82e8bae564fa0bbe2f9660e95555`, this task's program r0, then
`b133e8d75bd1b6c491502dc6c61f03767793482c`); then `repository.txt: 14 lines (want 14); not as reviewed: []`,
`REPOSITORY PASS`, `EXIT 0`.

**5. The non-ASCII folder and the wrapper.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T038" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" prepare "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"
```
Expected: `folder made: D:\DELETE_ME\a_p_r_i_r\T038\Prüfung` (the runner's screen may show the u-umlaut otherwise; the
next line is the check); `its name, by code point: U+0050 U+0072 U+00FC U+0066 U+0075 U+006E U+0067; as UTF-8 bytes:
50 72 c3 bc 66 75 6e 67; folders beginning Pr: 1`; `launch.cmd: 3708 bytes, ASCII, CRLF, 21 cases; SHA-256
0ac567a9f3c6056134abb506830b7a43a027002004a36b68bde316ff284cae6c`; `PREPARED`; `EXIT 0`.

**6. The scratch DEV tree: DEV's committed files, keeping the method families E_001 and E_002 (as TASK_T030).**
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T038/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T038" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" copy "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T038\files.txt" "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"
```
Expected: `files listed: 485; copied and read back: 179; families kept: ['E_001', 'E_002']`; `COPY PASS`; `EXIT 0`.

**7. (Refusals planted on purpose: a tree with no settings file; their refusal is this step's PASS.)** Each of the
three launchers refuses before running anything. Six commands, one at a time.
```
"D:/DELETE_ME/a_p_r_i_r/T038/launch.cmd" r1; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" r1 --refused Run_Research.bat; echo "EXIT $?"
"D:/DELETE_ME/a_p_r_i_r/T038/launch.cmd" p1; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" p1 --refused Run_Reports.bat; echo "EXIT $?"
"D:/DELETE_ME/a_p_r_i_r/T038/launch.cmd" i1; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" i1 --refused Install.bat; echo "EXIT $?"
```
Expected, for each launcher: `EXIT 2` from the wrapper (its line `EXIT 2` first); then the check: `<case>: exit
code 2; standard output 0 bytes, 0 lines; standard error <n> bytes, 1 lines`, both files `UTF-8, no signature, no
NUL, every line CRLF`, `<case>: the refusal line: REFUSED: ENVIRONMENT.ini is missing beside this launcher, so this
folder is not a tree. In DEV, copy ENVIRONMENT.example.ini to ENVIRONMENT.ini and check its paths.`, **`OUTPUT CHECK:
PASS`**, `EXIT 0`.

**8. The scratch DEV tree's settings: role DEV, `workers = 10`, `spread = auto`, every path under the scratch folder.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T038" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" settings "D:\DELETE_ME\a_p_r_i_r\T038" --role DEV --workers 10; echo "EXIT $?"
```
Expected: the thirteen lines `[environment]`, `role = DEV`, `workers = 10`, `spread = auto`, then for `[DEV]`, `[QA]`
and `[PROD]` a `tree_root` of `D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_<ROLE>` and a `backup_root` of
`D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\backups\<ROLE>`; `13 lines, UTF-8 without a signature, CRLF, read back the same;
every path above lies under D:\DELETE_ME`; `read by the tree's own settings module: role DEV; workers 10; spread auto;
origins ('from ENVIRONMENT.ini', 'from ENVIRONMENT.ini'); tree D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV`;
**`SETTINGS PASS`**; `EXIT 0`. **Every path in the file lies under `D:\DELETE_ME\`** (2A item 5): if one does not,
STOP.

**9. (Refusals planted on purpose: a tree with settings but no Python environment; their refusal is this step's
PASS.)** As step 7 with the cases `r2`, `p2` and `i2` (the same six commands with `r1`, `p1`, `i1` replaced).
Expected: as step 7, with the refusal line `REFUSED: this tree's Python, .venv\Scripts\python.exe beside this
launcher, was not found. Build the tree's .venv first.`

**10. (long) The scratch DEV tree's own Python environment, by its own two scripts.** Two commands, one at a time.
```
"D:/DELETE_ME/a_p_r_i_r/T038/launch.cmd" venv_dev_1; echo "EXIT $?"; tail -n 3 "D:/DELETE_ME/a_p_r_i_r/T038/out/venv_dev_1_stdout.txt"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/venv_dev_1_stderr.txt"
"D:/DELETE_ME/a_p_r_i_r/T038/launch.cmd" venv_dev_2; echo "EXIT $?"; tail -n 3 "D:/DELETE_ME/a_p_r_i_r/T038/out/venv_dev_2_stdout.txt"; tail -n 5 "D:/DELETE_ME/a_p_r_i_r/T038/out/venv_dev_2_stderr.txt"
```
Expected: `EXIT 0` (and the wrapper's `EXIT 0`) for each; the first script's last lines say the environment was made
and checked; the second's include `[DEPS] SUCCESS. ...`. Lines on standard error from `pip` (a notice) are not a
STOP: recorded in Observations.

**11. The scratch DEV tree's Python: where it lives, its version, how many packages** (a new environment holds the
package versions current today, which may differ from the real DEV tree's: nothing here claims they are equal).
```
"D:/DELETE_ME/a_p_r_i_r/T038/launch.cmd" info_dev; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/info_dev_stdout.txt" "D:/DELETE_ME/a_p_r_i_r/T038/out/info_dev_stderr.txt"
```
Expected: `EXIT 0`; `prefix 'D:\\DELETE_ME\\a_p_r_i_r\\T038\\Pr\xfcfung\\s38_DEV\\.venv'`; `version 3.<x>.<y>`
(record it); `packages <n>` (record it); nothing on standard error.

**12. Invented results for both games** (a seeded generator; no real draw), by the tree's own Python.
```
"D:/DELETE_ME/a_p_r_i_r/T038/launch.cmd" invented; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/invented_stdout.txt" "D:/DELETE_ME/a_p_r_i_r/T038/out/invented_stderr.txt"
```
Expected: `EXIT 0`; `POWERBALL: invented results through draw 1259`, `OZLOTTO: invented results through draw 1589`,
`INVENTED RESULTS WRITTEN`; nothing on standard error.

**13. The scratch DEV tree's research job through the real launcher, 10 placed workers; then its outputs by machine.**
Two commands, one at a time.
```
"D:/DELETE_ME/a_p_r_i_r/T038/launch.cmd" r3; echo "EXIT $?"; grep -E "^(RESEARCH JOB - (START|END)|About to work|WORKERS|AVAILABLE|REQUESTED|APPLIED|Backup made|The job finished|A STOP|REFUSED|WARNING)|: finished\." "D:/DELETE_ME/a_p_r_i_r/T038/out/r3_stdout.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" r3 --ran --applied 10; echo "EXIT $?"
```
Expected: `EXIT 0`; `RESEARCH JOB - START - <time> - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV`;
`About to work: POWERBALL, OZLOTTO (results updater left out: --no-update)`; the four start lines; `POWERBALL:
finished. Results on file through draw 1259; written: 155 forecasts, 151 scores, 2 series files, 39 report files.
...`, and `OZLOTTO: finished. Results on file through draw 1589; written: 155 forecasts, 151 scores, 2 series files,
32 report files. ...` (each twice: at the work and again after END); `Backup made: D:\DELETE_ME\a_p_r_i_r\T038\
Prüfung\backups\DEV\DEV_<time>_after_job.zip`; `RESEARCH JOB - END - ...`; `The job finished.` Then the check:
`r3: exit code 0; ...; standard error 0 bytes, 0 lines`, both files `UTF-8, no signature, no NUL, every line CRLF`,
`r3: standard output names the tree's folder in UTF-8 (50 72 c3 bc 66 75 6e 67): yes; an escaped character: no`, the
four start lines (`WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process <J>`; the
whole 3900X; the plan `cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2`; `APPLIED: 10 of 10 workers VERIFIED on
their planned cores (processes ...)`), `job process <J>; worker process IDs: 10, positive 10, distinct 10, the job's
among them 0`, `APPLIED CHECK: PASS`, **`OUTPUT CHECK: PASS`**, `EXIT 0`.

**14. The reports through the real launcher, 10 placed workers.** Two commands, one at a time.
```
"D:/DELETE_ME/a_p_r_i_r/T038/launch.cmd" p3; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/p3_stdout.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" p3 --ran --applied 10; echo "EXIT $?"
```
Expected: `EXIT 0`; `REPORTS - START - <time> - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV -
LAST`; the four start lines; for each game `reports made: 0 ranking files written for 0 draws, 0 removed; 0 other
report files written, 0 removed` and its `seconds:` line (the research job of step 13 made them; this run shows the
launcher and the pool, not report work); `REPORTS - END - <time> - every report asked for is made and current.` Then
the check as at step 13, ending **`OUTPUT CHECK: PASS`**, `EXIT 0`.

**15. Make_Installable, Create_Tree QA, and the QA tree's settings with `workers = 10` and `spread = auto`.** Four
commands, one at a time.
```
"D:/DELETE_ME/a_p_r_i_r/T038/launch.cmd" m1; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/m1_stdout.txt" "D:/DELETE_ME/a_p_r_i_r/T038/out/m1_stderr.txt"
"D:/DELETE_ME/a_p_r_i_r/T038/launch.cmd" c1; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/c1_stdout.txt" "D:/DELETE_ME/a_p_r_i_r/T038/out/c1_stderr.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" c1 --ran; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" settings "D:\DELETE_ME\a_p_r_i_r\T038" --role QA --workers 10; echo "EXIT $?"
```
Expected: `EXIT 0`; `already flagged, unchanged: E_001/FULL_HISTORY_RAW_COUNTS_V1 (fingerprint b86315c8ce9e...)`, the
same for `E_002/RECUR_MEAN_ALL_V1 (... 6214b45fbcab...)`, `E_002/RECUR_MEAN_LAST8_V1 (... 4a9cec6cb75c...)` and
`E_002/RECUR_MEDIAN_ALL_V1 (... 6be9053a6c02...)`; `flagged: the infrastructure (engine dd4a3727f37d..., updater
69f204cea1c2..., launchers d509ec38322b...)`; `Done.`; nothing on standard error. Then `EXIT 0`; `CREATE the QA tree
at D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA, from DEV (D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV):`; `  copied:
the infrastructure and 4 methods (75 files), and DEV's accepted results (4 files). The settings file was written
last.`; a line beginning `The QA tree is created.`; then its check **`OUTPUT CHECK: PASS`**, `EXIT 0`. Then the QA
settings: as step 8 with `role = QA` and `read by the tree's own settings module: role QA; ...; tree
D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA`, **`SETTINGS PASS`**, `EXIT 0` (the program writes only if the file is
exactly what Create_Tree.bat writes for these places).

**16. (long) The QA tree's own Python environment, by its own two scripts.** As step 10 with `venv_qa_1` and
`venv_qa_2`. Expected: as step 10.

**17. The QA tree's Python, and its first research job through the real launcher, 10 placed workers.** Three
commands, one at a time.
```
"D:/DELETE_ME/a_p_r_i_r/T038/launch.cmd" info_qa; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/info_qa_stdout.txt" "D:/DELETE_ME/a_p_r_i_r/T038/out/info_qa_stderr.txt"
"D:/DELETE_ME/a_p_r_i_r/T038/launch.cmd" q1; echo "EXIT $?"; grep -E "^(RESEARCH JOB - (START|END)|WORKERS|APPLIED|The job finished|A STOP|REFUSED|WARNING)|: finished\." "D:/DELETE_ME/a_p_r_i_r/T038/out/q1_stdout.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" q1 --ran --applied 10; echo "EXIT $?"
```
Expected: as step 11 with `s38_QA` (the version as step 11's); then `EXIT 0` with `the QA tree at
D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA`, the two `finished.` lines as step 13 (155 forecasts, 151 scores in each
game), `The job finished.`; then the check as step 13, **`OUTPUT CHECK: PASS`**, `EXIT 0`.

**18. A real change to install: one method changed in the scratch DEV tree, and its flag.** Two commands.
```
cd "D:/DELETE_ME/a_p_r_i_r/T038" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" plant-edit "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"
"D:/DELETE_ME/a_p_r_i_r/T038/launch.cmd" m2; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/m2_stdout.txt" "D:/DELETE_ME/a_p_r_i_r/T038/out/m2_stderr.txt"
```
Expected: `...\s38_DEV\src\methods\E_002\RECUR_MEDIAN_ALL_V1\method.py: SHA-256 27328fb40573707d... ->
608894810fdd4737...`, `EDIT PLANTED`, `EXIT 0`; then `EXIT 0`, `flagged: E_002/RECUR_MEDIAN_ALL_V1 (fingerprint
2d3fa40f8cbb...)`, `Done.`, nothing on standard error.

**19. The install's plan, nothing changed.** Two commands.
```
"D:/DELETE_ME/a_p_r_i_r/T038/launch.cmd" i3s; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/i3s_stdout.txt" "D:/DELETE_ME/a_p_r_i_r/T038/out/i3s_stderr.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" i3s --ran; echo "EXIT $?"
```
Expected: `EXIT 0`, exactly `INSTALL from DEV (D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV) into the QA tree
(D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA):`, `  replace: E_002/RECUR_MEDIAN_ALL_V1 (its results in the QA tree
are made again)`, `--show: nothing was changed.`; then **`OUTPUT CHECK: PASS`**, `EXIT 0`.

**20. THE INSTALL: the backup, the copy, and the QA tree's own job as another process under the lock the install
holds, with 10 placed workers; then its outputs, by machine.** Three commands, one at a time.
```
"D:/DELETE_ME/a_p_r_i_r/T038/launch.cmd" i3; echo "EXIT $?"; grep -E "^(INSTALL|  replace|Backup made|Installed into|Now the QA|RESEARCH JOB - (START|END)|WORKERS|APPLIED|REBUILT|The job finished|Install finished|A STOP|REFUSED|WARNING)" "D:/DELETE_ME/a_p_r_i_r/T038/out/i3_stdout.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" i3 --ran --applied 10; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-install "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"
```
Expected: `EXIT 0`; in order: the two lines of step 19; `Backup made of the QA tree: D:\DELETE_ME\a_p_r_i_r\T038\
Prüfung\backups\QA\QA_<time>_before_install.zip`; `Installed into the QA tree: 0 infrastructure files, 1 methods.`;
`Now the QA tree's own research job (results updater left out), under the lock held:`; the QA job's `RESEARCH JOB -
START - <time> - the QA tree at ...\s38_QA`, its four start lines, `POWERBALL: finished. ... written: 13 forecasts,
12 scores, 0 series files, 30 report files. ...` and `OZLOTTO: ... 13 forecasts, 12 scores, 0 series files, 23 report
files. ...`, `RESEARCH JOB - END - ...`, the two `REBUILT (said again): <GAME>: E_002/RECUR_MEDIAN_ALL_V1: its stored
results were made by other files than the method has now`, `The job finished.`; last `Install finished: the QA tree
has the software and its results are up to date with it.` Then the output check as step 13 (the start lines are the
child job's: the install itself starts no workers), **`OUTPUT CHECK: PASS`**, `EXIT 0`. Then the install check: the
ten `in order: ...: line <n>` lines, none `NOT FOUND`; `i3: exit code 0`; `APPLIED CHECK: PASS` (again); `the QA
job log: <n> lines; the last: workers_line 'WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from
ENVIRONMENT.ini);'...; complete True; applied 1 line(s); entries 10`; `the QA tree's settings file as its settings step wrote it:
yes; its Python still there: yes`; `the changed method in QA is DEV's, byte for byte: yes`; `backups before the
install: ['QA_<time>_before_install.zip']`; `locks in the task folder: []`; **`INSTALL CHECK: PASS`**; `EXIT 0`.
(A child job that runs under the install's key is the evidence that the key was accepted and the lock handed over
as designed; it is not an observation of the lock at every instant.)

**21. The repository untouched.**
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE doc exchange
```
Expected: no output.

**22. The report** (also the first thing after any STOP). Write `outbox\REPORT_T038.md` in the format of
`outbox\README.md`, with: the commit of step 1; each step's command, exit code and output, exactly as printed, as
"What goes into the report" says; the Python version and package count of steps 11 and 17; and what this task created
under `D:\DELETE_ME\` (`D:\DELETE_ME\a_p_r_i_r\T038`, with `launch.cmd`, `repository.txt`, `files.txt`, `out`, `tmp`,
`pip_cache`, and `Prüfung` with `s38_DEV`, `s38_QA` and `backups`), saying that nothing was removed. On a STOP, also
say at which step and command, and that the scratch folder was left as it was. In **Observations**, any warning or
notice as printed.

**23. Finish.** Commit the report:
```
"E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\tools\cc_clone.py" commit-report --task T038
```
Then tell the project owner the result line, the report's path, and "please push".
