# The worker-spreading probe v0.4: the short core-mode smoke runs (S_core) on both PCs: the owner's own commands

**From:** the Claude web chat (on Opus). **For:** the reviewer's review (turn 26 asked for these), then the owner, who
runs them himself **only after his separate GO for each PC**. As before: a plain Command Prompt window opened only for
this (no VS Code, no Claude Code), the per-user CPython 3.15 on the PATH, one command at a time, Ctrl+C in that window
to stop, 90 C or earlier STOP, never end processes in Task Manager. Each run takes a few seconds.

**What S_core is.** Probe v0.4 (SHA-256 below) with `--spread core`: on the 3900X its 8 workers each get one
physical core of their own (2 per CCX); on the i5 nothing is placed (one cache group). It proves on Windows that the
core masks are set, read back and kept, that every check holds, and that the answers equal v0.3's S runs task by task
(I compare the digests offline: `compare` rightly refuses records of a different program version, and is not
weakened). Not a result of the project.

## 3900X (first; its own GO)

Before: `git pull --ff-only` in the repository; nothing of the project running; HWMonitor and Task Manager's
per-logical-processor graphs open (nothing to measure: a few seconds).

**1. A new folder, the v0.4 probe as reviewed, and the Python.**
```
mkdir D:\DELETE_ME\probe_3900X_C
cd /d D:\DELETE_ME\probe_3900X_C
copy "E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\exchange\CLAUDE_WEB_TOOLS\worker_spreading\worker_spreading_probe.py" .
certutil -hashfile worker_spreading_probe.py SHA256
where python
python -I -B -c "import sys, struct, importlib.metadata as m; print(sys.executable); print(sys.version); print(struct.calcsize('P') * 8, 'bit'); print('numpy', m.version('numpy'), 'threadpoolctl', m.version('threadpoolctl'))"
dir S_core*.json
```
Expected: `mkdir` silent (if the folder exists: stop and tell me); `1 file(s) copied.`; the hash
`cf6a37b379d4e045df942f671d186d5e6b9da44de6fc4a93f9360738d94bbf57`; Python315 first; `3.15.2 ...`, `64 bit`, `numpy
2.5.5 threadpoolctl 3.8.0`; `File Not Found`. Anything
else: stop and tell me.

**2. S_core: 8 workers, 32 tasks, one physical core each.**
```
python -I -B worker_spreading_probe.py run --workers 8 --spread core --tasks 32 --ceiling 60 --task-limit 20 --label S_core --out S_core.json
echo EXIT %ERRORLEVEL%
```
Expected, among the lines: the first line `worker_spreading_probe v0.4 (6 December 2026); run S_core`;
`PLAN: workers 8: one per physical core; cores 0 6 3 9 1 7 4 10; per cache group 2 2 2 2; by die: no credible die
records; every cache group has the same count`; `APPLIED:` with eight workers each `VERIFIED`, planned and observed
(before and after importing NumPy) the same mask, in this order: worker 0 `0x000003 (0-1)`, worker 1
`0x003000 (12-13)`, worker 2 `0x0000C0 (6-7)`, worker 3 `0x0C0000 (18-19)`, worker 4 `0x00000C (2-3)`, worker 5
`0x00C000 (14-15)`, worker 6 `0x000300 (8-9)`, worker 7 `0x300000 (20-21)`; no `ATTENTION` line; `RESULT: COMPLETE`;
every worker `exit 0`; `tasks given out 32, done 32 of 32` with the aggregate `62ae783e...ade0` (the same as v0.3's
S on this PC); `SAMPLES: 64; outside the worker's expected processors 0`; `EXIT 0`. Anything else: stop and send me
what you have; run nothing again.

Send back: the window's text and `S_core.json`. Keep the folder.

## i5 (second; its own GO)

Before: the v0.4 probe copied to the i5 (USB stick, or GitHub's "Download raw file"), the package temperature
watched as a precaution.

**1. A new folder, the v0.4 probe as reviewed, and the Python.**
```
mkdir D:\DELETE_ME_probe_i5_C
cd /d D:\DELETE_ME_probe_i5_C
```
Copy `worker_spreading_probe.py` (v0.4) into that folder, then:
```
certutil -hashfile worker_spreading_probe.py SHA256
where python
python -I -B -c "import sys, struct, importlib.metadata as m; print(sys.executable); print(sys.version); print(struct.calcsize('P') * 8, 'bit'); print('numpy', m.version('numpy'), 'threadpoolctl', m.version('threadpoolctl'))"
dir S_core*.json
```
Expected: the hash `cf6a37b379d4e045df942f671d186d5e6b9da44de6fc4a93f9360738d94bbf57`; Python315 first; `3.15.2 ...`,
`64 bit`, `numpy 2.5.5 threadpoolctl 3.8.0`;
`File Not Found`. Anything else: stop and tell me.

**2. S_core: 4 workers, 16 tasks (nothing placed on this PC).**
```
python -I -B worker_spreading_probe.py run --workers 4 --spread core --tasks 16 --ceiling 60 --task-limit 20 --label S_core_i5 --out S_core_i5.json
echo EXIT %ERRORLEVEL%
```
Expected: the first line naming v0.4; `PLAN: workers 4: not placed: 1 cache group with processors this program may
use`; four workers `NOT PLACED (as planned)` with `0x00000F (0-3)` observed before and after importing NumPy (no set
call); no `ATTENTION`; `RESULT: COMPLETE`; every worker `exit 0`; `tasks given out 16, done 16 of 16` with the
aggregate `2f0e6242...bd4` (as v0.3's S on this PC); `SAMPLES: 32; outside the worker's expected processors 0`;
`EXIT 0`. Anything else: stop and send me what you have.

Send back: the window's text and `S_core_i5.json`. Keep the folder.

## Afterwards (Claude, offline)

Every task digest of `S_core.json` compared with v0.3's `S_off_3900X.json` (tasks 0 to 31) and of `S_core_i5.json`
with `S_off_i5.json` (tasks 0 to 15); every identity, readback, final report, exit code, thread report and sample
checked; the evidence committed for the reviewer. C8 only after that review and the owner's separate GO.
