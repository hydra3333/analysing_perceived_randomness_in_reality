# TASK_T038 - part A: the real launchers in scratch trees with their own environments, under a non-ASCII folder

**Task ID:** T038 (part A). **Version:** r1, for the reviewer's focused recheck. **Date:** 7 December 2026. **Author:**
the Claude web chat (on Opus). **Rulebook v0.10** (step 1 checks). **Section 2A applies to steps 2 to 22, in the new
folder `D:\DELETE_ME\a_p_r_i_r\T038`; step 23 commits the report.** r1 makes the corrections of the reviewer's turn
59 (R59-B01: every scratch command with `TMP` and `TEMP` inside the task folder; CMD started explicitly; the
wrapper's own refusals and working folder; a preflight of the processors and the space before the downloads; the
owner's choice of unattended running. R59-B02: the install's evidence by its own child job's log line; whole lines;
no lock after each run; the refusals change nothing. C59-01: literal commands; wording) and nothing else.

**Purpose.** RAT-154 section 8.3 item 4 (T038), as the owner narrowed it (decision log entries 777 and 778: no live
Ctrl+C and no live Excel check; both paths proof-read instead, turns 55 to 57, entry 780) and as the reviewer agreed
its shape (turns 56 and 59): on the final build (`b133e8d`), **the runner alone, with invented results**, shows on
Windows: the real launchers (`Run_Research.bat`, `Run_Reports.bat`, `Install.bat`, `Make_Installable.bat`,
`Create_Tree.bat`) of two scratch trees, each with **its own `.venv`** built by its own two environment scripts, in a
folder whose name is **not ASCII** (`Prüfung`); each of the three main launchers' two refusals; **CMD's own
redirection** of standard output and standard error into separate files, checked **as bytes**; the start lines at
**`workers = 10`, `spread = auto`** (both written in each tree's settings, entry 768) through the real launchers; and
**an install whose child job runs under the lock the install holds** (a real change installed, 10 placed workers,
the child's own job-log line, the lock gone at the end). Invented results only: nothing here is science, and nothing
is compared with a real tree. A new environment holds the package versions current today: nothing here claims they
equal the real DEV tree's.

**What it does not do.** Never the results updater (every research job is started with `--no-update`, the install's
child job too). No real data, no Ctrl+C, no Excel, no run at 4 or 8 workers, no i5, nothing of T042 repeated. No
network except the package downloads of the two trees' own environment scripts (rulebook 2A item 7). The runner never
runs `pip` or an activation script itself, never ends a process, never presses Ctrl+C, never changes the code page or
the affinity. Nothing is written outside `D:\DELETE_ME\a_p_r_i_r\T038` except this task's report.

**How the non-ASCII folder and CMD are used.** The runner never types the folder's name. This task's program makes it
from its code points (`P r U+00FC f u n g`) and writes one wrapper, `D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd` (ASCII
only). The runner
starts it as `cmd.exe /d /c <launch.cmd> <case>` from Git Bash with `MSYS2_ARG_CONV_EXCL='*'` (so that Git Bash
changes none of the arguments). The wrapper refuses before running anything (exit 9, a `STOP:` line) unless the case
is one of its 22 fixed names, exactly one folder `Pr*fung` lies beside it, it can make `D:\DELETE_ME\a_p_r_i_r\T038`
its working folder,
and none of the case's three output files exists yet. Then it runs **the one command the case names** (the table
below), with CMD's own `>` and `2>` into `out\<case>_stdout.txt` and `out\<case>_stderr.txt`, takes the command's
exit code on the next line, and writes it to `out\<case>_exit.txt` (if that cannot be written: exit 9, never a
success). It prints `EXIT <code>` and ends with that code. The launchers find their tree by `%~dp0`.

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` has been done and this is a
new Claude Code conversation in VS Code; nothing of the project is running; drive D: has at least 5 GB free (step 3
checks). **About 30 to 45 minutes, mostly the two environments' package downloads.** Every job is a few seconds on
invented results with 10 workers; whether it may run unattended is the owner's option U01.

## Owner options

- **U01 (asked with the GO):** "Part A may run unattended." Agreed: the runner goes on through the task without
  waiting for the owner. Not agreed: the owner stays at the PC while steps 13 to 20 run (the jobs with 10 workers),
  with HWMonitor open; the heat rule of TASK_T042 holds (stop at 90 C; the owner tells the runner `STOP`; O01, entry
  769, if no worker's PID can be matched); any stop is a STOP of the task. The owner's launch line says which, for
  example `Do inbox\TASK_T038.md (U01 agreed)`; if it says nothing, U01 is not agreed.

## Paths

| Name | Full path |
|---|---|
| MAIN | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python, as the interpreter only; 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| HELPER, GATE35, GATE38 (read only) | `...\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\` `REHEARSAL_HELPER.py`, `TASK_T035_gate.py`, `TASK_T038_gate.py` |
| SCRATCH (this task's folder, new) | `D:\DELETE_ME\a_p_r_i_r\T038` (its `tmp` is every scratch command's `TMP` and `TEMP`) |
| The non-ASCII folder (made at step 5) | `D:\DELETE_ME\a_p_r_i_r\T038\Prüfung` |
| DEV and QA (the scratch trees) | `...\T038\Prüfung\s38_DEV`, `...\T038\Prüfung\s38_QA` (`s38_PROD` named in the settings, never made) |
| BACKUPS | `...\T038\Prüfung\backups\DEV`, `...\QA`, `...\PROD` |

**The wrapper's cases** (each a command named with its arguments, rulebook 7(c); `<T>` is the non-ASCII folder; for
each, the wrapper sets `TMP` and `TEMP` to `D:\DELETE_ME\a_p_r_i_r\T038\tmp`, `PIP_CACHE_DIR` to
`D:\DELETE_ME\a_p_r_i_r\T038\pip_cache`, and clears
`VIRTUAL_ENV`, for that command alone):

| Case | Command |
|---|---|
| r1, r2, r3 | `<T>\s38_DEV\Run_Research.bat --no-update` |
| p1, p2, p3 | `<T>\s38_DEV\Run_Reports.bat LAST` |
| i1, i2, i3s | `<T>\s38_DEV\Install.bat QA --show` |
| venv_dev_1, venv_dev_2 | `<T>\s38_DEV\create_venv.bat`; `<T>\s38_DEV\install_upgrade_dependencies_into_venv.bat INSTALL` |
| info_dev, info_qa, info_qa2 | the tree's own `.venv\Scripts\python.exe -I -B -c "..."`: its prefix (escaped to ASCII), version, package count |
| invented | `<T>\s38_DEV\.venv\Scripts\python.exe -I -B HELPER invented <T>\s38_DEV 115` |
| m1 | `<T>\s38_DEV\Make_Installable.bat ALL INFRA` |
| c1 | `<T>\s38_DEV\Create_Tree.bat QA` |
| venv_qa_1, venv_qa_2 | the same two environment scripts of `<T>\s38_QA` |
| q1 | `<T>\s38_QA\Run_Research.bat --no-update` |
| m2 | `<T>\s38_DEV\Make_Installable.bat E_002/RECUR_MEDIAN_ALL_V1` |
| i3 | `<T>\s38_DEV\Install.bat QA` |

Run each command in Git Bash exactly as written, starting from MAIN. **One command at a time:** in a step with more
than one command, check each one's `EXIT` line and expected lines before the next; if one is not as expected, the
step's later commands are not run. **The exit code of a command is the one its `EXIT` line prints**, taken before any
`cat`, `tail` or `grep`; for a wrapper case the program's own `EXIT <code>` line comes first and the shell's `EXIT
<code>` must be the same. A missing `EXIT` line, a `cat` or `tail` that cannot read its file, or a missing expected
line is a STOP. **These lines are a STOP at any step:** a line beginning `STOP:` or `NOT SHOWN:`; the lines `OUTPUT
CHECK: FAIL`, `INSTALL CHECK: FAIL`, `APPLIED CHECK: FAIL`; an exit code 2 or a `REFUSED` line at any step but 7 and 9
(whose refusals are planted on purpose and checked by the program). On a STOP: leave the scratch folder exactly as it
is, run nothing more, and go to step 22 (the report). The long steps (10 and 16) may outlast the ten minutes a command
may run in the foreground: the runner starts the same command, unchanged, in the background and waits for it to end;
the same for any other command that runs long. Nothing is run again.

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

**3. This task's folder and its `tmp`; then, before any download, this PC's processors and the free space.** Two
commands, one at a time.
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T038/tmp"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" environment --need-workers 24 --need-gb 5; echo "EXIT $?"
```
Expected: `EXIT 0`; then as TASK_T042's step 3, with exactly `processors: 24 (usable by this Python: 24; at least 24
needed)` and `free space ...: <g> GB (at least 5 GB needed)`; `ENVIRONMENT PASS`; `EXIT 0`. Fewer than 24 usable (the
program refuses: `STOP: ...`) or a total other than 24: STOP, before anything is downloaded. Nothing is changed.

**4. The files that must be as reviewed, kept and checked by machine.** Two commands, one at a time.
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git rev-parse HEAD:a_p_r_i_r_DEV/Run_Research.bat HEAD:a_p_r_i_r_DEV/Run_Reports.bat HEAD:a_p_r_i_r_DEV/Install.bat HEAD:a_p_r_i_r_DEV/Make_Installable.bat HEAD:a_p_r_i_r_DEV/Create_Tree.bat HEAD:a_p_r_i_r_DEV/create_venv.bat HEAD:a_p_r_i_r_DEV/install_upgrade_dependencies_into_venv.bat HEAD:a_p_r_i_r_DEV/src/research_command.py HEAD:a_p_r_i_r_DEV/deploy/dev_command.py HEAD:a_p_r_i_r_DEV/src/research/work_pool.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T042_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T038_gate.py > "D:/DELETE_ME/a_p_r_i_r/T038/repository.txt" && git log --format=%H -1 -- a_p_r_i_r_DEV >> "D:/DELETE_ME/a_p_r_i_r/T038/repository.txt"; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/repository.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" repository "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"
```
Expected: `EXIT 0` and fifteen lines (the fourteen blobs, the last `5a74112d15e5119345ac9fde808a2f5b1991643d`, this
task's program r1; then
`b133e8d75bd1b6c491502dc6c61f03767793482c`); then `repository.txt: 15 lines (want 15); not as reviewed: []`,
`REPOSITORY PASS`, `EXIT 0`.

