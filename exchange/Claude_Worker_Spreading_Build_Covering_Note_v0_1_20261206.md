# Worker spreading (RAT-154): the build, covering note (v0.1)

6 December 2026. Written by the Claude web chat **on Opus** (the owner's build GO, entry 761; Fable's allowance is out
until about 8 December, so **the reviewer is asked to be extra vigilant**). It covers the one cloud build slice of
`doc/Predictive_Randomness_Worker_Spreading_Specification_v0_4.md` section 8.2. **Nothing runs on the owner's PC on
this note**: the qualification task (section 8.3), TASK_T038 and the installs each need his separate GO.

## 1. What is in the commit

| File | What changed | RAT-154 |
|---|---|---|
| `src/research/processor_layout.py` (new) | the layout reader and checks, the per-core planner, the five Windows calls, `identity`, `place`, `Placed`, the start-line and APPLIED words, `announce`, `say_applied`, `flush_output` | 2, 4.1, 4.2, 4.3, 6 |
| `src/research/work_pool.py` | `Workers(placement=, record=, on_unproved=)`; `_place_all` after `_settle_all`; `_contradiction`; `Worker.suspect`; the suspect guarded in `_force_end` and `_release`; `_DeferredInterrupt.leave_quiet`; header | 4.2 |
| `src/research/tree_lock.py` | `FileLock.keep_now`, `HeldLock.keep_now`, `append_kept_mark` (the old HeldLock write, now shared), `Unproved` | 4.2 (R40-B01) |
| `src/research/settings.py` | `spread` read and refused; `spread_value`, `origins()`; `SPREAD_VALUES`, `SPREAD_DEFAULT`; header | 3 |
| `src/research/research_job.py` | the count read once; `announce` and `say_applied`; the plan, record and latch passed to `Workers`; `workers_placement` in the job log; `end_unproved`; the latch checked first in every ending, and by `write_job_log` and `back_up_after_the_job` | 4.2, 4.3 |
| `src/reporting/report_job.py` | the same start lines (console only), the latch, `end_unproved` | 4.2, 4.3 |
| `ENVIRONMENT.example.ini` | the `workers` and `spread` comments of section 6, word for word with the 3900X and i5 recommendations | 6 |
| `OPERATIONS_MANUAL.md` | "Worker processes": no rebuild for a count; the `spread` bullet; the start lines; the recommended counts; the rare exit 5 ("ask Claude first"); the results bullet. **The owner's words to ratify** (then INFRA) | 5, 6 |
| `cpu_topology_tester/` (new, DEV only) | the probe v0.4 and its tests, baseline, maker (archival), CSV summary, each with its reviewed bytes; `README.md` | 6.1 |
| `tests/test_research_processor_layout.py` (new, 26) | the parser, the plan, placing one worker, the words, the setting, the latch | 7 |
| `tests/test_research_worker_placement.py` (new, 21, 2 Windows-only) | the step with real workers; the suspect ending; both jobs; the seams; Windows placement | 7 |
| `tests/processor_layout_frozen_plans.json` (new) | the frozen probe v0.4's plans: 16 fixtures, 226 plans | 7 |
| `tests/test_research_job_workers.py`, `_report_workers.py` | the equality tests leave out the start lines and the log key, which differ by worker count (section 5: the console and the log's operational fields are not compared) | 5 |

Outside DEV: `exchange/CLAUDE_WEB_TOOLS/worker_spreading_build/make_frozen_core_plans.py` (runs the frozen probe,
SHA checked, to make the table) and `planted_faults.py` with its output.

## 2. Where each rule is

- **The layout and its checks (2.1):** `parse_layout`, `read_processor_record`, `read_cache_record`, `check_layout`,
  `check_covering`, `mask_problems`: the probe's code, unchanged in logic; `read_layout` joins the masks' problems.
- **Nothing placed (2.2):** `plan`'s first lines, in the probe's order, plus the usable-count check (mask count against
  `os.process_cpu_count`); `plan_for` reads no layout for `off` or one worker.
- **The deal (2.3):** `plan` and `assign_cores`, the probe's `core` path exactly; counts and die counts recomputed from
  the masks; the words corrected (T26-C01): "N workers on M physical cores", "shared: core k by j".
- **The step (4.2):** `Workers.__enter__` calls `_place_all` after `_settle_all`, inside the same `try`. Each worker
  is dealt with under `_DeferredInterrupt() as guard`: `processor_layout.identity` (a failed `GetProcessId` is NOT
  PLACED; a different number returns False with `handle_pid` set), then `_contradiction` (guard told to leave Ctrl+C
  off; `worker.suspect` set; `on_unproved` called, a failure of it said and never allowed to divert; `PoolFatal`
  raised), else `processor_layout.place` (masks read; the plan within the worker's and the job's masks or nothing
  set; set; read back; the verdict). Only `OSError` and `ctypes.ArgumentError` are caught, at the calls
  (`calls.errors`); a program fault leaves by `__enter__`'s existing ordinary path (natural ending).
- **The narrow ending (4.2):** `_force_end`: `and not worker.suspect` before `is_alive`/`terminate`; its pipe is
  closed with the others. `_release`: a suspect is kept before `join` (no `join`, exit-code read or `close`);
  `WorkersNotGone`'s words name it with the three IDs.
- **The latch (R40-B01):** `tree_lock.Unproved.latch` sets the words, then `lock.keep_now()`: `FileLock` sets `kept`
  first, then `append_kept_mark` (CRLF, flush, fsync; returns the words of a failure, raises nothing else);
  `HeldLock` marks at once. `FileLock.__exit__` already keeps a kept or marked file whatever exception leaves. Both
  jobs make `unproved` before taking the lock and set `unproved.lock` inside it; every ending clause of `run` and
  `run_reports` (`WorkersNotGone`, `KeyboardInterrupt`, a new `except BaseException`, and the return after the block)
  checks `unproved.words` first and returns `end_unproved` (exit 5; flushed; let go if it cannot be said);
  `run_locked`'s and `run_reports`' `PoolFatal` clauses turn a latched `PoolFatal` into `WorkersNotGone`;
  `write_job_log` and `back_up_after_the_job` do nothing when latched.
- **One implementation choice, the reviewer's own suggestion (turn 40, "hold deferral/ignore for this exceptional
  path"):** after a contradiction, `_DeferredInterrupt.__exit__` leaves Ctrl+C ignored (SIG_IGN) in the main thread
  for the rest of that process, and `_force_end` restores that same SIG_IGN, so no later interrupt can arrive between
  the latch and the lock at all. The latch is still checked everywhere as above, so a synthetic interrupt (or one in
  another thread) changes only which exception travels. A normal run's signal handling is unchanged.
- **The start lines (4.3):** `processor_layout.announce` (WORKERS, AVAILABLE, REQUESTED, flushed) before `Workers`;
  `say_applied` inside the block before the first message; on a start that failed part way, `say_applied(..., False)`
  in the `PoolFatal` clause ("the start did not complete"), and the research job's exit-3 log keeps the record with
  `complete: false` and NOT REACHED entries.
- **The installing caller (R40 checkpoint):** `deploy/install_tools.py` line 300 and `deploy/tree_tools.py` line 220
  keep their own lock (`keep()`) when the job's code is `EXIT_LOCK_KEPT`, so an inherited lock whose mark could not be
  written is still kept by the caller (traced, not changed).

## 3. Evidence (the cloud: Linux, Python 3.15.0b4, 2 processors)

- **The new tests:** `test_research_processor_layout` 26 OK; `test_research_worker_placement` 21 run, 19 OK and the 2
  Windows-only skipped (as expected off Windows; the qualification task requires them run).
- **The frozen probe:** every one of 226 plans (16 fixtures: the two real buffers, the probe's built ones, an
  "unequal dies" and an "interleaved dies" fixture, and the new three-processor-core one) equals probe v0.4's `core`
  plan in placed, masks, per-group and per-die counts; the readings of every buffer equal the probe's.
- **Planted faults:** 27 of 27 caught
  (`exchange/CLAUDE_WEB_TOOLS/worker_spreading_build/planted_faults_output_20261206.txt`): the parser (4), the
  planner (7), placing one worker (3), the step (3), the suspect ending (2), the latch in the lock and the jobs (7),
  the setting (1). One was first MISSED (far-apart ties within a credible die): no fixture had a die whose cache
  groups' far-apart order differs from their numbering; the "interleaved dies" fixture was added and it is now
  caught.
- **The suite:** the whole DEV suite, **1195 tests OK, 2 skipped** (the two Windows-only placement tests), 776.8 s
  in the cloud (1148 before this build, plus 26 and 21 new).
- **Fingerprints after the build** (DEV as committed): engine `c71b888129ab`, reporting `078bf8d766ec`, updater
  `69f204cea1c2` (unchanged), launchers `d509ec38322b`.
- **The probe kept:** the five files' SHA-256 equal the reviewed ones (`README.md` lists them); its own 27 offline cases
  pass from the new folder.
- **pyflakes:** clean on every changed and new file, except the pre-existing `reporting.workbook imported but unused`
  in `report_job.py` (there before this build; left as it is).

## 4. For the reviewer's attention

- The suspect test plants a made-up process ID for one of the test's own workers and wraps that worker's process
  object so that any call through it fails the test; after the assertions the test unwraps it and joins it (it has
  ended by itself on its closed pipe, exit code 2).
- The seams are tested in the research job (before the clean-up, synthetic; after the clean-up, a real SIGINT and a
  synthetic one; between the pool and the lock, a real SIGINT and a synthetic one) and in the reports job (after the
  clean-up). The "before the clean-up" case leaves the other worker unended (the clean-up never ran): the lock is
  kept and the exit code is 5, and the test then ends its own worker.
- `work_pool.py`'s header said "What uses it: Nothing yet": corrected to the two jobs and the tests.
- The engine's fingerprint moves (`settings.py`, `work_pool.py`, `tree_lock.py`, `research_job.py`, the new module);
  so does the reporting part's (`report_job.py`) and the launchers' (the manual is a root file;
  `ENVIRONMENT.example.ini`
is not one: it stays in DEV, as before).
- The manual's words are new: the owner ratifies them (then INFRA), as before.

## 5. Next

The reviewer's reading of this commit; corrections if any; FINAL PASS. Then the qualification task (section 8.3) is
written for the reviewer, then the owner's GO.
