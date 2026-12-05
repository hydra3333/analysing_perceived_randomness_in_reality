# TASK_T040 - the worker-spreading probe's topology (P) on this PC: read only

**Task ID:** T040 (r1: the reviewer's T12-C01 and C02). **Date:** 6 December 2026. **Author:** the Claude web chat
(written on Opus). **Rulebook v0.10**
(step 1 checks), including section 2A items 1, 2, 4 and 7(b). **Section 2A applies to steps 2 to 4, in the new folder
`D:\DELETE_ME\a_p_r_i_r\T040`.**

**Purpose.** The worker-spreading investigation (decision log entries 707 to 720; the joint discussion
`exchange/Worker_Spreading_Joint_Discussion_v0_1_20261205.md`) needs, before anything else runs, what Windows reports
about this PC's processor: its cores, level-3 caches, dies, packages, processor groups and allowed processors, with
the raw bytes. The reviewer's turn 10 passed the probe's source for this one command (P) only. **P is read only:** it
starts no worker, imports nothing numerical, sets nothing, changes no setting of the PC and writes one JSON record in
this task's folder. It takes about a second and causes no load. **What it prints is a description of this PC, not a
result of the project.**

**What it does not do.** No other command of the probe (no `run`, no `compare`: S, A and B wait for the reviewer and
the owner). Never the results updater, no research job, no lottery website, no network, no `pip`, no install; DEV's
Python only as the interpreter, always `-I -B`, with the working folder, `TMP`, `TEMP` and the record inside
`D:\DELETE_ME\a_p_r_i_r\T040`; nothing written in the real DEV tree or in the repository but the report; the real QA
and PROD trees and their drives never named; the runner never ends a process and never presses Ctrl+C.

**Before the owner starts this task (the owner, not the runner):** `git pull --ff-only` has been done and this is a
new Claude Code conversation; nothing of the project is running. **About two minutes.** No temperature watch needed.

## Owner options

- None.

## Paths

| Name | Full path |
|---|---|
| MAIN (the main repository) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality` |
| DPY (the real DEV tree's Python; section 2A item 7(b)) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe` |
| PROBE (read only; the probe, as reviewed) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\exchange\CLAUDE_WEB_TOOLS\worker_spreading\worker_spreading_probe.py` |
| HELPER (read only; the scratch helper) | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py` |
| SCRATCH (this task's folder, new) | `D:\DELETE_ME\a_p_r_i_r\T040` |

Run each command in Git Bash exactly as written. Steps 1, 5 and 6 begin by changing to MAIN themselves (step 3
leaves the shell in the scratch folder); if that `cd` fails, it is a STOP. On anything other than the expected lines and
exit code of steps 1 and 2: STOP (rulebook rule 10), leave the scratch folder exactly as it is, and go to step 5 (the
report). **Step 3's exit code is reported, not judged** (see step 3). Nothing is run again.

- **What goes into the report:** every step's command, exit code and whole output; and, under its own heading, the
  whole text of `D:\DELETE_ME\a_p_r_i_r\T040\topology_3900X.json` (section 2A item 4: named here to be copied out as
  text into the report, and nowhere else).

## Steps

**1. The rulebook in force, the repository's state, and the probe as reviewed.**
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && grep -c "^\*\*Version:\*\* v0.10" CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md
git rev-parse HEAD
git status --short --untracked-files=all -- exchange/CLAUDE_WEB_TOOLS/worker_spreading CLAUDE_CODE_WORKING_FOLDER_TREE/inbox
git rev-parse HEAD:exchange/CLAUDE_WEB_TOOLS/worker_spreading/worker_spreading_probe.py HEAD:CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/REHEARSAL_HELPER.py
```
Expected: `1`; one commit hash (record it); no output from `git status`; then these two lines, in this order:
`f21419021e16f73e31118d67f9920764e4434727` (the probe v0.3) and `cff66cf905ced8e8ecc011a8b870c1d39ef00b58` (the
scratch helper). Anything else: STOP.

**2. The scratch folder is an ordinary folder on D:, and this task's folder is new.**
```
cd "D:/DELETE_ME" && TMP='D:\DELETE_ME' TEMP='D:\DELETE_ME' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\inbox\REHEARSAL_HELPER.py" check-scratch "D:\DELETE_ME\a_p_r_i_r\T040"; echo "EXIT $?"
```
Expected: `SCRATCH CHECK PASS`; `EXIT 0`.

**3. P: the topology, read only.**
```
mkdir -p "D:/DELETE_ME/a_p_r_i_r/T040/tmp" && cd "D:/DELETE_ME/a_p_r_i_r/T040" && TMP='D:\DELETE_ME\a_p_r_i_r\T040\tmp' TEMP='D:\DELETE_ME\a_p_r_i_r\T040\tmp' "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\exchange\CLAUDE_WEB_TOOLS\worker_spreading\worker_spreading_probe.py" topology --out topology_3900X.json; echo "EXIT $?"
```
Expected: the first line `worker_spreading_probe v0.3 (6 December 2026); topology (read only: no worker is started,
nothing numerical is imported)`; then the versions, the masks, the layout, `PLANS ...` with one line for each worker
count, the raw buffer in hexadecimal, `record: D:\DELETE_ME\a_p_r_i_r\T040\topology_3900X.json`, a `RESULT:` line and
an `EXIT` line. **Whatever the `RESULT` and the exit code (0 COMPLETE: the layout is trusted; 3 FAILED: it is not, a
diagnosis for the web chat; 2 REFUSED: it could not be read), this is not a STOP: record them as printed.** A
traceback, or no `EXIT` line: STOP. Do not run it again.

**4. The record, for the report.**
```
cat "D:/DELETE_ME/a_p_r_i_r/T040/topology_3900X.json"; echo "EXIT $?"; ls "D:/DELETE_ME/a_p_r_i_r/T040"; echo "EXIT $?"
```
Expected: the JSON record, `EXIT 0`, then `tmp` and `topology_3900X.json`, `EXIT 0`. (If step 3 wrote no record,
`cat` fails: report it as printed; not a STOP.)

**5. Nothing of the repository was changed by this task, and the report.**
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && git status --short --untracked-files=all -- a_p_r_i_r_DEV CLAUDE_CODE_WORKING_FOLDER_TREE doc exchange
```
Expected: no output. Then write `outbox\REPORT_T040.md` in the format of `outbox\README.md`, with: the commit of step
1; each step's command, exit code and whole output; the JSON record under the heading "Copied out of
D:\DELETE_ME\a_p_r_i_r\T040\topology_3900X.json"; and what this task created under `D:\DELETE_ME\` (the folder
`D:\DELETE_ME\a_p_r_i_r\T040` with `tmp` and the record), saying that nothing was removed. In **Observations**, any
`PROBLEM`, `note` or warning line, as printed.

**6. Finish.** Commit the report:
```
cd "E:/SOFTWARE-Win11/powerball/analysing_perceived_randomness_in_reality" && "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV\.venv\Scripts\python.exe" -I -B "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\CLAUDE_CODE_WORKING_FOLDER_TREE\tools\cc_clone.py" commit-report --task T040
```
Then tell the project owner the result line, the report's path, and "please push".
