# Slice S5: the ranking reports' draws on the workers (Part D), with Run_Reports.bat's own workers

**From:** the Claude web chat. **For:** the reviewer's review of S5, then the project owner.
**Design:** `doc/Predictive_Randomness_Multiprocessing_Design_v0_3.md` (RAT-140) sections 1.2, 5.1 to 5.5, 6.2 to
6.5. **Code:** the new `src/reporting/report_draws.py`; `src/reporting/report_job.py` (`make_rankings`,
`draw_replies`, `check_draw_reply`, `put_workbook`, `run_reports`); `src/reporting/printouts.py` (`report_bytes`);
`src/research/research_job.py` (the draws' time); the new `tests/test_research_report_workers.py`; one stand-in in
`tests/test_research_reporting_job.py` takes the new arguments; one key more among the log's varying fields in
`tests/test_research_job_workers.py`. Commit of entry 686.
**`work_pool.py` untouched** (blob `4da129c2`); `ov1_numeric.py` untouched (blob `8706e015`); nothing of the laws, the
tables, the formats or the writer changed in what they compute or write.

## What changed

**The draw is the task (5.1).** `make_rankings` keeps its shared calculation (the plan, the removals, the track
table's snapshots, the methods' history, the requests, the laws) and its order. The loop over the draws is now:

| Step | Where | What |
|---|---|---|
| `report_draws.make_draw(records, history, draw, rows, answers, kinds, text_sorts, method_sorts)` | a worker (or the job) | the draw's `make_table` and method table, then for each kind asked (sorted, as today) the bytes of each file in today's order, by the same functions (`printouts.report_bytes` is now the one place a report's text becomes its bytes, used by the writer too); a draw's failure, or a kind's failure with the files before it and the name it failed at, described in today's words. Writes nothing |
| `check_draw_reply` | the job | exact shapes and types: the same draw; proper times; either the draw's failure (a text) and no kinds, or exactly the kinds asked, each with exactly the names the job expects in order (a failed kind: those before the name it failed at, which is the next); bytes; a workbook either its one file or its failure. Anything else, or a task that raised, is PoolFatal |
| the job's loop | the job | today's writing, in today's order, with the existing `ReportWriter` (`write_bytes`): a byte-identical file skipped and not counted; `made_times.csv`; a workbook held open (`put_workbook`: NOT CURRENT; one already found held is not asked for); a failed kind's files removed; `failed_draws`, the counts, the inventory left pending |

**The worker's inputs (5.2).** Once a game, the job shares, under a token made for that share, the tree's folder, the
game, the tree's role and the stored science identity it holds (`RankingPlan` reads it; it names the digest of
every method's lists, the results and both series, and the blocked reason). The first task a worker gets for that
share makes it read the game itself with `report_inputs.load_game` (the same reading and checks
`Run_Reports.bat` uses), read the identity again and require it to equal the job's, set the role, and build the
methods' history once (`report_draws.inputs_of`); otherwise the task raises `ReportInputsRefused` and the run stops
(PoolFatal). A worker keeps one game's inputs. Each draw's task carries the draw, its rows, **only the answers its
own requests need** (the job now keeps the requests by draw, made in the same order as before), the kinds asked and
the sorts. What `load_game` does not know (the role) is sent; the reports read nothing of a method's failure in the
job, and the blocked reason is in the identity.

**One worker, and a draw night (5.5).** At one worker, and whenever a run makes a single draw (a draw night's LAST),
the draw is made in the job by the same function from the job's own records and history (`report_draws.hold`):
nothing is read again, nothing is shared. So the workers are used for the draws only when they can help.

**Run_Reports.bat has its own workers (1.2).** After it takes the tree's lock it starts `Workers(workers)` from the
tree's setting and uses them for the fair-law walks (S4) and the draws. Its endings, as the research job's:

| Ending | Exit | What it says |
|---|---|---|
| as before (done, incomplete, refused) | 0, 1, 2 | as before, plus the draws' time line |
| the workers failed (PoolFatal) | 3 | the times received in the game being made, then "THE RUN STOPPED: its worker processes failed: ..."; nothing more is made; what was written stands; the draws being made stay pending (the inventory is written pending before any draw is made, as today) |
| the owner's Ctrl+C | 4 | "stopped by the owner"; the workers end; the lock is released |
| a worker not proved ended | 5 | the lock is kept and marked (`tree_lock`, as S2); "THE TREE'S LOCK IS KEPT" |

No job log and no backup, as before (6.5).

## Timing (the owner, entry 681; the reviewer's direction at S4's FINAL PASS)

- The caller owns the dict (`report_job.new_draw_timing`: draws, seconds, longest, longest draw), as for the walks.
  `draw_replies` adds each draw when its reply is received **and checked**; the worker measures `seconds` where it
  ran. The job's writing time is not in it.
- **The research job** creates it with the walks' dict in `start_the_reporting_part` and says, after the walks'
  line, "POWERBALL: the ranking reports' calculation time, for the draws received, summed where they were made (not
  the job's elapsed time): 6 draws, 4.2 s (longest 0.9 s, draw 1163)", on a clean and on an ordinary incomplete
  ending; on a failure of the workers (or the owner's stop) it only keeps it; the job log gains `report_seconds`
  {game: {draws, seconds, longest, longest_draw}}.
- **Run_Reports.bat** says the same line after its timing line on done and incomplete endings, both lines of what
  was received after an ordinary fault, and those of the game being made when the workers failed.
- The existing timing line's parts keep their meaning: "tables" is the rows' making (measured where it ran),
  each format's seconds its making where it ran plus its writing here.

## Proof in the cloud (2 processors)

`tests/test_research_report_workers.py` (11 tests, three runs):

- **Run_Reports.bat ALL --workbooks at one worker and at two** (and four where the PC has the processors): the same
  exit code, the same lines said (time lines apart), every file under `results/research` byte for byte the same
  (14 draws, with their workbooks), the draws' time line said once; a second run writes nothing.
- **Ordinary failures in a worker keep their scope and words**, at one worker and at two alike: a planted draw
  failure ("every format") and a text that fails at its second file (its first removed, its CSV and workbook still
  made); exit 1; both draws pending in the inventory; the same lines and files at both counts.
- **Failures of the workers**, each at two workers: a reply for another draw; a worker that dies at a later draw (its
  last words name exit code 7; the draws received before it are timed and said); a worker whose shared identity is
  altered before it reads (it refuses: "is not the science the job holds"). Each: exit 3, the closing line, the lock
  released; the next ordinary run ends 0 with every file as a run in one process makes it.
- **The owner's stop** (Ctrl+C while the run speaks): exit 4, the lock released. **A worker not proved ended:**
  exit 5, the lock kept.
- **The worker's inputs, directly:** `inputs_of` reads and proves a share; one size changed in the identity shared:
  refused.
- **`check_draw_reply` directly:** four well-formed shapes accepted (made; a draw's failure; a kind's failure; a
  workbook's failure); twenty malformed shapes and a task that raised: PoolFatal.
- **In a research job** (two workers): a catch-up of six draws says and logs their time (`report_seconds`, 6
  draws); with a worker dying at a later draw, the job ends 3 with the pool-fatal log line and fewer than six draws
  logged; the next job makes every file as the uninterrupted job did.
- The S2 equality test (one, two and four workers through a fill, a catch-up of six draws and an idle job) now runs
  the catch-up's draws on the workers and still passes byte for byte. **Whole DEV suite: 1122 tests OK** in the
  cloud.

The planting seam is `report_draws.DRAW_TASK`, a module constant only the tests change.

## The largest messages (5.2: "measured in S5")

Measured in the cloud on toy trees (14 draws, Run_Reports ALL --workbooks, the task pickled as the job sends it at
one worker, that is with every answer; at more workers only the draw's own answers go):

| Methods (tracks) | Largest task | Largest reply | of which the files |
|---|---|---|---|
| 3 (6) | 129 KB | 448 KB | 445 KB |
| 12 (24) | 217 KB | 964 KB | 961 KB |

The reply is the files (the workbook most of it), which grow with the tracks and the draws held. The real sizes (64
methods, about 450 scored draws) are for the Windows timings of C05 (8.3); S1 qualified 256 MB each way at 461
MB/s, so a workbook of some megabytes is not a concern.

## Deliberate choices for the reviewer's eye

1. **Text and CSV files are returned as bytes made by `printouts.report_bytes`**, the function the writer itself
   now uses, so a file's bytes cannot differ by construction. A text that is not ASCII fails in the worker as that
   kind's failure, as it failed in the writer before.
2. **A failed kind's files are written, then removed,** exactly as before (the worker returns the files made before
   the failure; the job writes them, adds the name it failed at, removes them all): the counts and `made_times.csv`
   behave as they did.
3. **A single draw is made in the job** even with workers: reading the game again in each worker would cost more
   than it saves on a draw night (5.5 says such runs gain from Part C only).
4. **The share is dropped only after every draw is received.** After a failure of the workers or the owner's stop
   nothing more is sent to them; after an ordinary fault the share is left (it is small, and the next share replaces
   a worker's inputs).
5. **Any exception raised by the task is PoolFatal**, as in S3 and S4: the draw's and the kinds' ordinary failures
   are values in the reply, so only a failure to read or prove the inputs, or something unforeseen, raises.
6. **`make_workbook` stays** as the composition of the two halves (`report_draws.workbook_data`, `put_workbook`),
   so its tests stay.

## Next

The reviewer's review of S5. Then S6 (the UTF-8 file form for every project text reader and writer, and the manual:
Run_Reports.bat's new exit codes 3, 4 and 5 and its time lines go into it then). C05 kept and unchanged.
