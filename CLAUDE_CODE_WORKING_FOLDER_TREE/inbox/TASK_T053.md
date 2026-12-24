# TASK_T053 - R-052 on Windows: the results database's commands and its delivery, then DEV's whole suite

**Task ID:** T053. **Version:** r0. **Date:** 25 December 2026. **Author:** the Claude web chat (on Opus 5.6).
**Rulebook v0.11** (step 1 checks), including section 2A items 5, 7 and 8. **Section 2A applies to steps 2 to 12, in the
new folder `D:\DELETE_ME\a_p_r_i_r\T053`.**

**Purpose.** R-052's stage 4 (one results database for each game) is coded and tested in the cloud, on Linux only. This
task gives the native Windows evidence that closes stage 4 (the build plan, section 4; the reviewer's recheck of 24
December 2026, section 3, whose three cases are in it): the real BATs, started by `cmd.exe`, in scratch trees whose path
has spaces, on invented results. Then **DEV's whole test suite** at DEV's last commit: its first native run since
TASK_T052 (20 December, 1633 tests); it now has 2036.

**What it uses.** REHEARSAL_HELPER's `check-scratch`, `copy-dev`, `invented` and `run-tests` (unchanged since
TASK_T046), and one new program, `inbox\TASK_T053_db_check.py`, which types each command as the owner would in a Command
Prompt window (`cmd.exe /d /s /c "<line>"`), prints the command, every line it printed and its exit code, and says for
each case PASS or NOT AS EXPECTED.

**What it does not do.** Never the results updater: every research job is started with `--no-update` (the installer's
own job is too, by its own words); the updater's code runs only inside the suite's tests, on invented pages with a
browser that refuses. No lottery website. No real draw: every result is invented, and nothing is read under any
`source_data`, `results` or `transitory_data` folder of the repository or of the real DEV tree. Nothing is written in
the real DEV tree; the real QA and PROD trees and their drives are never named. The program never ends a process and
sets no time limit on a command; the runner never presses Ctrl+C.

**The rulebook's points, made plain.**
1. **The real DEV tree's Python is borrowed as an interpreter only** (section 2A item 7(b)), by its full path, always
   `-I -B`, with the working folder, `TMP`, `TEMP` and every output inside `D:\DELETE_ME\a_p_r_i_r\T053`. **This is
   taken only if the owner accepts it with his GO for this task, as he did for TASK_T048 to TASK_T052.**
2. **The commands of rule 7(b) run only against this task's three scratch trees** (rule 7(c)), only by the program,
   and only as the table of cases says: `Make_Installable.bat`, `Make_Release.bat`, `Install_Release.bat`,
   `Copy_From_Backup.bat`, `Backup.bat`, `Run_Research.bat --no-update` (and the `Run_Studies.bat` it calls), and the
   five `DB_...bat`. `DB_OPEN.bat` gets its input from the program and `DB_PYTHON.bat` a script the program writes:
   neither gives a free session. `Install_Release.bat`, `Copy_From_Backup.bat` and `create_venv.bat` start this PC's
   own `python` themselves; that is part of running them.
3. **The settings files.** Section 2A item 5 speaks of a settings file that names all three trees. Since 12 December the
   software refuses that older form: a settings file names only its own tree's role and backup folder. The program
   therefore writes the present form, and names the three scratch trees and their backup folders in its comment lines.
   Steps 4 and 8 show every path; each lies under `D:\DELETE_ME\`.
4. **The one use of the network** is the package downloads of the scratch trees' own two environment scripts (section 2A
   item 7(a)), three times, with `TMP`, `TEMP` and `PIP_CACHE_DIR` inside the task's folder.
5. **No step expects a refusal as its result:** each step's own expected line is a PASS. Inside the program's cases some
   commands of the scratch trees must refuse, and the program checks that they do, by exit code and words: R05's first
   command (one file listed twice), R06's release (a folder that may not be listed), W04's two, the last of W10 (a name
   in use) and of W12 (a file that is not there). W14's five launchers lie in a folder that is not a tree (section 2A
   item 5, kind (ii)).
6. **Two small Windows commands** run only on folders of this task: `icacls` (case R06), which takes away and gives back
   the right to list one new folder; and `mklink /J` (case D04), which makes a junction from one new folder to another.

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` in the main repository; a new
Claude Code conversation in VS Code; nothing of the project running. The words that start it: `Do inbox\TASK_T053.md`.
**Steps 1 to 10 take about 15 minutes; step 12 (the suite) about 30 to 40 minutes** (TASK_T052's 1633 tests took 1421
s on this PC). No temperature checks (entry 1008). If the owner says `STOP` while something runs, that ends no process:
the running command goes on to its end, the runner starts nothing more, and the task is a STOP (rulebook rule 10).

