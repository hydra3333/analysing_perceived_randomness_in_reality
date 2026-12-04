# Multiprocessing S1: independent implementation review v0.1

4 December 2026. Reviewed exact build 534c619aba95fe1bd845920b0043def413a4a780,
main 2e9ef3538fccced44df260dcd4ef7028d86ffa89, entries 662-665.
RAT-140 design, RAT-141 hard rule, RAT-142 file-form amendment; build GO
entry664. Owner's order DEV test, trial QA install, then PROD, each PC
step on his word. H2 v37 RAT-143. Timing direction entry665 read.
Independent static review of all five changed files/diffs, full new
work_pool.py and 19 test cases. Author's cloud 1036 OK (583s) accepted
as author evidence, not independently run. No local/Windows run.
S1 is not connected to jobs yet; no actual lock integration to test
until subsequent integration. No code/data/PC changes by reviewer.

VERDICT: CONDITIONAL PASS, S1-C01..05, then focused recheck.
Architecture accepted. Do not proceed to S2 until S1 corrections and
ratified Windows gate, or explicit owner-approved change to gate.
No redesign, no speculative optimisation. The 19 tests are useful
but do not establish all the failure/lifecycle guarantees.

## S1-C01 (blocking): startup/cleanup cannot lose an owned process

work_pool.Workers.__enter__: creates parent_end/child_end and calls
process.start(), then appends Worker only AFTER child_end.close().
If start raises, the parent end of that pair is not explicitly
closed, and if interrupted just after a successful start but before
append, the started process can escape self.workers. Further,
except BaseException -> _end(by_force=True) -> raise rethrows
e.g. OSError/RuntimeError from process.start as ordinary Exception,
not PoolFatal as RAT-140 6.2 requires. Blanket forced end on any
parent-side exception is wider than RAT-141. Register/track the
owned process and both ends safely throughout startup, including
partial start, and ensure explicit cleanup of never-started objects;
use a small interrupt-safe startup ownership boundary as necessary.
A genuine worker-start/protocol failure is PoolFatal with phase,
worker, reason; owner interruption remains KeyboardInterrupt; an
unrelated parent failure is not licence to terminate healthy workers.
Do not invoke join/terminate on never-started process objects.

_end currently finally sets self.workers=[] even if terminate(),
_stop_naturally(), join(), signal or close-related operations failed
before all exits were proved. A single cleanup exception can abandon
remaining owned live workers and falsely clear the proof. Ensure all
owned workers are accounted for; handle expected race/pipe failures,
check all exit proofs, preserve handles until confirmed gone. Never
release an enclosing lock merely because cleanup threw; no successful
end after incomplete cleanup. No time-based kill, no PID/name kill.
Close owned endpoints and release process handles after proof as
appropriate (tests may retain handles for checking exitcode).
Tests: planted start failure after first worker starts, interruption
at registration boundary, startup unexpected/invalid hello, cleanup
fault with remaining workers, no lost handles, proper exception
classification. Windows proof required.

## S1-C02 (blocking): death/protocol failure even when idle or discarded

_wait builds objects from busy workers ONLY; if not busy returns [].
_receive at startup/broadcast reads one pipe directly; _drain only
watches busy. _stop_naturally silently removes a dead worker, ignores
malformed/out-of-turn messages in _settle, and _end treats any
non-None exitcode as success (even exit 7). A worker can reply, die
while idle, then the last run returns normally and natural cleanup
accepts that death; similarly a failure on a discarded task can
be lost during shutdown. If a pipe and sentinel are both ready,
_wait prioritises the reply and may never notice the sentinel.
This conflicts with RAT-140 6.2 (any unexpected worker death,
including abandoned work, whole-job PoolFatal). Monitor all started
workers' sentinels even if idle, during startup/share/drain/run and
normal shutdown. Distinguish expected clean STOP acknowledgement/
exit from unexpected exit, including exit 0 before STOP; check
before normal return and cleanup. Preserve existing PoolFatal or
owner stop during forced shutdown, don't classify intentional
termination as new fault. If a worker fails while naturally
draining after ordinary error, now RAT-141 permits force cleanup
of remaining owned workers; surface PoolFatal. Do not swallow
unexpected EOF/broken pipe as successful normal finish.

Validate protocol message shape/type/arity/kind/task number and
Reply type/schema before indexing or consuming; validate startup
hello and share/drop acknowledgement including key (not just kind).
Currently a truncated tuple or arbitrary message[2] can give
IndexError/TypeError or silently accepted value, and _settle may
leave a worker marked busy forever despite it waiting for next
command. Classify malformed/unpicklable transport as PoolFatal,
not method failure. Task-specific phase/game/token/fingerprint/
view checks remain S2-S5 integration obligations, not demand for
scientific knowledge in pool. Keep protocol small.
Tests: worker exits immediately after correct reply, idle death
while other task slow, discarded task death, death at final cleanup,
bad hello/ack/reply incl malformed, unexpected clean exit.
No need for general security framework for trusted IPC.

## S1-C03 (blocking): Ctrl+C and transfer/wait qualification

_end masks SIGINT from entry even when by_force=False on ordinary
parent error, and _stop_naturally may wait forever for a valid long
task. Thus FIRST Ctrl+C during that natural wait is ignored, not
just the second during already-triggered cancellation. Owner must
be able to stop the job during natural cleanup; only suppress further
interrupts once cancellation/forced cleanup in progress. Switch
from natural drain to authorised own-worker ending on that first
owner stop; no automatic force on elapsed time. Ensure original
fault/owner-stop diagnostics clear.

