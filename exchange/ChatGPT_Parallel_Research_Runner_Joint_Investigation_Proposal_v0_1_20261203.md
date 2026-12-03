# Parallel research execution - joint investigation proposal v0.1

Prepared by ChatGPT, 3 December 2026 (Adelaide), at the owner's request.
Status: PARKED DISCUSSION PROPOSAL. Not ratified; no investigation, code, installation, PC run or real-data GO.
Activation: after the current method development, when the owner explicitly asks to resume.
Related: roadmap stage 8; R-006; doc/Deferred_Performance_Engineering_Proposal_v0_1.md.
This is a focused companion to that earlier performance paper, not a replacement or a reordering of the roadmap.

## 1. Purpose and owner directions

Investigate whether concurrent method execution can materially reduce elapsed time without changing the science,
operational reliability or maintainability of the living research system. Retain the reliable existing serial
runner as a selectable reference and fallback. Prefer less complexity, but this is a preference, not a mandate
to reject a better, demonstrably worthwhile approach. A negative feasibility or performance finding is a valid
outcome; there is no obligation to build a parallel runner.

The owner has discarded the cloud VM idea. He favours using his existing i5-4670 (4 cores, 4 threads, 16 GB RAM)
as an additional research computer, alongside his Ryzen 3900X (12 cores, 24 threads). He has a Patriot P220
512 GB SATA SSD (P220S512G25) to install first. Its capacity and the actual tree and backup sizes must be
checked, not assumed. NTFS compression is optional, initially off. Consider SUBST mappings to reproduce
required drive letters, with ordinary local directories, no junctions or symlinks. Do not alter either PC yet.
The 3900X's PROD remains authoritative; an isolated copied tree on the i5 is not another authoritative PROD.
No cloud spending, no new interpreter or free-threaded Python. Preserve the ordinary Python 3.15.2
environment and dependencies, subject to confirming the installed versions at activation. Four configurable
workers by default is the owner's suggested starting point, not a proven optimum.

## 2. Present architecture and starting evidence

A static inspection at main 61a84a2955fb6d93be56c35d03c34fd94757f3d4 found:
- a_p_r_i_r_DEV/src/research/research_job.py: run_game loops through target draws; complete_draw calls
  append_forecasts then, where an outcome is on file, append_scores. append_forecasts selects due variants,
  calls compute_target sequentially, appends canonical records, checkpoints and syncs. The parent also handles
  updater, locks, failures, OV-1, identity, reports and backup through the existing job machinery.
- a_p_r_i_r_DEV/src/research/forecast_engine.py: compute_target constructs a permitted earlier-draw view,
  computes, reads out, verifies and returns content and detail. It does not itself append a forecast list.
- a_p_r_i_r_DEV/src/research/code_identity.py: infrastructure changes can affect the fingerprint and trigger
  wholesale recomputation. A separate launcher alone does not solve that issue.

These are promising separation points, not a proven concurrency contract. Re-read all current governing
documents and code at activation, including the installer, locks, method loading, task/view contract,
recovery, fingerprint, tests, template and manual. The previous system had parallelism investigations
(R-006, WORKERS-1, WF-1C); recover useful lessons, but do not resurrect retired architecture.
The owner's observed approximately 4% total CPU on a 24-thread PC is consistent with a CPU-bound serial
worker; it is not a profile or a speedup guarantee. The E41 GMP experiment found a modest kernel improvement
and was closed; retain Fraction and the benchmark harness, not a new dependency.

## 3. Joint investigation alternatives (no architecture chosen)

| ID | Candidate | Reasons to investigate / costs |
| --- | --- | --- |
| A | Serial baseline and profiling; no change | Reference, possibly already adequate for routine weekly updates. |
| B | Parallel variants for each target draw; single parent writer | Natural seam, preserves draw barriers and most sequencing; one slow variant can leave workers idle. |
| C | Bounded batches of targets or per-variant historical ranges | May accelerate installing one expensive method or backfill; more memory, ordering, prefix and recovery obligations. |
| D | Hybrid bounded task queue across variants and targets | May improve load balancing and long-tail cases; consider only if simpler options leave significant measured benefit. |
| E | Threads or existing native-library parallel execution | Some native kernels release the GIL; ordinary CPU-heavy Python/Fraction work usually will not benefit from Python threads. Test only if evidence warrants it. |

