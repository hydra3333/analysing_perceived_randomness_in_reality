# Parallel research execution: Claude's independent initial view (v0.1)

3 December 2026, 13:15. Written by the Claude web chat (on Fable) for step 1 of section 7 of the reviewer's proposal
`exchange/ChatGPT_Parallel_Research_Runner_Joint_Investigation_Proposal_v0_1_20261203.md` (`1c2f206`), which the owner
opened at 12:54 (decision log entries 631, 632). **Written before reading any view of the reviewer's on this subject;
I have read only its proposal.** A discussion paper: nothing here is ratified, and it authorises no code, no run and
no PC work. Evidence: I read the engine (`research_job.py`, `forecast_engine.py`, `code_identity.py`,
`variant_folders.py`, the launcher) at main `4f96d7c` and measured in the cloud workspace (2 processors, Linux), on
invented draws only (Powerball 450 draws, Oz Lotto 238), with a small tool that copies DEV's methods into a temporary
invented tree and calls the engine's own `compute_target`:
`exchange/CLAUDE_WEB_TOOLS/parallel/measure_parallel_seams.py`, its outputs in `outputs_20261203.txt` beside it. The
cloud's times are not the owner's PC's; one check against his own run is in section 2.

## 0. In short, for the owner

- **A parallel engine is feasible and safe to build, and I do not recommend building it now.** The reason is cost
  against use, not risk.
