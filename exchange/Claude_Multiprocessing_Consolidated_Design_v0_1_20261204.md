# Multiprocessing: the consolidated design (candidate v0.1)

4 December 2026. Written by the Claude web chat (on Fable) for the reviewer's independent review and then the owner's
ratification. Basis: the owner's GO for a design investigation, not implementation (decision log entry 650); the
measurements of entries 651 and 656; the consensus of
`exchange/Multiprocessing_And_File_Form_Joint_Discussion_v0_1_20261204.md` (turns 1 to 3) and the owner's decisions D1
to D3 (entries 656, 657). **It authorises nothing: no code, install, run or PC work.** Code read at main `641b35d`.

## STATE OF THIS DOCUMENT (a checkpoint line, so that the work can be taken over)

The owner asked that this be written in checkpoints, each pushed, so that the reviewer can finish it if Claude's
session ends. Whoever continues: fetch main, read this table, write the next part marked TO DO, keep the parts already
DONE unless a fault is found.

| Part | What | State |
|---|---|---|
| 0 | Summary, scope, what is expected | DONE |
| 1 | The shared mechanism (workers, tasks, snapshot, order of writing) | DONE |
| 2 | Part A: the methods' calculation | DONE |
| 3 | Part B: the OV-1 series | DONE |
| 4 | Part C: the reports' fair laws (D2 REOPENED by a measurement: see 4.1) | DONE |
| 5 | Part D: remaking the reports of many draws | DONE |
| 6 | Failure, stopping, progress; the hard-rule amendment (D1) | TO DO |
| 7 | Settings, fingerprints, the one rebuild, the original records | TO DO |
| 8 | Proof: equality, faults, Windows qualification; build order | TO DO |
| 9 | Open points for the reviewer and decisions for the owner | TO DO |
| - | The separate file-form amendment (D3): `exchange/Claude_File_Form_Standard_Amendment_UTF8_v0_1_20261204.md` | TO DO |

## 0. Summary