Also compare a separate opt-in runner reusing shared components with a narrowly parameterised execution backend
and separate launcher. Preserve serial semantics and a reliable fallback without maintaining two diverging
scientific engines. The working name Run_Research_Parallel.bat --workers 4 is illustrative.
Prefer a persistent bounded process pool rather than creating a process for every forecast; inspect Windows
spawn/import rules, picklability, module identity, worker startup, data transfer, caches and memory before
selecting a mechanism. Use standard-library facilities if adequate. Do not assume a future can forcibly
stop a running task, or that a pool can survive loss of one process. Avoid nested native thread oversubscription.
No automatic fallback that silently changes semantics or hides a failed run.

## 4. Scientific, safety and operational requirements to preserve

- Identical accepted inputs, method definitions, identities, configurations, game/barrel separation, roster,
  fixed TOP/WORST readout and deterministic ties. Preserve N-1 permitted views for each target; no later or
  hold-out data to methods, no cross-game mixing, no shared mutable history or accidental future-result cache.
  Prefer workers receiving only necessary immutable inputs; any alternative must prove equivalent isolation.
  Reuse the existing compute and independent verify routes; never bypass validation for speed.
- The controller alone owns tree and job locks, accepted results/update operations, durable record publication,
  scores, OV-1, identities, reports, logs and backups. Workers cannot publish or mutate living records.
  Verify task/result identity and expected scope before accepting returned content; reject duplicates, missing
  results, wrong variants, targets, stale fingerprints and malformed responses. Preserve per-list chain order
  and forecast-before-score barriers. If publication order differs, establish that scientific and operational
  semantics remain unchanged. Do not wait on or accumulate unbounded result queues.
- Distinguish intentional NO_FORECAST (including declared method failure where the contract permits it) from
  an environmental fault, timeout, import/IPC/serialization failure, killed worker, broken pool or cancellation.
  Preserve the existing failure rules and retry eligibility. A failed computation is not a scientific result.
  Propose explicit failure matrix: continue independent work versus stop game/job, cleanup, exit code,
  recovery, and reporting of incomplete work. Never turn an unavailable worker into an accepted forecast.
- Timeouts: determine whether needed and at what scope, distinguish queue wait from active compute time, and
  accommodate known long-running methods. Prefer warning/progress first unless a justified policy requires
  termination. No arbitrary short default that systematically excludes expensive variants. On timeout,
  termination or Ctrl+C, ensure all affected processes are drained or stopped, no orphan worker remains,
  no late publication, lock ownership remains correct, and next run safely resumes from durable records.
  Consider parent crash, power loss, disk full, interrupted backup, torn writes, and restart under serial mode.
- File standard RAT-49 (doc/FILE_FORM_STANDARD_v0_2.md) and any later amendments govern. Explicit encodings
  and line endings; use the applicable UTF-8/ASCII contracts, preserve canonical JSONL LF and hashes, CRLF
  for ordinary project text, CSV and logs. Check non-ASCII paths, messages, Windows console encoding,
  subprocess stdout/stderr and redirected output; never silently lose characters or translate record bytes.
  Git converts nothing; no Git dependency for operational gates. Use project file-form checks.
- No symlinks, junctions or unintended aliases. SUBST only where verified to point to an ordinary local
  directory and not another tree. Verify resolved physical roots, lock identity, free disk, permissions,
  interpreter, package versions and tree type. Never let two controllers concurrently write one physical tree
  via different drive letters. No effect on actual PROD, sealed history, unrelated trees or backup folders.
- Investigate whether the existing infrastructure fingerprint necessarily changes and what that means for
  provenance, installed manifests, rebuilding and historic made-before-result evidence. The existing roadmap
  reminder about rebuilds marking earlier forecasts as retrospective must be resolved before an engine
  change. Do not exclude files from fingerprints, preserve old hashes by fiat, relabel historical predictions
  or relax checks merely to avoid recomputation. Propose an owner-reviewed migration and rollback path.

## 5. Workloads and scheduling study

Measure these separately: (1) ordinary next-draw work with all installed variants, (2) missed draws/catch-up,
(3) a single new expensive variant's historical walk-forward, (4) a batch of new variants, (5) full historical
rebuild, (6) no work due / report-only overhead. Both games, lightweight and heavy methods, including a
long-running method, uneven task durations and the new methods available at activation. Clarify whether the
existing draw-major order is required or whether bounded scheduling of independent target computations can
preserve the exact same semantics. Distinguish the historical walk-forward calculations from genuinely
prospective forecasts; do not redesign evaluation or reporting to make a scheduler faster.
Compare useful throughput and latency; a normal update may not justify extra workers while a full rebuild
might. Use the serial route for work where parallelism costs more than it saves, if the final design permits.

