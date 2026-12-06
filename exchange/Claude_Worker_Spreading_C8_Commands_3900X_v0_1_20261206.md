# The worker-spreading probe v0.4: C8 on the 3900X (one worker per physical core): the owner's own commands

**From:** the Claude web chat (on Opus). **For:** the reviewer's review, then the owner, who runs it himself **only
after his GO**. Exactly as A and B: a plain Command Prompt window, the per-user CPython 3.15 on the PATH, the v0.4
probe already copied and hashed in `D:\DELETE_ME\probe_3900X_C` (checked again), one command at a time, Ctrl+C in
that window to stop, **90 C or earlier on any processor sensor**, never end processes in Task Manager.

**What C8 is.** The same 2,800 invented tasks as A and B, 8 workers, `--spread core`: each worker on one physical core
of its own (cores 0 6 3 9 1 7 4 10: 2 per CCX, one core of each CCX free, 4 per CCD). Ceiling 300 s, task limit 20 s
(as A and B). About 3 minutes if the tasks keep S_core's 0.52 s. Not a result of the project.

**Measures, as stated before A and B (turns 19, 20, 23, 24):** HWMonitor reset just before: the hottest CCD peak (the
primary measure, either CCD), CCD #0 and CCD #1 peaks and their difference, Package and Cores (Max) peaks; elapsed and
median task time for the same work; samples per core from the record. **C8 is acceptable** if COMPLETE with every
check, no ATTENTION and no thermal concern, its hottest CCD peak not materially above B's 81.8 C (a degree or two),
and its elapsed not materially worse than B's 235.2 s. A borderline result is inconclusive: C10 is held and the owner
decides; a clearly inferior result favours B (CCX masks); either answers the question. One run: indicative.

## Before you start

- Nothing of the project running; fans as for A and B; HWMonitor (the same tool as A and B) and Task Manager's
  per-logical-processor graphs open.
- **Start from idle:** at least 5 minutes of rest; note (or screenshot) CCD #0, CCD #1 and Package as idle.

## The commands

**1. The probe, the Python, and no old C8 files.**
```
cd /d D:\DELETE_ME\probe_3900X_C
certutil -hashfile worker_spreading_probe.py SHA256
where python
python -I -B -c "import sys, struct, importlib.metadata as m; print(sys.executable); print(sys.version); print(struct.calcsize('P') * 8, 'bit'); print('numpy', m.version('numpy'), 'threadpoolctl', m.version('threadpoolctl'))"
dir C8*.json
```
Expected: the hash `cf6a37b379d4e045df942f671d186d5e6b9da44de6fc4a93f9360738d94bbf57`; Python315 first; `3.15.2 ...`,
`64 bit`, `numpy 2.5.5 threadpoolctl 3.8.0`; `File Not Found`. Anything else: stop and tell me.

**2. C8, about 3 minutes.** Reset HWMonitor's Min/Max (View, Clear Min/Max) just before pressing Enter; if
convenient, a screenshot at about 60 s and 120 s; **the screenshot as soon as it ends**.
```
python -I -B worker_spreading_probe.py run --workers 8 --spread core --tasks 2800 --ceiling 300 --task-limit 20 --label C8_core --out C8_core.json
echo EXIT %ERRORLEVEL%
```
Expected: `PLAN: workers 8: one per physical core; cores 0 6 3 9 1 7 4 10; per cache group 2 2 2 2; ...`; eight
`VERIFIED` with the same masks and order as S_core (worker 0 `0x000003 (0-1)` ... worker 7 `0x300000 (20-21)`); no
`ATTENTION`; `RESULT: COMPLETE`; every worker `exit 0`; `tasks given out 2800, done 2800 of 2800` with the aggregate
`dc55afe2...5e22` (the same as A and B); `SAMPLES: 5600; outside the worker's expected processors 0`; `EXIT 0`.
Anything else, or a STOP: keep what there is, run nothing further, send it to me.

## Sending it back

The window's text, `C8_core.json` (please keep a copy: B's was lost), the idle and end screenshots (and any in
between). Keep the folder. I compare every digest with A's record and B's printed aggregate, and the measures with A
and B, for the reviewer; C10 only after its verdict and the owner's separate GO.
