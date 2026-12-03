# Parallel research runner - ChatGPT independent initial view v0.1

3 December 2026. Owner activated only step 1 of section 7 of the parked proposal
(1c2f206). Discussion/design investigation, not implementation or PC GO.
Independent statement: I have NOT opened or read Claude's independent view.
Evidence: main 8da6a0037ed3f1dd38ca3e8f5e64296a9c28408b, static inspection.
No program executed, no accepted results accessed, no benchmark performed.
Numerical speed targets below are my proposed acceptance criteria, not measurements.
The older R-006/WF-1B/WF-1C experience motivates bounded worker counts and
reproducibility; the retired system is not a blueprint to restore.

## 1. Recommendation before comparison

A first as baseline, B first as operational implementation candidate,
with a small, bounded C extension considered explicitly for single-method
walk-forward/catch-up. Do not build D as a general scheduler, nor E as
a new interpreter/thread project. A no-build conclusion remains acceptable.

The primary bottleneck to investigate is the complete forecast calculation
(compute AND readout AND verify), not scoring, which is cheap-looking but
must be measured. Ordinary CPython processes are the natural candidate for
the pure-Python exact arithmetic families; a pool of ordinary threads does
not generally exploit multiple cores for that work. Existing native
libraries may already have internal threads; measure and avoid oversubscription.
No new packages, compiler, interpreter or native algorithm changes.

| Option | Independent view |
| --- | --- |
| A serial | Mandatory unchanged reference; time full job, not just kernels. Retain if benefit insufficient. |
| B same target, several variants | Preferred initial scope: one parent, a persistent pool, draw barrier, ordered commits. Directly helps the owner installing batches. |
| C same variant, several targets | Worth considering, especially E41 or one new slow variant; no scientific dependency between permitted-prefix computations, but publication and failure dependencies exist. |
| D unrestricted hybrid | Reject initially. A bounded contiguous target window is the only hybrid worth considering if B leaves material performance on the table. |
| E threads/native | No free-threaded Python; ordinary native thread profiling only as useful. Not the first solution. |

B is not necessarily the optimal final design. If one variant accounts for
most time, each B draw finishes at the speed of that variant. A first fill
of just one variant gives B no concurrency; that is a structural limit,
not a tuning problem. Consider C while designing the seam, not after
hard-coding a permanent B-only API. Compare a simple fixed lookahead of
2-4 target draws with B's one; don't invent a general dependency graph,
per-method services, shared memory, remote agents or dynamic priority tuning.
I favour B now unless baseline data shows the single-variant problem
dominates enough to justify a bounded window in the first useful release.
The choice of including C is for joint comparison, then owner approval.

Retain the existing command as serial by default (same invocation and
science), a separately named opt-in launcher or explicit worker option
for parallel work, and an explicit one-worker mode. One worker should
call the original inline calculation, not spawn a pointless child.
Default four *calculation processes* in the parallel command, parent
additional. Test 2 on the i5-4670 too. No inferred automatic adoption.
No forked copy of the research job, no runtime monkeypatch as production
architecture, no external wrapper writing forecast files independently.
A launcher alone cannot make the serial loop concurrent.

## 2. Actual engine seams

At the pinned head:
- src/research_command.py and Run_Research.bat validate the tree and
  interpreter, insert only its src and src/methods paths, use the tree's
  .venv Python -I -B -u, main guard. On Windows spawned workers require
  an importable top-level entry and safe startup, not a closure or
  pickled imported module. The child must never execute run_command,
  acquire a tree lock, invoke an updater or execute a job recursively.
