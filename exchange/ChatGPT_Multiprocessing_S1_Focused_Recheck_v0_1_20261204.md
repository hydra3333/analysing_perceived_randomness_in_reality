# Multiprocessing S1 - focused recheck of corrections

4 December 2026. Read exact commit 298708df74dab05e050efc90b417998e3aa0e8ea, entry666,
Claude_Multiprocessing_S1_Corrections_v0_1_20261204.md, complete
work_pool.py and test_research_work_pool.py, settings/guard corrections.
RAT-140/141/142, owner GO entry664 and timing direction entry665.
Static review only. Author 34 pool tests, three runs, 1051 full suite
cloud OK; no independent execution or Windows qualification.

VERDICT: CONDITIONAL PASS, narrow residual findings S1-R01..03.
State-machine approach accepted; no architecture change requested.
Do not advance to S2 yet. Windows S1 gate remains mandatory.

## Disposition of C01..05

C01 substantially corrected: ownership before start, close unused
ends, genuine start failure PoolFatal, force only for permitted
conditions, preserve unproved handles. Residual R02/R03 below.
C02 substantially corrected: all live sentinels and per-worker states,
unexpected exit incl idle/discarded and after STOP nonzero, reply
shape, ack key, tests. Residual R01/R02 below.
C03 natural first Ctrl+C handled, forced subsequent SIGINT masked.
Blocking transfers explicitly admitted, actual Windows gate not
passed. Residual cleanup exception R02; no new scheduler proposed.
C04 bounded discard, one active iterator, delivered not written,
progress with true dispatch age: accepted for parallel path.
C05 settings and targeted tests accepted; no new settings concern.

## S1-R01 (blocking, small validation correction)

_take, acking branch evaluates len(message) before ensuring it is
a tuple. A received None or integer raises TypeError instead of
PoolFatal; a list is also not a valid message. Add exact tuple/arity
guard before indexing/len and ensure every malformed ack remains
PoolFatal. Test non-tuple, not just wrong key (current worker_wrong_ack).
Apply same shape invariant throughout. For clarity also compare
hello PID to the owned Process.pid, task number exact int (not bool)
and consistent Reply success/error fields. Trusted protocol, not a
new security framework. Inline _sharing returns before checking
self.active, unlike parallel; move the guard before inline return
and test same one-phase rule at 1 and 2 (snapshot must not change
mid-phase). C04 otherwise closed.

## S1-R02 (blocking): unexpected parent wait/cleanup faults

Concrete remaining escape: _poll calls connection.wait unguarded.
An OSError/ValueError from the wait (e.g. invalid/broken handle)
escapes as an ordinary Exception, not PoolFatal. During
_end_naturally only KeyboardInterrupt/PoolFatal caught; the same
exception, or TypeError from malformed ack (R01), bypasses
_release entirely and may leave owned workers alive. Also the
cleanup progress/diagnostic self.say can raise (e.g. redirected
output pipe closed); in _force_end or _release a failed diagnostic
can bypass processing remaining workers. Preserve owned handles,
do not let reporting errors interrupt cleanup. Classify actual
transport/wait failures as PoolFatal with context; isolate
nonessential diagnostic failures in cleanup; if genuinely unrelated
parent error, natural end, not new force permission. If a worker
cannot be proved gone, propagate WorkersNotGone with retained
ownership, not a bare ordinary exception. Test planted wait
failure during run and during natural end, and a failing say during
cleanup, remaining workers all joined or explicit unproved state.
Do not use blanket force for every parent exception.

_send currently catches every Exception from Connection.send as
PoolFatal, including a parent-side unpicklable task or shared value
before any bytes sent. Such a parent data error alone is not a
worker failure under RAT-141. Distinguish pre-send serialization
failure (ordinary parent fault, natural drain/join) from actual
broken transport/worker/protocol failure (PoolFatal). Small
explicit serialization boundary if needed; do not add unnecessary
message copies without measuring. Likewise startup context/
Pipe/Process construction exceptions before start distinguish
genuine inability to start a worker from unrelated parent fault.
Do not expand D1. A simple tested classification is sufficient.

## S1-R03 (integration gate, not request to wire jobs in S1)

WorkersNotGone is a useful explicit signal, but merely throwing it
does not retain tree locks: actual FileLock.__exit__ and inherited
install/copy outer lock need S2 integration. Require proof at
S2's review that no own OR outer lock is released, no backup/job
completion while exits unproved; no routine PoolFatal catch that
erases this distinction. A child nonzero exit alone is not enough
if outer installer releases its lock. Agree smallest mechanism
when integrating, no broad lock redesign or manual process kill.
S1 test a lock-like boundary only; actual integration gate before
using mechanism on real tree.

Startup ownership test interrupts AFTER original process.start()
returns; it does not cover Ctrl+C inside the Windows spawn
implementation before Process.pid becomes available. Include that
race in actual S1 gate or mask/defer interrupt across the short
startup registration boundary and test pending stop. Do not claim
registration-before-start alone proves ownership if start partly
succeeded internally. Check actual partial startup, second Ctrl+C,
large send/recv both directions, mid-frame death and heartbeat as
agreed in turns9/10. STOP sent to idle only after reply drained;
a clean exit before consuming STOP should not be mistaken for
normal STOP (check death before sending; explicit acknowledgement
if needed by fault test). Keep small protocol.

## Next

Focused correction R01/R02, then S1 static recheck and the
planned section 2A Windows qualification on scratch DEV only
with owner's word. R03 lock integration to be proved in S2
before real use, startup race in S1 gate. No Windows result
claimed and no S2 advance before gate. No cache/template change.
Timing in S2 as entry665 and prior review; no new owner decision.
Existing backups and install order DEV, QA trial, PROD unchanged.

END.