## Paths

| Name | Full path |
|---|---|
| MAIN (the main repository) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python; section 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| HELPER (read only) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py` |
| PROGRAM (read only) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T053_db_check.py` |
| SCRATCH (this task's folder, new) | `D:\DELETE_ME\a_p_r_i_r\T053` |
| The scratch trees | `D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV`, `...\w_QA`, `...\w_PROD` |
| SOFT (a copy of DEV's committed software, for the suite) | `D:\DELETE_ME\a_p_r_i_r\T053\s_DEV` |

Run each command in Git Bash exactly as written, starting from MAIN. A step with more than one command: run them one at
a time, in order, checking each one's expected lines before the next. On anything other than the expected lines and
exit code: STOP (rulebook rule 10), leave the scratch folder exactly as it is, and go to step 13 (the report). The exit
code of a command is the one its `EXIT` line prints; a missing `EXIT` line or expected line is a STOP. The five commands
of step 1 print no `EXIT` line. **A command may outlast the ten minutes a command may run in the foreground:** the
runner then starts the same command, unchanged, in the background and waits for it to end; it never ends it and starts
nothing else meanwhile.

## The cases

| Case | What it shows |
|---|---|
| E_DEV, E_QA, E_PROD | each scratch tree's own two environment scripts make its Python |
| J01 | invented results for both games, then `Run_Research.bat --no-update` |
| R01 to R04 | a release without the database software; its first approval in a tree that never had one; an edit of the guide alone undoes that approval and leaves the infrastructure's flag the same file |
| R05 | a file several folders deep: listed twice, in two cases, it is refused; by its folder and by itself, it travels once |
| R06 | a listed folder that may not be listed stops the release, by name, and no release is made |
| R07 | the release into two empty folders: each pauses (exit code 6) with nothing of `DB` in it yet |
| D01 | the same command again, settings and Python made: every DB file arrives, the owner's recorded once |
| D02, D03 | taken off the list: the QA's edited copy stays, no longer recorded; listed again, in another case: replaced, one file, recorded once |
| D04 | a file the project no longer supplies, now reached through a junction: left alone, and the same file outside `DB` untouched |
| D05 | `Backup.bat` in the PROD, and its software copied into the QA: both sets as the PROD has them |
| W01, W02 | both games built; a second build is a second file and the first is unchanged |
| W03, W04 | a question by a game's name and by a file's name in either case; exit codes 2 and 3 reach CMD and nothing is kept |
| W05 to W08 | the owner's own table; **a CSV held open, work in memory, `--save-as`: exit code 4, one insertion in the new file, none in the source, the earlier CSV intact, the finished answer named**; `--save`; `--save` while another program holds the file |
| W09 | **`ALL` from a database in WAL mode: the copy, opened by itself, holds a committed row that the main file alone does not** |
| W10 | the owner's work carried to a newer build; the schema and a table saved; no file written over |
| W11, W12 | the shipped shell with its two settings on; the shipped `sqldiff` by example 12 |
| W13 to W15 | a script with a space in its name, its words and its exit code; a launcher outside a tree refuses; the QA builds with what it was sent |

## Steps

**1. The rulebook in force, the repository's state, and the helper and the program as committed.**
```
grep -c "^\*\*Version:\*\* v0.11" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T053_db_check.py
git log --format=%H -1 -- a_p_r_i_r_DEV
```
Expected: `1`; no output from `git status`; `cff66cf905ced8e8ecc011a8b870c1d39ef00b58` (the helper);
`a87fe9fb8224cfd0bda317b866ece94e5c57f594` (this task's program); `2d739cacd20bb3d71978efe4be76da9701fef338` (DEV's last commit). Anything
else: STOP.

**2. The scratch folder is an ordinary folder on D:, and this task's folder is new.**
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T053"; echo "EXIT $?"
```
Expected: `SCRATCH CHECK PASS`; `EXIT 0`.

**3. The Python borrowed, and two copies of DEV's committed software:** whole, for the suite; and with two method
families, for the scratch DEV. Three commands, one at a time.
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T053/tmp" "D:/DELETE_ME/a_p_r_i_r/T053/pip_cache" && cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B -c "import sys; print('Python', sys.version.split()[0])"; echo "EXIT $?"
```
Expected: `Python 3.15.<n>` or later (no version is prescribed, RAT-170); `EXIT 0`.
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T053/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T053\files.txt" "D:\DELETE_ME\a_p_r_i_r\T053\s_DEV"; echo "EXIT $?"
```
Expected: `files listed: 813; copied and read back: 813; families kept: all`; `COPY PASS`; `EXIT 0`.
```
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T053\files.txt" "D:\DELETE_ME\a_p_r_i_r\T053\with spaces\w_DEV" --families E_001,E_002; echo "EXIT $?"
```
Expected: `files listed: 813; copied and read back: 291; families kept: ['E_001', 'E_002']`; `COPY PASS`; `EXIT 0`.

**4. The scratch DEV's settings file,** written in full.
```
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T053_db_check.py" settings "D:\DELETE_ME\a_p_r_i_r\T053" DEV; echo "EXIT $?"
```
Expected: six comment lines with the scratch trees and their backup folders, then `[environment]`, `role = DEV`,
`backup_root = D:\DELETE_ME\a_p_r_i_r\T053\with spaces\backups\DEV`, `pc = <this PC>`, `workers = 2`;
`every path above lies under D:\DELETE_ME`; **`SETTINGS PASS`**; `EXIT 0`.

**5. The scratch DEV's own Python** (downloads; a minute or two).
```
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T053\pip_cache' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T053_db_check.py" environment "D:\DELETE_ME\a_p_r_i_r\T053" DEV > "D:/DELETE_ME/a_p_r_i_r/T053/env_DEV.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |DB CHECK|SETTINGS|STOP)" "D:/DELETE_ME/a_p_r_i_r/T053/env_DEV.txt"
```
Expected: `EXIT 0`; `  CASE E_DEV PASS`; `DB CHECK PASS: 1 cases, every one as expected`.

**6. Invented results, and the research job without the updater** (a minute or two).
```
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T053_db_check.py" job "D:\DELETE_ME\a_p_r_i_r\T053" > "D:/DELETE_ME/a_p_r_i_r/T053/job.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |DB CHECK|SETTINGS|STOP)" "D:/DELETE_ME/a_p_r_i_r/T053/job.txt"
```
Expected: `EXIT 0`; `  CASE J01 PASS`; `DB CHECK PASS: 1 cases, every one as expected`.

**7. The cases R01 to R07:** approvals, lists and releases.
```
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T053_db_check.py" release "D:\DELETE_ME\a_p_r_i_r\T053" > "D:/DELETE_ME/a_p_r_i_r/T053/release.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |DB CHECK|SETTINGS|STOP)" "D:/DELETE_ME/a_p_r_i_r/T053/release.txt"
```
Expected: `EXIT 0`; `  CASE R01 PASS` to `  CASE R07 PASS`, in order;
**`DB CHECK PASS: 7 cases, every one as expected`**.

**8. The QA's and the PROD's settings files, then their Pythons.** Four commands, one at a time.
```
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T053_db_check.py" settings "D:\DELETE_ME\a_p_r_i_r\T053" QA; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T053_db_check.py" settings "D:\DELETE_ME\a_p_r_i_r\T053" PROD; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T053\pip_cache' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T053_db_check.py" environment "D:\DELETE_ME\a_p_r_i_r\T053" QA > "D:/DELETE_ME/a_p_r_i_r/T053/env_QA.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |DB CHECK|SETTINGS|STOP)" "D:/DELETE_ME/a_p_r_i_r/T053/env_QA.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T053\pip_cache' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T053_db_check.py" environment "D:\DELETE_ME\a_p_r_i_r\T053" PROD > "D:/DELETE_ME/a_p_r_i_r/T053/env_PROD.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |DB CHECK|SETTINGS|STOP)" "D:/DELETE_ME/a_p_r_i_r/T053/env_PROD.txt"
```
Expected: twice, as in step 4 with the role and backup folder of the tree named, **`SETTINGS PASS`** and `EXIT 0`; then
twice `EXIT 0`, `  CASE E_QA PASS` (then `  CASE E_PROD PASS`) and `DB CHECK PASS: 1 cases, every one as expected`.

**9. The cases D01 to D05:** installs, a withdrawal, a junction, a copy.
```
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T053_db_check.py" deliver "D:\DELETE_ME\a_p_r_i_r\T053" > "D:/DELETE_ME/a_p_r_i_r/T053/deliver.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |DB CHECK|SETTINGS|STOP)" "D:/DELETE_ME/a_p_r_i_r/T053/deliver.txt"
```
Expected: `EXIT 0`; `  CASE D01 PASS` to `  CASE D05 PASS`, in order;
**`DB CHECK PASS: 5 cases, every one as expected`**.

**10. The cases W01 to W15:** working in the databases.
```
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T053_db_check.py" work "D:\DELETE_ME\a_p_r_i_r\T053" > "D:/DELETE_ME/a_p_r_i_r/T053/work.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE |  > |DB CHECK|SETTINGS|STOP)" "D:/DELETE_ME/a_p_r_i_r/T053/work.txt"
```
Expected: `EXIT 0`; `  CASE W01 PASS` to `  CASE W15 PASS`, in order; **`DB CHECK PASS: 15 cases, every one as
expected`**.

**11. The owner is ready.** The runner says, word for word: "The suite starts: DEV's whole suite on Windows, about 30 to
40 minutes. Reply READY to start." It waits. Only the reply `READY` continues; anything else: STOP.

**12. (long) DEV's whole test suite on Windows,** on the whole copy, its temporary trees in its own folder.
```
cd "D:/DELETE_ME/a_p_r_i_r/T053" && TMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T053\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T053\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T053\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T053/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|Ran |OK|FAILED|TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T053/suite.txt"
```
Expected: `EXIT 0`; `Ran 2036 tests in <s>s`; `OK (skipped=<n>)`; **`TESTS RUN 2036; FAILURES 0; ERRORS 0; SKIPPED
<n>`**, where `<n>` is 3, 4 or 5, and `<n>` `SKIPPED:` lines. These three are always skipped on this PC:
- `test_research_db_lists...` with the reason `this disk does not tell the two names apart, so there can be no two`;
- `test_research_db_query...` with the reason `the signal is sent as Linux sends it; on Windows it is pressed by hand`;
- `test_research_method_status...` with the reason `needs a file that cannot be read (POSIX, not root)`.

The other two, if any, are `test_research_study_E_068...`, each with the reason
`this machine cannot make a symbolic link to a file` (as in TASK_T052). Any failure or error, another total, or any
other skip: STOP, and put in the report every block of `suite.txt` that begins `FAIL:` or `ERROR:`, up to its next
line of `=` characters, and every `SKIPPED:` line.

**13. The report.** Write `outbox\REPORT_T053.md` as `outbox\README.md` says: every step's command, exit code and what
the step's command showed, the result line (`RESULT: PASS` only if every step was as expected; otherwise
`RESULT: STOP at step <n>`), and the folders this task created. Then, pass or STOP, add to its end the whole of the
program's outputs, by this command and not by hand:
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && for f in env_DEV job release env_QA env_PROD deliver work; do if [ -f "D:/DELETE_ME/a_p_r_i_r/T053/$f.txt" ]; then printf '\n## Copied from D:\\DELETE_ME\\a_p_r_i_r\\T053\\%s.txt\n\n```text\n' "$f"; tr -d '\r' < "D:/DELETE_ME/a_p_r_i_r/T053/$f.txt"; printf '```\n'; fi; done >> CLAUDE_CODE_WORKING_FOLDER_TREE/outbox/REPORT_T053.md; echo "EXIT $?"
```
Expected: `EXIT 0`. (Section 2A items 4 and 8: these files hold only what the scratch trees' commands printed, on
invented results; the program writes the Windows user's own folder as `%USERPROFILE%`. If any other line of the report
would show that folder, write it the same way.) Commit the report with `tools\cc_clone.py commit-report`; do not push.
**Nothing is cleaned up:** the owner deletes `D:\DELETE_ME\a_p_r_i_r\T053` himself when the reviewer has read the
report. Then tell the owner, in two or three lines: the result line, the report's path, and "please push".