- src/research/research_job.py blob 68aa151d23d5970f4d600c6f7ddeefb0a94e1532:
  run enters tree, holds tree_lock (or validates existing under-lock
  key); run_locked discovers variants, settles infrastructure, processes
  games sequentially, writes JOB_LOG, backs up, reports exit status.
  run_game fetches then removes science identity, open_game reads one
  ResultsOnFile, checks flags, settles establishment, validates/rebuilds
  stale lists, drops corrected-result and retirement suffixes. Preserve
  this orchestration exactly. No concurrent games or updater during jobs.
  run_game loops lowest first_target through last_draw+1 inclusive.
  complete_draw calls append_forecasts then append_scores only for
  a target on file. append_forecasts selects state.next_target==draw,
  not withdrawn, in scope (failed excluded). Calls compute_target with
  job.method_of (cached loaded module). On ordinary exception marks
  state.failed, skips that variant for remainder of game, leaves no
  TARGET line; other variants proceed, job not clean. On returned
  content, creates header if needed, cuts torn tail, appends TARGET with
  content digest and envelope, updates in-memory target summary, clears
  list lines cache, checkpoints, then syncs touched lists before scoring.
  append_scores uses stored FORECAST and actual outcome, links content
  digest, appends and syncs. Both OV-1 series, science_identity, reports
  and backup stay with existing controller. A report/backup fault does
  not erase science.
- forecast_engine.py blob d2c071dbd3d5e801723595ac766ca79d4890aa33:
  compute_target(variant, method, results, target) makes MethodTask,
  permitted_view, view digest, computes, read_out, verifies and
  returns (content, detail). No publication. Its content includes game,
  family/variant, target, view digest, configuration.variant_fingerprint,
  seed, status, exact score/ranking/TOP/WORST content. Only explicit
  MethodFailed, ReadoutRefused and verify ValueError become typed
  METHOD_FAILED; insufficient history is typed INSUFFICIENT_HISTORY.
  Every other exception propagates. Its docstring says stops game,
  but actual append_forecasts catches ordinary exceptions per variant;
  preserve actual caller contract, not the misleading comment.
- reader.py: frozen ResultsOnFile holds raw bytes, game, version,
  sha256, first and last draw. permitted_view parses exactly prior
  rows, no suffix decoding, returns owned copies, ordered/unordered
  kind and evidence. OPERATOR_DRAWN_ORDER E31 must survive intact.
  No change to reader or view digest required. Do not pass outcome
  data to method or rely on worker completion order for tie breaks.
- variant_folders.py: Variant describes identity, folder, declaration
  and fingerprint_lines; load_method imports by module path, checks
  resolved method.py location and callable compute/verify. Do not
  pickle Job, VariantState, imported modules, locks, live streams or
  GameRecords. Worker local import cache keyed by verified tree and
  variant, not arbitrary name. Audit all families' dependencies,
  mutable globals and any native threads before qualifying reusable
  processes; new processes may expose hidden module-state dependence.
  Keep no inter-target learned model state unless already scientific
  contract (none approved here). Check helper origins as well as
  entry module, no foreign project import paths.
- tree_lock.py enter_tree/lock and install-held-key arrangements stay
  parent-only. Launcher/deploy code and proof utility must be read in
  the design phase before changing any operational command.

Minimal refactor: split existing append_forecasts into task selection,
calculation provider and unchanged single publication routine. Inline
provider uses original call. Parallel provider submits selected jobs and
returns results to that same publication routine in original variant
order. It must not write anything. Retain checkpoint labels, sync
barrier, count and failure behaviour. Parent can publish each next
ready-in-order result without waiting for all calculations, but score
only once the draw's forecast writes are synced. No global sort of
new records and no reordering within a list. Lazy startup only when
actual parallel forecast tasks due, close pool before later phases
or game transition; benchmark reuse across games only if needed.

Two candidate transport boundaries for comparison:
(a) use existing compute_target unchanged, passing immutable validated
    game snapshot to *trusted* engine worker once per game, task only
    thereafter. Worker never gives anything but permitted view/task
    to method. This matches present N-1 interface and avoids a costly
    full-history pickle on each task. Caveat: whole raw snapshot in
    worker's memory, just as in serial engine; method is trusted
    reviewed code not an adversarial sandbox. Must not expose snapshot
    as method global or initializer accessible through method API.
(b) stronger worker data minimisation: parent constructs precisely
    task/view for each due forecast, sends only that to a pure
    compute/readout/verify helper extracted from forecast_engine.
    No target outcome in worker input. Check owned-array/read-only
    semantics after pickle (NumPy flags may change). Parent builds
    digest once and expects it back; measure IPC and serial reader
    cost. Could send only earlier raw bytes plus engine metadata,
    but never fabricate a new accepted-results version or digest.
