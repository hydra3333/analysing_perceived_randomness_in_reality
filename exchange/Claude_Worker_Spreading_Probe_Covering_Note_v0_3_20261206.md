# The worker-spreading probe v0.3: covering note for the reviewer's focused confirmation

**From:** the Claude web chat, **written on Opus** (extra care, as before). **For:** the reviewer's focused confirmation
of R10-B01, B02 and C01, and its review of the P commands. **Files** (`exchange/CLAUDE_WEB_TOOLS/worker_spreading/`,
CRLF, ASCII):
- `worker_spreading_probe.py` v0.3, 1921 lines, SHA-256
  `049d4f4e154089fac0f3587eccbd67aa1c77b64645eea7e6da66642be04dd400` (git blob `f21419021e16...4434727`);
- `worker_spreading_probe_tests.py`, 646 lines, SHA-256
  `d67f36ea4079c7be315110910361983c65a11ccdbe655a2931a2d24e891e46a7`;
- `worker_spreading_probe_v0_3_offline_evidence_20261206.txt`: 24 of 24 cases (Linux, Python 3.13.18, 2 processors).

The focused diff is this commit's diff of the probe (v0.2 to v0.3); nothing else in it changed. The approach, the
parser, the planner, the work and the placement steps are v0.2's, untouched.

## R10-B01: the ending survives failed reporting; identity faults stay unproved

- `say` passes over a failure to print (`OSError`, `ValueError`): no failure of reporting can cut the ending short.
- `run`: the body sits in `try / except ... / finally: end_safely(...)`; `end_safely` wraps `end_workers` and, if it
  ever raised, counts every started worker not proved gone. The reporting after the ending sits in an outer
  `try / except / finally`: a fault there gives `RESULT: FAILED (reporting failed after the workers were dealt
  with ...)`, and the `finally` leaves with `os._exit(6)` whenever any worker is not proved gone.
- A worker whose start raised after its process was launched counts as started (`process.pid is not None`), so it
  is asked to stop and waited for like the others.
- An identity mismatch sets `identity_fault`; that worker is never forced and never counted as proved gone: the
  line says its recorded process exited (or is still running), "but that it was the worker is NOT PROVED"; the run
  is UNPROVED END. No reopening by process ID.
- Evidence: `output_fails` (the output breaks, then a worker dies: exit 3, the record FAILED with the worker's exit
  code 7, both workers ended and gone, no traceback); `identity_fault` (now exit 6 UNPROVED END, never forced, both
  recorded processes asked, exit 0); `start_raises_after_launch` (worker 1 recorded as started, asked, exit 0, gone).

## R10-B02: owner STOP, grounds for force, collective bounds

- The owner's Ctrl+C and the ceiling are checked before every `go` and every task sent, not once a sweep.
- `end_workers(workers, owner, basis)`: basis `owner stop`, `worker failure`, `program fault` or `ordinary`. The grace
  is STOP_LIMIT (30 s) normally and **OWNER_STOP_GRACE (5 s)** once the owner has asked, including a Ctrl+C that comes
  during the ending (the grace is recomputed every poll). Then every worker still alive whose identity was proved is
  ended through its own handle **at once** (no serial waits), only on grounds: the owner stopped the run, a worker
  failed, or (basis `ordinary`: finished, ceiling, placement or known answer, identity) the worker itself did not stop
  within the grace, which is a worker failure. `program fault`: never forced unless the owner then stops it. **One
  collective END_LIMIT (15 s)** for all of them. Each forced worker's record says why (`forced_because`); the record
  names the run's `ending_basis`. Worst case on an owner stop: 5 s + 15 s after the stop is seen, whatever the count.
- Header section 6 now says the polls can overrun a limit by up to POLL (0.25 s), and that bounded waits do not make
  a blocked pipe call interruptible.
- Evidence: `owner_stop_slow` (both workers in 600 s tasks, Ctrl+C at 3 s: no further task, both forced at once,
  "the owner stopped the run", probe ended at 8.3 s, all gone); `owner_stop_slow_ending` (a worker ignoring stop with
  a 20 s grace: the owner's Ctrl+C during the ending cut it to 5 s and forced it, ended at 6.6 s); `worker_hang`
  ("a worker failed"); `terminate_fails` (exit 6, left at 8.4 s without waiting). Only 2 processors here, so 2
  workers: the collective wait does not depend on the count.

## R10-C01: small guards

- `topology`: an untrusted layout or masks gives "not placed: the layout or the masks are not trusted (a run would
  refuse)" for every count.
- `compare` (`load_run`): `arguments` must be a dict with `tasks` an integer of at least 1, `workers` and `spread`;
  digest keys exactly "0" to "T-1"; every digest 64 hexadecimal characters; then the aggregate recomputed. Evidence:
  `normal` adds four damaged records (a bad key, a short digest, zero tasks, no arguments): each NOT COMPARABLE,
  no traceback.
- Final proof also needs each final report's CPU time (a number, not negative) and libraries (list or text); on
  Windows every task must carry its two well-formed samples, else FAILED. Selftest: two new final and sample checks.

## The P commands (for review now; no run without the owner's GO)

- **3900X:** `CLAUDE_CODE_WORKING_FOLDER_TREE/inbox/TASK_T040.md`: the rulebook and the probe's blob checked, the
  scratch check, then the one `topology` command in `D:\DELETE_ME\a_p_r_i_r\T040` with DEV's interpreter `-I -B`,
  the record copied into the report. Its RESULT and exit code are reported, not judged: an untrusted layout is a
  diagnosis, not a STOP.
- **i5-4670 (the owner himself):** `exchange/Claude_Worker_Spreading_P_Commands_i5_v0_1_20261206.md`.

S, A and B stay on HOLD; their task file follows the confirmation and P's evidence.