**5. The non-ASCII folder and the wrapper.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" prepare "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"
```
Expected: `folder made: D:\DELETE_ME\a_p_r_i_r\T038\Prüfung` (the screen may show the u-umlaut otherwise; the next line
is the
check); `its name, by code point: U+0050 U+0072 U+00FC U+0066 U+0075 U+006E U+0067; as UTF-8 bytes: 50 72 c3 bc 66 75
6e 67; folders beginning Pr: 1`; `launch.cmd: 5240 bytes, ASCII, CRLF, 22 cases; SHA-256
b1183487bc1e4cd5ae0fa770d6f63e5f8016290f7dfefcdb027f8db16f182609`;
`PREPARED`; `EXIT 0`.

**6. The scratch DEV tree: DEV's committed files, keeping the method families E_001 and E_002 (as TASK_T030).** Two
commands, one at a time.
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T038/files.txt"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" copy "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T038\files.txt" "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"
```
Expected: `EXIT 0`; then `files listed: 485; copied and read back: 179; families kept: ['E_001', 'E_002']`; `COPY
PASS`; `the scratch DEV tree's files kept for the refusals' check: 179`; `EXIT 0`.

**7. (Refusals planted on purpose: a tree with no settings file; each refusal is this step's PASS.)** Each of the
three launchers refuses before running anything, and changes no file of the tree. Six commands, one at a time.
```
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' r1; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" r1 --refused Run_Research.bat; echo "EXIT $?"
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' p1; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" p1 --refused Run_Reports.bat; echo "EXIT $?"
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' i1; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" i1 --refused Install.bat; echo "EXIT $?"
```
Expected, for each launcher: the wrapper's `EXIT 2` and the shell's `EXIT 2`; then the check: `<case>: exit code 2;
standard output 0 bytes, 0 lines; standard error <n> bytes, 1 lines`, both files `UTF-8, no signature, no NUL, every
line CRLF`, `<case>: the refusal line: REFUSED: ENVIRONMENT.ini is missing beside this launcher, so this folder is not
a tree. In DEV, copy ENVIRONMENT.example.ini to ENVIRONMENT.ini and check its paths.`, `<case>: the scratch DEV tree's
files against those kept: 179 then, 179 now; added, removed or changed: []`, `locks in the task folder: []`,
**`OUTPUT CHECK: PASS`**, `EXIT 0`.

**8. The scratch DEV tree's settings: role DEV, `workers = 10`, `spread = auto`, every path under the scratch folder.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" settings "D:\DELETE_ME\a_p_r_i_r\T038" --role DEV --workers 10; echo "EXIT $?"
```
Expected: the thirteen lines `[environment]`, `role = DEV`, `workers = 10`, `spread = auto`, then for `[DEV]`, `[QA]`
and `[PROD]` a `tree_root` of `D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_<ROLE>` and a `backup_root` of
`D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\backups\<ROLE>`; `13 lines, UTF-8 without a signature, CRLF, read back the same;
every path
above lies under D:\DELETE_ME`; `read by the tree's own settings module: role DEV; workers 10; spread auto; origins
('from ENVIRONMENT.ini', 'from ENVIRONMENT.ini'); tree D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV`; `the scratch DEV
tree's files kept
for the refusals' check: 180`; **`SETTINGS PASS`**; `EXIT 0`. **Every path in the file lies under `D:\DELETE_ME\`**
(2A item 5): if one does not, STOP.

**9. (Refusals planted on purpose: a tree with settings but no Python environment; each refusal is this step's
PASS.)** Six commands, one at a time.
```
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' r2; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" r2 --refused Run_Research.bat; echo "EXIT $?"
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' p2; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" p2 --refused Run_Reports.bat; echo "EXIT $?"
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' i2; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" i2 --refused Install.bat; echo "EXIT $?"
```
Expected: as step 7, with the refusal line `REFUSED: this tree's Python, .venv\Scripts\python.exe beside this
launcher, was not found. Build the tree's .venv first.` and `180 then, 180 now`.

**10. (long) The scratch DEV tree's own Python environment, by its own two scripts.** Two commands, one at a time.
```
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' venv_dev_1; echo "EXIT $?"; tail -n 3 "D:/DELETE_ME/a_p_r_i_r/T038/out/venv_dev_1_stdout.txt"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/venv_dev_1_stderr.txt"
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' venv_dev_2; echo "EXIT $?"; tail -n 3 "D:/DELETE_ME/a_p_r_i_r/T038/out/venv_dev_2_stdout.txt"; tail -n 5 "D:/DELETE_ME/a_p_r_i_r/T038/out/venv_dev_2_stderr.txt"
```
Expected: the wrapper's and the shell's `EXIT 0` for each; the first script's last lines say the environment was
made and checked; the second's include `[DEPS] SUCCESS. ...`. A notice from `pip` on standard error is not a STOP: it
goes into Observations.

**11. The scratch DEV tree's Python: where it lives, its version, how many packages.**
```
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' info_dev; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/info_dev_stdout.txt" "D:/DELETE_ME/a_p_r_i_r/T038/out/info_dev_stderr.txt"
```
Expected: `EXIT 0` (twice); `prefix 'D:\\DELETE_ME\\a_p_r_i_r\\T038\\Pr\xfcfung\\s38_DEV\\.venv'`; `version 3.<x>.<y>`
and
`packages <n>` (both recorded); nothing on standard error.

**12. Invented results for both games** (a seeded generator; no real draw), by the tree's own Python.
```
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' invented; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/invented_stdout.txt" "D:/DELETE_ME/a_p_r_i_r/T038/out/invented_stderr.txt"
```
Expected: `EXIT 0` (twice); `POWERBALL: invented results through draw 1259`, `OZLOTTO: invented results through draw
1589`, `INVENTED RESULTS WRITTEN`; nothing on standard error.

**13. The scratch DEV tree's research job through the real launcher, 10 placed workers; then its outputs by machine.**
Two commands, one at a time.
```
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' r3; echo "EXIT $?"; grep -E "^(RESEARCH JOB - (START|END)|About to work|WORKERS|AVAILABLE|REQUESTED|APPLIED|Backup made|The job finished)|: finished\." "D:/DELETE_ME/a_p_r_i_r/T038/out/r3_stdout.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" r3 --ran --applied 10; echo "EXIT $?"
```
Expected: `EXIT 0` (twice); `RESEARCH JOB - START - <time> - the DEV tree at
D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV`; `About to
work: POWERBALL, OZLOTTO (results updater left out: --no-update)`; the four start lines; `POWERBALL: finished. Results
on file through draw 1259; written: 155 forecasts, 151 scores, 2 series files, 39 report files. ...` and `OZLOTTO:
finished. Results on file through draw 1589; written: 155 forecasts, 151 scores, 2 series files, 32 report files.
...` (each twice); `Backup made: ...\backups\DEV\DEV_<time>_after_job.zip`; `RESEARCH JOB - END - <time> - the DEV
tree at ...\s38_DEV`; `The job finished.` Then the check: `r3: exit code 0; ...; standard error 0 bytes, 0 lines`,
both files `UTF-8, no signature, no NUL, every line CRLF`, `r3: standard output names the tree's folder in UTF-8 (50
72 c3 bc 66 75 6e 67): yes; an escaped character: no; lines beginning as a failure does: 0`, `r3: 8 lines checked
whole, in order: yes`, the four start lines and `job process <J>; worker process IDs: 10, positive 10, distinct 10,
the job's among them 0`, `APPLIED CHECK: PASS` (TASK_T042's check: both origins, the whole 3900X, the plan `cores 0
6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2`, `APPLIED: 10 of 10 workers VERIFIED ...`), `locks in the task folder:
[]`, **`OUTPUT CHECK: PASS`**, `EXIT 0`.

**14. The reports through the real launcher, 10 placed workers.** Two commands, one at a time.
```
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' p3; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/p3_stdout.txt" "D:/DELETE_ME/a_p_r_i_r/T038/out/p3_stderr.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" p3 --ran --applied 10; echo "EXIT $?"
```
Expected: `EXIT 0` (twice); `REPORTS - START - <time> - the DEV tree at D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV -
LAST`; the four
start lines; for each game `reports made: 0 ranking files written for 0 draws, 0 removed; 0 other report files
written, 0 removed` and its `seconds:` line (step 13's job made them: this run shows the launcher and the pool, not
report work); `REPORTS - END - <time> - every report asked for is made and current.`; nothing on standard error. Then
the check as step 13, with `p3: 6 lines checked whole, in order: yes`, ending **`OUTPUT CHECK: PASS`**, `EXIT 0`.

**15. Make_Installable, Create_Tree QA, and the QA tree's settings with `workers = 10` and `spread = auto`.** Four
commands, one at a time.
```
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' m1; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/m1_stdout.txt" "D:/DELETE_ME/a_p_r_i_r/T038/out/m1_stderr.txt"
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' c1; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/c1_stdout.txt" "D:/DELETE_ME/a_p_r_i_r/T038/out/c1_stderr.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" c1 --ran; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" settings "D:\DELETE_ME\a_p_r_i_r\T038" --role QA --workers 10; echo "EXIT $?"
```
Expected: `EXIT 0` (twice); `already flagged, unchanged: E_001/FULL_HISTORY_RAW_COUNTS_V1 (fingerprint
b86315c8ce9e...)`, the same for `E_002/RECUR_MEAN_ALL_V1 (... 6214b45fbcab...)`, `E_002/RECUR_MEAN_LAST8_V1 (...
4a9cec6cb75c...)` and `E_002/RECUR_MEDIAN_ALL_V1 (... 6be9053a6c02...)`; `flagged: the infrastructure (engine
dd4a3727f37d..., updater 69f204cea1c2..., launchers d509ec38322b...)`; `Done.`; nothing on standard error. Then `EXIT
0` (twice); `CREATE the QA tree at D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA, from DEV
(D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV):`; `  copied: the
infrastructure and 4 methods (75 files), and DEV's accepted results (4 files). The settings file was written last.`; a
line beginning `The QA tree is created.`; nothing on standard error; then its check with `c1: 3 lines checked whole,
in order: yes`, **`OUTPUT CHECK: PASS`**, `EXIT 0`. Then the QA settings: as step 8 with `role = QA` and `read by the
tree's own settings module: role QA; ...; tree D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA` (no `files kept` line),
**`SETTINGS PASS`**,
`EXIT 0` (the program writes only if the file is exactly what Create_Tree.bat writes for these places).

**16. (long) The QA tree's own Python environment, by its own two scripts.** Two commands, one at a time.
```
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' venv_qa_1; echo "EXIT $?"; tail -n 3 "D:/DELETE_ME/a_p_r_i_r/T038/out/venv_qa_1_stdout.txt"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/venv_qa_1_stderr.txt"
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' venv_qa_2; echo "EXIT $?"; tail -n 3 "D:/DELETE_ME/a_p_r_i_r/T038/out/venv_qa_2_stdout.txt"; tail -n 5 "D:/DELETE_ME/a_p_r_i_r/T038/out/venv_qa_2_stderr.txt"
```
Expected: as step 10.

**17. The QA tree's Python; its first research job through the real launcher, 10 placed workers; then its
environment kept for the install's check.** Four commands, one at a time.
```
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' info_qa; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/info_qa_stdout.txt" "D:/DELETE_ME/a_p_r_i_r/T038/out/info_qa_stderr.txt"
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' q1; echo "EXIT $?"; grep -E "^(RESEARCH JOB - (START|END)|WORKERS|APPLIED|The job finished)|: finished\." "D:/DELETE_ME/a_p_r_i_r/T038/out/q1_stdout.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" q1 --ran --applied 10; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" qa-snapshot "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"
```
Expected: as step 11 with `s38_QA` (the version as step 11's); then `EXIT 0` (twice) with `the QA tree at
D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA`, the two `finished.` lines as step 13 (155 forecasts, 151 scores in each
game), `The job
finished.`; then the check as step 13 with `q1: ...`, **`OUTPUT CHECK: PASS`**, `EXIT 0`; then `the QA tree's
environment kept: pyvenv.cfg SHA-256 <16 hex>...; python.exe <n> bytes`, `SNAPSHOT MADE`, `EXIT 0`.

**18. A real change to install: one method changed in the scratch DEV tree, and its flag.** Two commands, one at a
time.
```
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" plant-edit "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' m2; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/m2_stdout.txt" "D:/DELETE_ME/a_p_r_i_r/T038/out/m2_stderr.txt"
```
Expected: `...\s38_DEV\src\methods\E_002\RECUR_MEDIAN_ALL_V1\method.py: SHA-256 27328fb40573707d... ->
608894810fdd4737...`, `EDIT PLANTED`, `EXIT 0`; then `EXIT 0` (twice), `flagged: E_002/RECUR_MEDIAN_ALL_V1 (fingerprint
2d3fa40f8cbb...)`, `Done.`, nothing on standard error.

**19. The install's plan, nothing changed.** Two commands, one at a time.
```
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' i3s; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/i3s_stdout.txt" "D:/DELETE_ME/a_p_r_i_r/T038/out/i3s_stderr.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" i3s --ran; echo "EXIT $?"
```
Expected: `EXIT 0` (twice), exactly `INSTALL from DEV (D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_DEV) into the QA tree
(D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\s38_QA):`, `  replace: E_002/RECUR_MEDIAN_ALL_V1 (its results in the QA tree are
made again)`,
`--show: nothing was changed.`, nothing on standard error; then `i3s: 3 lines checked whole, in order: yes`,
**`OUTPUT CHECK: PASS`**, `EXIT 0`.

**20. THE INSTALL: the backup, the copy, and the QA tree's own job as another process under the lock the install
holds, with 10 placed workers; then its evidence by machine; then the QA tree's Python again.** Four commands, one at
a time.
```
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' i3; echo "EXIT $?"; grep -E "^(INSTALL|  replace|Backup made|Installed into|Now the QA|RESEARCH JOB - (START|END)|About to work|WORKERS|AVAILABLE|REQUESTED|APPLIED|REBUILT|The job finished|Install finished)" "D:/DELETE_ME/a_p_r_i_r/T038/out/i3_stdout.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-out "D:\DELETE_ME\a_p_r_i_r\T038" i3 --ran --applied 10; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T038" && TMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T038\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T038_gate.py" check-install "D:\DELETE_ME\a_p_r_i_r\T038"; echo "EXIT $?"
MSYS2_ARG_CONV_EXCL='*' cmd.exe /d /c 'D:\DELETE_ME\a_p_r_i_r\T038\launch.cmd' info_qa2; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T038/out/info_qa2_stdout.txt" "D:/DELETE_ME/a_p_r_i_r/T038/out/info_qa2_stderr.txt"
```
Expected: `EXIT 0` (twice); in order: the two lines of step 19; `Backup made of the QA tree:
D:\DELETE_ME\a_p_r_i_r\T038\Prüfung\backups\QA\QA_<date>_<time>_before_install.zip`; `Installed into the QA tree: 0
infrastructure
files, 1 methods.`; `Now the QA tree's own research job (results updater left out), under the lock held:`; `RESEARCH
JOB - START - <time> - the QA tree at ...\s38_QA`; `About to work: POWERBALL, OZLOTTO (results updater left out:
--no-update)`; its four start lines; `RESEARCH JOB - END - <time> - the QA tree at ...\s38_QA`; `REBUILT (said
again): POWERBALL: E_002/RECUR_MEDIAN_ALL_V1: its stored results were made by other files than the method has now`
and the same for `OZLOTTO`; `The job finished.`; `Install finished: the QA tree has the software and its results are
up to date with it.` Then the output check as step 13, with `i3: 16 lines checked whole, in order: yes` (the start
lines are the child job's: the install starts no workers itself), **`OUTPUT CHECK: PASS`**, `EXIT 0`. Then the
install check: `i3: 16 lines checked whole, in order: yes`; `i3: exit code 0`; `APPLIED CHECK: PASS` (again); `the QA
job log: 2 lines (want 2: the QA tree's first job, then the install's child job)`; for `QA log line 1 (q1)` and `QA
log line 2 (i3)` each, fifteen facts each `yes` (`how finished`, `no_update`, `role and tree`, `games`, `rebuilt`
(none for q1; both games' E_002/RECUR_MEDIAN_ALL_V1 for i3), `failed and warnings none`, `workers`, `workers_line as
printed`, `available as printed`, `requested as printed`, `applied as printed`, `placed and complete`, `10 entries,
in worker order`, `each entry VERIFIED, its PID as printed and its handle's`, `each entry set accepted, its mask
after as planned`); `the QA tree's settings file as its settings step wrote it: yes; its environment as kept before
the install: yes`; `the changed method in QA is DEV's, byte for byte: yes; the backup the install named is the one
there: yes; its method differs from the installed one: yes`; `locks in the task folder: []`; **`INSTALL CHECK:
PASS`**; `EXIT 0`. Then `EXIT 0` (twice), the QA prefix and version as step 17, nothing on standard error. (A child
job that ran under the install's key is the evidence that the key was accepted and the lock handed over as designed;
not an observation of the lock at every instant.)

**21. The repository untouched.**
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE doc exchange
```
Expected: no output.

**22. The report** (also the first thing after any STOP). Write `outbox\REPORT_T038.md` in the format of
`outbox\README.md`, with: the commit of step 1; the owner's U01 choice as his words; each step's command, exit code
and output, exactly as printed, as "What goes into the report" says; the Python version and package count of steps
11 and 17; and what this task created under `D:\DELETE_ME\` (`D:\DELETE_ME\a_p_r_i_r\T038`, with `launch.cmd`,
`repository.txt`,
`files.txt`, `tree_files.json`, `qa_venv_before.json`, `out`, `tmp`, `pip_cache`, `gate_errors.txt` if a fault was
kept, and `Prüfung` with `s38_DEV`, `s38_QA` and `backups`), saying that nothing was removed. On a STOP, also say at
which step and command, and that the scratch folder was left as it was. In **Observations**, any warning or notice
as printed. Nothing else leaves the scratch folder.

**23. Finish.** Commit the report:
```
"E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\tools\cc_clone.py" commit-report --task T038
```
Then tell the project owner the result line, the report's path, and "please push".
