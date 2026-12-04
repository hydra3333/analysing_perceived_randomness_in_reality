# Slice S2: the methods' forecasts on the job's workers (Part A), with method timing and the lock rule

**From:** the Claude web chat. **For:** the reviewer's review of S2, then the project owner.
**Design:** `doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md` (RAT-140) sections 1.7, 2.1 to 2.7, 6.2 to
6.5; the timing as entry 665 and the reviewer's qualifications; the reviewer's S1-R03 (own and inherited locks).
**Code:** commit `ff221d3` (decision log entry 673),
with the window taken out by the commit of entry 674. Built in the cloud only; the Windows
timings at 1, 2 and 4 workers (design 8.3) come later, on the owner's word.

## What changed, file by file

| File | Change |
|---|---|
| `src/research/forecast_engine.py` | `forecast_task(variant, target, token)`: the one function a worker runs for a forecast (and the job itself runs at one worker). It takes the game's results from what the job shared under the token, loads the method once per process, works out the method's fingerprint from the files it found, times the `compute_target` call alone with `perf_counter`, and returns `answer`, `raised` (the method's ordinary failure, with its traceback text) or `not loaded`. `compute_target` is unchanged. |
| `src/research/research_job.py` | `ForecastFeed`: the game's forecast tasks, made lazily in the serial order (draw by draw, then `job.in_scope` order), handed out at most 4 x workers ahead; answers used one at a time inside `append_forecasts`, which keeps today's loop and its eligibility test on the live state. The parent loads each method first (`job.method_of`); a method it cannot load gets no task and fails at its first due draw, as today. Checks on each answer (2.4): the task ran; the worker loaded the method; the same fingerprint; the same game, family, variant and target; at more than one worker, the permitted-view digest the parent computes itself. `append_forecasts` and `append_scores` sync in a `finally` (2.6). The workers are started after the lock and settled infrastructure, used by every game, ended before the job log. Endings: pool-fatal (exit 3: job-log line, no backup, lock released); the owner's Ctrl+C (exit 4: no line, no backup, lock released, a plain last line instead of a traceback); a worker not proved gone (exit 5: no line, no backup, **lock kept**). Timing: said at the end of each game and logged (below). |
| `src/research/tree_lock.py` | `EXIT_LOCK_KEPT = 5`; `FileLock` leaves its file when `WorkersNotGone` leaves its block, or after `keep()`; `HeldLock.keep()` does nothing (a held lock is always left). |
| `src/research/work_pool.py` | **Unchanged**: byte for byte the version qualified on Windows (`37ccd52`). |
| `deploy/install_tools.py`, `deploy/tree_tools.py` | Install and Copy_From_PROD: if the destination's job ends with `EXIT_LOCK_KEPT`, the command keeps its own lock on that tree (`keep()`) and says so. |
| `tests/research_fixtures.py` | Invented trees' settings name `workers = 1` (the reference path) unless a test asks for more (`with_workers`). Every existing test therefore runs the reference path unchanged. |
| `tests/test_research_job_workers.py` (new), `tests/test_research_install.py`, `tests/test_research_tree_moves.py` | The tests below. |

## The lock rule (S1-R03), as built

- **The job's own lock:** `WorkersNotGone` is raised only after every other worker is dealt with and leaves the
  `with Workers` block, then `run_locked` (re-raised past the pool-fatal handler), then `tree_lock`'s `FileLock`,
  which leaves the file, then `run`, which says so and returns 5. No job-log line and no backup on that path; no
  handler catches `PoolFatal` as an ordinary failure (it is a `BaseException`; the game scopes catch `Exception`).
- **An install's or a copy's lock** on the destination: the job there runs under `HeldLock`, which never removes
  the file; its exit code 5 makes the command call `keep()` on its own lock for that tree before its block ends. The
  other trees' locks of that command are released as usual (the workers belong to the destination's job).