Startup/broadcast _receive is blocking without sentinel/timed wait;
_wait's timeout only bounds connection.wait, not subsequent recv()
nor _send. On Windows readiness need not mean whole message, so
long transfer, partial frame or stalled transfer can prevent
heartbeat and interrupt detection. Do not assume passing 40MB
whole-message cloud test proves this. Use ratified S1 gate before
S2: actual Windows large payload both directions, death mid-frame,
full pipe + owner stop, natural join while a large reply is
outstanding, partial spawn, real Ctrl+C twice (including first
during natural drain), progress during transfer and head waits.
Observe all handles, startup/ack state, safely end only owned
workers. If blocking transport cannot meet gate propose smallest
correction; not an arbitrary runtime timeout or new scheduler.
The existing mocked connection.wait KeyboardInterrupt test is
useful but not actual Windows console signal or mid-message proof.
Actual inherited lock/job log/backup integration remains S2/S5
qualification as appropriate; can test lock-like context in S1.
User's PC steps separate word. Do not mark Windows PASS from cloud.

## S1-C04: bounded abandoned-state and truthful counters

run finally adds every queued number without an answer to discard,
including UNSENT tasks. These numbers can never reply and are
never removed; _settle also does not remove them. Repeated abandoned
phases leave growing state, contrary to bounded mechanism. Track
only genuinely dispatched unfinished tasks and clear when drained
or pool ended. Ensure a phase explicitly closes its generator before
reuse; document that only one run iterator may be active; prevent
silent loss of replies if accidentally reused concurrently. _drain
should not hide unexpected worker/protocol fault. Test repeated
abandon/reuse with a slow head and many unhanded queued tasks.
Progress counter "written" is actually yielded/consumed, incremented
before caller publication; not evidence a scientific line was
written (law tasks have none, skipped/failed tasks too). Rename to
consumed/delivered, or caller actual publication count in S2; don't
claim writes that didn't happen. Check heartbeat when head completes
and many ready replies/publications, inline path long tasks not
observable until return unless parent has actual progress hook.
No extra method hook required. Keep dispatch age label.

## S1-C05: tests and small settings watchpoint

Settings optional local and same_places unchanged are good, parser
PC validation at entry and one CPU default sensible. settings_from_text
int(text_value) can raise raw ValueError for excessive ASCII digit
length (Python integer string limit); handle as named SettingsRefused
if practical, don't build a special parser. Test absent/default on
mock one CPU, actual bounds and read/restore/create compatibility.
Guard exception narrowly for actual work_pool.py path (not every
future file with that basename); no other forbidden imports relaxed.
New test fixture write_text without explicit newline in
test_too_many_for_this_pc... should name CRLF for project-format
fixture (S6 rule compliance); keep actual runtime writer audit S6.
Tests count: 19 author pass. test_two_workers_are_other_processes
only excludes parent PID, does not assert both workers used. Assert
both owned PIDs on a workload that guarantees both dispatches.
Large replies test checks len/first byte; compare full payload or
digest, especially binary transport and malformed/truncated cases.
No need to expand test infrastructure beyond targeted adversarial
checks and Windows gate.

## Owner's timing addition (entry665): AGREE for S2

Measure each actual compute_target call in the executing process
(inline parent at one worker), monotonic perf_counter_ns or
perf_counter, around compute/readout/verify as a single calculation.
Exclude pipe transfer, queue wait, parent publication/scoring,
startup/import if outside compute_target; say what is included.
Capture elapsed for ordinary failed calls too, do not invent elapsed
for worker death/no reply or skipped/unstarted tasks. Per game and
variant: count actual returned calculations, total seconds, mean
and max (optional number failed), show slowest by total and/or
max (label clearly), keep all per-variant summaries in job log if
useful. Distinguish discarded speculative calculations (real CPU
work, not scored/published) from accepted work; simple counts
and totals enough, no per-draw timing files or timer overhead
inside method. Sum of worker wall durations can exceed overall
wall time; do not call it elapsed job time or exact CPU time.
Useful to identify costly histories and future acceleration.
Actual completed duration measured in worker DOES NOT retrospectively
make live in-flight age exact. Keep "since handed out" until reply;
a separate worker start event would be needed for measured live
start, not necessary for owner's simple progress preference.
No template/method change. Timing outside scientific contents/
digests, no ranking, seed, inputs or eligibility impact. Existing
job log operational metadata only, tolerate nondeterministic timing
in equality comparator with precise exclusion. S2 tests at 1/2,
failed/abandoned task, zero calculation case, don't compare exact
clock values. Owner already agrees timing in S2; no further decision
needed. S6 as entry665 includes every controlled text reader/writer
incl reporting/updater/deploy/launchers as applicable; no automatic
updater modification, inspect and name any needed changes to owner.

## Next

Focused S1 corrections and independent recheck. Keep S1 Windows
gate before S2; no owner PC action by AI. No new method/template,
cache or ZIP work. No approval to install or delete any files.
Existing old/new fingerprint means coordinated rebuild once after
all slices passed. Relay findings to Claude; Claude records log.
No edit of parked or already concluded design discussion.

END.