- **One mechanism, used by three phases of a job in turn:** a small pool of worker processes (two by default; one
  means today's code path exactly, with no pool at all). The parent hands out pure calculations, receives the answers,
  checks them, and alone writes every scientific record, in today's order.
- **Part A, methods:** the forecasts of several draws ahead are calculated at once; lines are written draw by draw as
  now.
- **Part B, OV-1:** each draw's exact factor table is calculated by a worker; the parent keeps the running sums.
- **Part C, fair laws:** the independent law walks run on the workers. **The stored cache of decision D2 measures at
  about 430 MB a tree, more than a whole PROD backup; section 4.1 puts that to the owner before anything is built.**
- **Part D, reports of many draws** (after an install or a copy): each draw's files are made by a worker into staging
  names; the parent publishes.
- **No change to any figure.** Same forecasts, scores, series and report figures at 1, 2 or more workers; proved by
  comparing whole outputs (section 8). Methods, the template and their interface are untouched.
- **Cost:** parts A and B change engine files, so each tree recalculates everything once (itself faster with workers);
  parts C and D change the reporting part only.

**What to expect (estimates from the cloud measurements, not measurements of the design; two workers; backups
unchanged):**

| Job | Now (cloud) | Estimate, 2 workers | Estimate, 4 workers |
|---|---|---|---|
| A draw night, every draw's reports held | 381 s | about 285 s | about 240 s |
| After an install or copy (every draw's reports remade) | 626 s | about 410 s | about 300 s |
| Everything calculated from nothing | 3,304 s | about 1,750 s | about 950 s |

The backup (161 s of each of the first two) is untouched by the owner's direction, which bounds the first two rows.

## 1. The shared mechanism

**1.1 Processes.** Spawned Python processes (the only kind Windows has), made with the standard library's
`concurrent.futures.ProcessPoolExecutor`. The pool is made once by the job after it holds the tree's lock, and is used
by the phases one after another, never two at once, so a job never has more than `workers` calculating processes and
nothing is nested. `workers = 1` makes no pool: the phase calls the same pure function in the parent, which is today's
path and the reference for every equality test.

**1.2 What a worker may do.** Import the tree's own software (the same `src` the parent runs), read files of the tree,
calculate, and return a value. A worker never takes the lock, never writes a scientific record, never prints to the
console, and never starts a process. The one place a worker writes is Part D's staging files (5.2), each named for one
task.

**1.3 Tasks and replies.** A task is a small picklable request naming a pure function of this design and its
arguments; a reply is the value or a described failure (the exception's type name, text and traceback text). They
travel over the pool's own pipes in Python's binary pickling: between processes this job started, running the same
software; nothing pickled is ever written to a file or read from one. Every reply is matched to its task by the pool's
future; a reply for a task the parent has given up (a method passed over, a job stopping) is dropped unread.

**1.4 The snapshot.** For each game the parent reads the results on file once, as now. A worker is given the game and
the SHA-256 of the results file the parent read; it reads the file itself (`reader.results_on_file`, read-only),
refuses if the digest differs, and keeps it for the game's tasks. The parent holds the lock for the whole job and the
updater has finished before any worker is asked, so the file cannot change; the digest check proves it.

**1.5 Order of writing.** Workers finish in any order; the parent consumes replies strictly in the order a serial job
would have produced them, waiting for the head of the queue. Work is submitted only a bounded distance ahead (2.2,
3.2, 5.2), so memory and wasted work are bounded with no special memory system.

**1.6 Identical figures.** Every function given to a worker is deterministic and uses exact integer or fraction
arithmetic (methods, the OV-1 kernel) or the same NumPy operations in the same order (reports). Nothing depends on
which process ran it. Section 8 proves it on whole outputs.

## 2. Part A: the methods' calculation

**2.1 The unit of work** is today's `forecast_engine.compute_target(variant, method, results, target)`: a pure
function of the method's installed files and the draws before the target. The worker loads the method as the parent
does (`variant_folders.load_method`), once for each variant it meets.

**2.2 Looking ahead.** Today `run_game` completes one draw at a time: forecasts, then scores. A variant's due targets
are consecutive, so the parent knows, for the next K draws (K = `lookahead_draws`, default 8), which (variant, draw)
forecasts will be due if nothing fails. It submits those, and writes each draw exactly as now when all its replies are
in: the TARGET lines in today's variant order, then the scores (the parent's own cheap arithmetic, unchanged). Then
the window moves on one draw.

**2.3 What the parent checks before writing a line** (all cheap): the reply's game, family, variant, target and
variant fingerprint are the task's; and its `permitted_view_digest` equals the one the parent computes itself from its
own results (`view_digest_for`). A mismatch is an infrastructure failure (6.2), never a line.

**2.4 Failures keep today's meaning.** A method's declared failure is the NO_FORECAST content it is today (made inside
`compute_target`). Any other exception in a method comes back as a described failure: the variant is reported and
passed over for the rest of the job in that game, exactly as now, and the replies already asked for its later draws
are dropped. Nothing is ever written for a calculation that did not return.

**2.5 What is identical and what is not.** Each line's `content` and `content_digest` are identical to a serial run's,
in the same order in the same files. The envelope's `time` is the moment of writing, as now, and differs between any
two runs, serial or not. `target_result_on_file`, `computed_in` and the results digest are set by the parent at
writing, as now.

**2.6 Adaptive methods later.** A method whose forecast needs its own earlier stored lines is outside this design:
today's interface gives a method only the permitted view, and that stays. Such a method would need its own reviewed
interface (the reviewer, turns 2 and 4 of the earlier comparison).

## 3. Part B: the OV-1 series

**3.1 What costs the time.** `research_job.make_series` builds both series from nothing in every job
(`ov1_ledger.exploratory_series`, `prevailing_series`). For each draw, `draw_line` gathers the cohort and its weights
(cheap), calls the kernel's `factor_table(weights)` (the exact table: nearly all of the 128 s measured), then adds the
six log factors to the running sums and forms the lower bound and the crossing (cheap).

**3.2 The split.** `draw_line` is divided into three steps with the same arithmetic and the same order:

1. **Parent, in draw order:** the cohort, the members, the weights, X from the weights and from the score lines, the
   audit; every check that raises `Blocked` or the X disagreement happens here, as now. A series stops at its first
   blocked draw exactly as now, because nothing later is asked for.
2. **Worker:** `factor_table(weights)` and, from it, the variance and the six log factors at X (or "the factor is
   exactly 1"). The reply is those few whole numbers, not the table. A kernel refusal comes back as a described
   failure and is raised by the parent at that draw, in order.
3. **Parent, in draw order:** the running sums, `mixture_lower`, `crossing`, the Z text and the line. Fixed-point
   integers throughout, as now.

Step 2 is submitted up to `lookahead_draws x 8` draws ahead. Within one job the parent asks once for a weight vector
it has already asked for (a dictionary keyed by the weights and X); nothing is stored between jobs: **no OV-1 cache**
(agreed, turn 3).

**3.3 Identical bytes.** A series line holds no time, so each series file must be byte-identical to a serial run's.
That is the test.

## 4. Part C: the reports' fair laws

**4.1 A measurement that reopens decision D2 (for the owner).** On 4 December the owner chose the stored cache (entry
657) on Claude's figures: the laws take about 63 s of a reporting run, the cache would save nearly all, parallel walks
only about 12 s. Designing it, Claude measured what the cache must hold (cloud, the invented tree of entry 651; the
reviewer's CACHE-01 and CACHE-02):

| Law (both roundings, both tails: four float64 arrays) | Array length | One stored state |
|---|---|---|
| Powerball rarity (MR1) | 1,481,453 | 47.4 MB |
| Powerball information (MR12) | 447,089 | 14.3 MB |
| Oz Lotto rarity (MR1) | 532,590 | 17.0 MB |
| Oz Lotto information (MR12) | 225,275 | 7.2 MB |

- A reporting run asks for five different history lengths n a game (tracks began at different draws). To save "nearly
  all", a state must be stored at each: **about 430 MB a tree, growing with every draw**, against a whole PROD backup
  of 290 MB today. Float tails compress poorly. With backups as they are, every backup would more than double and take
  longer: the reviewer's CACHE-02 test ("a cache which saves 60 s in arithmetic but adds comparable backup time is no
  gain") fails.
- One stored state a game (86 MB) would save only about half the walk (the walk from the shortest history to the
  longest remains).
- **Claude's "about 12 s" for the parallel route was wrong.** It treated the rarity walk as one indivisible
  calculation. It is two independent laws (the weights rounded down, and up), and so is the information walk: eight
  independent walks over the two games, the largest about 17 s of the 49 s the walks take. On two workers the walks
  take about half the time; no file, no metadata, no recovery procedure, no backup growth.
- The other 12 to 14 s of the "laws" figure is not law walking at all: it is the track table through each draw, the
  methods' histories and the gathering of requests (`report_job.make_rankings`). No cache of laws would touch it.

**So Claude now recommends C1 below, and that the cache (C2) is not built now.** This changes D2, so it is the owner's
decision (section 9, O1); nothing else in this design depends on it.

**4.2 C1: the walks in parallel (recommended).** `fair_laws.answer` sorts the requests by law and walks each law
upward in n. The rarity and information laws each hold two `RarityTails` (rounded down, rounded up) that never read
one another. C1 makes each (law, rounding) walk one task: the worker builds the same object with the same length,
advances it through the same n, and returns the tails read at the requested (n, place) points, as exact float64
values. The parent assembles `Tails` exactly as `answer_bit_totals` does today. The same class, the same operations in
the same order, the same array length: the figures are bit-identical (the property the code already documents: a
figure depends only on the game, the grid, n and its own total). The small laws (binomial, totals, runs, places: under
2 s together) stay in the parent.

**4.3 C2: the stored cache (specified in outline only; not recommended now).** If the owner still wants it, at the
measured price: a folder of the tree's own beside `src\`; binary arrays with an embedded header (game, law, rounding,
grid, n, length, dtype, a SHA-256 of the data, and a computed identity over the whole dependency closure:
`fair_laws.py`, `evaluation/divisions.py`, the game profiles, the grids, NumPy's version, the format number); another
identity is "missing" (calculate, store, LARGE WARNING); a file claiming the active identity that fails any check is a
STOP; no automatic deletion. On CACHE-01: a stored state is usable only for requests whose array length is at most its
own (a longer one cannot be had by extending: places beyond the end were never calculated); a wider request re-walks
from nothing at the new length, says so, and stores the wider state. Its real cost and gain would have to be shown by
a prototype before any ratification.

## 5. Part D: remaking the reports of many draws

**5.1 Where the time goes** (run R: every draw, 316 s): laws 89 s (4.2 applies), table rows 37 s, text 97 s, CSV 82 s,
workbooks 10 s. In `make_rankings`, one shared calculation (the track table's snapshots, the methods' histories, the
requests, `fair_laws.answer`) is followed by a loop over the draws, each making its own table
(`ranking_reports.make_table`, `method_table.make_table`) and its own files. The loop is about 220 s of the 316 s and
each draw is independent.

**5.2 The split.**

1. **Parent:** the plan, the inventory written as "pending", the removals, and the shared calculation (with C1 for the
   laws), all as now.
2. **Workers, one task a draw:** the worker has loaded the game's records itself, read-only (as `Run_Reports.bat`
   does; the parent gives it the science identity it must find, and it refuses otherwise), and is given the draw, the
   formats to make and the answers that draw's requests need. It makes the tables and renders each file to a staging
   name in the reports folder, `<final name>.writing.<task number>`, and returns the names, sizes and digests, or the
   failure in today's words.
3. **Parent, in draw order:** renames each staged file to its final name (the existing replace-by-rename of the report
   writer), counts it, records failures exactly as now, and keeps the inventory, `made_times.csv` and the README,
   which only the parent touches. Workbooks keep today's handling of a file Excel holds open (the parent's rename is
   what fails, and is reported as now).

**5.3 Leftovers.** A stopped run can leave `.writing.*` files. Nothing ever reads one: at the start of a reporting run
the parent deletes every such file in the folders it is about to make (they are its own staging, never a report), and
a draw whose files were not published is still "pending" in the inventory, as now.

**5.4 Small runs.** A run that makes one draw's reports (a draw night) gains from 4.2 only; it uses the same code with
one task.


**(Checkpoint: the parts marked TO DO are not yet written.)**

END.
