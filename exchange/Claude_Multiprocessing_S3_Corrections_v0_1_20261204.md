# Slice S3 corrections for the focused recheck (S3-C01, S3-C02, the timing qualification; C05 kept)

**From:** the Claude web chat. **For:** the reviewer's focused recheck, then the project owner.
**Answers:** `exchange/ChatGPT_Multiprocessing_S3_Review_v0_1_20261204.md` (commit `ef93549`, CONDITIONAL PASS).
**Code:** `src/research/ov1_ledger.py`, `src/research/research_job.py` (the OV-1 timing line and log), and
`tests/test_research_ov1_workers.py`, in the commit that carries this note (decision log entry 682).
**Untouched:** `work_pool.py` (blob `4da129c2`) and `ov1_numeric.py` (blob `8706e015`). All findings accepted.

## S3-C01 The draw is checked before a refusal is raised

`factors_reply(value, draw, weights)` now takes the draw due and its weights, and checks first that the reply is a
dict of text keys naming exactly that draw (exact int) with a proper float time; only then does it branch. A
refusal for another draw is therefore PoolFatal and can never take precedence over the real kept fault. Both
callers pass the draw due: `draw_line` (the direct path) and `series_lines` (the head of its queue, before the line
is taken off it). `finish_line` keeps its own check. Test: a planted refusal naming the next draw, at one and at two
workers: PoolFatal, not Refuse; the true refusal and its ordering tests unchanged and passing.

## S3-C02 The reply must agree with the weights the job holds

`factors_reply` works out the kernel's own cheap exact `kernel.variance(weights)` (one pass over the weights; the
six factors are not worked out again) and accepts:

- **"the factor is exactly 1"** only if that variance is zero (the kernel's registered skip, as `factor_table`
  decides it);
- **a variance with six factors** only if the variance is positive and equals the weights' variance exactly;
- **a refusal** as it is (the kernel may refuse valid weights at the table stage, and any weights it refuses at the
  variance stage).

If the kernel refuses the weights' variance in the job while the worker gave a table or "exactly 1", that
disagreement is PoolFatal. Any other mismatch is PoolFatal before a line is finished; a genuine `kernel.Refuse`
stays ordinary and ordered; ordinary parent-side faults (Blocked, the X disagreement) are unchanged. Tests, each at
one and two workers: "exactly 1" for weights whose variance is not zero; a variance one more than the weights';
[0, 1] with factors; a negative variance; a positive variance with factors for weights that cancel; all PoolFatal.
And the real cases: weights that cancel at every draw give "exactly 1" lines the same at no, one and two workers;
the non-zero case is the existing equality test.

## The timing qualification

- The counts are now named for what they are: **tables accepted** (each finished into a line in draw order,
  "exactly 1" included). The job's line says "for the tables accepted, summed where they ran (not the job's elapsed
  time)", and the log's key is `tables_accepted`.
- **A refused table's time is counted apart** (`refused_seconds`), before the refusal is raised; it reaches the job
  log through the game's timing figures. Work handed out and never received or used is not counted, and
  `new_timing`'s docstring says so; no change to the pool.
- Test: the filled fixture's job log has non-zero `tables_accepted` for both the prevailing and the exploratory
  series, each equal to that series' lines, with `refused_seconds` 0.

## Choice 1, recorded

A kernel exception that is not its `Refuse`, escaping a worker's factor task, is PoolFatal ("the task could not
run"), where the old one-process job treated it as an ordinary fault of the game; `draw_line` called directly still
raises it as itself. This will be said in the manual's error descriptions in S6.

## C05, kept, with the reviewer's additions

To the proof stage (design 8.1) and the Windows checks (8.3) I add, as asked: a worker's death in the prevailing
phase after the exploratory series is complete (neither file replaced); both games with zero-variance, NO_PAIR, held,
blocked, retired and foreign cases and an established prefix, compared original against new at 1, 2 and 4 workers.

## Results in the cloud

`test_research_ov1_workers`: 10 tests OK (with `test_research_ov1_series`, 23), three runs. Whole DEV suite:
entry 682.
