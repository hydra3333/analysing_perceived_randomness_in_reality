# TASK_T057 - RAT-202 on Windows: infrastructure apart from research, from today's release to the new one and back

**Task ID:** T057. **Version:** r0: TASK_T056 r2 again from an empty folder, with one line of its program corrected (below). **Date:** 31 December 2026. **Author:** the Claude web chat (on Opus 5.6).
**Rulebook v0.14** (step 1 checks), above all section 2A items 5, 7 and 8. **Section 2A applies to steps 2 to 12, in the
new folder `D:\DELETE_ME\a_p_r_i_r\T057`.**

**Purpose.** RAT-202 moved the software that installs, copies and backs up a tree into `infrastructure\`. It is coded and
tested in the cloud, on Linux only. This task is the Windows rehearsal before anything of it runs in a real tree (the plan,
`exchange\Claude_Infrastructure_And_Research_Plan_v0_2_20261230.md`, section 10, step 4): the real BATs, started by
`cmd.exe`, in throwaway trees whose path has a space in it, on invented results. **The old software** is that of the release
of 28 December, which QA, PROD and the i5 have (commit `db9820c4`); **the new** is what lies on `main`.

**Why again.** TASK_T056 stopped at step 10 (`outbox\REPORT_T056.md`): the stand-ins of the owner's helpers call `tar`, and the
runner's Git Bash finds Git's own before Windows' own; Git's cannot unpack a ZIP on `D:`. The fault was the rehearsal's. The
program now puts Windows' own programs first for what it starts, as they are in the owner's Command Prompt. Later cases need the
trees as the earlier ones leave them, so all of it is run, in a new folder. T056's folder is not touched.

**What it uses.** `REHEARSAL_HELPER.py` (since TASK_T053 two lines have changed: a tree's own folder is on the path, because
the tests need its `infrastructure`); `TASK_T053_db_check.py` (unchanged: it types each command as the owner would in a
Command Prompt window, prints the command, every line it printed and its exit code, and says of each case PASS or NOT AS
EXPECTED); and one new program that builds on both, `TASK_T056_layout_check.py`.

**What it does not do.** Never the results updater: every research job is started with `--no-update` (the installer's own
job is too, by its own words). No lottery website. No real draw: every result is invented, and nothing is read under any
`source_data`, `results` or `transitory_data` folder of the repository or of the real DEV tree. Nothing is written in the
real DEV tree; the real QA and PROD trees and their drives are never named. No real `BACKUP_EXCLUDE.ini` and no real
experiments' folder is looked for: the tests of step 12 make invented ones. The program never ends a process and sets no
time limit on a command; the runner never presses Ctrl+C.

**The rulebook's points, made plain.**
1. **The real DEV tree's Python is borrowed as an interpreter only** (section 2A item 7(b)), by its full path, always
   `-I -B`, with the working folder, `TMP`, `TEMP` and every output inside `D:\DELETE_ME\a_p_r_i_r\T057`. **This is taken only if
   the owner accepts it with his GO for this task, as he did for TASK_T048 to TASK_T055.**
2. **The old software is read from Git** by the program, with `git show db9820c4:<path>`, for the files under
   `a_p_r_i_r_DEV/` alone, and written into the scratch folder (section 4 allows the command; section 2A item 3 the copy).
   It is not of the retired first system (rule 6).
3. **The commands of rule 7(b) run only against this task's scratch trees** (rule 7(c)), only by the program, and only as
   the table of cases says: `Make_Installable.bat`, `Make_Release.bat`, `Install_Release.bat`, `Copy_From_Backup.bat`,
   `Backup.bat`, `Run_Research.bat --no-update`, `Run_Studies.bat`, `DB_BUILD.bat BOTH`, `AV_RUN.bat INVENTED`, and the
   program `infrastructure\deploy\compare_science_with_backup.py` of the scratch DEV.
4. **What `Run_Research.bat` starts by itself after a clean job:** `Run_Studies.bat` (the study E_68), then
   `DB\DB_BUILD_AND_RUN_AV.bat`: two databases, their movies, and the study AV, all of the 110 invented draws of each game.
   AV then says `NOT DONE`, because its table of chance begins at a later draw. That is as it should be, and changes no exit
   code. (Case R10 runs AV for itself, on invented histories of its own.) After the move E_68 ends with a `WARNING` too,
   until its earlier reports are moved aside: that is case A5's subject.
5. **The settings files** are in the present form: each names only its own tree's role and backup folder. Steps 4 and 7 show
   every path; each lies under `D:\DELETE_ME\`.
6. **The one use of the network** is the package downloads of the scratch trees' own two environment scripts (section 2A
   item 7(a)), three times, with `TMP`, `TEMP` and `PIP_CACHE_DIR` inside the task's folder.
7. **No step expects a refusal as its result:** each step's own expected line is a PASS. Inside the program's cases some
   commands of the scratch trees must refuse or fail, and the program checks that they do, by exit code and words: R1 (an
   install meets a file held open, fails and leaves the tree's lock, which the program then takes away, in the scratch PROD;
   the job started meanwhile is refused), R3 and R5 (software too old for what it is given), R9 (a pause), L1 to L11.
8. **Small Windows commands** run only on folders of this task: `md` and `move` (the study's reports, as the owner will type
   them); `mklink /J` (L1 to L9 and L12: a junction from one folder of this task to another); `icacls` (L11: takes away and
   gives back the right to list one folder).

**Before the owner starts this task (the owner, not the runner):** his go for it; `git pull --ff-only`; a new Claude Code
conversation in VS Code, on the repository's folder; nothing of the project running. The words that start it:
`Do CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T057.md`. **About 15 to 20 minutes in all** (T056's steps 1 to 10 took some twelve).
No temperature checks (entry 1008). If the owner says `STOP` while something runs, that ends no process: the running command goes on
to its end, the runner starts nothing more, and the task is a STOP (rulebook rule 10).

## Paths

| Name | Full path |
|---|---|
| MAIN (the main repository) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python; section 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| HELPER, PROGRAM (read only) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py`, `...\TASK_T056_layout_check.py` |
| SCRATCH (this task's folder, new) | `D:\DELETE_ME\a_p_r_i_r\T057` |
| The scratch trees | `D:\DELETE_ME\a_p_r_i_r\T057\with spaces\w_DEV`, `...\w_QA`, `...\w_PROD`, `...\fresh_QA` |
| s_DEV (a copy of DEV's committed software, for the tests) | `D:\DELETE_ME\a_p_r_i_r\T057\s_DEV` |

Run each command in Git Bash exactly as written, starting from MAIN. A step with more than one command: run them one at a
time, in order, checking each one's expected lines before the next. On anything other than the expected lines and exit
code: STOP (rulebook rule 10), leave the scratch folder exactly as it is, and go to step 13 (the report). The exit code of a
command is the one its `EXIT` line prints; a missing `EXIT` line or expected line is a STOP. The commands of step 1 print no
`EXIT` line. **Every command is started once.** Each of steps 5 to 12 whose output goes to a file is started in the background from the
outset, once, and waited for; it is never ended, and nothing else is started meanwhile. **No command is ever started a second
time,** not even if the runner loses sight of it: if how it ended cannot be established, that is a STOP, and the report says so.

## The cases

| Case | What it shows |
|---|---|
| E_DEV, E_QA, E_PROD | each scratch tree's own two environment scripts make its Python |
| O1 to O3 | the old software: DEV's job and backup, its approvals and release, two empty folders that pause |
| O4_QA, O4_PROD | the QA and the PROD of today: installed, their jobs run, with backups |
| A1 | the new software takes the old one's place in DEV, as a pull brings it; the job makes everything again, once |
| A2 | the project's own proof against the backup made before: **SAME** |
| A3 | the next job writes nothing, and nor does one after a change in `infrastructure\shared` |
| A4 | the approvals; one release before `DB` is approved and one that carries it; the release's own check |
| A5 | the study E_68 goes on, with the same reports, once the earlier ones are moved aside |
| R1, R2 | PROD: an install that fails at a file held open, and is finished; then its own job |
| R3 | the old copier refuses the new backup's software; the plan of a release without `DB` says that `DB` may not start |
| R4 | the owner's helper 2a, as a stand-in, brings the new release into the QA; `DB_BUILD.bat` and `Backup.bat` run there |
| R5, R6 | the old installer, the old copier and an old backup are refused by the new QA; `--older` takes it back whole; the new release brings it forward |
| R7, R8 | helpers 3 and 4, as stand-ins: PROD's software and data into the QA; its data into DEV |
| R9, R10 | an empty folder pauses with nothing of `infrastructure` in it yet; the study AV runs from an installed tree |
| L0 | a later release, so that an install and a copy have work in every place |
| L1 to L9 | **nine folders, each in turn put elsewhere with a real junction in its place** (`src`, `infrastructure`, its two folders, the reporting part, the updater, `methods`, a family, one of the owner's own): an install and a copy, shown and real, refuse by name; the other place is as it was; no backup is made |
| L10, L11 | a file where `infrastructure` must be; a folder that may not be listed |
| L12 | a fact and no verdict: whether an ordinary backup follows a junction in `DB` |
| L13 | with every folder back in its place the same two commands do their work |

## Steps

**1. The rulebook in force, the repository's state, and the programs as committed.**
```
grep -c "^\*\*Version:\*\* v0.14, " CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git status --short --untracked-files=no -- a_p_r_i_r_DEV ':!a_p_r_i_r_DEV/DB/DB_INSTALL_OWNER.ini' CLAUDE_CODE_WORKING_FOLDER_TREE/inbox exchange/OWNER_SCRIPTS
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T053_db_check.py
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T056_layout_check.py
git log --format=%H -1 -- a_p_r_i_r_DEV
```
Expected: `1`; no output from `git status`; `0d7d1e3460b19a306462c13744e37ffd6542b1f9` (the helper);
`a87fe9fb8224cfd0bda317b866ece94e5c57f594` (TASK_T053's program); `1278ef75febcdd8d402ed92e940fe1bbebe2455f` (this task's);
`908a3f99d4711492c30a10e1182656e9a90bb25b` (DEV's last commit). Anything else: STOP. (Files that Git does not know, the owner's own
in `a_p_r_i_r_DEV\DB` among them, are not asked about: the task copies by Git's list alone.
Nor is `DB\DB_INSTALL_OWNER.ini`: it is the owner's own list, he may have changed it, and it is neither read nor copied. The
scratch copies get it as committed, from Git, with no entries.)

**2. The scratch folder is an ordinary folder on D:, and this task's folder is new.**
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T057"; echo "EXIT $?"
```
Expected: `SCRATCH CHECK PASS`; `EXIT 0`.

**3. The Python borrowed; a whole copy of DEV's committed software, for the tests; and the two softwares, the old one read
from Git.** Three commands, one at a time.
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T057/tmp" "D:/DELETE_ME/a_p_r_i_r/T057/pip_cache" && cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B -c "import sys; print('Python', sys.version.split()[0])"; echo "EXIT $?"
```
Expected: `Python 3.15.<n>` or later (no version is prescribed, RAT-170); `EXIT 0`.
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV ':!a_p_r_i_r_DEV/DB/DB_INSTALL_OWNER.ini' > "D:/DELETE_ME/a_p_r_i_r/T057/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T057\files.txt" "D:\DELETE_ME\a_p_r_i_r\T057\s_DEV"; echo "EXIT $?"
```
Expected: `files listed: 853; copied and read back: 853; families kept: all`; `COPY PASS`; `EXIT 0`.
```
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" software "D:\DELETE_ME\a_p_r_i_r\T057" "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality"; echo "EXIT $?"
```
Expected: `old software: 327 files of db9820c4`; `files listed: 853; copied and read back: 331; families kept: ['E_001',
'E_002']`; `COPY PASS`; `DB/DB_INSTALL_OWNER.ini: as committed, in both copies`; `the old one has the old layout: True; the new one the new: True`; **`SOFTWARE PASS`**; `EXIT 0`.

**4. The scratch DEV's settings file,** written in full.
```
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" settings "D:\DELETE_ME\a_p_r_i_r\T057" DEV; echo "EXIT $?"
```
Expected: comment lines with the scratch trees and their backup folders, then `[environment]`, `role = DEV`,
`backup_root = D:\DELETE_ME\a_p_r_i_r\T057\with spaces\backups\DEV`, `pc = <this PC>`, `workers = 2`;
`every path above lies under D:\DELETE_ME`; **`SETTINGS PASS`**; `EXIT 0`.

**5. The scratch DEV's own Python** (downloads; a minute or two).
```
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T057\pip_cache' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" environment "D:\DELETE_ME\a_p_r_i_r\T057" DEV > "D:/DELETE_ME/a_p_r_i_r/T057/env_DEV.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/env_DEV.txt"
```
Expected: `EXIT 0`; `  CASE E_DEV PASS`; `DB CHECK PASS: 1 cases, every one as expected`.

**6. The cases O1 to O3:** the old software (a minute or two).
```
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" before "D:\DELETE_ME\a_p_r_i_r\T057" > "D:/DELETE_ME/a_p_r_i_r/T057/before.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/before.txt"
```
Expected: `EXIT 0`; `  CASE O1 PASS` to `  CASE O3 PASS`, in order; **`DB CHECK PASS: 3 cases, every one as expected`**.

**7. The QA's and the PROD's settings files, then their Pythons.** Four commands, one at a time.
```
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" settings "D:\DELETE_ME\a_p_r_i_r\T057" QA; echo "EXIT $?"
```
```
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" settings "D:\DELETE_ME\a_p_r_i_r\T057" PROD; echo "EXIT $?"
```
```
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T057\pip_cache' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" environment "D:\DELETE_ME\a_p_r_i_r\T057" QA > "D:/DELETE_ME/a_p_r_i_r/T057/env_QA.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/env_QA.txt"
```
```
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T057\pip_cache' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" environment "D:\DELETE_ME\a_p_r_i_r\T057" PROD > "D:/DELETE_ME/a_p_r_i_r/T057/env_PROD.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/env_PROD.txt"
```
Expected: twice, as in step 4 with the role and backup folder of the tree named, **`SETTINGS PASS`** and `EXIT 0`; then twice
`EXIT 0`, `  CASE E_QA PASS` (then `  CASE E_PROD PASS`) and `DB CHECK PASS: 1 cases, every one as expected`.

**8. The cases O4:** the QA and the PROD of today (two minutes or so).
```
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" today "D:\DELETE_ME\a_p_r_i_r\T057" > "D:/DELETE_ME/a_p_r_i_r/T057/today.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/today.txt"
```
Expected: `EXIT 0`; `  CASE O4_QA PASS`; `  CASE O4_PROD PASS`; **`DB CHECK PASS: 2 cases, every one as expected`**.

**9. The cases A1 to A5:** the new software in DEV (two or three minutes).
```
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" pull "D:\DELETE_ME\a_p_r_i_r\T057" > "D:/DELETE_ME/a_p_r_i_r/T057/pull.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/pull.txt"
```
Expected: `EXIT 0`; `  CASE A1 PASS` to `  CASE A5 PASS`, in order; one line that begins `  SEEN:`;
**`DB CHECK PASS: 5 cases, every one as expected`**.

**10. The cases R1 to R10:** installs, copies and the owner's helpers (five minutes or so).
```
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" receive "D:\DELETE_ME\a_p_r_i_r\T057" "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" > "D:/DELETE_ME/a_p_r_i_r/T057/receive.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/receive.txt"
```
Expected: `EXIT 0`; `  CASE R1 PASS` to `  CASE R10 PASS`, in order; **`DB CHECK PASS: 10 cases, every one as expected`**.

**11. The cases L0 to L13:** a folder that is not where it seems (three minutes or so).
```
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" links "D:\DELETE_ME\a_p_r_i_r\T057" > "D:/DELETE_ME/a_p_r_i_r/T057/links.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |  SEEN|DB CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/links.txt"
```
Expected: `EXIT 0`; `  CASE L0 PASS` to `  CASE L13 PASS`, in order; one line that begins `  SEEN:`, whichever of its two
forms; **`DB CHECK PASS: 14 cases, every one as expected`**.

**12. The project's own tests of what works with files and folders, on Windows:** twelve test files, 318 tests, from the
whole copy, their temporary trees in this task's folder (five minutes or so). Not DEV's whole suite: the owner's choice of 30
December. The research job, the reports, the studies and the databases are run by the real BATs in the steps above.
```
cd "D:/DELETE_ME/a_p_r_i_r/T057" && TMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T057\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T056_layout_check.py" tests "D:\DELETE_ME\a_p_r_i_r\T057" > "D:/DELETE_ME/a_p_r_i_r/T057/tests.txt" 2>&1; echo "EXIT $?"; grep -E "^(####|Ran |TESTS|SKIPPED|FAIL:|ERROR:|STOP)" "D:/DELETE_ME/a_p_r_i_r/T057/tests.txt"
```
Expected: `EXIT 0`; for each of the twelve files a line `TESTS RUN <n>; FAILURES 0; ERRORS 0; SKIPPED <n>`; last,
**`TESTS PASS: 12 of 12 test files passed`**. A `SKIPPED:` line is no STOP: put each one in the report. Any failure or error:
STOP, and put in the report every block of `tests.txt` that begins `FAIL:` or `ERROR:`, up to its next line of `=`
characters.

**13. The report.** Write `outbox\REPORT_T057.md` as `outbox\README.md` says: every step's command, exit code and what the
step's command showed, the result line (`RESULT: PASS` only if every step was as expected; otherwise `RESULT: STOP at step
<n>`), and the folders this task created.

**If the task stopped at step 1 or 2, or before the first command of step 3 had made the task's folder,** the report is written
from the console alone: nothing at `D:\DELETE_ME\a_p_r_i_r\T057` is this run's, so it is not looked into, and the command below
is not run. **Otherwise,** pass or STOP, add to the report's end the whole of this run's outputs, by this command and not by
hand:
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && ( for f in env_DEV before env_QA env_PROD today pull receive links; do if [ -f "D:/DELETE_ME/a_p_r_i_r/T057/$f.txt" ]; then printf '\n## Copied from D:\\DELETE_ME\\a_p_r_i_r\\T057\\%s.txt\n\n```text\n' "$f" || exit 1; tr -d '\r' < "D:/DELETE_ME/a_p_r_i_r/T057/$f.txt" || exit 1; printf '```\n' || exit 1; fi; done ) >> CLAUDE_CODE_WORKING_FOLDER_TREE/outbox/REPORT_T057.md; echo "EXIT $?"
```
Expected: `EXIT 0`; any other code means that a file could not be read or added whole: say so in the report, and do not run
it again. (Section 2A items 4 and 8: these files hold only what the scratch trees' commands printed, on invented
results; the program writes the Windows user's own folder as `%USERPROFILE%`. If any other line of the report would show that
folder, write it the same way.) Commit the report with `tools\cc_clone.py commit-report`; do not push. **Nothing is cleaned
up:** the owner deletes `D:\DELETE_ME\a_p_r_i_r\T057` himself when the reviewer has read the report. Then tell the owner, in two
or three lines: the result line, the report's path, and "please push".
