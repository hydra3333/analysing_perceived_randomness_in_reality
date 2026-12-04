# Multiprocessing: the consolidated design (candidate v0.3)

4 December 2026. Written by the Claude web chat (on Fable). v0.1 (`c148bef`) had the reviewer's CONDITIONAL PASS with
MP-01 to MP-08 (turn 5 of `exchange/Multiprocessing_And_File_Form_Joint_Discussion_v0_1_20261204.md`); v0.2
(`837df43`) answered them and was rechecked (turn 7, `be4c458`): the narrow corrections MP-R01 to MP-R04 are made here
(section 11 says where). The architecture is v0.2's. Basis: the owner's GO for a design investigation, not
implementation (decision log entry 650); the measurements of entries 651, 656 and 658; his decisions D1 and D3, his
choice of C1 (entries 656 to 658) and his word on backups of broken runs (entry 660). **Status: RATIFIED by the
project owner, RAT-140, and the amended hard rule of its section 6.7, RAT-141 (decision log entry 662: "Ratified 1 2
3").** Its candidate is `exchange/Claude_Multiprocessing_Consolidated_Design_v0_3_20261204.md` (`f702731`), which had
the reviewer's FINAL PASS (turn 9, `072f4e4`); only this sentence differs. **It authorises no implementation: that
needs the owner's separate GO.**

**State: every part is written (sections 0 to 11); nothing is left but the final recheck.**

## 0. Summary

- **One mechanism, used by the phases of a job in turn:** a small set of worker processes the job starts itself (two
  by default; one means no workers at all: the same pure functions called in the parent). The parent hands out pure
  calculations, checks the answers, and alone writes every file, in today's order. **A worker never writes a file.**
- **Part A, methods:** forecasts are calculated a few tasks ahead; lines are written draw by draw as now.
- **Part B, OV-1:** each draw's exact factor table is calculated by a worker; the parent keeps the running sums.
- **Part C, fair laws:** the independent law walks run on the workers (the owner's choice, C1; no stored cache).
- **Part D, reports of many draws:** a worker makes one draw's report files as bytes and returns them; the parent
  writes them with today's report writer.
- **No figure changes** at 1, 2 or more workers; proved on whole outputs (section 8). Methods, the template and their
  interface are untouched.
- **Cost:** parts A and B change engine files, so each tree recalculates everything once; parts C and D change the
  reporting part only.

**Estimates only** (from cloud timings of today's software on invented draws; not measurements of this design; backups
unchanged):

| Job | Now (cloud) | Estimate, 2 workers |
|---|---|---|
| A draw night, every draw's reports held (run D) | 381 s | about 285 s |
| Every draw's reports remade, nothing calculated (run M) | 626 s | about 410 s |
| Everything calculated from nothing (run A) | 3,304 s | about 1,750 s |

Run M was not a successful install: its copied family failed its identity check, so it timed the remaking of reports,
the series and the backup with no new calculation. More than two workers help the first two rows little (the backup,
and four law walks a game of which one is the largest); they help the third most. Windows figures replace all of these
at qualification (8.3).

## 1. The shared mechanism

**1.1 Workers the job owns.** The job starts `workers` processes itself with `multiprocessing` (the spawn method, the
only one on Windows), keeping each `Process` object and one two-way pipe to it. v0.1 proposed the library's
`ProcessPoolExecutor`; it is not used, because its `terminate_workers()` is an attempt, not a proof that the workers
have gone (MP-01), and because with its queue the parent cannot know when a task really started (MP-04). With owned
handles the parent hands a worker one task at a time, knows the moment it did, sees a worker die by that process's own
handle, and proves an exit by `join()` and the exit code. It is about 150 lines in one engine file, with no reliance
on a library's internals.

**1.2 One at a time, never nested.** The workers are started after the job holds the tree's lock and used by the
phases one after another. The research job hands the same workers to the reporting part; `Run_Reports.bat` run by
itself starts its own after taking its lock, under the same setting; an install's or a copy's job is an ordinary job.
`workers = 1` starts none.

**1.3 What a worker may do.** Import the tree's own software, calculate, and reply. It never takes the lock, writes no
file, prints nothing and starts no process. It ignores Ctrl+C from its first statement (6.3) and ends by itself when
its pipe closes.

**1.4 The worker proves its software.** On starting, a worker reports the folder of the `research` package it
imported; the parent compares it with its own, and a difference is fatal (6.2). For every method it loads, the worker
works out the variant's fingerprint from the files it loaded and returns it with each reply; the parent compares it
with the fingerprint it expects. Ordinary installed code is trusted as today: no sandbox.

**1.5 The snapshot is the parent's.** After a game's update and reading, the parent sends each worker the game's
`ResultsOnFile` as it read and validated it (the bytes, digest, version and draw range), under a snapshot token (the
job, the game, the digest, the version). Workers never read the results file. Every task names its token; a worker
refuses a token it was not given, and the parent drops the previous game's snapshot when a game ends. A method still
receives only its permitted view, built in the worker from that snapshot exactly as now.

**1.6 Tasks and replies.** Each carries the phase, the game, the snapshot token, a task number and a schema number,
pickled over the job's own pipes; nothing pickled ever reaches a file. A reply whose identity is not the outstanding
task's is fatal. A reply for a task the parent has given up is read and dropped.

**1.7 Bounded hand-out, ordered writing.** The parent makes tasks lazily in the order a serial job would do the work.
A worker holds at most one. The parent hands out the next task only while the tasks handed out or answered but not yet
consumed number fewer than four times the workers (and, for forecasts, lie within eight draws of the draw being
written). It consumes answers strictly in serial order, one at a time, waiting for the head answer while later ones
wait in memory, and hands out again after each one consumed. No scheduler beyond that; no special memory system.

**1.8 Identical figures.** Every function given to a worker is deterministic: exact integers and fractions (methods,
the OV-1 kernel) or the same NumPy operations in the same order (reports). Section 8 proves it.

**1.9 The pipes, so that nothing can hang.** Each process closes at once every pipe end that is not its own, also when
a start-up fails part way. The parent waits on all the pipes and all the workers' own handles together, with a timeout
(that wait is what lets the progress line appear); it reads a pipe only when the wait says so. A reply may be large
and still arriving: the read then lasts only as long as the worker is sending, and if the worker dies in the middle
the read fails and that is pool-fatal. The parent sends a task only to a worker that is waiting to read. A worker that
meets the end of its pipe or a broken pipe, reading or writing, writes nothing more and exits. When the parent
abandons ordinary work without ending its workers (6.4), it sends each a STOP message and goes on reading and
discarding whatever replies arrive until each worker has exited, so that a worker in the middle of sending a large
reply is never left blocked. No transport beyond this, and no timeout. S1 proves it on Windows with large invented
payloads before S2 uses it.

## 2. Part A: the methods' calculation

**2.1 The unit of work** is today's `forecast_engine.compute_target(variant, method, results, target)`.

**2.2 The parent loads each method itself, as now** (`job.method_of`), when it first makes a task for that variant. A
method that cannot be loaded is today's ordinary failure, but it is reported only at that variant's own place in its
first due draw, and only if the variant is really due there (2.3): never early, and never for a method that turns out
not to be due. A worker that cannot load a method the parent loaded, or loads other files (1.4), is an infrastructure
failure, not a method's.

**2.3 Looking ahead, publishing as today.** A variant's due targets are consecutive, so the parent can ask for
(variant, draw) forecasts a little ahead (1.7), each on the assumption that the variant's earlier lines get written.
Publication is today's `append_forecasts` with the waiting moved inside its loop: for the head draw the parent goes
through `job.in_scope` in today's order and, for each state whose `next_target` is the draw and which is not
withdrawn, waits for that variant's answer, checks it (2.4) and appends the line (or reports its failure, 2.5),
handing out more work after each one. Only when every forecast of the draw is resolved are the touched forecast lists
synced; then the draw is scored and the score lists synced, as now. So a draw with more due variants than the hand-out
bound cannot stall: answers are consumed one by one. Eligibility is judged at that moment from the live state, never
from what was assumed when the task was made: a variant retired, held, failed or already holding the line gets none,
and its answers are dropped. A line is only ever appended for a variant's `next_target`, so a list cannot get a hole.

**2.4 The parent's checks on an answer:** the task identity (1.6); the game, family, variant and target; the worker's
own fingerprint of the method (1.4); and the `permitted_view_digest`, which the parent computes itself from its own
snapshot. Any mismatch is fatal (6.2).

**2.5 A method's failure keeps today's meaning.** A declared failure is the NO_FORECAST content, made inside
`compute_target`. Any other exception comes back described (type, text, traceback text): at that variant's place in
the draw the parent reports it in today's words, passes the variant over for the rest of the job in that game, hands
out no more of its tasks and drops its later answers. A worker dying, even while calculating a task whose answer would
have been dropped, is fatal (6.2).

**2.6 Syncing.** `append_forecasts` and `append_scores` sync the lists they touched after their loop. Both get a
`finally`, so that lines already appended are flushed when a stop arrives part way through a draw. Publishing a draw
waits on no worker, so only Ctrl+C or a parent-side error can interrupt it; what is then on disk is a state today's
code already meets (a forecast not yet scored; a torn last line), and the next job completes it. No claim is made
about a power cut beyond today's.

**2.7 Identical and not.** Each line's `content` and `content_digest`, and the order of lines in each file, are a
serial run's. The envelope's `time` is the moment of writing, as now.

**2.8 Adaptive methods later** stay outside: a method that needs its own stored lines would need a reviewed interface
of its own.

## 3. Part B: the OV-1 series

**3.1 The cost** is the kernel's exact `factor_table(weights)` for each of about 690 draws, for both series, in every
job (`research_job.make_series`).

**3.2 `draw_line` in three steps, the arithmetic and order unchanged:**

1. **Parent (prepare):** the cohort, members, NO_PAIR entries, weights, X from the weights and from the scores, and
   the audit, as now.
2. **Worker:** `factor_table(weights)`; the reply is the variance and the six log factors at X, or "the factor is
   exactly 1", or the kernel's refusal described.
3. **Parent (finish), in draw order:** the running sums, `mixture_lower`, `crossing`, the Z text, the line.

**3.3 Order of faults.** The parent prepares draws lazily, in order, as it hands them out (1.7). If preparing draw j
raises (a `Blocked`, or the X disagreement), the parent prepares nothing later in that series and keeps the exception
for position j. It goes on finishing the earlier draws in order; a kernel refusal at an earlier draw is therefore
raised first, as in a serial run; at j the kept exception takes effect exactly as now (the prevailing series stops
there with its blocked line; the exploratory series' fault propagates as now). Answers already asked for later draws
are dropped. The two series stay separate. Both are built in memory and written together by `write_series`, as now: no
partial replacement.

**3.4 No cache and no dictionary.** v0.1's in-job dictionary of repeated weight vectors is removed: its value was
unmeasured (MP-05).

**3.5 Identical bytes.** A series line holds no time: each series file is byte-identical to a serial run's on the same
records.

## 4. Part C: the reports' fair laws (C1; the owner, 09:36 on 4 December, entry 658)

**4.1 Why no cache.** The stored cache would be about 430 MB a tree and growing (four float64 arrays a law;
Powerball's rarity law has 1,481,453 places; five history lengths a game), more than a PROD backup; its compressed
size and backup time were not measured. The owner decided against it for now. Nothing of it is built: no file, no
metadata, no lifecycle.

**4.2 The walks.** In `fair_laws.answer`, the rarity (MR1) and information (MR12) laws each hold two `RarityTails`,
the weights rounded down and up, that never read one another: four independent walks a game. For each, the parent
works out exactly what `answer_bit_totals` works out today: the rounded weights, each request's lower and upper place,
the common array length, and the list of distinct (n, place) points. The worker builds the same `RarityTails` with
that length, advances it through the same n, calls `check()` at the same n as now, and returns the float64 tail values
at the points, keyed to its law, rounding and points. The parent validates the key and coverage and then does
everything else in today's order with today's code: the own-profile chance, the outward bound, the reporting limit,
the brackets. No tail is formed by subtracting from one; no arithmetic changes; the all-zero cases stay exact.

**4.3 Faults.** A `LawFault` in a worker is raised in the parent as a `LawFault` and has today's effect (the shared
calculation fails; every draw of the run stays pending). A worker dying is fatal (6.2).

**4.4 The rest stays in the parent:** the small laws (under 2 s together) and the track table, methods' histories and
request gathering (the other 12 to 14 s of the "laws" timer).

## 5. Part D: remaking the reports of many draws

**5.1 The seam** (`report_job.make_rankings`): one shared calculation (the plan, the removals, the track table's
snapshots, the `MethodHistory`, the requests, the laws), then a loop over the draws: `ranking_reports.make_table`,
`method_table.make_table`, and each format's files. The loop is about 220 s of run R's 316 s; each draw is
independent.

**5.2 The worker's inputs.** Once a game, each worker loads the game's report inputs itself, read-only, with the same
loading and checks `Run_Reports.bat` uses today (`report_inputs.load_game`), and builds its `MethodHistory` once, not
for each draw. It then proves it holds what the parent holds: the parent sends the science identity and the digest of
every method's lists it loaded, and any difference is fatal. What `load_game` does not know by itself (the tree's
role, a blocked series' reason, a method this job failed) the parent sends, so that the worker's report state is
exactly the parent's (a build watchpoint from the recheck). For each draw the parent sends the draw, that draw's rows
from its own snapshots, the answers that draw's requests need, the formats wanted and the settings' sorts. The largest
messages are measured in S5.

**5.3 The worker returns bytes, and the parent writes them.** For each format the worker returns either the files as
(name, bytes) or the failure, described. The parent requires exactly the names its own plan expects for that draw and
format (a missing, extra, duplicate or wrong name is fatal), and writes each with the existing `ReportWriter`, in
today's order. So everything the writer does today holds by construction: a byte-identical file is skipped and not
counted; `made_times.csv` and the NOT CURRENT tracking; a workbook Excel holds open (one already skipped stays
skipped); the clean-up of a format's partial files after a failure; nothing made for a draw whose table failed;
`failed_draws`, the counts, the inventory left pending. v0.1's staging files are gone. The parent still does the disk
writing, so not all of the loop's 220 s moves to the workers; S5 measures what does.

**5.4 Faults.** A draw's or a format's failure in a worker is that draw's or format's failure as now: the other
formats, draws and games go on. A worker dying is fatal (6.2).

**5.5 Small runs** (one draw's reports, a draw night) gain from Part C only; a run that changes nothing writes
nothing, as now.

## 6. Failure, stopping and progress

**6.1 Ordinary failures keep their scopes.** A method's failure (2.2, 2.5), a law fault (4.3), a report format's or
draw's failure (5.4), a game's STOP and the updater's STOP are handled where they are handled today, and the job goes
on to whatever it goes on to today.

**6.2 A pool-fatal failure stops the whole job.** It is one named signal, `PoolFatal`: a worker that dies, cannot
start, is the wrong software (1.4), refuses its snapshot, or sends a reply that fails the parent's checks (1.6, 2.4,
5.2). It is defined so that the existing `except Exception` scopes do not catch it (it derives from `BaseException`,
as Ctrl+C's does): it passes through the per-variant, per-game, per-draw and reporting scopes untouched to the job's
outer boundary. There: no more work is handed out in any phase or game; no second set of workers, no silent serial
fall-back, no updater retry; the workers are ended and seen gone (6.4); the job prints one final line with the reason
and the tasks in flight, and exits with a code of its own. Everything already written is complete and stays; the next
job carries on.

**6.3 The owner stops a job (Ctrl+C).** A worker ignores the interrupt from the first statement of its entry function;
one caught while still starting up simply dies, which the parent, itself stopping, treats as part of the stop. The
parent stops handing out, flushes what it appended (2.6), ends its workers and sees them gone, then releases the lock
and ends "stopped by the owner". While it is cleaning up, a second Ctrl+C is ignored.

**6.4 Ending workers, and proof that they have gone.** In a normal ending and after a parent-side error that is not
pool-fatal, the parent stops its workers by message (1.9) and each ends by itself; the parent waits for it, however
long a task in flight takes, holding the lock meanwhile; it does not end a healthy worker for the parent's own fault.
Only on a pool-fatal failure or the owner's stop does the parent end its workers (`Process.terminate()` on the objects
it created). In every case it then joins each worker and requires an exit code before it does anything else: before
any backup, before the job log's line, and before the lock is released, whether the lock is the job's own or one it
was given by an install or copy. Never a process found by name or number. If a worker never exits, the job waits and
says so; no bounded recovery is claimed.

**6.5 The job log and the backup, by ending** (today's code read by the reviewer, turn 7: `run_locked` writes the
job-log line and makes the after-job backup even when a game stopped; Ctrl+C passes through both and neither happens):

| How the job ends | Job-log line | After-job backup |
|---|---|---|
| finished, or finished with a method, game, law or report failure handled in its ordinary scope | yes, as now | yes, as now |
| pool-fatal (6.2) | yes: how it ended and why | **no** |
| stopped by the owner (Ctrl+C) | no, as now | no, as now |
| `Run_Reports.bat` by itself, any ending | none, as now | none, as now |

**The owner's word (4 December, relayed with turn 7; entry 660): there is no use backing up a broken run; the reviewer
concurs for pool-fatal and owner-stopped runs.** The scope is exactly those two endings. Every other ending backs up
as today; the backup's contents and compression do not change; no existing backup is touched.

**6.6 What cannot be promised.** If the parent is killed from outside or the power fails, nothing cleans up. A worker
then ends by itself when it next reads or writes its pipe; one in the middle of a long calculation finishes it first,
writes no file, and ends. The lock's existing recovery is unchanged: as the manual says today, the owner checks that
nothing of that tree is still running (Task Manager's Details view with the command line shows each `python.exe` and
the tree it belongs to; not every Python on the PC is the project's) and he alone removes a stale lock. No tool of the
project searches for or ends processes. To be confirmed in the build: that a worker, started with the parent's own
interpreter flags, leaves no bytecode, cache or temporary file in the tree.

**6.7 The amendment of a hard rule, for the owner's ratification (D1, entry 656).**

- Now: "No program ends another process."
- Proposed: "No program ends another process, with one exception: a research or reporting job may end worker processes
  that it started itself in that run, and only when one of them has failed or the owner has asked the job to stop. It
  knows them by the process objects it created, never by a name or a number, and it waits until they have gone before
  it releases the tree's lock."

Until he ratifies it the old rule stands. Its other homes change with it: section 2 of H-1 and H-2 and their blurbs,
and the coding practices where they repeat it. The local runner's rulebook is about the runner's own conduct and does
not change.

**6.8 Progress, truthful.** Today's lines stay. Added, from the parent only, once a minute while a phase runs (1.9's
timed wait lets it appear even while the head task is slow): the game and phase; how many tasks are calculated and how
many written; each task in flight with the time since the parent handed it to its worker, labelled as that (the worker
starts it at once, having nothing else, but the parent does not measure the start). A total is shown only where it is
exact (the draws of a series; the draws of a report run), never for forecasts, where work can become ineligible. No
estimate of the time left. A task in flight for fifteen minutes gets one line saying so. **Nothing is ever ended for
being slow: no timeout.** No method, template or interface change.

## 7. Settings, fingerprints and the one rebuild

**7.1 One setting.** `workers` in the tree's own settings file, optional and local to the tree (never copied by an
install or a copy): absent means 2, or 1 on a PC with a single usable processor; 1 means none. Accepted: whole numbers
from 1 to the smaller of the PC's usable processor count and 30 (Windows waits on at most 64 handles at once, and each
worker has two); a larger number is refused with that reason. `ENVIRONMENT.example.ini` and the manual show it. The
bounds of 1.7 and the progress times are constants of the code.

**7.2 What changes (to be confirmed file by file in each slice; nothing is placed outside its proper fingerprint to
avoid a rebuild).**

| Part | Files expected | Consequence |
|---|---|---|
| The engine | `src/research/settings.py`; a new `src/research/work_pool.py`; `research_job.py`; `ov1_ledger.py`; the entry point `src/research_command.py`; the file-form lines (`reader.py`, `windows_text.py`, and any other the amendment's slice lists) | the engine's fingerprint changes once: every tree makes everything again, once |
| The reporting part | `src/reporting/report_job.py`, `fair_laws.py`, and the amendment's lines in `printouts.py` | the reporting fingerprint changes: reports are remade; no forecast or score on its account |
| The updater | none expected; the amendment's slice inspects it and names any file before touching it | its own fingerprint, only if a file is named |
| The launchers | `OPERATIONS_MANUAL.md`, `ENVIRONMENT.example.ini` | installing only |
| `deploy/`, `tests/` | the proof tool's two decodes; the checker; new tests | no fingerprint |
| Methods, the template | none | unchanged |

**7.3 One implementation.** There is no second engine: at `workers = 1` the parent calls the same new pure functions
(the three steps of `draw_line`, the law walk, the draw's report bytes) that a worker would. "Serial" in section 8
means that path; "the software before the change" means today's engine.

**7.4 The one rebuild.** Every slice is reviewed and passed before the owner pulls, so each tree recalculates once.
Order as usual: DEV, with the proof tool against the backup made before it; PROD by install; QA by copy. Each step on
his separate GO.

**7.5 The original records.** After the rebuild every forecast for a draw already on file truthfully reads "after (a
look back)". "Made before its result" has only ever meant "before the result was on file in this tree", not proof of
being before the draw. The second OV-1 series keeps its draws (`IN_PLACE_SINCE` is not touched) and, on the same valid
records and cohorts, its figures; its audit counts change with the status, and a method that failed or was held in
between could change figures. The backup made before the rebuild keeps the originals; the decision log records how
many "before" lines it holds; the owner decides separately when. Nothing is restamped.

**7.6 The parked two-PC work** is not part of this and is not bundled.

## 8. Proof

**8.1 Equality.** On fixed invented inputs with the fixtures' fixed clock and fixed envelope times:

- the software before the change against the new at `workers = 1`: every forecast and score (content, digest, order),
  both OV-1 series files, and every report file, byte for byte, except the differences that follow from the change
  itself, which the proof lists beforehand (the engine and reporting fingerprints where a file shows them);
- the new at 1 against 2 and 4: the same, and the same meaningful warnings, refusals, counts and endings (progress
  lines, timings and traceback texts aside);
- a job run twice: the second writes nothing;
- covering: one game and both; a catch-up of several draws; a corrected results file; a retirement; a held and a
  foreign list; the drawn-order method E_31; a new method's whole history; `LAST`, `DRAW n`, `ALL` with and without
  workbooks; workbooks made in a worker byte-identical to the parent's, ZIP members included; each law request alone
  and inside a wide `ALL` batch, compared bit for bit; unequal n, repeated places, zero and extreme tails.

**8.2 Planted faults, each ending as a serial run would or as a clean pool-fatal stop:** a worker killed in each phase
(stop; the rerun completes and equals serial); a stop in the middle of a draw and between a forecast and its score
(rerun equality, no late write); a reply with a wrong task, variant, phase or snapshot; a wrong view digest; a worker
importing another tree's software or other method files; a method raising (same lines as serial, later answers
dropped); a method the parent cannot load (ordinary) against one only the worker cannot load (fatal); a kernel refusal
at an earlier draw than a blocked one; empty and zero weights, NO_PAIR, a missing score, the first blocked draw; a law
fault in a worker; a report format failing in a worker; a workbook Excel holds open; a slow head task with later
answers waiting (the progress line still appears; nothing is retried); a draw with more due variants than four times
the workers; a large reply with the parent stopping, a worker dying in the middle of a message, a start-up that fails
part way, a parent-side fault with a task in flight (natural join, no worker ended); the job log and backup at each
ending of 6.5, under the job's own lock and an install's; an invalid `workers` value.

**8.3 On Windows (the owner's PC, each step on his separate GO; scratch trees by the local runner first):** the
workers' start-up and exit; Ctrl+C in each phase and during start-up, and a second Ctrl+C: no worker left, the lock
released, the rerun complete; a worker killed by hand; the launchers and an install's child job as entry points; the
progress lines; the full suite; and the timings at 1, 2 and 4 workers that replace section 0's estimates (the
postponed item 6).

**8.4 Build order, each slice reviewed before the next:** S1 the mechanism, the setting and the pool-fatal path, used
by nothing yet, with its Windows qualification; S2 Part A; S3 Part B; S4 Part C; S5 Part D; S6 the file-form lines and
the manual. The existing suite is kept; no parallel test-suite runner is part of this.

## 9. For the owner

- **O1. The fair laws:** decided (C1, entry 658).
- **O2. The hard-rule amendment (6.7):** its words, for ratification with this design.
- **O3. The defaults:** two workers; a progress line each minute; no timeout.
- **O4. The rebuild and the original records (7.4, 7.5):** decided at the implementation GO.

## 10. What changed from v0.1, by finding

| Finding | Answer | Where |
|---|---|---|
| MP-01 | owned `Process` handles in place of the library pool; exits proved by join and exit code before the backup, the log and the lock; ending workers only on a worker's failure or the owner's stop, otherwise a natural join; Ctrl+C ignored from the first statement, the start-up race and a second Ctrl+C covered; what a killed parent cannot promise; the limit of 30 from Windows' 64 handles | 1.1 to 1.3, 6.3 to 6.6, 7.1 |
| MP-02 | `PoolFatal` passes every ordinary scope and stops the whole job; no fall-back, no retry; job log yes, backup no; the parent loads methods first, so an import failure is ordinary there and fatal only in a worker; syncing in a `finally` | 2.2, 2.6, 6.1, 6.2, 6.5 |
| MP-03 | the parent sends its own validated snapshot under a token, a game at a time; workers never read the results file; the worker proves its tree and each method's fingerprint itself; every task and reply identified | 1.4 to 1.6, 2.4 |
| MP-04 | at most one task a worker and four times the workers unpublished, with the eight-draw window; eligibility judged at publication from live state; no holes; a dead worker is fatal even on a dropped task; the progress line shows calculated and written and true start times, a total only where exact | 1.7, 2.3, 2.5, 6.8 |
| MP-05 | a preparation fault is kept for its own position; an earlier kernel refusal comes first; the two series separate; written together as now; the dictionary removed | 3.2 to 3.4 |
| MP-06 | the parent computes the weights, places, length and points; the worker returns float64 values and calls `check()` at the same n; the parent's arithmetic unchanged; four walks a game, games in turn, so no claim for four workers | 0, 4.2 to 4.4 |
| MP-07 | workers return bytes and the parent writes with the existing `ReportWriter`, so skip-if-identical, counts, `made_times`, NOT CURRENT, held workbooks and clean-up hold by construction; no staging files at all; the worker's inputs loaded and proved; `Run_Reports.bat` alone has its own workers, never nested | 1.2, 5.2 to 5.5 |
| MP-08 | one implementation; the before-against-new-at-1 comparison for the series and the reports too; the wider cases; the dependency table; the example settings and the manual; 7.5's careful words; run M named for what it was | 0, 7.1 to 7.5, 8.1 to 8.4 |

## 11. What changed from v0.2, by finding of the recheck (turn 7)

| Finding | Answer | Where |
|---|---|---|
| MP-R01 | answers are consumed one at a time inside today's forecast loop, so a draw with more due variants than the bound cannot stall; forecasts synced, then scores; a load failure reported only at its serial place and only if due | 1.7, 2.2, 2.3 |
| MP-R02 | the pipe protocol: unused ends closed at once; timed waits on pipes and process handles; why a large reply cannot hang the parent; STOP by message and draining before a natural join; the worker's exit on a closed or broken pipe; the age labelled as since hand-out | 1.9, 6.4, 6.8 |
| MP-R03 | the job log and backup stated for each ending, from the reviewer's reading of `run_locked`; no backup of a pool-fatal or owner-stopped run, on the owner's word; everything else as today | 6.5 |
| MP-R04 | the wrong reference to `Who_Uses.bat` removed; the manual's existing stale-lock rule; the worker's side files a build watchpoint | 6.6 |
| Build watchpoints accepted | the report state sent with the inputs; exact names; one usable processor; the worker's fingerprint from what it really loaded; expected identity differences enumerated in the proof | 5.2, 5.3, 7.1, 8.1 |

END.