- **A pool-fatal ending** proves every worker gone (S1) before the job-log line; the lock is then released.

## Method timing (entry 665, the reviewer's qualifications)

Each `compute_target` call is timed where it runs (compute, readout, verify; failed calls included; transfer,
queue and publication excluded). Per game and method: forecasts, total, mean and longest; the five slowest are said
at the end of the game's forecasts, with calculations made ahead and dropped counted apart. The line says plainly
that the sums are over the calls where they ran, not the job's elapsed time. The job log gets `workers` and
`method_seconds` per game and method. Nothing is in any list line, digest, series or report; the comparison tool
compares science files only. In-flight progress keeps "since handed out". No method or template change.

## Proof in the cloud (2 processors)

- `test_research_job_workers` (13 tests): **one worker against two** (and four where the PC allows; the cloud has
  two processors, so four is proved on Windows): ten toy methods (more than the bound of two workers) with every
  planted behaviour (a crash, declared failures, too little history, a verify that disagrees, a bad output,
  scaled, reversed and rotated orders), through a fill, a catch-up after new results, and a job that writes
  nothing: every file under `results/research` byte for byte, the same exit codes, the same said
  lines (timings and progress aside) and the same job-log lines (times, timings and versions aside). A
  method the job cannot load fails as it does at one worker.
- **Pool-fatal endings**, each with exit 3, a job-log line "stopped: the worker processes failed (pool-fatal)", no
  backup and the lock released: a worker that dies at a target (the next job completes it, and every list's
  contents equal a reference tree's); a method only a worker cannot load; an answer from other draws (the view
  digest); a worker given no results (the snapshot); other method files (the fingerprint).
- **The owner's Ctrl+C** in the middle of the forecasts: exit 4, no job-log line, no backup, the lock released;
  the next job completes it.
- **An ordinary fault in one game** (a parent-side error): that game stops as today, the workers carry on into
  the next game, which finishes.
- **The lock kept:** a planted `WorkersNotGone` keeps the job's lock (exit 5, no job-log line, no backup); an
  install and a copy whose destination's job ends with 5 keep their lock on that tree and release the others;
  `FileLock.keep()`.
- Whole DEV suite: entry 673 (all existing tests run the reference path, unchanged).

## Deliberate choices for the reviewer's eye

1. **The view-digest check runs only at more than one worker.** At one worker the parent computed the answer itself
   from its own snapshot, so the check would compare a value with itself; leaving it out keeps the reference path's
   speed. The other checks run at every count.
2. **A failed method's traceback text** is now the one captured where `forecast_task` ran (the same frames at every
   count), not the parent's own `format_exc`; the warning lines are word for word today's.
3. **Ctrl+C** now ends the job with a plain last line and exit 4 instead of Python's traceback (design 6.3).
4. **The job's exit codes** 3, 4 and 5 are new; the manual is S6's.
5. **No window of eight draws (the owner, entry 674).** The design's 1.7 also limited forecasts to eight draws
   ahead. The owner and the reviewer asked whether it was worth its complexity; it is not. The workers' own
   bound (four tasks a worker) already limits what is calculated ahead to at most 120 tasks at 30 workers, under
   two draws of 64 methods; work done ahead is lost only when a method fails part way, and then at most that
   bound; the files written are the same either way. It was built in the first commit of S2 (`ff221d3`, with an
   `ahead` addition to `Workers.run`) and taken out before this review: `work_pool.py` is back to the qualified
   version and the job has no window.

## Not in S2

OV-1 (S3), the fair laws (S4), the reports (S5), the file form and the manual (S6); the timings on Windows (8.3).
The engine's fingerprint changes with this slice, but nothing is installed until every slice has passed (7.4).

## How the process went (short)

The S1 work made this slice mostly plumbing. One real bug was caught by the tests before review: at one worker a
method that could not be loaded was looked for only after its task should have existed; the feed now checks for
a load failure each time it waits.
