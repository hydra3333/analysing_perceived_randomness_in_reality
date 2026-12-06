# The worker-spreading probe's smoke run (S) on the 3900X: the owner's own commands

**From:** the Claude web chat (on Opus). **For:** the reviewer's focused confirmation (T16-C01 to C03), then the
owner, who runs these himself **only after his GO**. This replaces TASK_T041 (withdrawn). **As on the i5:** a plain
Command Prompt window opened only for this (not VS Code, not Claude Code), the owner's **per-user CPython found on
the PATH as `python`** (installed and kept up to date by the same dependency script as the i5's; entry 728), and a
copy of the probe in a new folder. Ctrl+C in that window reaches the probe itself (its 5 s stop grace), and no one
ever has to pick a process to end. The runner takes no part.

**What S is.** The probe's own 8 worker processes do 32 small invented tasks, first with spread `off` (nothing
placed), then, **only if the first run was COMPLETE and you decide to go on**, with spread `auto` (2 per cache
group), then `compare`. Each run takes a few seconds and causes no lasting load. It is not a result of the project.

## Before you start

- `git pull --ff-only` in the repository; nothing of the project is running.
- Open the temperature monitor (both CCDs) and Task Manager's per-logical-processor graphs (Performance, CPU,
  right-click the graph, Change graph to, Logical processors). **Stop at 90 C, or earlier if anything is unusual.**
- **To stop a run:** press **Ctrl+C in that Command Prompt window**. The probe stops giving out tasks, waits 5 s,
  ends its own workers through their own handles and reports `RESULT: STOPPED` (exit 4). Do not end processes in
  Task Manager. If it ever reports `NOT PROVED GONE` or `UNPROVED END`: run nothing else; look in Task Manager,
  Details, only for the process numbers that run printed on its `APPLIED` lines (`worker N (process NNNN)`), and
  tell me what you see.

## The commands (Start, type `cmd`, Enter: a new Command Prompt window; one command at a time; read each result)

**1. A new folder, a copy of the probe as reviewed, and the Python.**
```
mkdir D:\DELETE_ME\probe_3900X_S
cd /d D:\DELETE_ME\probe_3900X_S
copy "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\exchange\CLAUDE_WEB_TOOLS\worker_spreading\worker_spreading_probe.py" .
certutil -hashfile worker_spreading_probe.py SHA256
where python
python -I -B -c "import sys, struct, importlib.metadata as m; print(sys.executable); print(sys.version); print(struct.calcsize('P') * 8, 'bit'); print('numpy', m.version('numpy'), 'threadpoolctl', m.version('threadpoolctl'))"
```
Expected: `mkdir` silent (if the folder exists already: stop and tell me); `1 file(s) copied.`; the hash
`049d4f4e154089fac0f3587eccbd67aa1c77b64645eea7e6da66642be04dd400`; `where` listing the per-user Python first (a path
ending `\AppData\Local\Programs\Python\Python315\python.exe`); then that same path, `3.15.2 ...`, `64 bit`, and the
numpy and threadpoolctl versions. If the first path ends `\WindowsApps\python.exe` (the Microsoft Store stub), the
version is not 3.15, it is not 64 bit, or numpy is not found: stop and tell me.

**2. S with spread off.**
```
python -I -B worker_spreading_probe.py run --workers 8 --spread off --tasks 32 --ceiling 60 --task-limit 20 --label S_off --out S_off.json
echo EXIT %ERRORLEVEL%
```
Expected, among the lines: `PLAN: workers 8: not placed: spread is off`; `APPLIED:` with eight workers each
`NOT PLACED (as planned)`, observed `0xFFFFFF (0-23)` before and after importing NumPy; `TASKS: given out now.`;
`RESULT: COMPLETE`; `ended:` every worker `exit 0`; `tasks given out 32, done 32 of 32`; `SAMPLES: 64; outside the
worker's expected processors 0; ...`; `EXIT 0`.

**Checkpoint: go on to step 3 only if** step 2 printed `RESULT: COMPLETE` and `EXIT 0`, printed no `ATTENTION` line,
and the temperatures looked normal. Otherwise stop and send me what you have; you may also simply decide not to go on.

**3. S with spread auto (your decision, after the checkpoint).**
```
python -I -B worker_spreading_probe.py run --workers 8 --spread auto --tasks 32 --ceiling 60 --task-limit 20 --label S_auto --out S_auto.json
echo EXIT %ERRORLEVEL%
```
Expected, among the lines: `PLAN: workers 8: per cache group 2 2 2 2; by die: no credible die records; every cache
group has the same count`; `APPLIED:` with eight workers each `VERIFIED`, planned and observed (before and after
importing NumPy) the same mask, in this order: workers 0 and 4 `0x00003F (0-5)`, workers 1 and 5 `0x03F000 (12-17)`,
workers 2 and 6 `0x000FC0 (6-11)`, workers 3 and 7 `0xFC0000 (18-23)`; `RESULT: COMPLETE`; every worker `exit 0`;
`tasks given out 32, done 32 of 32`; `SAMPLES: 64; outside the worker's expected processors 0; ...`; `EXIT 0`.

**4. Compare: only if steps 2 and 3 both printed `RESULT: COMPLETE`.**
```
python -I -B worker_spreading_probe.py compare S_off.json S_auto.json
echo EXIT %ERRORLEVEL%
```
Expected: `runs: 'S_off' (workers 8, spread off) and 'S_auto' (workers 8, spread auto)`; `tasks compared 32;
different 0`; two equal aggregates; `SAME`; `EXIT 0`.

## Sending it back

The whole window's text (from step 1 on) and whichever of `S_off.json` and `S_auto.json` exist, attached to the
Claude web chat, with anything you noticed in the temperatures or the processor graphs. Run nothing again, and keep
the folder until the reviewer has seen the evidence.