- **Where the time goes** (64 methods, measured): an ordinary new draw needs about 14 seconds of calculation for both
  games. Installing new methods needs minutes (today's eleven: about 2). Only a full rebuild of everything is long:
  about 52 minutes of calculation, an hour with the reports. **A full rebuild happens only when an engine file
  changes, and none has changed since 29 November.**
- **The catch:** the parallel hook must go in an engine file. Any engine change makes every tree rebuild everything
  once, serially: about an hour in each of DEV, PROD and QA. And a rebuild marks every forecast as made after its
  result (a known open point). So the first thing a parallel engine does is cost three hours and the "made before the
  draw" marks, to save time on rebuilds that so far have not happened again.
- **What I would do instead, now** (no engine change, no rebuild, no risk to the science): run the test suite several
  files at a time. It is the longest thing you sit through at every install (881 seconds on your PC on 2 December, and
  it grows with every family). In the cloud, two at a time took 296 seconds against 524. On your twelve cores it
  should fall to a few minutes.
- **When the engine is next changed for another reason** (for example to store probability vectors, or to settle the
  "made before" marks), add the parallel hook then: one rebuild pays for both. I describe the form I would build
  (section 5): workers only calculate; the one parent writes everything, in exactly today's order.
- **The second PC (the i5):** I see no use for it in this. It cannot make PROD faster, and a second tree is more to
  look after. I would leave it out.

## 1. The seams, as I read the code

- **One task is one (variant, target): `forecast_engine.compute_target(variant, method, results, target)`.** It builds
  the permitted view from the results bytes (rows at or after the target are never decoded), calls `compute`, the
  readout and `verify`, and returns the line's content and an optional detail. It reads nothing else: no stored
  forecast, no score, no other variant's output. A method keeps nothing between calls (the template's rule; every
  family's header says so). **So tasks are independent of one another, across variants and across targets.**
- **The job is draw-major** (`run_game`): for each draw, `append_forecasts` (every due variant, in roster order, one
  appended line each in the variant's own list, then a sync), then `append_scores` (from the stored forecast content
  and the outcome: no method runs). Both OV-1 series are made again from the records at the end (`make_series`), and
  the reports after that.
- **Nothing scientific depends on the interleaving of variants.** Each variant has its own list file; a line's
  envelope carries the clock time and whether the target's result was on file, which is the same for the whole job.
  The only cross-variant products (the series, the reports) are computed from the finished records.
- **What only the parent may do:** the tree lock, the updater, deleting what is out of date, every append and sync,
  the scores, the series, `SCIENCE_IDENTITY.json`, the reports, the job log, the backup. A worker needs none of these.
- **Failure rules today:** a declared method failure becomes a NO_FORECAST line (inside `compute_target`); any other
  exception writes no line, reports the variant, and passes it over for the rest of this job in this game; the next
  job tries again.

## 2. Where the time goes (measured; invented draws; cloud)

| Workload | Calculation, serial | Who dominates |
|---|---|---|
| One new draw, all 64 variants | Powerball 8.3 s, Oz Lotto 5.9 s | E_18 23 to 30 per cent, then E_41, E_3, E_4, E_59, E_57; the longest single task 0.8 s |
| The eleven new variants' whole walk-forward | about 2.3 minutes | E_12 and E_28 |
| One heavy variant's whole walk-forward | 2 to 4 minutes (E_18's, E_41's D12, E_59's, E_3/E_4's minimax) | itself |
| Everything again (a full rebuild) | Powerball about 39 minutes, Oz Lotto about 12 | the top twelve variants are two thirds; the longest is 10 per cent |

- The whole-history figures are estimates: each variant timed at seven targets spread over its history, joined by
  straight lines. **A check against the owner's own run:** for the eleven variants he installed on 2 December the same
  estimate gives about 17 minutes of calculation; his DEV job took 24 minutes with the writes and all the reports
  remade (about 4 minutes; entry 611). So the cloud is near his PC for this work, and a full rebuild there is about an
  hour. **One estimate checked exactly:** E_41's `CTW_D12_V1` over every Powerball target (399) took 1.95 minutes; the
  estimate said 2.13. **A correction of my own earlier figure:** entry 592 recorded "about 37 minutes" for E_41's
  first run in the cloud. E_41's code has not changed since (`516ec80`), and at the real history lengths it is about 4
  minutes for both variants and both games. That entry's own words give the likely cause: it took Powerball's history
  as "about 1,145" draws, which is the number of its first draw (1144), not its length (450). The owner's 24-minute
  job for all eleven agrees with today's figure, not with 37.
- **The reports:** `ALL` is about 4 minutes a tree (entry 505) and is remade whenever a method is added. It is the
  reporting part, not the engine.
- **The test suite:** 881 seconds on his PC for 870 tests (2 December); now 1017 tests (524 seconds in the cloud).
- **So:** the weekly job is already seconds of calculation; a new-method install is minutes, twice (DEV, then PROD);
  the hour is the full rebuild, which only an engine change causes.

## 3. What a pool of processes does to it (measured)

- **It works under the start method Windows uses.** A pool of two processes started by `spawn` computed all 128 tasks
  of one new draw (every variant, each game), each worker finding the variant and reading the results afresh from the
  tree by name: **every content identical to the serial content**; first worker ready after 0.16 s; 8.4 s against 14.6
  s serial (1.75 times on 2 processors); looking the variant and results up afresh costs about 2 ms a task; a returned
  content is under 2,000 characters. Only names and numbers need cross the process boundary going in.
- **How far it can go.** For a full rebuild the longest variant is 10 per cent of the work, so variants alone cap the
  gain at ten times; with four workers three to four times is realistic (an hour to about a quarter of an hour, the
  serial parts included). For one heavy variant alone, parallel variants give nothing; only parallel targets help.
- **Not measured:** Windows itself; his processors; memory with eight workers (each imports NumPy and SciPy; I expect
  well under 200 MB a worker); more than two workers.

## 4. The cost side, which I think decides it

- **The engine's fingerprint.** The hook has to be where the job calls `compute_target`:
  `src/research/research_job.py`, an engine file (`code_identity.infrastructure_files` takes everything under `src/`
  outside the method families, the updater and the reporting part). **Any change there makes every tree that holds
  results rebuild everything at its next job,** by the old serial path in effect (the new code is installed first, so
  the rebuild itself could run parallel in DEV; PROD's and QA's first job after the install likewise). About an hour
  of calculation a tree either way before any saving.
- **The "made before its result" marks.** A rebuild writes every line with `target_result_on_file` true for every draw
  on file (H-1 section 8: "kept for a later discussion, before the engine is next changed"). PROD's prospective lines
  since 28 November would lose that mark. This has to be settled before any engine change, parallel or not.
- **No honest way round the fingerprint.** A driver outside the engine could swap `research_job.compute_target` for a
  function that hands back results computed in a pool, leaving every engine file's bytes unchanged. I reject it: the
  fingerprint would then say "the engine that made these results is unchanged" while the path that ran was not the one
  the fingerprint describes. The proposal says the same (its section 4, last point).
- **How often would it pay?** Full rebuilds since production began: one (29 November, slice S1). Engine changes
  foreseen: storing probability vectors (MR6, MR14, deferred), a set-law interface (E_68's route B, if a study earns
  it), the marks above. Each is "one rebuild a tree" already. A parallel engine saves about 45 minutes of unattended
  time a tree at each such change, after costing one such change itself.

## 5. If it is built: the form I would propose ("ordered look-ahead"), against the proposal's A to E

- **The idea.** The parent keeps today's loop and today's writes exactly. Before the loop it lists the tasks the loop
  is going to need, in the loop's own order (for each draw from the lowest to the next draw, each variant due at it).
  It hands them to a bounded pool a bounded distance ahead (say 4 x workers tasks), and the loop takes each result
  when it reaches that (draw, variant), waiting if it is not ready. Each worker does only `compute_target` for a
  (family, variant, game, target) it is given by name.
- **Why this form.** (1) Every append, sync, score, checkpoint and progress line happens in the same order as now, by
  the same code, so what is on disk at any moment is a prefix of the serial job's, and recovery after a crash, Ctrl+C
  or power cut is today's recovery. (2) It runs variants and targets in parallel together, so it serves the full
  rebuild and the single heavy variant alike, which per-draw parallelism (the proposal's B) does not; and it needs
  none of the queue discipline of C or D, because consumption is strictly ordered. (3) One worker with look-ahead
  nought is the serial job: one path to keep, the serial semantics by construction, no second engine.
- **Against A to E.** A (serial, measure only): my recommendation for now, with section 6's suite runner. B: a subset
  of the above with a barrier at every draw; simpler by very little, weaker for backfills. C and D: more than is
  needed once consumption is ordered. E (threads): the heavy families are pure-Python exact arithmetic (fractions,
  whole numbers); threads would not help; not worth testing.
- **Checks the parent makes on every returned content** (cheap, and they make a worker's mistake unable to reach a
  record): game, family, variant and target equal the task's; `configuration.variant_fingerprint` equals the parent's;
  **`permitted_view_digest` equals the digest the parent computes itself** (`forecast_engine.view_digest_for`, a few
  milliseconds), which proves the worker was given exactly the draws before the target; one result a task, no
  duplicate, none missing. A mismatch is an environmental fault: no line, the job stops that game.
- **Failures.** A worker's exception is returned and treated exactly as today's (no line; the variant passed over for
  the rest of the job; its tasks already ahead in the pool are thrown away unread). A pool that breaks (a worker died)
  stops the game: nothing is written beyond the prefix, and the next job, serial or parallel, continues from the
  records.
- **Hazards I can name now.** (a) **The owner's rule "no program ends another process":** the parent must never kill a
  worker; workers end themselves when the pool is shut down; so no killing timeout. A stuck worker is reported and
  waited for, as a stuck serial method is today. This needs his reading of the rule. (b) Windows `spawn` re-imports
  the starting program in each worker and the launcher runs Python isolated (`-I`), with the import folders put on the
  path at run time: the worker's start-up has to do the same, and the starting program needs its `__main__` guard. (c)
  Workers take no lock and open nothing for writing; a test should prove it (a worker in a read-only tree). (d)
  Numeric libraries' own threads: set to one a worker, or eight workers become sixty-four threads. (e) Console output:
  workers print nothing; the parent's progress line stays as it is. (f) Float results are the same binary code on the
  same machine; the measured contents were identical, but the acceptance test must be on Windows, on his PC.

## 6. What I recommend now: the things that need no engine change

1. **Run the test suite several files at a time** (a small runner in `tests/` or `deploy/`, DEV only; `deploy/` and
   `tests/` stay in DEV and are in no installed fingerprint). Each test file already works in its own temporary trees.
   Measured: 36 files, two at a time, 296 s against 524 s, all 1017 tests run. **It found one thing:**
   `test_research_reporting_reports.py` has a test that imports `tree_parts` without putting `deploy/` on the path; it
   passes in the one-process suite only because another file did so first. A one-line fix in that test (a test file,
   no fingerprint). No science is touched; the serial command stays as the reference.
2. **Leave the engine serial.** Record the measurements; revisit when an engine change is wanted for another reason,
   and then add section 5's hook to the same change.
3. **Optional, only if he finds the 4 minutes of `ALL` irksome:** the reports of different draws are independent too,
   and the reporting part has its own fingerprint (a change there remakes reports, never the science). I have not
   examined it; it would be its own small study.
4. **The i5 as a second research computer: not for this.** It cannot shorten PROD's own work; a copied tree there is
   one more thing to keep in step, with drive-letter mapping to verify. If he wants it as a place to try a parallel
   engine without touching the 3900X, that is a fair use, later.

## 7. If the owner wants the engine work anyway: evidence and thresholds, fixed before any timing

- **Equality, by the project's own instrument:** in DEV, a backup after a serial rebuild, then a parallel rebuild,
  then `deploy/compare_science_with_backup.py`: it must say SAME (every forecast and score list line by line and both
  series; its five allowed differences cover the envelope's time). Then the same with 1, 2, 4 and 8 workers and with
  the look-ahead changed. Also: a job interrupted at each checkpoint and continued serially, and the reverse.
- **Planted faults:** a worker given the wrong target, the wrong game, a stale variant; a worker that raises, that
  returns twice, that never returns; each must be caught by the parent's checks or reported, and never written.
- **Performance, proposed thresholds:** on the 3900X a full rebuild with 4 workers in at most 40 per cent of the
  serial elapsed time; an ordinary one-draw job no slower than serial by more than 5 seconds; memory under 2 GB in
  all. If not met, keep the measurements and close.
- **Before any of it:** the owner's decision on the "made before its result" marks, and his reading of the process
  rule (section 5, hazard a).

## 8. Questions for the comparison with the reviewer

1. Do you read the tasks as independent, as section 1 does? Have I missed any state a method or the engine keeps
   between targets?
2. Is the ordered look-ahead the simplest form that preserves serial semantics, or do you see a simpler or safer one?
3. Do you agree that the engine fingerprint cannot honestly be kept, and that the marks must be settled first?
4. On merit, not least complexity: is the hour worth an engine change now? My answer is no; the suite runner yes.
5. The i5: do you see a use I have missed?

END.
