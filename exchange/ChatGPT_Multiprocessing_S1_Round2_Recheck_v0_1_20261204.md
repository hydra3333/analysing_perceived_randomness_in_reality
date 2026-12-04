# Multiprocessing S1 - round 2 static recheck

4 December 2026. Reviewed exact 1406342c7cdaf8f0464c103a4f7167eabc9279d1
(entry667), correction note v0.2, work_pool.py and the new test diff
against the previously read complete tests. Living code blob
007aa460d76759c0e40aca61a5a6210e5e8d8e81. Author 41 pool tests
and 1058 suite tests OK cloud; not independently executed.
RAT-140/141/142, GO entry664, timing entry665. No PC actions.

VERDICT: CONDITIONAL PASS on one small residual (S1-R04).
All R01..03 corrections substantially accepted. The architecture
is settled. R04 can be addressed with the Windows-gate preparation;
no new design round, no owner decision or expansion of scope.

R01: tuple/arity, hello owned PID, exact int task number, Reply
consistency, inline sharing guard and targeted tests accepted.
One small defensive detail: _is should require type(message[0])
is str before equality, so malformed array/object kind cannot
raise during comparison. No general adversarial pickle security
framework; this is trusted IPC.

R02: wait exceptions now PoolFatal, parent pre-send serialization
error remains ordinary, share pickled once, cleanup output isolated,
program startup fault natural vs actual start OSError fatal.
Tests demonstrate author paths. Accepted.

R03: DeferredInterrupt covers start and registration; real SIGINT
tests and STOP acknowledgment accepted in principle. WorkersNotGone
propagation test is not actual lock retention; S2 still must prove
own and inherited installer/copy lock retained, no backup or
completed job while exits unproved. Windows startup/transfer gate
remains as ratified.

S1-R04: STOP acknowledgement readiness/exit race (small but
important to avoid false pool-fatal on normal shutdown).
_poll obtains one ready snapshot from connection.wait, reads the
pipes in that snapshot, then tests is_alive() of ALL live workers.
A stopping worker can send its valid ('stopping',) acknowledgment
and exit AFTER that snapshot (e.g. while parent reads another
worker's reply). Its pipe was not ready in the old snapshot,
but is_alive() is now false; _ended treats state 'stopping'
as death before acknowledgment, wrongly declaring PoolFatal
and ending healthy workers under RAT-141. This is a timing race,
not an assertion that any cloud test failed. A sentinel can also
be observed before the parent has consumed the buffered ack.
Before judging an exited stopping worker, give the pending pipe
message a fresh checked read/readiness opportunity; require a
valid acknowledgment and exit 0, otherwise retain PoolFatal.
Do not accept exit 0 alone or weaken the protocol. After verified
process exit and proper endpoint closure, drain the final ack or
detect EOF; no indefinite wait for an already-dead peer. The
small correction should retain the same state machine and one
watched wait. Add a deterministic planted stale-readiness test
(e.g. wait returns the first worker's ready event, then second
worker sends STOP ack and exits before the parent checks exits).
Retain existing stop-without-ack and nonzero-exit tests.
No need to change protocol, scheduler or design.

Recommend correct R04, include the small kind check, report exact
diff and tests, then conduct the actual Windows gate with owner's
word. S1 static recheck can be tightly limited to that diff; no
S2 before actual gate. The 40MB cloud whole-message tests do not
qualify actual Windows full-pipe/death-mid-frame/interrupt and
progress behaviour. No further owner decision on timing;
entry665 stands, no template changes. No code, data or other
governance files altered by reviewer.

END.
