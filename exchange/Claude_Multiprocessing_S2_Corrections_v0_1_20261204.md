# Slice S2 corrections for the focused recheck (S2-C01 to S2-C04; C05 kept)

**From:** the Claude web chat. **For:** the reviewer's focused recheck, then the project owner.
**Answers:** `exchange/ChatGPT_Multiprocessing_S2_Review_v0_1_20261204.md` (commit `d5b3e06`, CONDITIONAL PASS).
**Code:** `src/research/forecast_engine.py`, `src/research/research_job.py`, `src/research/tree_lock.py`,
`tests/test_research_job_workers.py`, in the commit that carries this note (decision log entry 675).
**`work_pool.py` is untouched** (still blob `4da129c2`, the Windows-qualified version). All findings accepted.

## S2-C01 Application replies classified and checked

- **The reply names itself.** `forecast_task` returns `schema` (1), `identity`, `target` and `token` with every kind,
  so the design's 1.6 contract is met as follows: the task number is work_pool's (checked there); the phase is the
  task's function; game, results version and digest are in the token (`forecast_engine.snapshot_token`); schema,
  method and target are in the reply.
- **The snapshot is checked once per process** (`check_snapshot`): what was shared under the token must be a
  `ResultsOnFile` whose game, version and digest the token names, and whose bytes have that digest. A missing or
  wrong snapshot raises inside the task, before any calculation, so it can only reach the job as a task that could
  not run: PoolFatal. A method's own exception is caught only around `compute_target` itself.
- **`ForecastFeed.check_reply`** runs before anything of a reply is used or written, at every worker count:
  the task ran; the value is a dict of this schema and a known kind; same method, an exact-int target equal to the
  draw, the same token; `not loaded` is PoolFatal; the same fingerprint; a finite non-negative time; a `raised`
  reply has text error and trace; an answer's content is a dict with this game, family, variant and target, the
  configuration `{'variant_fingerprint': <the job's>}`, and either FORECAST with its barrels or NO_FORECAST with
  one of its two reasons; `detail` is None or text; and, at more than one worker, the view digest the parent
  computes. A dropped reply's science is not examined (only its time, if well formed, is counted).
- **The timing of a failed call** is taken before the traceback is formatted.
- **Tests:** eight planted replies (not a dict; unknown kind; another target; another configuration; an unknown
  status; a time that is not a number; a `raised` reply for another snapshot; a badly formed `raised` reply), each
  at one and at two workers: exit 3, no backup, no line written. A planted task that is the real one writes as
  usual (the seam itself is sound). Results shared with another version: exit 3 (SnapshotRefused).
  The seam is `ForecastFeed.TASK`, a class constant only the tests change.

## S2-C02 Interrupted writing, and stops kept

- A list is added to the loop's `touched` **before** its line is appended (after the header and the torn-tail
  cut), in both loops.
- `sync_touched` tries every list. While a stop is on its way (Ctrl+C, PoolFatal, WorkersNotGone, a fault), a
  failing sync is said for that list ("its last lines may not be on the disk yet ... the next job reads the file as
  it is and completes it") and the original stop goes on unchanged; with no stop on its way, the first failure is
  raised as before (an ordinary fault of the game).
- **Tests:** a stop right after a forecast's bytes and right after a score's bytes, at one and two workers: that
  list is synced, exit 4, and the next job completes it. A sync that fails while the owner's stop or a worker's
  death is on its way: exit 4 and exit 3 respectively, no backup, and the failure said.

## S2-C03 The lock kept whatever is said

- **A job under an install's or a copy's lock** (`HeldLock`) writes `KEPT_MARK` into the lock file, flushed and
  synced, the moment `WorkersNotGone` leaves its block: before `run` says anything. The command's own `FileLock`
  keeps any lock file that holds the mark, whatever the job's exit code turns out to be; `keep()` on exit 5
  remains as a second path. A held lock with the mark can no longer be validated by `HeldLock` (its last words
  change), which is right: nothing should start under it.
- **`run`** says the lock-kept line inside a guard that swallows any failure, then returns 5; nothing can turn it
  into another code. `research_command.py` passes `run`'s code to `sys.exit`, and `tree_parts.run_job_of` returns
  the child's exit code from its wait; both read, no change needed.
- **Test:** a job run under an install's `FileLock` (`under_lock`), with an unproved worker end and an output
  that fails exactly on the lock-kept line: exit 5, the mark in the file, and the install's lock still there after
  its block. The real child process and launcher path stays in the Windows proof before installation, as C05 says.

## S2-C04 Honest timing and endings

- The line says **calculations** (forecasts, NO_FORECASTs and failures), not forecasts; the job log's per-method
  key is `calculations`.
- Dropped work is labelled **"seen not to be used: at least N"**, a lower bound (answers the workers made that
  never reached the job are not counted), and is logged apart as `dropped_seen` per game.
- **A stop after the games' work** (during the job log line, the backup or the closing lines) now says what was
  already done (`StoppedLate`, a `KeyboardInterrupt`): "the job log line was written; the backup after the job was
  begun and may not be whole ...", and so on. Nothing is removed.
- `run`'s docstring gives the exit codes 3, 4 and 5; `tree_lock`'s words "No program ever ends another process"
  now give RAT-141's exception.
- **Tests:** a job with nothing to do says no time; the log's `calculations` equals the lines written; a stop
  during the backup says so, and the log line is there.

## S2-C05 Kept

Accepted as qualifications, not done now: the original engine against the new at one worker, and one against two
and four with both games, real methods, corrections, retirement, foreign and held lists, and reports and OV-1 (the
proof stage of 8.1, after S5); the Windows 4-worker run and the real launcher, lock and install-child checks before
installation (8.3); the manual in S6; DEV, trial QA, PROD on the owner's separate words.

## Results in the cloud

`test_research_job_workers`: 19 tests OK. Whole DEV suite on this commit: entry 675.
