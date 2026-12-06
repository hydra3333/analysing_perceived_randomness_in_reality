# The worker-spreading probe's A and B on the 3900X: the owner's own commands (proposal for review)

**From:** the Claude web chat (on Opus). **For:** the reviewer's review, then the owner, who runs these himself **only
after his GO**. As S: a plain Command Prompt window, the per-user CPython 3.15 on the PATH, the probe copy already in
`D:\DELETE_ME\probe_3900X_S` (its hash checked again), one command at a time, Ctrl+C in that window to stop.

**What A and B are.** The question of the whole investigation: at 8 workers, does spreading (2 per cache group) lower
the hottest CCD's temperature, compared with Windows' own placement, at no real cost in speed? **A** is spread `off`,
**B** spread `auto`; both do **the same 2,800 invented tasks** (owner, entry 719: about 3 minutes each; S's median
task time on this PC was 0.52 s, so about 182 s at 8 workers). Hard ceiling **300 s** (start-up and any slowdown
inside it; the program's own limit is 720 s), task limit 20 s. Only the 3900X: on the i5 nothing is ever placed, so A
and B there would be the same run twice. Not a result of the project.

**What is compared (stated before the runs).** From HWiNFO, reset just before each run: the **Max** of CCD #0,
CCD #1, Cores (Max) and Package, and the CCD #0 minus CCD #1 difference. From the records: elapsed time and the median
task time (throughput), and where the samples fell. One pair of runs on one afternoon: indicative, not a statistic.
Spreading would look worth having if B's CCD #0 peak is clearly lower (a few degrees or more) and B is not slower by
more than a few per cent; similar peaks mean it does not help this PC's heat at 8 workers, which is also an answer.

## Before you start

- Nothing of the project running; the room and the PC's fans as usual (fan on H, the external fan as for T039).
- HWiNFO (both CCDs) and Task Manager's per-logical-processor graphs open. **Stop at 90 C, or earlier if anything is
  unusual: Ctrl+C in that window** (the probe stops giving out tasks, waits 5 s, ends its own workers, reports
  `RESULT: STOPPED`). Do not end processes in Task Manager. On `NOT PROVED GONE` or `UNPROVED END`: run nothing else;
  look only for the process numbers on that run's `APPLIED` lines, and tell me.
- **Start each run from idle:** CCD #0 back near its idle reading (about 50 C or below in S's screenshots) after at
  least 5 minutes of rest.

## The commands (a new Command Prompt window; one at a time; read each result)

**1. The probe, the Python, and no old A or B files.**
```
cd /d D:\DELETE_ME\probe_3900X_S
certutil -hashfile worker_spreading_probe.py SHA256
where python
python -I -B -c "import sys, struct, importlib.metadata as m; print(sys.executable); print(sys.version); print(struct.calcsize('P') * 8, 'bit'); print('numpy', m.version('numpy'), 'threadpoolctl', m.version('threadpoolctl'))"
dir A_*.json B_*.json
```
Expected: the hash `049d4f4e154089fac0f3587eccbd67aa1c77b64645eea7e6da66642be04dd400`; Python315 first; `3.15.2 ...`,
`64 bit`, `numpy 2.5.5 threadpoolctl 3.8.0`; `File Not Found`. Anything else: stop and tell me.

**2. A: spread off, about 3 minutes.** Reset HWiNFO's Min/Max (the clock button) just before pressing Enter.
```
python -I -B worker_spreading_probe.py run --workers 8 --spread off --tasks 2800 --ceiling 300 --task-limit 20 --label A_off --out A_off.json
echo EXIT %ERRORLEVEL%
```
Expected: as S's step 2 (eight `NOT PLACED (as planned)`, `0xFFFFFF (0-23)`), then `RESULT: COMPLETE`, every worker
`exit 0`, `tasks given out 2800, done 2800 of 2800`, `SAMPLES: 5600; outside the worker's expected processors 0`,
elapsed about 180 to 200 s, `EXIT 0`. **As soon as it ends, take the HWiNFO screenshot** (the Max column).

**Checkpoint: go on only if** A printed `RESULT: COMPLETE` and `EXIT 0`, no `ATTENTION` line, and stayed below 90 C;
then rest at least 5 minutes, until CCD #0 is back near idle. You may also decide not to go on.

**3. B: spread auto, about 3 minutes (your decision, after the checkpoint).** Reset HWiNFO's Min/Max just before.
```
python -I -B worker_spreading_probe.py run --workers 8 --spread auto --tasks 2800 --ceiling 300 --task-limit 20 --label B_auto --out B_auto.json
echo EXIT %ERRORLEVEL%
```
Expected: as S's step 3 (eight `VERIFIED`, the masks in the same order: workers 0 and 4 `0x00003F`, 1 and 5
`0x03F000`, 2 and 6 `0x000FC0`, 3 and 7 `0xFC0000`), then `RESULT: COMPLETE`, every worker `exit 0`, `tasks given
out 2800, done 2800 of 2800`, `SAMPLES: 5600; outside the worker's expected processors 0`, `EXIT 0`. **As soon as it
ends, the HWiNFO screenshot.**

**4. Compare: only if A and B both printed `RESULT: COMPLETE`.**
```
python -I -B worker_spreading_probe.py compare A_off.json B_auto.json
echo EXIT %ERRORLEVEL%
```
Expected: `tasks compared 2800; different 0`; two equal aggregates; `SAME`; `EXIT 0`.

## Sending it back

The window's text, `A_off.json` and `B_auto.json` (each about 1 to 2 MB), the two HWiNFO screenshots, and the idle
CCD #0 reading at the start of each run. Run nothing again; keep the folder until the reviewer has seen it.
