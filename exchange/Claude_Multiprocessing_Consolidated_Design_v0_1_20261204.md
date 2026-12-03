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
| 3 | Part B: the OV-1 series | TO DO |
| 4 | Part C: the reports' fair laws (D2 REOPENED by a measurement: see 4.1) | TO DO |
| 5 | Part D: remaking the reports of many draws | TO DO |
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
  about 425 MB, more than a whole PROD backup; section 4.1 puts that to the owner before anything is built.**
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


**(Checkpoint: the parts marked TO DO are not yet written.)**

END.