I lean (a) for minimum change and distributing existing reader cost,
provided owner agrees existing trust boundary is sufficient and
initializer/cache isolation is proved. If (b) is required, do it by
one shared helper, not duplicate the forecast engine. In either
case no worker reads the current mutable results file itself.
No precomputed whole-history statistic or cache leaking future.

## 3. Scheduling, catch-up and minimal first release

Keep the current draw-major, game-major controller. For B each draw
builds due list from actual state, not a second estimate of eligibility.
No extra history read, no job mutation by child. Use bounded outstanding
tasks (at most 2 times workers proposed), incremental ordered publication
and a finite reorder buffer. Asynchronous completion is not permission
to append out of order. Every submitted task has unique tuple:
game, variant, target, expected variant fingerprint, snapshot identity,
and expected view identity. Bind future to submitted task; reject
mismatched result, duplicate, malformed identity/status, wrong roster,
wrong digest or stale snapshot. Use ordinary existing readout/verify
inside worker, not expensive parent duplicate science; validate returned
record structure and expected identity/digest using existing contracts.
If parent independent digest calculation adds cost, measure it; do not
silently drop a required check to improve timings.

C if merited: within one game, bounded contiguous target window W,
derive each variant's eligible target interval from current next_target,
retirement and snapshot last_draw+1. A future target may be computed
early using only its own earlier prefix. Do not publish it until
normal controller reaches it with preceding forecast/score barriers.
Failure at target t invalidates all speculative results for that
variant at t+1 onward in this job, even if they completed first.
Never use a result past a gap, or accidentally retry a failed variant
at a later draw. Speculative work is not durable and can be discarded.
Window <= a small fixed number of targets and <= fixed cap outstanding
tasks/results; define backpressure so many completed later results
cannot crowd out earliest needed task. Need no checkpoint of scheduling
state; restart reconstructs due work from durable lists exactly as today.
No inter-game overlap. This extends B (W=1) without a new scientific
time axis. Do not change report scoring, OV-1, historical eligibility
or new method establishment to make scheduler convenient.
If one method is extremely slow, C can distribute independent targets
of that one method across workers, which B cannot. A prototype comparison
of B vs bounded C is worthwhile only after design GO. Prefer B unless
additional gain justifies C's failure/recovery proof.

Keep serial default for ordinary job, report-only, installer/copy
child jobs until explicitly approved. This is a significant boundary:
install/copy launches existing research job under parent's lock, and
parallel acceleration of those first fills is likely valuable. At adoption
decide explicit propagation of worker count into those existing calls;
not part of initial experimental runner. Never nest a parallel job in
a second independent job; never bypass --under-lock validation.
No actual new CLI or deploy changes now.

## 4. Failure and Windows lifecycle (proposed contract)

| Situation | Proposed parent action |
| --- | --- |
| Returned normal FORECAST or typed NO_FORECAST | Validate identity, commit in normal order, same score eligibility. |
| Worker reports ordinary calculation/import exception | No line for failed target, mark variant failed in game, preserve other work, exit not cleanly as existing. Retain exception class, context and traceback. |
| Initializer failure, lost/broken pool, IPC/pickle failure, malformed/misrouted result | STOP affected game; no fabricated scientific NO_FORECAST; reject untrusted result and undispatched later results. Preserve durable prefix. Do not silently fall back or restart. Other game only if pool fully closed and ordinary game policy permits it. |
| Parent append/sync/disk failure | Existing STOP and torn-tail/recovery rules; no worker publication; do not imply that earlier bytes cannot have been written. |
| Long task | Parent progress heartbeat and elapsed running time, distinguish queued time. Warning threshold, not forced abort or arbitrary time budget. |
| Ctrl+C/cancel | Stop submitting and publishing new work, cancel only not-started tasks; wait for running tasks to return, retain lock until drained. Report interruption nonzero. No new accepted line from a late result. |
| Hung child | State explicit limitation: cannot guarantee prompt return with current no-process-termination rule. Parent says what is still running, keeps lock, no automatic killing. Owner decides safe recovery. |
| Parent crash/power loss | Children must have no durable writes, no lock token, no updater or publication rights. A stale lock remains if crash leaves it; owner confirms no related job/process before removal. No automatic orphan cleanup by killing. |