Progress should remain meaningful under concurrency: parent reports game, current phase, completed/total
eligible forecast tasks, active workers or long-running task identities, failed and pending work, elapsed
time, last progress and durable-write counts. No misleading percentage when work estimates are unknown.
Avoid noisy interleaved worker prints. Provide rate-limited updates and useful failure diagnostics, even
during one long task. Keep normal operation easy to read on the owner's PC; verbose diagnostic detail optional.
The existing job log should remain useful; record effective worker count and execution mode, runtime
and worker failures in an appropriate existing or explicitly approved format.

## 6. Evidence and acceptance plan

First establish an unchanged serial baseline and profile phase times, CPU-seconds, elapsed time, process
startup, input preparation, calculation/verification, writing and reporting, memory, paging and disk I/O.
Measure on invented histories first; no live results fetching by either AI and no actual data work without
owner authority. Use matched isolated tree copies, frozen inputs, identical variants/configurations and
environment. No live update during equivalence/timing comparisons. On owner-authorised Windows runs,
compare 1, 2 and 4 workers on both PCs, and higher counts on the 3900X only if useful. Four workers may
saturate the i5; test responsiveness, RAM and paging (16 GB total) as well as elapsed time. Record cold/warm
runs, repetitions, medians and variability. Separate startup and end-to-end gains from kernel speedups.

Require exact forecast content/digests, scores, ranking, TOP/WORST and accepted record semantics for the same
inputs, not merely matching aggregate hit counts. Compare OV-1 and reports on the same scientific basis;
explicitly identify legitimate run-envelope/timestamp/chain differences and compare canonical scientific
content separately. Never discard unexplained differences as "metadata". Validate all eligible targets,
insufficient histories, method failures and missing methods; both barrels and both games.
Test schedule variation, repeated runs, worker counts, one worker vs existing serial, long tasks,
worker exception/exit/hang, Ctrl+C, parent interruption at publication checkpoints, restart from partial
work, malformed or misrouted result, lock conflict, paths/encoding/CRLF/LF, and memory/queue limits.
Include negative/mutation tests that demonstrate detection of scientific mismatch or leakage, invalid
publication and unsafe recovery. Check existing full suite and template impact. Windows qualification is
essential; cloud/Linux success alone is insufficient. Agree measurable performance acceptance criteria
before inspecting timing outcomes; no promised 4x gain. If not worthwhile, retain baseline and close.

## 7. Proposed collaborative workflow and gates

1. When the owner activates, Claude and ChatGPT independently inspect the living system, assess A-E (or
   better alternatives), identify hazards, propose minimal useful scope and benchmark designs. Write their
   initial views separately before comparing. Reuse relevant stage 8 and previous WF-1 findings.
2. Compare, resolve differences and jointly recommend an approach or no build. Keep a short decision
   table (agreed / varied / open / rejected) with evidence, tradeoffs, and important owner decisions.
   Ordinary choices by consensus under current owner delegation; important ones go to the owner.
3. Submit one coherent proposal with exact architecture, task and failure contracts, file/lock/fingerprint
   effects, test and recovery plan, benchmark matrix, installation and rollback; owner ratification required.
4. Only on separate GO implement in isolation, independently review, qualify in DEV/QA as directed by the
   owner, then consider adoption. The owner alone authorises PC runs, installation, real-data work and PROD.
   Retain the serial runner; avoid unrelated changes. Update manual/template only as justified.
5. If Claude's quota runs out during paper or development, the owner may temporarily transfer design/coding
   to ChatGPT. Preserve stopping point, pinned commit, decisions, tests, unfinished work and next steps.
   Do not treat self-review as independent approval. Claude independently catches up and reviews when
   available; owner decides any interim gates. No automatic role transfer is authorised here.

## 8. Open questions for activation

Which workload dominates and is the cost substantial? Is the method-per-target seam sufficient, or do
single-method backfills need bounded target parallelism? How do dynamic imports and independent verification
behave in a spawned process? How is task-specific permitted history supplied without excessive copying?
What precisely is the failure/cancellation policy and bounded timeout implementation? What is the safe
fingerprint and prospective-evidence migration? Does any method have stateful globals/native threads?
What is the simplest deployment that preserves serial recovery and avoids duplicated scientific code?
Will four workers fit and improve the i5's performance without paging? What are the owner-approved acceptance
thresholds and maximum scope? What is the exact secondary-tree setup, disk usage and SUBST mapping?

Deliverables when activated: joint investigation paper, evidence and alternatives table, recommended design
or closure finding, open questions for owner, and only after approval a reviewed implementation plan.
For now: record this pointer in the normal continuity/roadmap/reminders at the next appropriate update.
Do not interrupt E12/E28/E31 or other current method work. No code or PC work authorised.
