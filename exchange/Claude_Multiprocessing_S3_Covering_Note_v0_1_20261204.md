# Slice S3: the OV-1 series on the job's workers (Part B)

**From:** the Claude web chat. **For:** the reviewer's review of S3, then the project owner.
**Design:** `doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md` (RAT-140) sections 3.1 to 3.5, and 6.2.
**Code:** `src/research/ov1_ledger.py`, `src/research/research_job.py` (`make_series`, and S3a's timing), and the
new `tests/test_research_ov1_workers.py`: S3 in commit `4d60b40` (entry 680), S3a in the commit of entry 681.
**`work_pool.py` untouched** (blob `4da129c2`); the kernel `ov1_numeric.py` untouched.

## What changed

`draw_line` is now three steps, the arithmetic and its order unchanged (3.2):

| Step | Where | What |
|---|---|---|
| `prepare_line(game_id, draw, cohort, drawn_main)` | the job | the cohort's members and NO_PAIR entries, the weights, X from the weights checked against X from the score lines, the audit: the first half of the old function, word for word; raises `Blocked` and the X `ValueError` as before |
| `factors(draw, weights, x)` | a worker (or the job at one worker) | `kernel.factor_table(weights)`; the reply names its draw and is one of: the factor is exactly 1; the variance and the six log factors read at X; the kernel's `Refuse`, described by its text. Anything else the kernel raises is not caught |
| `finish_line(prepared, reply, running_logs)` | the job, in draw order | the running sums, `mixture_lower`, `crossing`, the Z text, the line: the second half of the old function |

- `draw_line` itself remains, as the three steps one after the other in this process, so its callers and tests see
  the same function.
- `series_lines(game_id, draws, cohort_of, outcome_of, workers, phase)` makes one series: it prepares draws lazily,
  in order, as the workers take them (at most four tasks a worker ahead), and finishes them in draw order.
  `exploratory_series` and `prevailing_series` both use it; `make_series` passes the job's workers. With no
  workers given (the reporting part's and the tests' direct calls) it runs everything in this process, through the
  same code (`Workers(1)`, which starts no process).
- **Order of faults (3.3):** if preparing draw j raises, nothing later is prepared and the exception is kept;
  the earlier draws are finished in order; a kernel refusal at an earlier draw is therefore raised first, as the same
  class with the same text (`factors_reply`); then the kept exception takes effect exactly as before: the second
  series stops there with its blocked line (`Blocked`), anything else propagates; the exploratory series' fault
  propagates. Answers already asked for later draws are dropped (the run is closed). The two series stay separate,
  are built in memory and written together by `write_series`, as before: no partial replacement.
- **Replies are checked** (`factors_reply`, `finish_line`): a dict naming an exact-int draw equal to the draw due;
  exactly one of the three shapes; the variance two exact ints and the log factors six exact ints. Anything else,
  a task that could not run, or a kernel exception that is not its `Refuse`, is PoolFatal.
- **No cache and no dictionary (3.4).** Nothing is kept between draws but the running sums.
- **Identical bytes (3.5):** a series line holds no time; both series files are byte for byte a one-process job's.

## Proof in the cloud (2 processors)

`tests/test_research_ov1_workers.py` (7 tests, three runs):

- **The lines are the same** for no workers given, one worker and two, and equal `draw_line` applied draw by draw
  (twelve draws, two methods by hand, factors that are not all 1).
- **A draw that cannot be prepared** (the seventh) is kept after the six lines before it, at every count.
- **A kernel refusal at an earlier draw is raised first** (planted at the fourth draw with the seventh unpreparable),
  at every count, as `Refuse` with its text. The kernel's real refusal (weights that do not sum to zero) is described
  by `factors` and raised by `factors_reply` with the kernel's own text.
- **Seven replies that are not factor replies** (None; another draw; a float variance; five factors; True among the
  factors; "exactly 1" with factors as well; a kernel exception that is not a refusal), each at one and two workers:
  PoolFatal.
- **In a job:** both series files byte for byte the same at one worker and at two, through a fill and a catch-up; and
  a worker that dies while the series are made stops the job (exit 3, no backup) with **both series files left
  exactly as they were**, and the next job completes them.
- The S2 equality test already compares every file under `results/research`, the two series files among them, at
  one worker against two. Whole DEV suite: entry 680.

The planting seam is `ov1_ledger.FACTORS_TASK`, a module constant only the tests change (as `ForecastFeed.TASK` in
S2).

## Deliberate choices for the reviewer's eye

1. **A kernel exception that is not `Refuse`** used to be an ordinary fault of the game; through the workers it is
   PoolFatal at every count (the design's 3.2 names only "the kernel's refusal described" as a reply). `draw_line`
   called directly still raises it as itself.
2. **OV-1 is timed (S3a, the owner, entry 681):** see the next section. The workers' progress lines also name the
   phase ("POWERBALL OV-1 exploratory", "... prevailing").
3. **The reply carries only what the line needs** (the variance and six numbers), not the kernel's whole table.

## S3a: OV-1 timing (the owner, 20:22: "yes please do it now as S3a")

The owner widened entry 665's timing from the methods to every phase that runs on the workers (entry 681).

- `factors` times the kernel's `factor_table` call where it runs (`perf_counter`) and returns `seconds` with each
  of its three replies; `factors_reply` requires it as a finite float of zero or more (an int, a missing one:
  PoolFatal); `finish_line` ignores it, so no series line changes.
- `series_lines` adds each draw's time to an optional `timing` dict (`new_timing`: draws, seconds, the longest and
  its draw); `exploratory_series` and `prevailing_series` pass it through; `make_series` fills one per series.
- **Said** at the end of each game's series, one line: "POWERBALL: the OV-1 factor tables' calculation time,
  summed where they ran (not the job's elapsed time): exploratory 433 draws, 41.2 s (longest 0.31 s, draw 1502);
  prevailing ...". **Logged** in the job log as `ov1_seconds` per game and series. Never in a line or a digest.
- **Tests:** each draw timed and summed at no, one and two workers, with no time in any line's content; the job
  says the line once and logs the exploratory draws' count; two more malformed replies (no time; a whole-number
  time) are PoolFatal. The S2 equality test ignores the new line and log field, as it does the methods' timing.
- The same will be built into S4 (the fair laws) and S5 (the reports) from the start.

## Not in S3

The fair laws (S4), the reports (S5), the file form and the manual (S6); C05's proof and Windows checks.
