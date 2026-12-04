# Multiprocessing S2 - independent implementation review v0.1

4 December 2026. Exact commits ff221d380fee3df7a345241725e0a4f7906e2aeb
and 79c89555ed1d9c519e111b501512be370ce0bc50, entries673-674.
Reviewed revised covering note, research_job ForecastFeed/publication/
endings, forecast_engine, tree_lock, install/copy and child wait seam,
new job-worker tests and changed fixture/install/copy tests, relevant
ratified design clauses and old append path. Static review only;
author 1075 suite tests before window removal, 163 affected tests
after removal; not a new independent execution or Windows S2 pass.
RAT-140/141/142, GO664, timing665, S1 Windows PASS a6fefd5.

VERDICT: CONDITIONAL PASS. Architecture, removal of eight-draw window,
parent-only ordered publication and ordinary failure intent accepted.
S2-C01..04 for focused corrections; C05 proof/wording qualifications.
Do not start S3 until focused review. No further change to S1's
mechanism requested.

## Independent exact identity check (owner's explicit question)

Fetched work_pool.py separately at Windows-qualified 37ccd52,
S2 ff221d3, corrected S2 79c8955 and main:
37ccd52: Git blob 4da129c23233707abe12147dfd49e152d8e5525c, 36491 chars.
ff221d3: Git blob fd3882103185be28cca5f2e8f6fecf0189e04f7b.
79c8955 and main: 4da129c23233707abe12147dfd49e152d8e5525c, 36491 chars.
Actual returned content equality also checked. All ASCII/CRLF, same
bytes; claim VERIFIED. S1 qualification of this mechanism stands.
S2 integration is new and needs its own proof, not a repeat of S1.

Owner KISS decision entry674: concur. 4x workers bound on outstanding
tasks sufficient without eight-draw horizon. 120 tasks at max30,
only under two draws' worth when all 64 variants due; with sparse
due variants actual draw distance can be larger (not a problem).
Discarded work can also arise from ordinary parent fault/owner stop
and other abandoned tasks; no special eight-draw limit needed.
Keep design1.7 as varied by entry674. No template/method change.

## S2-C01 (blocking): classify and validate application replies

ForecastFeed.answer_for checks reply.ok, fingerprint, game/family/
variant/target, independent view digest at parallel count. Good.
But it assumes reply.value is a dict of the expected schema:
value.get, value['seconds'], value['kind'], value['content'],
content.get, value['detail'] etc. A structurally valid pool Reply
containing a malformed application value (e.g. None, {}, wrong kind,
missing content, nonnumeric seconds, wrong content configuration)
can raise AttributeError/KeyError/TypeError as ordinary game fault
instead of PoolFatal, or allow a malformed TARGET onto disk.
Under RAT-140 1.6/2.4/6.2 a bad worker reply is whole-job fatal.
Validate minimal application schema, allowed kind and required
fields/types before using or writing, including fingerprint and
configuration consistency, and finite nonnegative timing; no
unnecessary second full method verification. Existing S1 task
number/Reply checks are useful and remain unchanged. Task-specific
identity can be bound via existing Task arguments + explicit small
reply schema/identity; the raised/not-loaded paths also need
unambiguous context (do not treat a snapshot/identity mismatch as
ordinary method failure). 1.6 names phase/game/token/schema; explain
how existing typed task and reply fields satisfy that contract or
add the missing small fields in forecast_task/ForecastFeed, not
work_pool. Parent snapshot token includes game/version/digest;
worker shared(token) gives the object but only successful content's
view digest is checked. Validate shared results identity against
expected token/metadata (including actual bytes digest once per
snapshot/process if needed, not repeatedly on every target);
a bad/missing snapshot is infrastructure failure even if the
calculation would raise. No independent file read by worker.
Do not need to validate abandoned method's scientific content
(1.6 permits dropping); actual worker death remains fatal even
for discarded tasks. For application-level infrastructure errors
already delivered to feed, do not quietly reclassify as ordinary
calculation failures. Distinguish legitimate raised method errors
from wrapper/identity faults.
Targeted tests for malformed outer application value, bad kind,
inconsistent identity/configuration, wrong shared snapshot or
raised result's context. No worker mechanism change necessary.
Inline digest check omission accepted (same input/reference call);
other checks still apply at every count. Preserve NO_FORECAST
semantics and old ordinary-method warnings.

## S2-C02 (blocking): flush on interruption without losing STOP

Both append loops now finally sync touched lists; intent accepted.
However each adds the list to touched only AFTER append_line,
state.targets/score_contents update and other work. If Ctrl+C or
a fault lands after bytes appended but before touched.append,
finally never syncs that list. Register list immediately BEFORE
attempt to append (after header/torn-tail setup), so even partly
appended or interrupted writes are covered. Current checkpoint
test interrupts after registration and misses this boundary.
More importantly, a sync_list OSError in finally can replace an
already-propagating PoolFatal or KeyboardInterrupt. Example:
earlier forecast appended, later worker dies, sync fails; the
outer game scope now sees ordinary OSError, may close/drain,
continue another game and backup, violating 6.2/6.3/6.5.
Attempt all touched syncs, preserve original stop/fatal (including
WorkersNotGone), report sync failure truthfully; do not claim
durability where failed. Ordinary sync error keeps existing
ordinary failure semantics when no stop was already propagating.
No arbitrary hard timeout, new persistence scheme or power-cut
guarantee. Test interruption between append and bookkeeping and
sync fault coincident with fatal/owner stop (no next game/backup).
Include score-side interruption, retry equivalence and torn tail
as appropriate. Avoid changing S1 worker code.

