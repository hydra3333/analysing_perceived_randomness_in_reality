# Slice S4: the fair laws' walks on the job's workers (Part C)

**From:** the Claude web chat. **For:** the reviewer's review of S4, then the project owner.
**Design:** `doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md` (RAT-140) sections 4.1 to 4.4, and 6.2.
**Code:** `src/reporting/fair_laws.py`, `src/reporting/report_job.py`, `src/research/research_job.py`, the new
`tests/test_research_fair_law_workers.py`, and one word in `tests/test_research_job_workers.py` (the new job-log key
among the fields that vary). Commit of entry 683.
**`work_pool.py` untouched** (blob `4da129c2`); `ov1_numeric.py` untouched (blob `8706e015`). No cache (4.1).

## What changed

`answer_bit_totals` (MR1 and MR12) is now three steps; the arithmetic and its order are unchanged (4.2):

| Step | Where | What |
|---|---|---|
| `prepare_bit_totals(...)` | the job | the first half of the old function, word for word: every request checked (the same `LawFault`), the all-zero requests answered exactly at once, the rounded weights, each request's lower and upper place, the common array length; then each rounding's walk: its weights, n from 1 to the largest n asked, the n checked (every n asked, as now) and the distinct (n, place) points it must give (the rounding down's at each request's upper place, the rounding up's at its lower place, only places inside the array) |
| `walk(measure, name, weights, chances, no_prize, length, last, checks, points)` | a worker (or the job at one worker) | the same `RarityTails`, advanced through the same n, `check()` at the same n, its two float64 tails read at the points; or, if a check fails, the points read before that n with the fault's words and its n. Anything else raised is not caught |
| `finish_bit_totals(plan, walks, answers)` | the job | the second half of the old function, word for word: at each n asked, in order: the rounding down's fault, then the rounding up's, then each request (a total outside the array; the own profile's chance; the outward bound; the bracket) |

- `answer_bit_totals`, `answer_rarity` and `answer_information` keep their signatures (two optional arguments added:
  `workers`, `timing`), so their callers and tests see the same functions.
- `answer(laws, requests, ..., workers=None, timing=None)`: binomials and totals as before; then MR1 is prepared
  (its faults raised as before), MR12 is prepared (a fault kept); **the four walks run in one phase** on the workers;
  MR1 is finished; MR12's kept preparing fault is raised; MR12 is finished; then the runs and places as before. So
  every `LawFault` takes effect in the order of one process, with the same class and words (4.3).
- **Replies are checked** (`walk_reply`): the task ran; a dict with string keys; the same measure and rounding; a
  proper float time; either no fault and exactly the points asked for, in order, or a fault (words a string, its n an
  int and one of the n checked) and exactly the points before that n; each point a tuple of two ints and two floats.
  Anything else is PoolFatal.
- **Where the workers come from:** the research job passes `job.workers` to `report_job.make_reports`, which passes
  them to `make_rankings` and so to `fair_laws.answer`. `Run_Reports.bat` passes none: it runs the same code in its
  one process (`Workers(1)` starts no process) until S5 gives it workers of its own.
- **Identical bytes:** no report holds a time; the reports are byte for byte a one-process job's.

## Timing (the owner, entry 681)

- `walk` times itself where it runs (`perf_counter`) and returns `seconds`; the job sums the walks received
  (`new_walk_timing`: walks, seconds, the longest and which it was). A walk handed out and never received (after a
  failure or a stop) is not counted. The time is never part of a report.
- **The research job** says one line a game, after its reports: "POWERBALL: the fair-law walks' calculation time, for
  the walks received, summed where they ran (not the job's elapsed time): 4 walks, 41.5 s (longest 21.3 s)", and logs
  `fair_law_seconds` {game: {walks, seconds, longest}}. Nothing is said when no walk was made.
- **Run_Reports.bat's timing line** gains, after the laws' time, "(fair-law walks 41.5, summed where they ran)" when
  walks were made. It is not "of which": with workers the sum can be more than the laws' own elapsed time.

## Proof in the cloud (2 processors)

`tests/test_research_fair_law_workers.py` (10 tests, three runs):

- **The answers are the same to the last bit** (every float compared by its hex) with no workers, one and two, in
  both games, as each request answered alone (MR1 and MR12 at four n, an all-zero request, another law among them).
  `answer_bit_totals` called directly answers as `answer` does.
- **The order of faults**, planted, at every count: the rounding up failing at an earlier n than the rounding down
  is raised first; both at the same n, the rounding down's; a fault at the last n (the earlier n answered first, so
  the points before a fault are needed: see below); MR12's walk failing early and MR1's late, MR1's raised; MR12's
  own fault. A fault in preparing MR12 is raised after MR1 is finished: MR1's planted fault comes first, MR1's own
  preparing fault comes before MR12's.
- **A real check fault**: chances that lose mass; the walk's fault, through the workers, is raised by
  `finish_bit_totals` as a plain `LawFault` with exactly the words `RarityTails.check` gives directly.
- **Nineteen replies that are not a walk's reply** (not a dict; another measure; another rounding; no time; a whole-
  number, NaN or negative time; a point missing, twice, or out of order; a whole-number tail; a point as a list;
  another place; an extra key; a fault at an n not checked, without words, with later points, or without points; a
  walk that raises something else), each at one and two workers: PoolFatal.
- **Timing:** four walks when MR1 and MR12 are asked, two for MR1 alone, none without them; the sum positive; the
  longest named. The timing line says the walks only when there were some.
- **In a job (two workers):** the line said once and `fair_law_seconds` logged (4 walks), no time in any report;
  and a worker that dies during the walks stops the job (exit 3, the phase named, no backup, lock released), and
  the next job makes every file under `results/research` byte for byte as a job that was never stopped (made in the
  same folder, since the reports name it).
- The S2 equality test already compares every file under `results/research` (the reports among them; only
  `made_times.csv` left out) at one, two and four workers through a fill, a catch-up and an idle job; it passes with
  the walks on the workers. **Whole DEV suite: 1107 tests OK** (before the tenth S4 test was added; that test was then
  run three times with the other nine).

The planting seam is `fair_laws.WALK_TASK`, a module constant only the tests change (as `ForecastFeed.TASK` and
`ov1_ledger.FACTORS_TASK`).

## Deliberate choices for the reviewer's eye

1. **The four walks run in one phase.** MR12's walks therefore run even when MR1 will fault; that costs time only on
   a fault. A failure of the workers in any walk (PoolFatal) comes before an MR1 `LawFault` of the same run, since
   the replies are checked as they arrive; among `LawFault`s the one-process order holds exactly.
2. **The points before a fault come back with the fault.** My first version returned the fault alone; a request at
   an earlier n would then have had no tails. Found in my own reading before the tests ran; the fault-at-the-last-n
   test covers it.
3. **The walk returns Python floats**, which are the float64 values exactly (`float()` of each array element, as
   `answer_bit_totals` did when it formed the brackets).
4. **The chances travel as floats**, as `RarityTails` received them before; the exact `Fraction`s stay in the job for
   the own profile's chance.
5. **KISS:** no shared arrays, no keys beyond measure, rounding and points; the parent knows which walk is which from
   the task it handed out, and the reply must name the same.

## Next

The reviewer's review of S4. Then S5 (the reports on the workers; `Run_Reports.bat` gets workers of its own, its
timing and its endings), then S6. C05 (the proof stage and the Windows timings at 1, 2 and 4 workers) is kept and
unchanged.