Use standard-library ProcessPoolExecutor (spawn explicit on Windows),
or a very small manually managed pool only if executor cannot meet
safe lifecycle. In Python 3.15, do not assume future.cancel or
result(timeout) interrupts running work; do not use terminate_workers,
kill_workers, Process.terminate or automatic pool termination. Note
multiprocessing.Pool context manager terminates on exit, so not a
drop-in safe choice. Need to review actual installed runtime before
implementation. Keep executor lifetime inside tree lock including
exception paths; shutdown waiting/cancel pending, no release while
live work could affect the job. Windows console Ctrl+C may reach
workers directly; test ordinary interrupt/worker exit, not assume
signal behaviour. No watchdog forcibly terminates anything. If owner
wants hard timeout/guaranteed orphan termination, it is a separate
safety policy decision: explain exact tradeoff, not infer authority.
Potential controller crash leaves worker process alive briefly; if it
cannot finish naturally, a safe manual recovery is owner territory.
A no-kill bounded-wait guarantee is impossible for arbitrary hung
code. Do not promise both. No automatic process inspection daemon.

Progress: parent-only rate-limited messages, e.g. every 15-30 s while
work pending, plus existing per-25-draw checkpoints and final counts.
Game, target/window, completed vs scheduled, committed forecasts/scores,
active/queued, oldest outstanding identity and elapsed duration.
If no actual start acknowledgment, say "submitted", not "running for".
Avoid extra IPC heartbeat messages unless useful; parent can poll
futures with timeout to print. A warning is not an accepted result.
Exception summary includes variant/target/worker and diagnostic
traceback (no result values dumped). Record effective worker count,
execution mode and elapsed phase times via existing log schema or
one specifically approved extension. No changing file formats just
for progress. Stop/exit semantics and recovery tests before adoption.

## 5. Fingerprints, rebuild and rollback - important owner decision

code_identity.py blob 953d21741c43d257a3084406df3a6084ab5784a5:
infrastructure_files walks src except method families (keeps _common),
updater, reporting, caches. Thus ANY scheduler source there or
research_job change changes the engine fingerprint. A new launcher
alone changes launcher/INFRA packaging but not engine; it cannot
legitimately opt out of the engine hash by hiding executable scientific
coordination elsewhere. Do not create an alternate writer under deploy
or monkeypatch outside the fingerprint to avoid rebuild.

settle_infrastructure deletes every stored variant result and OV-1
in BOTH games, including foreign lists, if engine hash differs, even
--game single. Existing IN_PLACE_SINCE per method identity ordinarily
unchanged for engine-only change; verify actual flag behaviour.
New envelope target_result_on_file is draw<=snapshot.last_draw;
a historical rebuild legitimately changes false->true, audit before/
after counts shift. Original truly prospective records are lost from
active tree unless retained in backup. Content equality does not
recover their provenance; never copy false marker to newly computed
record or rewrite old evidence. This is the outstanding roadmap
rebuild/provenance discussion, not a reason to suppress fingerprints.

My first choice: qualification on isolated copies, compare old serial
with changed engine serial AND parallel, then owner decides whether
one-time full rebuild plus ordinary verified backup preserving original
records is acceptable. This is simplest honest path under current
scheme. Keep dated original backup and comparison results, do not
pretend active regenerated records were prospective. Existing manual
section 3 and deploy/compare_science_with_backup.py already define
comparison incl exact header/content/type, flags, both OV-1 series,
five allowed directed envelope/audit changes TIME, COMPUTED_IN,
RESULTS_FILE, MADE_LATER, AUDIT_SPLIT; use that comparator, not new
proof system. It explicitly allows prospective-to-retrospective,
which is science equality but not evidence preservation. If owner
requires preservation in active tree, separate migration design and
ratification BEFORE changing engine. Alternative separate scheduler
identity vs scientific engine identity could avoid rebuild for future
non-science changes, but introduces compatibility claims and proof
obligations; not my default, no hash exclusion or restamping now.
Do not change the existing schema solely to avoid a ~49-minute old
full fill (manual estimate, newer actual workload may differ).
Compare benefit with cost of rebuilding every tree and provenance.

