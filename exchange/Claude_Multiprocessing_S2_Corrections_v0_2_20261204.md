# Slice S2 corrections, round 2 (S2-R01 to S2-R03; C05 kept)

**From:** the Claude web chat. **For:** the reviewer's recheck, then the project owner.
**Answers:** `exchange/ChatGPT_Multiprocessing_S2_Focused_Recheck_v0_1_20261204.md` (commit `f23a03c`).
**Code:** `src/research/forecast_engine.py`, `src/research/research_job.py`, `src/research/tree_lock.py`,
`tests/test_research_job_workers.py`, in the commit that carries this note (decision log entry 676).
**`work_pool.py` untouched** (blob `4da129c2`). All three findings accepted.

## S2-R01 No incomplete reply can reach a list

- **The TARGET content's shape is checked before anything is written** (`target_content_fault`, `barrels_fault`):
  exactly the fields `compute_target` makes (with `barrels` for a FORECAST, `reason` for a NO_FORECAST); the
  game, family and variant as text and the target as an exact int, equal to the task's; the permitted-view digest
  as 64 lowercase hexadecimal characters (at every worker count; the recomputed digest still only at more than
  one); the configuration `{'variant_fingerprint': <the job's>}`; no seed. A NO_FORECAST has one of its two
  reasons, with a text detail for METHOD_FAILED and none for INSUFFICIENT_HISTORY; a FORECAST has no detail and
  exactly the game's barrels (from `get_profile`), each with exactly its seven fields: the barrel's range and count
  as exact ints, one score (int or float) for each number, a ranking that is the barrel's numbers, and TOP and
  WORST taken from that ranking. Last, the content must make its canonical digest (so it can be written as a line).
  The readout in the worker remains the authority on the figures; no second calculation. Types are compared before
  values, so no odd object can raise inside the check.
- **`detail` must be present** in an answer (not taken as None when missing).
- **The time** must be a finite float of zero or more (what `forecast_task` gives); an int, NaN or a huge int is
  refused without arithmetic on it. Dropped replies with an improper time are simply not counted.
- **The snapshot is checked for each share, not once per token forever.** The token now names the game, the
  version, the first and last draws, the digest, and ends with a word made for that one share
  (`secrets.token_hex(6)`), so the same results shared again by the next job, or in the same process at one worker,
  are checked again. The check (`check_snapshot`): the object is exactly a `ResultsOnFile` with bytes; its token
  matches; its bytes have the digest; and `reader.check_results_bytes` on the shared bytes (no file read) gives the
  named last draw from the game's first draw.
- **Tests:** seven more planted replies (no `detail`; a barrel without `top`; no barrels; a digest that is not one;
  a float target; a whole-number time; a time of 10**400), with the first eight: fifteen, each at one and at two
  workers, exit 3 and no line. Results shared wrongly (another version, another last draw, changed bytes), each at
  one and two workers and **after a good job on the same results in the same process**: exit 3, SnapshotRefused, no
  line.

## S2-R02 A Ctrl+C while syncing

`sync_touched` now tries every list whatever happens: a Ctrl+C during a sync is kept and raised only after every
list has been tried (and every failed sync said); while a stop is already on its way, a further Ctrl+C is ignored
and the original stop (Ctrl+C, PoolFatal, WorkersNotGone, a fault) goes on unchanged. A list whose sync failed is
said, never claimed durable. **Tests:** a Ctrl+C on the first of two syncs: both tried, exit 4; a Ctrl+C during the
syncs while a worker's death is on its way: still exit 3; and a direct test of `sync_touched` (Ctrl+C on one list
and a failure on another, with and without a stop on its way: all tried, the stop kept or raised, each failure
said). One earlier test case (a sync failure exactly while a death is on its way, end to end) depended on timing;
it is replaced by that direct test.

## S2-R03 Locks and endings

- `marked_kept`: a missing lock file is "not marked"; a lock file that cannot be read for any other reason is
  treated as marked, so the holder leaves it (there is no output channel inside `FileLock.__exit__`; the owner sees
  the lock and the job's own line). The mark and exit 5 remain two independent paths.
- `back_up_after_the_job` returns whether the backup was made, and a Ctrl+C in the closing lines says "the backup
  after the job was NOT made" when it failed.
- A pool-fatal ending's closing lines are inside the late-stop boundary too: a Ctrl+C there says that the workers
  had failed, the job-log line was written and no backup was made.
- The `unittest.main` guard is the last thing in the test file.
- **Tests:** a failed backup then a Ctrl+C in the closing lines; a worker failure then a Ctrl+C in its closing
  lines; an unreadable lock is kept and a missing one is not. The real child, launcher and re-entry refusal with
  a marked lock and a non-5 exit stay in the Windows proof before installation (C05).

## C05

Unchanged, kept: the proof stage of 8.1 after S5; the Windows checks of 8.3 before installation; the manual in S6.

## Results in the cloud

`test_research_job_workers`: 25 tests OK, three runs. Whole DEV suite on this commit: entry 676.
