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
| 4 | Part C: the reports' fair laws (D2 changed by the owner on a measurement: see 4.1) | DONE |
| 5 | Part D: remaking the reports of many draws | DONE |
| 6 | Failure, stopping, progress; the hard-rule amendment (D1) | DONE |
| 7 | Settings, fingerprints, the one rebuild, the original records | DONE |
| 8 | Proof: equality, faults, Windows qualification; build order | DONE |
| 9 | Open points for the reviewer and decisions for the owner | DONE |
| - | The separate file-form amendment (D3): `exchange/Claude_File_Form_Standard_Amendment_UTF8_v0_1_20261204.md` | DONE (candidate v0.1) |

## 0. Summary

- **One mechanism, used by three phases of a job in turn:** a small pool of worker processes (two by default; one
  means today's code path exactly, with no pool at all). The parent hands out pure calculations, receives the answers,
  checks them, and alone writes every scientific record, in today's order.
- **Part A, methods:** the forecasts of several draws ahead are calculated at once; lines are written draw by draw as
  now.
- **Part B, OV-1:** each draw's exact factor table is calculated by a worker; the parent keeps the running sums.
- **Part C, fair laws:** the independent law walks run on the workers. **The stored cache of decision D2 measured at
  about 430 MB a tree, more than a whole PROD backup; the owner was told and decided against it for now (09:36, 4
  December; section 4.1).**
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

**4.1 A measurement that changed decision D2.** On 4 December the owner chose the stored cache (entry 657) on Claude's
figures: the laws take about 63 s of a reporting run, the cache would save nearly all, parallel walks only about 12 s.
Designing it, Claude measured what the cache must hold (cloud, the invented tree of entry 651; the reviewer's CACHE-01
and CACHE-02):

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

**So Claude recommended C1 below, and that the cache (C2) is not built now. THE OWNER, 09:36 on 4 December, asked
"drop the cache for the present and do the law calculations on the workers. Yes or no?": "Yes" (decision log entry
658). C1 is the design; C2 is kept below in outline only, for a later decision.**

**4.2 C1: the walks in parallel (the owner's choice).** `fair_laws.answer` sorts the requests by law and walks each
law upward in n. The rarity and information laws each hold two `RarityTails` (rounded down, rounded up) that never
read one another. C1 makes each (law, rounding) walk one task: the worker builds the same object with the same length,
advances it through the same n, and returns the tails read at the requested (n, place) points, as exact float64
values. The parent assembles `Tails` exactly as `answer_bit_totals` does today. The same class, the same operations in
the same order, the same array length: the figures are bit-identical (the property the code already documents: a
figure depends only on the game, the grid, n and its own total). The small laws (binomial, totals, runs, places: under
2 s together) stay in the parent.

**4.3 C2: the stored cache (in outline only; not to be built now).** If it is ever wanted, at the measured price: a
folder of the tree's own beside `src\`; binary arrays with an embedded header (game, law, rounding, grid, n, length,
dtype, a SHA-256 of the data, and a computed identity over the whole dependency closure: `fair_laws.py`,
`evaluation/divisions.py`, the game profiles, the grids, NumPy's version, the format number); another identity is
"missing" (calculate, store, LARGE WARNING); a file claiming the active identity that fails any check is a STOP; no
automatic deletion. On CACHE-01: a stored state is usable only for requests whose array length is at most its own (a
longer one cannot be had by extending: places beyond the end were never calculated); a wider request re-walks from
nothing at the new length, says so, and stores the wider state. Its real cost and gain would have to be shown by a
prototype before any ratification.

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

## 6. Failure, stopping and progress

**6.1 A method's failure** is what it is today (2.4): a declared failure is a NO_FORECAST line; any other exception
passes the variant over for the rest of the job in that game. The worker stays alive and goes on.

**6.2 An infrastructure failure** is anything else: a worker that dies or cannot start, a reply that fails the
parent's checks (2.3), a results digest that differs (1.4), a broken pipe. The parent stops handing out work, writes
nothing more, ends the pool, and the job ends as a STOP that names the phase and the tasks in flight. Every line
already written is complete and stays; the next job carries on from there, as after any stop today. There is no
automatic fall-back to one worker: a STOP is a STOP, and the owner may set `workers = 1` himself.

**6.3 The owner stops a job (Ctrl+C).** Workers ignore the interrupt; only the parent acts on it: it stops handing out
work, ends its workers, waits until every one has gone, releases the lock and ends "stopped by the owner". A
calculation in flight is abandoned, never written.

**6.4 Ending workers: the amendment of a hard rule, for the owner's ratification (D1, entry 656).**

- Now: "No program ends another process."
- Proposed: "No program ends another process, with one exception: a research or reporting job may end worker processes
  that it started itself in that run, and only when one of them has failed or the owner has asked the job to stop. It
  knows them by the process objects it created, never by a name or a number, and it waits until they have gone before
  it releases the tree's lock."

Until he ratifies it the old rule stands. In code this is the pool's own shutdown and `terminate_workers()` (as far as
Claude knows, new in Python 3.14; to be confirmed in the build), nothing else. The rule's other homes change with it:
H-1 and H-2 section 2 and their blurbs, and the coding practices where they repeat it. The local runner's rulebook is
about the runner's own conduct and does not change.

**6.5 Progress.** The parent's lines stay as they are (a line every 25 draws, the endings). Added, from the parent
only: once a minute while a phase runs, one line: the game and phase, tasks done of the total, how many are in flight
with the oldest's name and how long it has run, and the time elapsed. No estimate of the time left. A task that has
run for fifteen minutes gets one line saying so and that Ctrl+C stops the job safely; nothing is ever ended for being
slow. **No timeout.** Methods, the template and the method interface are not changed: a method-level progress hook is
left until a long-running method exists and shows the need (the owner allows it; consensus, turn 3).

## 7. Settings, fingerprints and the one rebuild

**7.1 One setting.** `workers` in the tree's own settings file, optional: absent means 2, so no existing tree needs an
edit. Whole numbers from 1 to the PC's processor count are accepted; anything else is refused when the tree is
entered. The look-ahead (8 draws), the progress interval (60 s) and the long-task line (15 minutes) are constants of
the code, changed only by a later decision.

**7.2 What changes, by fingerprint.**

| Part | Files (expected) | Consequence |
|---|---|---|
| The engine | `src/research/settings.py`, a new `src/research/work_pool.py`, `research_job.py`, `ov1_ledger.py`, and the file-form lines (`reader.py`, `windows_text.py`) | the engine's fingerprint changes once: every tree makes everything again, once |
| The reporting part | `src/reporting/report_job.py`, `fair_laws.py` | the reporting fingerprint changes: reports are remade; no forecast or score is made again on its account |
| The launchers | `OPERATIONS_MANUAL.md` (workers, progress lines, stopping a job) | installing only |
| Methods, the template, the updater | none | unchanged |

**7.3 The one rebuild.** All slices are reviewed and passed before the owner pulls, so each tree recalculates once (as
for the reporting part's five slices). The rebuild itself runs on the workers. Order as usual: DEV, with the proof
tool against the backup made before it (every forecast and score SAME); PROD by install; QA by copy.

**7.4 The original records.** After the rebuild every forecast for a draw already on file truthfully reads "after (a
look back)". The second OV-1 series keeps its draws and its figures (each method's `IN_PLACE_SINCE` is not touched).
The lines that are truly "made before" today are those from Powerball 1594 and Oz Lotto 1711 on in PROD: the backup
made before the rebuild keeps them, and the decision log records their count. Nothing is restamped. The sooner the
rebuild, the fewer such lines.

**7.5 The parked two-PC work** is not part of this. Its settings change would be another engine change later; it is
not bundled here merely to save a rebuild (the reviewer), and a rebuild on workers costs about half of today's.

## 8. Proof

**8.1 Equality (the main oracle).** On invented draws, the same job at `workers` 1, 2 and 4 gives: every forecast and
score line equal in content and digest, in the same order in the same files; both OV-1 series files byte-identical;
every report file byte-identical (with the fixtures' fixed clock); the same warnings, counts and endings. And `workers
= 1` equals the software before the change, by the existing proof tool.

**8.2 Planted faults, each with the outcome a serial run would give or a clean STOP:** a reply with a wrong identity;
a wrong view digest; a results file that differs from the parent's; a method raising in a worker (passed over, its
later replies dropped, the same lines as serial); a method that ends its process (STOP; the rerun completes and equals
serial); a blocked draw in the prevailing series with later tables already calculated (never published); a kernel
refusal raised at its own draw; staging leftovers from a stopped run; a workbook Excel holds open; a method that
cannot be imported in the worker; an invalid `workers` value.

**8.3 On Windows (the owner's PC, each step on his separate GO; scratch trees by the local runner first):** the
workers' start-up cost; the three jobs of section 0 timed at 1, 2 and 4 workers (the postponed item 6 is done here);
Ctrl+C in each phase leaves no process and no lock; the progress lines; the full suite. The estimates of section 0 are
replaced by these measurements before anyone relies on them.

**8.4 Build order, one reviewed commit each:** S1 the mechanism and the setting, used by nothing yet; S2 Part A; S3
Part B; S4 Part C (C1); S5 Part D; S6 the file-form lines and the manual. Routine coding once this design is ratified.

## 9. Open points

**For the owner:**

- **O1. The fair laws (4.1): DECIDED by the owner, 09:36 on 4 December:** C1, the walks on the workers; no stored
  cache now.
- **O2. The hard-rule amendment (6.4):** its words, for ratification with this design.
- **O3. The defaults (7.1, 6.5):** two workers; a progress line each minute; no timeout.
- **O4. The rebuild (7.3, 7.4):** decided at the implementation GO, not now.

**For the reviewer, to attack:**

1. The library pool against processes managed by hand: is `ProcessPoolExecutor` with `terminate_workers()` the
   simplest thing that meets 6.2 to 6.4 on Windows?
2. 1.4: each worker reads the results file itself and proves it by digest, against being sent the bytes.
3. 2.2: a look-ahead in draws (8) against a count of tasks; the waste when a variant fails early.
4. 3.2: the three-step split of `draw_line` keeps every check, audit and order.
5. 4.2: that a (law, rounding) walk in a worker is bit-identical to today's, and how the requested points are passed.
6. 5.2: the seam in `make_rankings`; whether workbooks made in a worker are byte-identical; the size of the answers
   sent with each draw.
7. Anything in sections 6 to 8 that is missing, or more than the research needs.


END.
