# Slice S2 corrections, round 3 (S2-R04 and S2-R05; C05 kept)

**From:** the Claude web chat. **For:** the reviewer's recheck of this diff, then the project owner.
**Answers:** `exchange/ChatGPT_Multiprocessing_S2_Round2_Recheck_v0_1_20261204.md` (commit `600e1b7`).
**Code:** `src/research/research_job.py` and `tests/test_research_job_workers.py`, in the commit that carries this
note (decision log entry 678). **`work_pool.py` untouched** (blob `4da129c2`); `forecast_engine.py` and
`tree_lock.py` unchanged since round 2. Both findings accepted.

## S2-R04 The owner's first Ctrl+C during an ordinary fault's syncing stops the job

- `sync_touched(job, touched, pending)` now receives the exception on its way out of the loop (or None) instead
  of a yes/no. `whole_job_stop(pending)`: anything that is not an ordinary `Exception` (the owner's Ctrl+C,
  PoolFatal, WorkersNotGone, a planted kill) stops the whole job; an ordinary `Exception` stops only the game.
- **Every list is tried, then:** a whole-job stop on its way goes on unchanged (a Ctrl+C here is ignored, 6.3);
  otherwise a Ctrl+C here is the owner's first stop and is raised (`from` the ordinary fault, so both are in the
  traceback), and it stops the whole job: exit 4, no job-log line, no backup, no next game; otherwise an ordinary
  fault on its way goes on with failing syncs only said, and with nothing on its way the first failing sync is
  raised, as before.
- **A sync cut short by a Ctrl+C is tried once more;** if it fails or is cut short again it is said ("may not be on
  the disk yet"), never claimed durable. A Ctrl+C while a failed sync is being said is treated the same way.
- **Tests:** a direct test of `sync_touched` against every case (an ordinary fault on its way and a Ctrl+C on the
  first sync: all tried, `a` twice, then KeyboardInterrupt; nothing on its way: the same; a Ctrl+C, a PoolFatal and
  a WorkersNotGone on their way: nothing raised, each failing sync said; a sync cut short twice: said; ordinary sync
  failures: raised only with nothing on its way). End to end: a parent-side fault right after a forecast line's
  bytes, then the first Ctrl+C on that list's sync, two games, two workers: exit 4, no backup, no job-log line, and
  the second game never worked. The earlier end-to-end Ctrl+C test now expects the one retry.

## S2-R05 Exact types before comparisons

- `exact(value, kind, expected)`: the exact type, then equality (True is not 1, 1.0 is not 1). The reply's schema,
  kind, method, target, token and fingerprint are all checked this way, and every key of the reply is text, before
  anything is compared.
- The content: every key is text, and a bad set of fields is said without sorting them; the configuration is a
  dict with exactly `variant_fingerprint`, an exact str equal to the job's; the barrels' and each record's keys are
  text; TOP and WORST are lists of exact ints before they are compared with the ranking.
- A `not loaded` reply's error text is cut to 200 characters in the message.
- **Tests:** three more planted replies (a content with an integer key; a TOP of floats equal to the right ints; a
  schema of True), each at one and at two workers: exit 3, no line. Eighteen planted replies in all.

## Results in the cloud

`test_research_job_workers`: 26 tests OK, three runs. Whole DEV suite on this commit: entry 678.
