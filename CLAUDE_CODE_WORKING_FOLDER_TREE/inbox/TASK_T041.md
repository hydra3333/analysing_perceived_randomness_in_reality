**WITHDRAWN (6 December 2026, entry 727): DO NOT RUN.** At the reviewer's T16-C01 the owner runs S on the 3900X
himself in a dedicated Command Prompt window: `exchange/Claude_Worker_Spreading_S_Commands_3900X_v0_1_20261206.md`.
This file is kept unchanged below as the record of what was reviewed.

# TASK_T041 - the worker-spreading probe's smoke run (S) on this PC: 8 workers, spread off then auto, a few seconds

**Task ID:** T041. **Date:** 6 December 2026. **Author:** the Claude web chat (written on Opus). **Rulebook v0.10**
(step 1 checks), including section 2A items 1, 2, 4 and 7(b). **Section 2A applies to steps 2 to 6, in the new folder
`D:\DELETE_ME\a_p_r_i_r\T041`.** **Only on the reviewer's PASS of this file and the owner's separate GO.**

**Purpose.** The worker-spreading investigation (decision log entries 707 to 725). P on this PC (TASK_T040, entry
724) found four level-3 cache groups of three cores and a trusted layout. S is the short smoke run: the probe's own
8 worker processes, first with spread `off` (nothing placed), then with spread `auto` (2 per cache group), each doing
the same 32 invented tasks (a few seconds), then `compare`. It proves on Windows what the cloud could not: the
identity checks, the placement and its readbacks, the samples of where each worker ran, the ending, and that the
work's answers do not depend on placement. Its task times give the count of tasks for about 3 minutes in A and B
(the owner's target, entry 719). **What it computes is an invented workload, not a result of the project.**

**What it does not do.** No A or B (each needs its own review and GO). Never the results updater, no research job,
no lottery website, no network, no `pip`, no install; DEV's Python only as the interpreter, always `-I -B`, with the
working folder, `TMP`, `TEMP` and the records inside `D:\DELETE_ME\a_p_r_i_r\T041`; nothing written in the real DEV
tree or in the repository but the report; the real QA and PROD trees and their drives never named; the runner never
ends a process and never presses Ctrl+C (the probe ends only its own workers, by its own rules).

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` has been done and this is a
new Claude Code conversation; nothing of the project is running. **About three minutes; each run is a few seconds at
8 workers.** Have the temperature monitor (both CCDs) and Task Manager's per-logical-processor graphs open; **stop at
90 C** (not expected in a few seconds). **To stop (the owner only; as in TASK_T039):** tell the runner `STOP`; then
in Task Manager, Details, with the column "Command line", end **one** worker of the probe, a `python.exe` whose command
line holds `--multiprocessing-fork`; never the probe itself (its command line holds `worker_spreading_probe.py run`)
and never `python.exe` processes wholesale. The probe then sees a worker failure, stops giving out tasks, ends its
other workers through their own handles and reports FAILED (exit 3). (Not Ctrl+C in the runner's window: that
interrupts Claude Code, not only the probe.) If it reports `NOT PROVED GONE` or `UNPROVED END`, look in Task Manager
for a `python.exe` with `--multiprocessing-fork` in its command line before anything else runs, and tell the web
chat.

## Owner options

- None.

## Paths

| Name | Full path |
|---|---|
| MAIN (the main repository) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python; section 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| PROBE (read only; the probe, as reviewed) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\exchange\CLAUDE_WEB_TOOLS\worker_spreading\worker_spreading_probe.py` |
| HELPER (read only; the scratch helper) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py` |
| SCRATCH (this task's folder, new) | `D:\DELETE_ME\a_p_r_i_r\T041` |

Run each command in Git Bash exactly as written. Steps 1, 7 and 8 begin by changing to MAIN themselves (steps 3 to 6
leave the shell in the scratch folder); if that `cd` fails, it is a STOP. On anything other than the expected lines
and exit code of a step: STOP (rulebook rule 10), leave the scratch folder exactly as it is, and go to step 7 (the
report). **The exit code of a step is the one its `EXIT` line prints**; a missing `EXIT` line is a STOP. Nothing is
run again.

- **What goes into the report:** every step's command, exit code and whole output; and, under their own headings,
  the whole text of `S_off.json` and `S_auto.json` from `D:\DELETE_ME\a_p_r_i_r\T041` (section 2A item 4: named
  here to be copied out as text into the report, and nowhere else).
- **How the report is written:** with the editor tool (create the file, then add to it), never with a shell
  here-document or part-files.

## Steps

**1. The rulebook in force, the repository's state, and the probe as reviewed.**
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git rev-parse HEAD
git status --short --untracked-files=all -- exchange/CLAUDE_WEB_TOOLS/worker_spreading CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git rev-parse HEAD:exchange/CLAUDE_WEB_TOOLS/worker_spreading/worker_spreading_probe.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
```
Expected: `1`; one commit hash (record it); no output from `git status`; then these two lines, in this order:
`f21419021e16f73e31118d67f9920764e4434727` (the probe v0.3, unchanged since TASK_T040) and
`cff66cf905ced8e8ecc011a8b870c1d39ef00b58` (the scratch helper). Anything else: STOP.

**2. The scratch folder is an ordinary folder on D:, and this task's folder is new.**
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T041"; echo "EXIT $?"
```
Expected: `SCRATCH CHECK PASS`; `EXIT 0`.

**3. S with spread off: 8 workers, 32 tasks, nothing placed.**
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T041/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T041" && TMP='D:\DELETE_ME\a_p_r_i_r\T041\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T041\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\exchange\CLAUDE_WEB_TOOLS\worker_spreading\worker_spreading_probe.py" run --workers 8 --spread off --tasks 32 --ceiling 60 --task-limit 20 --label S_off --out S_off.json; echo "EXIT $?"
```
Expected, among the lines: `PLAN: workers 8: not placed: spread is off`; `APPLIED:` with eight workers each
`NOT PLACED (as planned)` and observed `0xFFFFFF (0-23)` before and after importing NumPy; `TASKS: given out now.`;
`record: D:\DELETE_ME\a_p_r_i_r\T041\S_off.json`; `RESULT: COMPLETE`; `ended:` with every worker `exit 0`;
`tasks given out 32, done 32 of 32` with an aggregate SHA-256; `SAMPLES: 64; outside the worker's expected
processors 0; ...`; `EXIT 0`. Any `ATTENTION` line is reported, not a STOP. Any other `RESULT` (or an exit code
other than 0): STOP.

**4. S with spread auto: the same 8 workers and 32 tasks, two per cache group.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T041" && TMP='D:\DELETE_ME\a_p_r_i_r\T041\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T041\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\exchange\CLAUDE_WEB_TOOLS\worker_spreading\worker_spreading_probe.py" run --workers 8 --spread auto --tasks 32 --ceiling 60 --task-limit 20 --label S_auto --out S_auto.json; echo "EXIT $?"
```
Expected, among the lines: `PLAN: workers 8: per cache group 2 2 2 2; by die: no credible die records; every cache
group has the same count`; `APPLIED:` with eight workers each `VERIFIED`, planned and observed (before and after
importing NumPy) the same mask, in this order: workers 0 and 4 `0x00003F (0-5)`, workers 1 and 5 `0x03F000 (12-17)`,
workers 2 and 6 `0x000FC0 (6-11)`, workers 3 and 7 `0xFC0000 (18-23)`; `TASKS: given out now.`; `record:
D:\DELETE_ME\a_p_r_i_r\T041\S_auto.json`; `RESULT: COMPLETE`; every worker `exit 0`; `tasks given out 32, done 32 of
32`; `SAMPLES: 64; outside the worker's expected processors 0; ...`; `EXIT 0`. Any `ATTENTION` line is reported, not
a STOP. Any other `RESULT`, an `UNVERIFIED` worker, or an exit code other than 0: STOP.

**5. The two runs did the same work with the same answers.**
```
cd "D:/DELETE_ME/a_p_r_i_r/T041" && TMP='D:\DELETE_ME\a_p_r_i_r\T041\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T041\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\exchange\CLAUDE_WEB_TOOLS\worker_spreading\worker_spreading_probe.py" compare S_off.json S_auto.json; echo "EXIT $?"
```
Expected: `runs: 'S_off' (workers 8, spread off) and 'S_auto' (workers 8, spread auto)`; `tasks compared 32;
different 0`; the two aggregates, equal; `SAME`; `EXIT 0`. `DIFFERENT`, `NOT COMPARABLE` or another exit code: STOP.

**6. The records, for the report.**
```
cat "D:/DELETE_ME/a_p_r_i_r/T041/S_off.json"; echo "EXIT $?"; cat "D:/DELETE_ME/a_p_r_i_r/T041/S_auto.json"; echo "EXIT $?"; ls "D:/DELETE_ME/a_p_r_i_r/T041"; echo "EXIT $?"
```
Expected: the two JSON records, each followed by `EXIT 0`; then `S_auto.json`, `S_off.json` and `tmp`; `EXIT 0`.

**7. Nothing of the repository was changed by this task, and the report.**
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE doc exchange
```
Expected: no output. Then write `outbox\REPORT_T041.md` (with the editor tool) in the format of `outbox\README.md`,
with: the commit of step 1; each step's command, exit code and whole output; the two records under the headings
"Copied out of D:\DELETE_ME\a_p_r_i_r\T041\S_off.json" and "... S_auto.json"; anything the owner tells the runner
about temperatures, the CCDs or the processor graphs, under its own heading as the owner's words; and what this task
created under `D:\DELETE_ME\` (the folder `D:\DELETE_ME\a_p_r_i_r\T041` with `tmp` and the two records), saying that
nothing was removed. In **Observations**, any `ATTENTION`, `PROBLEM`, `note` or warning line, as printed.

**8. Finish.** Commit the report:
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\tools\cc_clone.py" commit-report --task T041
```
Then tell the project owner the result line, the report's path, and "please push".
