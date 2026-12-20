# TASK_T052 - RAT-188 on Windows: the two BATs checked natively with stand-ins, then DEV's whole suite at a9fc4129

**Task ID:** T052. **Version:** r0. **Date:** 20 December 2026. **Author:** the Claude web chat (on Opus 5.5).
**Rulebook v0.10** (step 1 checks), including section 2A items 5 and 7. **Section 2A applies to steps 2 to 9, in
the new folder `D:\DELETE_ME\a_p_r_i_r\T052`.**

**Purpose.** RAT-188 (decision log entries 1304 to 1307) makes the studies run after every clean research job,
through a new root command `Run_Studies.bat`. The reviewer passed the code (FINAL PASS, `76ec2d91`, entry 1307) and
asked for one deliberate check of the two BATs on Windows itself, which the cloud cannot run; the owner put this task
first in the remaining gates (entry 1308). This task gives that evidence: **`Run_Research.bat` and `Run_Studies.bat`,
byte for byte as committed, run by `cmd.exe` in a scratch tree with stand-ins** (a stand-in research job that only
prints its words and ends with a set exit code; stand-in studies that print one line and end with a set code), in
the 25 cases of the table below. Then **DEV's whole test suite natively** at DEV's last commit `a9fc4129`: the first
native run since TASK_T051 (12 December, `d4b9b079`, 1333 tests); DEV now has 1633.

**What it uses.** REHEARSAL_HELPER's `check-scratch`, `copy-dev`, `settings` and `run-tests` (unchanged since
TASK_T046); the scratch tree's own copy of `create_venv.bat`; and one new program,
`inbox\TASK_T052_bat_check.py` (`build` makes the stand-in tree; `cases` runs the 25 cases and checks every line and
exit code).

**What it does not do.** Never the results updater (its code runs only inside the suite's own tests, on invented
pages with a browser that refuses, as the rulebook allows when a task runs the suite). **No real research job:** the
stand-in tree holds only the two BATs, `create_venv.bat`, a stand-in `src\research_command.py` and the stand-in
studies; no engine, no updater, no study, no data. No real study. No lottery website and no network: the stand-in
tree's `.venv` is made by its `create_venv.bat` from the installed Python, with no download (its second script,
`install_upgrade_dependencies_into_venv.bat`, is **not** run: the stand-in needs no package). No `pip`. The real DEV
tree's Python is used as an interpreter only (section 2A item 7(b)), by its full path, always `-I -B`, with the
working folder, `TMP`, `TEMP` and every output inside `D:\DELETE_ME\a_p_r_i_r\T052`. One of the suite's tests builds
a throwaway Python environment, with no packages, inside the task's own temporary folder (section 2A item 5). **This
borrowed interpreter is taken only if the owner accepts it with his GO for this task, as he did for TASK_T048 to
TASK_T051.** Nothing is read under any `source_data`, `results` or `transitory_data` folder; nothing is written in
the real DEV tree; the real QA and PROD trees and their drives are never named. The runner never ends a process and
never presses Ctrl+C; the program sets no time limit on a case.

