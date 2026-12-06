# The worker-spreading probe v0.4: C12 on the 3900X (twelve workers, one per physical core): the owner's own commands

**From:** the Claude web chat (on Opus). **For:** the reviewer's review, then the owner, who runs it himself **only
after his GO**. Exactly as A and B: a plain Command Prompt window, the per-user CPython 3.15 on the PATH, the v0.4
probe already copied and hashed in `D:\DELETE_ME\probe_3900X_C` (checked again), one command at a time, Ctrl+C in
that window to stop, **90 C or earlier on any processor sensor**, never end processes in Task Manager.

**What C12 is.** The owner's request (14:35, entry 746). The same 2,800 invented tasks, **12 workers**, `--spread core`:
one worker on every physical core (per CCX 3 3 3 3, so 6 and 6 by CCD whatever the pairing). **No core is left free**:
Windows, the parent, HWMonitor and anything else then share cores with workers, so expect the most heat of all the
runs (about 12 busy cores at roughly 5 to 6.5 W each, against C8's 8). Ceiling 300 s, task limit 20 s. About 2 minutes
at 0.52 s a task (perhaps longer if background work shares the cores). Not a result of the project. **Only after the
reviewer's review, the owner's separate GO, C10 first, and at least 5 minutes' rest after C10.** Watch both CCDs
closely: **90 C or earlier, Ctrl+C**.

**Measures (as C8 and C10; compared with C8 and C10):** HWMonitor
reset just before: the hottest CCD peak (the
primary measure, either CCD), CCD #0 and CCD #1 peaks and their difference, Package and Cores (Max) peaks; elapsed and
median task time for the same work; samples per core from the record. **C8 is acceptable** if COMPLETE with every
check, no ATTENTION and no thermal concern, its hottest CCD peak not materially above B's 81.8 C (a degree or two),
and its elapsed not materially worse than B's 235.2 s (C8's gate, met: turn 31). For C10 against C8: elapsed for
the same work, the hottest CCD peak and the plateau (the HWMonitor log), the CCD difference and Package; the owner
chooses 8 or 10 on sustainable throughput, peak temperatures and balance (entry 735). One run: indicative.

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
dir C12*.json
```
Expected: the hash `cf6a37b379d4e045df942f671d186d5e6b9da44de6fc4a93f9360738d94bbf57`; Python315 first; `3.15.2 ...`,
`64 bit`, `numpy 2.5.5 threadpoolctl 3.8.0`; `File Not Found`. Anything else: stop and tell me.

**2. C12, about 2 minutes.** Reset HWMonitor's Min/Max (View, Clear Min/Max) and start its logging (F5) just
before pressing Enter; stop the logging about 30 s after `EXIT`; **the screenshot as soon as it ends**.
```
python -I -B worker_spreading_probe.py run --workers 12 --spread core --tasks 2800 --ceiling 300 --task-limit 20 --label C12_core --out C12_core.json
echo EXIT %ERRORLEVEL%
```
Expected: `PLAN: workers 12: one per physical core; cores 0 6 3 9 1 7 4 10 2 8 5 11; per cache group 3 3 3 3; by die:
no credible die records; every cache group has the same count`; twelve `VERIFIED`: workers 0 to 9 as in C10, worker
10 `0x000C00 (10-11)`, worker 11 `0xC00000 (22-23)`; no
`ATTENTION`; `RESULT: COMPLETE`; every worker `exit 0`; `tasks given out 2800, done 2800 of 2800` with the aggregate
`dc55afe2...5e22` (the same as A and B); `SAMPLES: 5600; outside the worker's expected processors 0`; `EXIT 0`.
Anything else, or a STOP: keep what there is, run nothing further, send it to me.

## Sending it back

The window's text, `C12_core.json` (keep a copy), the HWMonitor log (CSV) and the end screenshot. Keep the folder. I
compare every digest with A's and C8's records, and the measures with C8 and C10, for the reviewer.