Serial selection within same new engine fingerprint does not trigger
a second rebuild. Reverting installed software bytes to old engine
does; rollback after a failed adoption is restore of matched backup
software/results (owner-approved, existing restore), not copying only
old fingerprint or dropping new results. New outcomes after backup
must be handled under approved existing updater/copy/recovery route.
No new migration/recovery utility unless clearly necessary. INFRA
flags, ROOT_FILES (new launcher if chosen), install/copy/restore and
manual impact need explicit review. Methods, updater, reporting and
template scientific interfaces should remain unchanged (template
impact expected NONE, confirm). No deployment changes now.

## 6. File form, secondary PC and scope constraints

Correction to parked proposal section 4: current simple scheme,
file_form.py and H2 v34 say ALL living text CRLF/ASCII INCLUDING
JSONL. Former LF physical-file exception gone. Preserve exact
canonical record digest convention (which may use internal LF bytes
in hashing, not physical file endings). Parent alone writes through
existing writers, no text pipe protocol for scientific records.
UTF-8 decoding only where actual existing interface specifies it;
Windows Unicode paths/traceback console messages should work without
silently discarding characters. IPC typed pickle only trusted local
objects, not untrusted pickle files or network. Explicitly test spaces,
non-ASCII path/console or fail clearly if unsupported by existing
contract, CRLF byte output and redirection, no Git line conversion.
No new files under frozen top level, no lottery access, no real-data
execution by AI, no new dependency, no free-threaded interpreter.

i5-4670 four cores/four threads, 16 GB, Patriot P220 512GB; 3900X
12c/24t authoritative PROD. Secondary PC setup separate, not a
prerequisite for design; actual SSD space, backups, interpreter,
physical path mapping unverified. SUBST aliases only with ordinary
local dirs; no symlink/junction, no duplicate controllers on same
physical tree. Same existing lock path must protect aliases, no
separate lock by logical drive string. Check existing settings
path validation; do not weaken it to make SUBST work. No OS/hardware/
cloud purchase or change. Do not assume four workers plus parent
is optimal on four cores. Profile 2 and 4 and memory before choosing.

## 7. Proposed measurements and gates (agree BEFORE benchmarking)

All correctness/safety requirements absolute, performance criteria
provisional for joint agreement and owner decision. No tuning to
actual lottery outcomes. Existing author test suite 1017 OK at
01fd20f, Windows only 870 recorded before newest methods; refresh
baseline after owner's actual local session. No live updates during
comparisons. Start invented histories, matched snapshot, installed
roster, flags, environment, tree role and benchmark workload;
qualification on owner-approved isolated Windows copies only.
Measure old serial, new serial, 2 and 4 workers; 3900X 8 only if
4 remains CPU-bound and memory permits. At least three independent
runs per key comparison (same starting state restored each run,
not repeated already-complete jobs); five for short noisy ones.
Report median and range, cold/warm imports/disk state and variability,
elapsed time incl startup, teardown, writing, reporting, backup;
CPU seconds across parent+children, peak aggregate private memory,
system available RAM, paging, IO, native thread counts, task wait and
per-variant compute+verify, utilization, imbalance. Profile separately
from uninstrumented timings; no new profiling dependency by default.
Use actual whole-job duration as primary, not sum of worker CPU times.

Workloads:
1. No work due/report-only and one new draw across all variants.
2. 5-10 missing draws across established variants, score-only catch-up.
3. Single expensive new variant E41-like full walk-forward (B structural
   limit); another fast variant, observe whether C earns its cost.
4. Multi-variant install/backfill, including four+ heavy and mixed
   duration methods (represent actual owner workflow).
5. Full rebuild, both games, 64 variants as of baseline; include
   exact arithmetic E41, E12, E28, ordered E31 and native code.
6. Fault cases with partial existing lists, withdrawal, corrected
   result, mismatched fingerprint, short history and no forecast.
Use representative actual prefix lengths and both games/barrels;
do not benchmark only tiny artificial methods. Run same deterministic
invented input across serial and all worker modes.