**Three points of the rulebook, made plain.** (1) `Run_Research.bat` is a command of rule 7(b). Here it runs only
against the scratch tree `bat_DEV` (its settings file written in step 5, every path in it under `D:\DELETE_ME\`),
and only with the words the table names (rule 7(c)). **Every case carries `--no-update`** (rule 7(a); section 2A
item 5), although the stand-in job could update nothing; the "no words" case is therefore `--no-update` alone, which
takes the same path through the BAT (the word scan reaching the end of the words). (2) `Run_Studies.bat` is newer
than rulebook v0.10 and is not named in rule 7; this task treats it as rule 7(c): it runs only in `bat_DEV`, only as
the table names it. (3) The program runs the 25 cases itself, one after another, each by `cmd.exe /d /s /c "<line>"`,
so that each line reaches `cmd.exe` exactly as typed in a Command Prompt window (Git Bash would rewrite an empty word
`""`). The program's `CASES` holds the same 25 cases as the table, with every line each case must print.

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` in the main repository; a new
Claude Code conversation in VS Code; nothing of the project running. The words that start it: `Do
inbox\TASK_T052.md`. **Steps 1 to 7 take about 3 minutes; step 9 (the suite) about 25 to 30 minutes** (TASK_T051's
1333 tests took 1221 s on this PC; this suite has 1633). No temperature checks (the owner, entry 1008). If the owner says
`STOP` while the suite runs, that ends no process: the running command goes on to its end, the runner starts nothing
more, and the task is a STOP (rulebook rule 10).

## Paths

| Name | Full path |
|---|---|
| MAIN (the main repository) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python; section 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| HELPER (read only) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py` |
| PROGRAM (read only) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T052_bat_check.py` |
| SCRATCH (this task's folder, new) | `D:\DELETE_ME\a_p_r_i_r\T052` |
| SOFT (a copy of DEV's committed software) | `D:\DELETE_ME\a_p_r_i_r\T052\s_DEV` |
| BAT (the stand-in tree, a scratch tree) | `D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV` |

Run each command in Git Bash exactly as written, starting from MAIN. A step with more than one command: run them one
at a time, in order, checking each one's expected lines before the next. On anything other than the expected lines
and exit code: STOP (rulebook rule 10), leave the scratch folder exactly as it is, and go to step 10 (the report).
The exit code of a command is the one its `EXIT` line prints; a missing `EXIT` line or expected line is a STOP. The
five read-only commands of step 1 print no `EXIT` line: their expected output is exactly as given there.

## The cases of step 7

Each `Run_Research.bat` case prints first the stand-in job's line, `STAND-IN JOB: words ['research', <the words>];
exit code <n>`, then what the table says. "Studies run" means: `STUDIES - START - ...`, the one stand-in study's line,
`STUDIES - END - every study switched on ended cleanly.`. "Help skip" means: `The studies were skipped: help was
asked for, so no research job ran.`. "Job skip (n)" means: `The studies were skipped: the research job did not end
cleanly (exit code n). They run after the next clean job, or with Run_Studies.bat.`. The versions of
`Run_Studies.bat` differ from the committed one only in their list of studies: ONE_CLEAN lists one clean study
(SR); ONE_FAILING one study ending 3 (SF); MIXED lists S1 (ends 3), then S2 switched off by `rem` (it would end 3
and print a line if it ran), S3 (0), S4 (ends -1), S5 (0) and S6 (its BAT missing); CLEAN lists S1 switched off,
S3 and S5; NONE lists only S1 switched off; COMMITTED is the committed file itself, unchanged.

| Case | Command | Words typed after it | Job ends | Run_Studies.bat in place | Expected after the job's line; exit code |
|---|---|---|---|---|---|
| R01 | Run_Research.bat | `--no-update` | 0 | ONE_CLEAN | studies run; 0 |
| R02 | Run_Research.bat | `--no-update -h` | 0 | ONE_CLEAN | help skip; 0 |
| R03 | Run_Research.bat | `--no-update -hh` | 0 | ONE_CLEAN | help skip; 0 |
| R04 | Run_Research.bat | `--no-update --h` | 0 | ONE_CLEAN | help skip; 0 |
| R05 | Run_Research.bat | `--no-update --he` | 0 | ONE_CLEAN | help skip; 0 |
| R06 | Run_Research.bat | `--no-update --hel` | 0 | ONE_CLEAN | help skip; 0 |
| R07 | Run_Research.bat | `--no-update --help` | 0 | ONE_CLEAN | help skip; 0 |
| R08 | Run_Research.bat | `--help --no-update` | 0 | ONE_CLEAN | help skip; 0 |
| R09 | Run_Research.bat | `--no-update "" --help` | 0 | ONE_CLEAN | help skip (the job's words show the empty word); 0 |
| R10 | Run_Research.bat | `--no-update --rebuild "" --help` | 0 | ONE_CLEAN | help skip; 0 |
| R11 | Run_Research.bat | `--no-update --game POWERBALL` | 0 | ONE_CLEAN | studies run; 0 |
| R12 | Run_Research.bat | `--no-update --rebuild E_001/E_001_V1` | 0 | ONE_CLEAN | studies run; 0 |
| R13 | Run_Research.bat | `--no-update --rebuild-all --game OZLOTTO` | 0 | ONE_CLEAN | studies run; 0 |
| R14 | Run_Research.bat | `--no-update --game BOTH ""` | 0 | ONE_CLEAN | studies run; 0 |
| R15 | Run_Research.bat | `--no-update` | 1 | ONE_CLEAN | job skip (1); 1 |
| R16 | Run_Research.bat | `--no-update --help` | 1 | ONE_CLEAN | job skip (1), before any word is read; 1 |
| R17 | Run_Research.bat | `--no-update --not-a-word` | 2 | ONE_CLEAN | job skip (2); 2 |
| R18 | Run_Research.bat, with a variable `ERRORLEVEL=0` set | `--no-update` | 1 | ONE_CLEAN | job skip (1); 1 |
| R19 | Run_Research.bat | `--no-update` | 0 | ONE_FAILING | START, SF's line, `WARNING: study SF did not end cleanly (exit code 3); ...`, the not-clean END line; **0** |
| R20 | Run_Research.bat | `--no-update` | 0 | none | `WARNING: Run_Studies.bat is missing beside this launcher, ...`; 0 |
| S01 | Run_Studies.bat | (none) | - | MIXED | START; S1's line; S1's WARNING (exit code 3); S3's; S4's; S4's WARNING (exit code -1); S5's; S6's "could not start ... is missing" WARNING; the not-clean END line; nothing of S2; 1 |
| S02 | Run_Studies.bat, with a variable `ERRORLEVEL=0` set | (none) | - | MIXED | as S01; 1 |
| S03 | Run_Studies.bat | (none) | - | CLEAN | START; S3's line; S5's line; the clean END line; 0 |
| S04 | Run_Studies.bat | (none) | - | NONE | START; the clean END line; 0 |
| S05 | Run_Studies.bat | (none) | - | COMMITTED | START; `WARNING: study E_68 could not start: "...\bat_DEV\src\reporting\studies\E_068\Run_Study_E68.bat" is missing. ...`; the not-clean END line; 1 |

## Steps

**1. The rulebook in force, the repository's state, and the helper and the program as reviewed.**
```
grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
git rev-parse HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T052_bat_check.py
git log --format=%H -1 -- a_p_r_i_r_DEV
```
Expected: `1`; no output from `git status`; `cff66cf905ced8e8ecc011a8b870c1d39ef00b58` (the helper, unchanged since
TASK_T046); `6452123a4f7361297be8c44ff000fe9bb4bbcb14` (this task's program); `a9fc4129977418fce0aee0562f961fb8b447d168`
(DEV's last commit, RAT-188 as corrected, entry 1306). Anything else: STOP.

**2. The scratch folder is an ordinary folder on D:, and this task's folder is new.**
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T052"; echo "EXIT $?"
```
Expected: `SCRATCH CHECK PASS`; `EXIT 0`.

**3. The Python borrowed, and a copy of DEV's committed software.** Two commands, one at a time.
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T052/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T052" && TMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B -c "import sys; print('Python', sys.version.split()[0])"; echo "EXIT $?"
```
Expected: `Python 3.15.3` (DEV's Python since entry 1110); `EXIT 0`. Another version from 3.15 on: carry on, and say so
in the report's Observations (no version is prescribed, RAT-170). An earlier version or no `Python` line: STOP.

The second command:
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T052/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T052" && TMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T052\files.txt" "D:\DELETE_ME\a_p_r_i_r\T052\s_DEV"; echo "EXIT $?"
```
Expected: `files listed: 725; copied and read back: 725; families kept: all` (725 at `a9fc4129`; another number
is a STOP); `COPY PASS`; `EXIT 0`.

**4. The stand-in tree, built from the copy.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T052" && TMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T052_bat_check.py" build "D:\DELETE_ME\a_p_r_i_r\T052\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV"; echo "EXIT $?"
```
Expected: `Run_Research.bat in the copy of DEV's software: SHA-256
ebf252ec4b6d1aff7bfacaebd542ba9bfb357ca7b24d0bcf549ff4fcdee20e46`, `Run_Studies.bat ...
21cbb573cf4df5d62ad48c51a74ae8718741b585840dc40e2a5100376139b648`, `create_venv.bat ...
2eabc541774d42b04bf93c3da5e06a4aaccf788320113eff9041398ed914a428`; two `copied byte for byte:` lines; the stand-in
job's and the stand-in studies' lines; six `Run_Studies.bat version` lines (MIXED, CLEAN, NONE, ONE_CLEAN,
ONE_FAILING, and COMMITTED with SHA-256 `21cbb573...` again); `every version differs from the committed
Run_Studies.bat only in its list of studies`; **`BUILD PASS`**; `EXIT 0`.

**5. The stand-in tree's settings file** (section 2A item 5: written in full; every path in it under
`D:\DELETE_ME\`).
```
cd "D:/DELETE_ME/a_p_r_i_r/T052" && TMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" settings "D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV" DEV; echo "EXIT $?"
```
Expected: `[environment]`, `role = DEV`, then for DEV, QA and PROD in turn `[<role>]`, `tree_root =
D:\DELETE_ME\a_p_r_i_r\T052\bat_<role>` and `backup_root = D:\DELETE_ME\a_p_r_i_r\T052\backups\<role>`; `every path
above lies under D:\DELETE_ME`; **`SETTINGS PASS`**; `EXIT 0`. (Only `bat_DEV` is made; nothing reads this file but
`Run_Research.bat`, which looks only for it to be there.)

**6. The stand-in tree's own Python, by its own `create_venv.bat`** (section 2A item 7(a); the second script is not
run).
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T052/tmp_env" "D:/DELETE_ME/a_p_r_i_r/T052/pip_cache" && ( unset VIRTUAL_ENV; TMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp_env' TEMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp_env' PIP_CACHE_DIR='D:\DELETE_ME\a_p_r_i_r\T052\pip_cache' "D:/DELETE_ME/a_p_r_i_r/T052/bat_DEV/create_venv.bat" > "D:/DELETE_ME/a_p_r_i_r/T052/venv_bat_DEV.txt" 2>&1 ); echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T052/venv_bat_DEV.txt"
```
Expected: `EXIT 0`; the log's lines `[VENV] Making .venv with this Python:`, a `Python 3.<n>.<n>` line, and last
`[VENV] SUCCESS: .venv made beside this file. Next: install_upgrade_dependencies_into_venv.bat`. Do **not** run the
next script.

**7. The 25 cases** (the table above), run by the program one after another.
```
cd "D:/DELETE_ME/a_p_r_i_r/T052" && TMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T052_bat_check.py" cases "D:\DELETE_ME\a_p_r_i_r\T052\bat_DEV" > "D:/DELETE_ME/a_p_r_i_r/T052/bat_cases.txt" 2>&1; echo "EXIT $?"; grep -E "^(  CASE [RS][0-9]+ |BAT CHECK|STOP)" "D:/DELETE_ME/a_p_r_i_r/T052/bat_cases.txt"
```
Expected: `EXIT 0`; 25 lines `  CASE R01 PASS` to `  CASE R20 PASS`, then `  CASE S01 PASS` to `  CASE S05 PASS`, in
that order; **`BAT CHECK PASS: 25 cases, every one as expected`**. Anything else (a `NOT AS EXPECTED` line, a
`STOP` line, another exit code): STOP. **Pass or STOP, the report holds the whole of
`D:\DELETE_ME\a_p_r_i_r\T052\bat_cases.txt`** (every case's command, the lines it printed and its exit code), under
the heading `Copied from D:\DELETE_ME\a_p_r_i_r\T052\bat_cases.txt` (section 2A items 4 and 8: it holds only what the
two BATs, the stand-in job and the stand-in studies printed).

**8. The owner is ready.** The runner says, word for word: "The suite starts: DEV's whole suite on Windows, about 25 to
30 minutes. Reply READY to start." It waits. Only the reply `READY` continues; anything else: STOP.

**9. (long) DEV's whole test suite on Windows**, on the copy, its temporary trees in its own folder, timed by the suite
itself. It may outlast the ten minutes a command may run in the foreground: the runner starts this same command,
unchanged, in the background and waits for it to end, however long it takes; it never ends it and starts nothing
else meanwhile.
```
cd "D:/DELETE_ME/a_p_r_i_r/T052" && TMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T052\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T052\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T052\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T052/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|Ran |OK|FAILED|TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T052/suite.txt"
```
Expected: `EXIT 0`; `Python: <DPY>; temporary folder: D:\DELETE_ME\a_p_r_i_r\T052\tmp_suite`; `Ran 1633 tests in
<s>s`; `OK (skipped=<n>)`; **`TESTS RUN 1633; FAILURES 0; ERRORS 0; SKIPPED <n>`**, where `<n>` is 1, 2 or 3; and
`<n>` `SKIPPED:` lines, each one of these three and no other:
- `test_research_method_status.RetireTest.test_a_file_that_cannot_be_reached_stops` with the reason `needs a file
  that cannot be read (POSIX, not root)` (always skipped on Windows, as in TASK_T051);
- `test_research_study_E_068.TheProgramRefuses.test_a_linked_output_folder_or_log_is_refused_on_the_console_only`
  with the reason `this machine cannot make a symbolic link to a file`;
- `test_research_study_E_068.TheProgramRefuses.test_a_linked_report_name_planned_or_earlier_is_refused_for_the_game_and_not_followed`
  with the reason `this machine cannot make a symbolic link to a file`.
(Windows lets a program make a symbolic link to a file only with Developer Mode on or as an administrator; where it
cannot, these two E_068 tests stop at that point, after checking the folder link, which a junction covers.) Any
failure or error, another total, or any other skip: STOP, and put in the report every block of `suite.txt` that
begins `FAIL:` or `ERROR:`, up to its next line of `-` characters, and every `SKIPPED:` line. **The `Ran ... tests in
<s>s` line is the suite's time on this PC.**

**10. The report.** Write `outbox\REPORT_T052.md` as `outbox\README.md` says, and commit it with
`tools\cc_clone.py commit-report`; do not push. It holds every step's command, exit code and whole output exactly as
printed (step 7: the lines its `grep` shows, the `EXIT` line, and the whole of `bat_cases.txt` under its heading;
step 9: the lines its `grep` shows, the `EXIT` line, and any blocks step 9 names), the result line (`RESULT: PASS`
only if every step was as expected; otherwise `RESULT: STOP at step <n>`), and the folders this task created under
`D:\DELETE_ME\`. **Nothing is cleaned up:** the owner deletes `D:\DELETE_ME\a_p_r_i_r\T052` himself when the reviewer
has read the report. Then tell the owner, in two or three lines: the result line, the report's path, and "please
push".