## S2-C03 (blocking): lock-kept result must survive diagnostics

Normal paths are correct: WorkersNotGone escapes run_locked,
own FileLock retains, HeldLock leaves its file, run returns 5,
install/copy keep destination lock before printing and release
other locks. Tests demonstrate those paths (own exception planted
after actual workers joined, outer exit code mocked).
One concrete hole: run's except WorkersNotGone calls say(...) BEFORE
return EXIT_LOCK_KEPT. If output fails (closed pipe/encoding/I/O),
this raises an ordinary exception and child no longer returns 5.
The inherited parent, which only keeps on 5, then removes its
destination lock despite unproved exits. S1 explicitly insulated
cleanup diagnostics for this reason. Ensure reporting cannot
defeat lock retention across actual child boundary. Consider
minimal explicit durable keep indication in already-held lock if
necessary (preserve held-key validation) or equivalently robust
exit/outer policy; no broad lock redesign. A failed diagnostic
must not turn unproved exit into ordinary code1; also account for
unexpected child status/interrupt at the return-to-keep boundary
proportionately. Ordinary known cleanly handled child errors
should still release lock; no new claim for arbitrary external
parent kill/power cut. Check actual research_command exit
propagation and install/copy run_job_of wait path; targeted test
for failure to print lock-kept diagnostic and no destination lock
release. Actual inherited subprocess/Windows launcher integration
proof still needed before real installation, not merely mocked
return code. No backup/completion on WorkersNotGone.
Existing S1 Windows result stands, no change to work_pool.

## S2-C04: honest timing and endings (small)

Timing outside scientific lists/digests, perf_counter around
compute_target, sum/mean/max by variant, top five by total, parent
dispatch age retained: accepted. Label number of calculation calls,
not forecasts, since raised or NO_FORECAST calls are counted.
Dropped figures only count replies already delivered to ForecastFeed
and found unused; Workers.run.close/_settle_all can discard other
calculated replies internally without delivering them. Therefore
"Calculated ahead and not used" is not an exact total of ALL
speculation. Label observed/received dropped count/time as lower
bound or count available dropped replies, do not change qualified
work_pool merely for timing. Log the available dropped totals as
operational metadata, separate from used per-method time, if
displayed (currently job log omits dropped). No requirement to
recover elapsed from a dead worker or never-run task. Avoid
traceback formatting overhead in failed compute duration if easily
captured immediately on exception. No calculation clock affects
scientific decisions. Test an ordinary failed/NO_FORECAST call and
a zero-work job, and the observed-drop label/count, exact values
not compared across processes. Existing log compatibility, user
manual explanation in S6.

run catches KeyboardInterrupt around the entire job, including
AFTER write_job_log or during backup. Its new unconditional final
message "no job log line and no backup were made" can be false
if stop arrives at this late stage. Distinguish worker-phase
stop (no log/backup) from interrupt after log or backup began:
report actual completed/attempted status, do not remove existing
log/backup or claim otherwise. No need to change owner's policy
about a pool-fatal/owner-aborted calculation. Clarify late
post-calculation stop boundary in manual. Update run docstring
exit3/4/5 and stale tree_lock no-process-ending words during
current change or S6 per agreed rule.

## S2-C05: proof and choices

Evidence useful: ten toy methods exceeds 2-worker bound, fixed
clock and same tree restored, identical science files/warnings/
endings at 1/2, ordinary import fault, worker death/retry,
missing snapshot, independent view digest mismatch, method
fingerprint mismatch, ordinary first game fault + second game
continues. Cloud suite before owner variation, affected tests
after. No claim old pre-multiprocessing engine equivalence based
only on new1/new2 comparison. Keep agreed full original vs new1
and new1/2/4 proof with both games, old/new provenance differences
enumerated, real methods and correction/retirement/foreign/held,
catch-up, NO_FORECAST, fail and retry, reports/OV1 equality and
Windows tests as later stages. S2 Windows 4-worker and actual
launcher/locks/integration checks before installation; no new
S1 gate, no need repeat the exact S1 tests solely because S2
used it. Continue to enforce no worker writes, N-1, game
separation and unchanged science. No forecast time in contents.
Choices 1-5 in covering note supported as qualified above;
traceback text intentionally changes (warning text same); exit
codes fine and manual S6; window removed. 163 tests after removal
are targeted evidence, not 1075 full suite of revised version.
Follow owner DEV -> trial QA -> PROD and separate PC GOs.
No changes to living code, data, PC or other governance files
by reviewer. Focused recheck S2-C01..04 before S3.

END.