Hard gates:
- exact every forecast content and digest, scores, rank/tie order,
  TOP/WORST, score links, headers/flags, both OV-1 content; compare
  scientific identity after accounting for real engine fingerprint,
  provenance allowed only documented directed differences. Exact
  type equality; no tolerance that masks changes. Reports same
  scientific cells/text apart from documented presentation/time,
  no byte equality demand for ZIP/XLSX timestamp metadata.
- Full existing suite and focused tests, repeated schedules and
  changed worker counts, suffix alteration and E31 ordered-view
  digest, wrong-result rejection, typed failure vs environment
  fault, failure at earliest vs later speculative task, restore/
  restart serial and parallel, checkpoint interruptions, lock
  refusal, installer held lock, no orphan writes, no hidden fallback.
  Demonstrate actual fault detection; no program kills processes.
  Test hang policy with finite slow task and manual interruption
  scenario rather than automatic kill. If lifecycle cannot be
  qualified without policy change, STOP and owner decides.
- no unbounded memory/tasks, no data writes outside normal parent
  contract, same game separation and accepted results. No scientific
  discrepancy, unresolved safety finding or Windows incompatibility.

Proposed useful performance thresholds:
- Initial acceptance of B: >=1.5x median END-TO-END speedup on at
  least the representative multi-variant backfill/full-rebuild
  workload on i5 (>=33% less time); target >=1.8x on compute/verify
  dominated portion with 4 workers. 3900X should show material
  benefit too (>=1.5x for same bulk workload), not regression.
  If 2 workers meets goal with lower memory, favour it on i5;
  default 4 remains owner preference subject to benchmark.
- Routine next draw and no-work mode: new serial path <=5% or
  <=2 seconds additional median (whichever is larger); parallel
  opt-in may cost startup on tiny work, but if >10% or >5 sec
  additional (whichever larger), recommend serial for that workload.
  No startup/pool on no due tasks. Do not force auto selection.
- C only if it improves end-to-end single-expensive-variant
  walk-forward >=1.5x over B/serial AND gives >=15% additional
  benefit over B on a representative workload that matters to
  owner (single-variant qualifies if that is the workload); no
  significant regression on multi-method B case. If a fixed
  window fails to improve, omit C. Avoid extra complexity merely
  to chase a high worker utilization number.
- i5: no sustained paging caused by workers, proposed >=2 GiB
  available system memory at peak measured normal workload;
  peak aggregate worker+parent private memory target <=10 GiB,
  actual available RAM criterion governs. Report owner-visible
  responsiveness. On both PCs no excessive native thread
  oversubscription. Lower worker count if memory pressure.
- Variability: do not count a single favourable run; all key bulk
  runs should beat serial barring identified external noise;
  if ranges overlap materially, more repeats or no claim.
  No assumed 4x. Amdahl upper bound for p=0.8 parallel fraction
  and 4 workers is 1/(.2+.8/4)=2.5 before overhead; backup/report/
  fsync may dominate. Report absolute minutes saved and estimate
  one-time adoption cost vs expected use. Owner may accept lesser
  speed for low cost or reject greater speed for provenance risk.

No benchmark or code GO from this paper. If threshold fails,
recommend no adoption or a narrowly justified second design only
after owner decision. No speculative optimization of E41, no
new method science or reporting changes.

## 8. Issues to settle in step 2

1. B first vs bounded C in initial scope; quantify single-variant need.
2. Snapshot worker (a) vs prefix-only transport (b); N-1 trust boundary.
3. Optional entry point and one-worker/serial contract; installer scope.
4. No-kill timeout policy and interrupt handling, worker/cache safety.
5. Rebuild/provenance: one honest rebuild+backup or separate migration
   design; owner decision, no workaround.
6. Exact comparison/benchmark plan and numeric thresholds; lower worker
   count on i5 if beneficial; secondary PC separate.
7. Documentation, INFRA/launchers/rollback impact; no template changes
   unless actual interface need. Review of coding standards at design.
8. Role transfer not activated. Compare independent papers only after
   both committed; then shared attributed discussion with decisions
   and open issues, no implementation before owner-approved design GO.

END.
