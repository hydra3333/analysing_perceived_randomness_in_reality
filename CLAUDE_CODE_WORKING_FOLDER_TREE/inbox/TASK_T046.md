# TASK_T046 - RAT-158's Windows qualification, A1 and A2: the suite timed; the same science on DEV's real data

**Task ID:** T046. **Version:** r1, for the reviewer's focused recheck. **Date:** 8 December 2026. **Author:** the
Claude web chat (on Fable). **Rulebook v0.10** (step 1 checks), including section 2A items 3, 5 and 7(b). **Section
2A applies to steps 2 to 19, in the new folder `D:\DELETE_ME\a_p_r_i_r\T046`.** r1 makes the corrections of the
reviewer's CONDITIONAL TASK PASS of r0 (`exchange/ChatGPT_TASK_T046_r0_Review_v0_1_20261208.md`, commit `ee6b25e3`):
T46-B01 (what starts the job, and whose Python), T46-B02 (option O01 in full, and the words that carry it), T46-C01
(the reports' scope), T46-C02 (the results check is the shared last-line check) and T46-C03 (literal corrections).
r0's steps and their order are unchanged.

**Purpose.** Phase A, parts A1 and A2, of the consolidated operational test plan (RAT-159,
`exchange/Claude_Consolidated_Operational_Test_Plan_v0_4_20261208.md`, with the reviewer's consensus of decision log
entry 857), for the build of RAT-157 as corrected and accepted (RAT-158), with the wording-only commit of entry 858:
DEV's last commit `1948f7b1`. **A1:** the four full fingerprints of the software; DEV's whole suite on Windows,
timed, every test run and none skipped; a gate by machine. **A2, the same science on the same input:** a scratch
tree seeded from the real DEV tree's stored results (made by the engine the trees run now, `dd4a3727f37d`); each
game's accepted results read by the new engine's reader and kept; the rebuild by the new engine (`0938c84ea0ed`) at
10 placed workers, `spread = auto`, which must say `REBUILD: everything` (a SAME after no rebuild would prove
nothing); the science compared by the project's own tool (`RESULT: SAME`, the made-after marks allowed); the reports
the job made as its last stage compared with the stored ones (TASK_T036's comparison, `REPORTS: SAME`; its scope is
stated at step 16); the accepted results and their ledgers shown unchanged by the rebuild. **What the scratch runs
compute is a rehearsal and a comparison, not a result of the project.** A difference is a STOP to be looked into, not
a proof of which side is wrong (the owner's principle, entry 848).

**What it reuses, and what it does not repeat** (the owner: no repeat testing for its own sake). The runs use
TASK_T035's reviewed program, TASK_T042's reviewed program and REHEARSAL_HELPER, all unchanged (every name they call
in the tree's software is still there: since they were last used, of the folders they call only `reader.py` and
`research_job.py` changed); this task's own program adds only the identity of this build, the gate after A1 and the
check of the accepted results. TASK_T042's strict placement tests and its run of every report with every workbook
are not repeated: the worker mechanism and the reporting part are unchanged (their blobs and the reporting
fingerprint are checked at steps 1 and 5).

**What starts the job, and what A2 therefore does and does not exercise [T46-B01].** TASK_T035's program starts the
job's own entry point, `research.research_job.main`, in a process of its own, and makes the reference backup by
`research.backup.make_backup`. **It does not go through `Run_Research.bat` or `research_command.py`.** So A2
exercises, on Windows and on DEV's real data: the science, the placing of the workers, the reader with its shared
check of the ledger's last line, the master file of game definitions as every module loads it, the reports the job
makes as its last stage, and the making of a backup. **A2 does not exercise:** the launchers; the command program's
own start (its check that the tree's own Python runs it, RAT-157's plain refusal of a faulty definitions file, its
lock path); or `Run_Reports.bat` started by itself. Those rest on other evidence, and this task claims none of it:
the suite of A1 (which runs the command program's own tests, the refusal among them); TASK_T038 (the launchers,
unchanged since but for the manual's words); TASK_T047 (the commands themselves, in scratch trees with their own
Python); and phase B (the owner's real launchers, `Run_Reports.bat` among them).

**Whose Python [T46-B01]: a deliberate departure from the plan's wording, for the owner to accept with his GO.** The
test plan (RAT-159) says each scratch tree of A1 and A2 has its own Python environment. This task instead borrows
the real DEV tree's interpreter, as an interpreter only (rulebook 2A item 7(b)), exactly as TASK_T042 did: no
environment is built, nothing is downloaded, and the packages are exactly those installed in DEV, which the seed
prints and compares with those the stored results were made with. The ordinary launchers are not run with a borrowed
Python (their own guard would refuse). The reviewer recommends this route; **it is taken only if the owner accepts
it in so many words with his GO for this task** (the web chat asks him and records his answer in the decision
log). If he does not, this task is not run and a version with its own environments is drafted instead.

**What it does not do.** Never the results updater: the research job is started only with `--no-update` (TASK_T035's
program refuses otherwise). No lottery website, no network, no `pip`, no install, no environment built: DEV's Python
is used only as the interpreter, always `-I -B`, with the working folder, `TMP`, `TEMP` and every output inside
`D:\DELETE_ME\a_p_r_i_r\T046`. Nothing is written in the real DEV tree. **What the task reads there:** its committed
software (by `git ls-files`; checked by Git's own status at steps 1 and 18 and by the blobs and fingerprints), and, by
reading, its `source_data`, `results\research` and job log `records\JOB_LOG.jsonl` (copied) and its method flags under
`src\methods` (compared by the seed); it only looks whether a `REPORT_SETTINGS.ini` exists (never opened). It never
reads its lock, another record, or its `ENVIRONMENT.ini`. Steps 4 and 18 compare the names, sizes and modification
times of those files and the existence of `REPORT_SETTINGS.ini` (no file is opened for that): bounded evidence, not a
proof of content; the seed's own checks prove what was copied. The real QA and PROD trees and their drives are never
named. No draw's drawn numbers, forecast or score is printed or reported (draw numbers that bound a range, versions
and SHA-256s are printed). **No new runner permission.** The worker processes are started and ended only by the job
and the tests themselves; **the runner never ends a process and never presses Ctrl+C** (rulebook 2A item 6).

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` has been done in the main
repository, and this is a new Claude Code conversation in VS Code. **The words that start it carry option O01** (see
"Owner options"): `Do inbox\TASK_T046.md. O01 AGREED.` or `Do inbox\TASK_T046.md. O01 NOT AGREED.` **After that pull
the real DEV tree's software is the new build: until phase B installs it, nothing is run in DEV at all** (no
`Run_Research.bat`, no `Run_Reports.bat`, no `Copy_From_PROD.bat` into DEV: any of them would rebuild DEV with the new
engine before its turn, and step 10 would then STOP). PROD and QA may be run as usual, but not while this task runs.
Nothing of the project is running when it starts; drive D: has at least 15 GB free; **HWMonitor is open, both CCDs'
temperatures visible, with its CSV log started** (File, Start logging, 0.5 s), kept for the whole task. **About 1 to
1.5 hours, NOT unattended:** the owner watches the temperatures throughout steps 7 and 14 and answers the runner at
steps 6 and 9. The times are estimates, not promises (the suite perhaps 25 minutes; the rebuild at 10 workers perhaps
15 to 20 minutes, against 872 s for TASK_T042's scratch rebuild at 10 placed workers).

**The PC's heat (as TASK_T042; the owner's decisions of entries 757 and 769) [T46-B02].** The same rule from the
first command to the last, whether or not a run's start lines have appeared: stop at 90 C on any processor reading,
or earlier if a reading keeps climbing; never rely on the processor slowing itself (this PC runs a fixed 4 GHz
all-core setting). **Heat protection never waits for a process ID, for the runner, or for anyone's permission: the
PC is the owner's, and he protects it himself, at once.** Telling the runner `STOP` ends no process (the running
command goes on to its end); it only stops the runner starting anything more. **How to stop (the owner only; the
runner never ends a process, never presses Ctrl+C, never removes a lock, never shuts the PC down):**
1. Tell the runner `STOP`, when there is time to. It records the STOP and the owner's words, starts nothing more, and
   waits for the running command to end.
2. **If the running command is the rebuild (step 14) and its start lines are already there:** open
   `D:\DELETE_ME\a_p_r_i_r\T046\run_rebuild.txt` in Notepad, read-only: the `WORKERS:` line ends `job process <J>`,
   and the `APPLIED:` line ends `(processes <P1> ... <P10>)`. In Task Manager, Details, end **one** process whose PID
   you have matched to one of `<P1> ... <P10>` in the lines of **this** run. Never `<J>` (the job), never the watcher
   (its command line holds `TASK_T035_gate.py run`), never a process chosen by its name, its command line or a
   pattern, never `python.exe` wholesale. The job, left alive, ends its other workers and waits for them. If it proves
   them all gone it releases the scratch tree's lock (exit code 3, `THE JOB STOPPED`); if it cannot prove one gone it
   keeps the lock (exit code 5, the lock left as a record). Either is the expected end of a stop.
3. **Option O01 (the owner's decision of entry 769, stated again for this task in the words that start it):**
   whenever no worker's PID can be matched positively (step 7, whose tests start and end their own short-lived
   workers and print no start lines; the rebuild before its start lines appear; or a PID that cannot be matched) and
   the heat demands it at once, the owner shuts the PC down himself as equipment protection: **first the safe
   shutdown (Start, Shut down); and, only as the last resort, if Windows does not respond quickly enough or a
   reading keeps climbing towards the danger point, by pressing and holding the power button.** A forced power-off
   can leave half-written files; here they can only be in the scratch folder, since nothing writes the real DEV tree
   or the repository during the runs. It is the owner's act alone: never a program's, never the runner's, never
   automatic, and never a way to complete or qualify a stopped test.
4. Any stop, of any kind, and any power-off, chosen or not, is a **STOP of the task** (rulebook rule 10): nothing is
   run again, restarted, retried, cleaned up or unlocked, no after-check is run (not even step 18's comparison: the
   snapshot of step 4 and every output stay as they are in the scratch folder), until the web chat has looked. If
   the PC stayed on, the runner goes to the report (step 19). **If the PC was powered off, the runner's conversation
   is gone and no report is promised:** the owner tells the web chat what happened, and anything written afterwards
   is a record of the STOP, in a new conversation, on the web chat's word; nothing of the task is run again.

**The long steps (7 and 14).** Each may outlast the ten minutes a command may run in the foreground: the runner starts
that same command, unchanged, in the background and waits for it to end, however long it takes. It never ends it,
never presses Ctrl+C and starts nothing else of this task while it runs.

## Owner options

- **O01, the last-resort shutdown (entry 769; the heat section's item 3).** The owner states it in the words that
  start the task: `O01 AGREED` or `O01 NOT AGREED`. **If the starting words carry neither, the runner asks once,
  before step 1, word for word: "Is option O01 agreed or not agreed for this task?"** and records the reply exactly
  (TASK_T042's report recorded "not agreed" only because the words never reached the runner: entry 772). It is
  recorded for the report; whatever was recorded, nothing in this task stops the owner protecting his PC, and any
  power-off is a STOP.
- **The borrowed interpreter [T46-B01]:** accepted by the owner with his GO (asked and recorded by the web chat, not
  by the runner); see "Whose Python" above.

## Paths

| Name | Full path |
|---|---|
| MAIN (the main repository) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python; section 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| HELPER (read only) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py` |
| GATE35 (read only; TASK_T035's program, as reviewed) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py` |
| GATE42 (read only; TASK_T042's program, as reviewed) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py` |
| GATE46 (read only; this task's program) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T046_gate.py` |
| SCRATCH (this task's folder, new) | `D:\DELETE_ME\a_p_r_i_r\T046` |
| SOFT (a copy of DEV's committed software: the identity and the suite) | `D:\DELETE_ME\a_p_r_i_r\T046\s_DEV` |
| TREE (the scratch tree for A2, role DEV, 10 workers, spread auto) | `D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV` |
| BACKUPS (the scratch tree's backup folder) | `D:\DELETE_ME\a_p_r_i_r\T046\backups\DEV` |

Run each command in Git Bash exactly as written, starting from MAIN. **A step with more than one command:** run its
commands one at a time, in order, and check each one's `EXIT` line and expected lines before the next; if one is not
as expected, the step's later commands are not run, not even a check. On anything other than the expected lines and
exit code of a step: STOP (rulebook rule 10), leave the scratch folder exactly as it is, and go to step 19 (the
report). **The exit code of a command is the one its `EXIT` line prints** (the program's own, taken before any `grep`,
`tail` or `cat`); a missing `EXIT` line, or a missing expected line, is a STOP. **The one exception [T46-C03]:** the
five read-only commands of step 1 and the `git status` of step 18 print no `EXIT` line; their expected output is
exactly as given there, and an error message from Git or `grep` in its place is a STOP. **These lines are a STOP at
any step**
(the whole line, or its beginning, as written; not the same words inside a passing line, such as `NOT CURRENT 0;` in a
reports line or `OUTSIDE: UNCHANGED`): a line beginning `STOP:`, `NOT SHOWN:`, `REFUSED`, `THE RUN STOPPED`, `THE JOB
STOPPED` or `A STOP is a STOP`; the lines `GATE A: FAIL`, `APPLIED CHECK: FAIL`, `IDENTITY: DIFFERENT`, `OUTSIDE:
CHANGED`, `REPORTS: DIFFERENT`, `RESULTS: CHANGED`; a line beginning `RESULT: DIFFERENT` or `RESULT: NOT COMPARED`;
and a `NOT CURRENT` count other than 0. Nothing is run again.

- **What goes into the report:** every step's command, exit code and whole output, exactly as printed, except steps 7
  and 14 (the lines their `grep` and `tail` show, and the `EXIT` line). The files stay in the scratch folder; the owner
  deletes it himself when the reviewer has read the report.

## Steps

### Before anything: the repository and the scratch folder

**1. The rulebook in force, the repository's state, and the files that must be as reviewed** (read here; kept in the
scratch folder and checked by machine at steps 4 and 8).
```
grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git rev-parse HEAD
git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git rev-parse HEAD:a_p_r_i_r_DEV/src/research/reader.py HEAD:a_p_r_i_r_DEV/src/updater HEAD:a_p_r_i_r_DEV/src/methods/_common/game_profiles.py HEAD:a_p_r_i_r_DEV/src/methods/_common/GAME_DEFINITIONS.json HEAD:a_p_r_i_r_DEV/src/research/research_job.py HEAD:a_p_r_i_r_DEV/src/research_command.py HEAD:a_p_r_i_r_DEV/src/research/work_pool.py HEAD:a_p_r_i_r_DEV/src/reporting HEAD:a_p_r_i_r_DEV/src/research/ov1_numeric.py HEAD:a_p_r_i_r_DEV/src/methods/_common/canonical_encoding.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T042_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T046_gate.py
git log --oneline -1 -- a_p_r_i_r_DEV
```
Expected: `1`; one commit hash (record it); no output from `git status`; then these fourteen lines, in this order:
`c5f6487a99cf2c0eb9e9ecf2a3bf7e697e67a875` (the engine's reader, with the shared check of the ledger's last line);
`418a236a7b1ae67382e14d7e443ed2b477d86d38` (the updater's folder, with entry 858's wording);
`4c3c8eb6b4c02ca507a7c46c6b8c4d7a3e67ec3e` (the strict reader of the game definitions);
`08c48859ad559210847dcccab5c5901d1cdcef1b` (the master file of the game definitions);
`e125309b2be07419a5c0392e7db7a57817e5291f` (the research job); `50b56c2674d0d95b96785a8ca694290507dd2f7e` (the command
program); `9e03b0a20dcb852bb9c364b5173b3bc55fe86808` (the worker mechanism, unchanged since TASK_T042);
`5d419d4a713d7d8e0f0e703e78f62f1b2805f4eb` (the reporting part's folder, unchanged);
`8706e015809c35ed889a70247ad2ac065a509d40` (OV-1's arithmetic, unchanged); `246a8a2db6214fffe3fa10a1793a21c3dc97e560`
(the canonical encoding, unchanged); `9b7dfc9dcb1631d23c0b416564a8b0e3fc985de0` (TASK_T035's program, unchanged since
TASK_T036); `cff66cf905ced8e8ecc011a8b870c1d39ef00b58` (the scratch helper, unchanged);
`40cad7c5a9c31e1f98e6a2a7f4fef330642a9a74` (TASK_T042's program, unchanged);
`66df2a8d53cccbe1a996d97d75798f063c80aba3` (this task's program, r1, as the reviewer rechecks it; step 8 also checks
it against the bytes of the file that runs). Then a line beginning `1948f7b` (the living system as RAT-158 with entry
858's wording). Anything else: STOP.

**2. The scratch folder is an ordinary folder on D:, and this task's folder is new.**
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T046"; echo "EXIT $?"
```
Expected: `SCRATCH CHECK PASS`; `EXIT 0`.

**3. DEV's Python, its packages, this PC's processors and memory, and the free space: all 24 logical processors
usable.**
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T046/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" environment --need-workers 24 --need-gb 15; echo "EXIT $?"
```
Expected: as TASK_T042's step 3, with exactly `processors: 24 (usable by this Python: 24; at least 24 needed)` and
`free space ...: <g> GB (at least 15 GB needed)`; `ENVIRONMENT PASS`; `EXIT 0`. Fewer than 24 usable, or a total
other than 24: STOP.

**4. Before anything else: the details of what the task will read in the real DEV tree (names, sizes and modification
times only; no file opened), and the repository's blobs kept for the gate.** Two commands, one at a time.
```
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" outside-snapshot "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\outside_before.json"; echo "EXIT $?"
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git rev-parse HEAD:a_p_r_i_r_DEV/src/research/reader.py HEAD:a_p_r_i_r_DEV/src/updater HEAD:a_p_r_i_r_DEV/src/methods/_common/game_profiles.py HEAD:a_p_r_i_r_DEV/src/methods/_common/GAME_DEFINITIONS.json HEAD:a_p_r_i_r_DEV/src/research/research_job.py HEAD:a_p_r_i_r_DEV/src/research_command.py HEAD:a_p_r_i_r_DEV/src/research/work_pool.py HEAD:a_p_r_i_r_DEV/src/reporting HEAD:a_p_r_i_r_DEV/src/research/ov1_numeric.py HEAD:a_p_r_i_r_DEV/src/methods/_common/canonical_encoding.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T035_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T042_gate.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T046_gate.py > "D:/DELETE_ME/a_p_r_i_r/T046/repository.txt" && git log --format=%H -1 -- a_p_r_i_r_DEV >> "D:/DELETE_ME/a_p_r_i_r/T046/repository.txt"; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T046/repository.txt"
```
Expected, first: `the real DEV tree, read only: source_data <n> files; results/research <m> files; method flags <f>;
job log present; REPORT_SETTINGS.ini absent`; `snapshot kept: ...`; `SNAPSHOT MADE`; `EXIT 0`. Then `EXIT 0` and
fifteen lines: the fourteen blobs of step 1, in its order, and `1948f7b1f9e6438e325a95402ba969330086096e`.

**5. A copy of DEV's committed software, and its four full fingerprints** (kept in `identity.txt` for the gate). Two
commands, one at a time.
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git ls-files a_p_r_i_r_DEV > "D:/DELETE_ME/a_p_r_i_r/T046/files.txt" && cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" copy-dev "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "D:\DELETE_ME\a_p_r_i_r\T046\files.txt" "D:\DELETE_ME\a_p_r_i_r\T046\s_DEV"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T046_gate.py" identity "D:\DELETE_ME\a_p_r_i_r\T046\s_DEV" > "D:/DELETE_ME/a_p_r_i_r/T046/identity.txt" 2>&1; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T046/identity.txt"
```
Expected: `files listed: 487; copied and read back: 487; families kept: all` (487 at the pinned commit, here and at
step 10; another number is a STOP), `COPY PASS`, `EXIT 0`; then `EXIT 0` and four lines, each `<name>: <64 hexadecimal
characters> (as expected)`, for `engine` (`0938c84ea0ed...`), `reporting` (`db980cca4beb...`), `updater`
(`cfed122a9c44...`) and `launchers` (`f975c9a7b150...`), then `IDENTITY: PASS`.

### A1: the whole suite on Windows, timed

**6. The owner is ready.** The runner says, word for word: "A1 starts: DEV's whole suite, about 25 minutes. Option
O01 is recorded as <AGREED or NOT AGREED, as the owner stated it>. Is HWMonitor logging, with both CCDs visible? Reply
READY to start." It waits. Only the reply `READY` continues; anything
else: STOP.

**7. (long; the owner watches) DEV's whole test suite on Windows**, on the copy (its temporary trees in its own
folder), timed by the suite itself.
```
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp_suite' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp_suite' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" run-tests "D:\DELETE_ME\a_p_r_i_r\T046\s_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\tmp_suite" > "D:/DELETE_ME/a_p_r_i_r/T046/suite.txt" 2>&1; echo "EXIT $?"; grep -E "^(Python:|Ran |TESTS RUN|SKIPPED|FAIL:|ERROR:)" "D:/DELETE_ME/a_p_r_i_r/T046/suite.txt"; tail -3 "D:/DELETE_ME/a_p_r_i_r/T046/suite.txt"
```
Expected: `EXIT 0`; `Python: ...`; `Ran 1253 tests in <s>s`; **`TESTS RUN 1253; FAILURES 0; ERRORS 0; SKIPPED 0`**
(1253 at `1948f7b`: 1249 ran in the cloud and 4 were skipped there, all four Windows-only and needing a PC that
places 8 and 10 workers; here none may be skipped; another total is a STOP); the last three lines an empty line, `OK`
and the `TESTS RUN` line again. Any failure, error or skip: STOP, and also put every block of `suite.txt` that begins
`FAIL:` or `ERROR:`, up to its next line of `-` characters, and every `SKIPPED:` line, in the report. **The `Ran ...
tests in <s>s` line is the suite's time on this PC** that the manual's section 3 will give (its words are changed by
the web chat afterwards, not by this task).

**8. THE GATE AFTER A1, by machine, from the kept outputs** (`repository.txt` the fourteen blobs and DEV's last commit
exactly, the fourteenth checked against the bytes of the program that runs; `identity.txt` the four fingerprints
exactly; `suite.txt` exactly one summary of 1253 tests with none failed, in error or skipped, `Ran 1253 tests` and
`OK`; no lock).
```
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T046_gate.py" gate-a "D:\DELETE_ME\a_p_r_i_r\T046"; echo "EXIT $?"
```
Expected: `repository.txt: 15 lines (want 15); not as reviewed: []`; `identity.txt: the four fingerprints as expected
and IDENTITY: PASS: yes`; `suite.txt: ['TESTS RUN 1253; FAILURES 0; ERRORS 0; SKIPPED 0']`; `locks in the task
folder: []`; **`GATE A: PASS`**; `EXIT 0`. Anything else: STOP; A2 does not start.

**9. The owner's thermal go.** The runner says, word for word: "A1 passed. A2 is the 10-worker rebuild on a copy of
DEV's real data: the heaviest load of the task. When the processor is back near idle and both CCDs read normally,
reply THERMAL GO." It waits. Only the reply `THERMAL GO` continues; anything else: STOP.

### A2: the same science on the same input, at 10 placed workers

**10. The scratch tree, and the proof that what it copies is a genuine, whole reference** (TASK_T035's seed,
unchanged; its settings file has no `spread` line yet: step 11 writes it).
```
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" seed "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality" "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\files.txt" "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV" --old-engine dd4a3727f37d --old-reporting db980cca4beb --workers 10; echo "EXIT $?"
```
Expected: the copy line with 487 and 487, `COPY PASS`; the settings, which are these twelve lines and no others:
```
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
```
then `every path above lies under D:\DELETE_ME`; the lines about what was copied by reading; the method flags, none
different; the environment lines; the engine line, whose second part is `dd4a3727f37d...` and whose first part is
the new engine, `0938c84ea0ed...`; three lines for each game, ending `inventory exactly current: yes`; `SEED PASS`;
`EXIT 0`. **The stored science was made by `dd4a3727f37d`:** if the seed says otherwise (DEV was run after the pull),
STOP. The seed refuses if the real DEV tree has a `REPORT_SETTINGS.ini` of its own (its reports were then not made
with the default settings): a STOP, nothing adapted. **The environment lines go into the report as printed** (`Python:
stored results made with ...; this Python ...` and `packages: <n> the same; ...`): they are the record of which
packages this borrowed interpreter has [T46-B01]. Not a STOP, but repeated in Observations: the environment NOT
RECORDED, or a Python or package version different from the stored results'.

**11. The scratch tree's settings with the explicit `spread = auto`** (as in the real trees; TASK_T042's program,
unchanged: it writes the file again only if it is exactly the twelve lines of step 10, adds `spread = auto` after
`workers = 10`, reads the file back, and reads it as a job does).
```
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" settings "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV" --workers 10; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T046/q10_DEV/ENVIRONMENT.ini"
```
Expected: the thirteen lines below, then `13 lines, CRLF, read back the same; every path above lies under
D:\DELETE_ME`, `read by the tree's own settings module: role DEV; workers 10; spread auto; origins ('from
ENVIRONMENT.ini', 'from ENVIRONMENT.ini')`, **`SETTINGS PASS`**, `EXIT 0`; then the same thirteen lines from the file:
```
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
**Every path in the settings file lies under `D:\DELETE_ME\`** (rulebook section 2A item 5): if one does not, STOP.

**12. Each game's accepted results as copied, put to the new engine's shared check of the ledger's last line**
(RAT-158's `accepted_last_line`, on DEV's real ledgers, on Windows) [T46-C02], kept for step 17. This is that one
check and the two files' bytes; the reader's whole reading of a results file is made by the seed (step 10), the job
(step 14) and the comparison (step 15) themselves.
```
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T046_gate.py" results "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\results_before.json"; echo "EXIT $?"
```
Expected: for each game, `<GAME>: results <64 hexadecimal characters> (<n> bytes); ledger <64 hexadecimal
characters>; the ledger's last line names this file (the shared check): version <v>, draws <first> to <last>, <count>
draws` (POWERBALL from 1144, OZLOTTO from 1474; the version and the last draw those the seed printed at step 10);
`kept: ...`; `RESULTS KEPT`; `EXIT 0`. A refusal (`STOP: <GAME>: the check of the ledger's last line refuses the
pair: ...`): STOP.

**13. The backup the comparison is made against** (TASK_T035's program).
```
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" backup "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV"; echo "EXIT $?"
```
Expected: `backup: D:\DELETE_ME\a_p_r_i_r\T046\backups\DEV\DEV_<date>_<time>_before_the_rebuild.zip`; a line `<n>
files; <m> MB; made in <s> s`; `BACKUP MADE`; `EXIT 0`. Then, and nothing else of this step, the runner tells the
owner: "The rebuild starts now, at 10 workers. Its start lines, with the job's and every worker's process ID, will be
in D:\DELETE_ME\a_p_r_i_r\T046\run_rebuild.txt once the job has started its workers (usually within a minute or two,
but not promised; open the file in Notepad, read-only, to read them). Until they are there, no worker PID can be
matched." and goes on at once.

**14. (long; the owner watches) The rebuild: the scratch tree's research job, both games, 10 placed workers, the
software unmodified, `--no-update`**; then its start lines, by machine. Two commands, one at a time.
```
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" run "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\run_rebuild.txt" research --game BOTH --no-update; echo "EXIT $?"; grep -E "^(RESEARCH JOB - (START|END)|About to work:|REBUILD: |REBUILT|The job finished|THE |A STOP is a STOP|REFUSED|WARNING|Backup made:)|calculation time|s so far\.|still waiting for|has been with worker" "D:/DELETE_ME/a_p_r_i_r/T046/run_rebuild.txt"
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" check-applied "D:\DELETE_ME\a_p_r_i_r\T046\run_rebuild.txt" --workers 10; echo "EXIT $?"
```
Expected, first: as TASK_T042's step 15 (`RUN research --game BOTH --no-update: exit code 0; elapsed <s> s (<m>
minutes)`, `MEMORY ...`, `EXIT 0`; `RESEARCH JOB - START - ...`, `About to work: ...`, **one `REBUILD: everything`
line**, progress lines, each game's `calculation time` lines, `Backup made: ..._after_job.zip`, `RESEARCH JOB - END -
...`, `REBUILT (said again) ...`, `The job finished.`). An `EXIT` other than 0, no `REBUILD: everything` or `The job
finished.` line, or a STOP line: STOP, and the check is not run. Then the check: the four start lines, each once and
in this order: `WORKERS: 10 (from ENVIRONMENT.ini); spread = auto (from ENVIRONMENT.ini); job process <J>`, exactly
`AVAILABLE: this Python may use 24 of 24 logical processors (the most workers: 24); 12 physical cores (12 with two or
more threads) in 4 level-3 cache group(s) (3 3 3 3 cores); no die records`, exactly `REQUESTED: 10 workers on 10
physical cores: cores 0 6 3 9 1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED`,
and `APPLIED: 10 of 10 workers VERIFIED on their planned cores (processes <P1> ... <P10>)`; then `job process <J>;
worker process IDs: 10, positive 10, distinct 10, the job's among them 0`, **`APPLIED CHECK: PASS`**, `EXIT 0`.
Anything but `APPLIED CHECK: PASS`: STOP (**a run whose start lines do not pass counts for nothing**). A `WARNING`
line is not a STOP: recorded as printed and repeated in Observations.

**15. THE PROOF: the science the new engine made at 10 placed workers against the science the old engine made** (the
project's own tool, through TASK_T035's program).
```
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-science "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\backups\DEV"; echo "EXIT $?"
```
Expected: the tool's whole output, whose last line begins **`RESULT: SAME`**; `EXIT 0`. Anything else: STOP; the
whole output goes into the report.

**16. The reports the job made as its last stage, against the stored ones (TASK_T036's comparison, unchanged);
then a manifest of the tree as it now stands [T46-C01].** What the comparison judges, and what it does not: the
reports' inventory current by the system's own rule; the coverage; every ranking report and every companion text
byte for byte (a workbook member by member, the column widths and the column holding the tree's folder set aside),
those that count a forecast newly marked as made after its result judged against the system's own report maker with
the marks put back in memory; **the OV-1 and next-draw print-outs only as present, not judged** (their science is
compared at step 15); a next-draw print-out the backup has and the tree has not is allowed only where the comparison
itself explains it (a draw whose forecasts the rebuild marked made after its result). **`Run_Reports.bat` is not
started by itself in this task:** that regression is phase B's, on the real trees; the plan's row F10 named it for
A2, and this is a stated departure, with the reporting part unchanged. Two commands, one at a time.
```
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" compare-reports "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\backups\DEV"; echo "EXIT $?"
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T035_gate.py" manifest "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\manifest_after_rebuild.json"; echo "EXIT $?"
```
Expected, for each game, as REPORT_T042's step 17 printed them: the staleness line (`yes`); its `reports:` line
(`complete coverage: yes`, `missing 0, unexpected 0`, `NOT CURRENT 0; pending 0; inventory exactly current: yes`);
`coverage the same as the backup's ...: yes`; the line counting the forecasts the rebuild marked made after their
result (any number; where it is not 0, the two lines after it, the first ending `byte for byte: <n> of <n>` with
both numbers equal); the line naming the two folders; **`files by name: <a> in the backup, <b> in the tree; in the
backup only <k> ...; in the tree only 0; not explained 0; ... missing 0; not in the backup 0`** (`<a>` and `<b>`
may differ by `<k>`, each of those explained on the line as a next-draw print-out of such a draw; what must be 0 is
`in the tree only`, `not explained`, `missing` and `not in the backup`); `RANKING REPORTS: <n> compared ...; the
same <n>` (both equal); `companion texts ...: <c> compared; the same <c>` (both equal); `OV-1 and next-draw
print-outs: <p> present in both, not judged`; last **`REPORTS: SAME`**; `EXIT 0`. Then `manifest: ...`, `MANIFEST
MADE`, `EXIT 0`.

**17. The accepted results and their ledgers, unchanged by the rebuild** (a job with `--no-update` writes nothing in
`source_data`).
```
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T046_gate.py" results "D:\DELETE_ME\a_p_r_i_r\T046\q10_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\results_after.json" --against "D:\DELETE_ME\a_p_r_i_r\T046\results_before.json"; echo "EXIT $?"
```
Expected: the same two game lines as step 12, character for character; `kept: ...`; `against ...: 0 differences
[]`; **`RESULTS: UNCHANGED`**; `EXIT 0`.

**18. The real DEV tree untouched, and the repository untouched** (only after every step before has passed; never
after a STOP). Two commands, one at a time.
```
cd "D:/DELETE_ME/a_p_r_i_r/T046" && TMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T046\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\TASK_T042_gate.py" outside-compare "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV" "D:\DELETE_ME\a_p_r_i_r\T046\outside_before.json"; echo "EXIT $?"
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE doc exchange
```
Expected: `the real DEV tree against the snapshot: <n> files then, <n> now; added 0, removed 0, changed 0`, **`OUTSIDE:
UNCHANGED`** (the names, sizes and modification times unchanged: bounded evidence, not a proof of content), `EXIT 0`;
and no output from `git status`. Anything else: STOP.

### The report

**19. The report** (also the first thing after any STOP). Write `outbox\REPORT_T046.md` in the format of
`outbox\README.md`, with: the commit of step 1; each step's command, exit code and output, exactly as printed, as
"What goes into the report" says; the owner's replies at steps 6 and 9, as his words; a short table of the
measurements, copied from the lines printed and from nowhere else: step 7's `Ran ... tests in <s>s` and its `TESTS
RUN` line (the suite on Windows: the count, the time, none skipped; beside it TASK_T042's 1207 tests in 1232 s); step
13's `made in`; step 14's `RUN` and `MEMORY` lines and its `calculation time` lines (worker wall time summed, not
elapsed or CPU time; beside them TASK_T042's rebuild at 10 placed workers, as REPORT_T042 printed it); any
temperature, any stop and any shutdown that the owner tells the runner, under its own heading as the owner's words,
with whether he kept the HWMonitor log (he commits or sends it himself: the runner copies nothing out of the scratch
folder but this report); and what this task created under `D:\DELETE_ME\` (`D:\DELETE_ME\a_p_r_i_r\T046`, with
`s_DEV`, `q10_DEV`, `backups`, `tmp`, `tmp_suite`, `files.txt`, `outside_before.json`, `repository.txt`,
`identity.txt`, `suite.txt`, `results_before.json`, `results_after.json`, `run_rebuild.txt`,
`manifest_after_rebuild.json`, and `gate_errors.txt` if a fault was kept), saying that nothing was removed: the runner
removes nothing of it, pass or STOP. **The report says what A2 exercised in the words of this task file's "What starts
the job" [T46-B01]:** the job's own entry point with DEV's borrowed interpreter, not the launchers or the command
program; O01 as the owner stated it, in his words. On a STOP, also say at which step and command, and that the scratch
folder, the snapshot and every output were left as they were. In **Observations**, any `WARNING` line and any other
warning, as printed, and step 10's environment lines and notes. No draw's drawn numbers, forecast, score or other
figure of a result goes into the report; if a line a `grep` shows seems to hold one, leave it out and say so in
Observations.

**20. Finish.** Commit the report:
```
"E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\tools\cc_clone.py" commit-report --task T046
```
Then tell the project owner the result line, the report's path, and "please push".
