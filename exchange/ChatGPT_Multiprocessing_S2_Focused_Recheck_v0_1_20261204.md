# Multiprocessing S2 - focused recheck

4 December 2026. Exact ff2543e4879cd10037e25f0a321b624480dd975e,
entry675. Read correction note v0.1, changed code and tests, relevant
existing reader/readout/list/state functions. Author 1081 cloud tests
OK; not independently executed. work_pool.py independently checked
again: blob 4da129c23233707abe12147dfd49e152d8e5525c unchanged from
Windows-qualified 37ccd52. No S1 mechanism change requested.

VERDICT: CONDITIONAL PASS; narrow residuals S2-R01..03. Architecture
accepted, no redesign or owner decision. Focused correction before S3.

C01: substantially addressed (reply schema/identity, fingerprint,
snapshot check, timing, malformed reply tests). Residual R01.
C02: registering touched before append and preserving an original
stop against ordinary sync failure accepted, targeted tests good.
Residual R02 is the interrupt boundary during syncing itself.
C03: durable kept marker plus guarded exit5, outer keeps on mark
or exit5; normal tested paths accepted. Actual launcher/child
proof remains C05. R03 small conservative/error-message details.
C04: calculation count, observed-drop lower bound and logging,
timing of failed call, late-stop distinction accepted, minor
residual R03. C05 explicitly retained, not qualified yet.

## S2-R01 (blocking): incomplete reply can still reach disk

check_reply now validates outer dict, identity and kind, but
value.get('detail') accepts an absent key as None; answer_for
then indexes value['detail'], producing ordinary KeyError.
A FORECAST with barrels={} or barrels={'MAIN': {}} passes the
current check and is appended before summarise_target_line
or scoring discovers missing fields. This is a concrete bad
reply written to a living list, contrary to 2.4/6.2. Similarly
a missing permitted_view_digest at one worker passes, and
content target equality permits floats equal to the draw.
No second computation or full duplicate verification needed.
Use a small structural check of the existing TARGET schema:
required keys including detail, exact types for identities,
target, schema, digest shape even inline; forecast covers
exactly the game's barrels, required record fields and basic
shape/lengths consistent with get_profile (readout supplies
these); NO_FORECAST reason/shape; canonical serializability
before append. Existing readout checks remain the mathematical
authority, no new method semantics. Validate before any disk
append; use PoolFatal for invalid reply, ordinary parent
input/refusal separately. Avoid unchecked equality with non-
scalar kinds/fields and math.isfinite on huge int (OverflowError).
Timing producer returns float; simplest exact finite nonnegative
float contract or safe bounded numeric check, including dropped
negative/bad timing ignored. Targeted missing-detail, missing
barrel/record field, digest and malformed scalar tests at 1/2.
Do not write a generic IPC security framework.

Snapshot _CHECKED currently caches by token alone globally;
token omits first/last range, and same token shared again in
the inline process across jobs skips validation entirely.
The agreed job-scoped snapshot must be checked when newly
shared, not once for that token forever. Include expected range
in token and validate range against raw bytes/profile once
per newly received snapshot (reader.check_results_bytes, no
filesystem read). A job-unique token or cache of the actual
immutable object with bounded lifetime suffices; no expensive
rehash per forecast. Test wrong range and repeated/replaced
snapshot, especially inline. This is small input identity
plumbing, not a new scientific calculation.

## S2-R02: a stop during sync itself

sync_touched now tries all lists on ordinary sync faults and
does not overwrite a propagating PoolFatal/KeyboardInterrupt
with OSError: good. But if the first Ctrl+C occurs in
sync_touched(..., stopping=False) after the loop, the call
is outside the append loop's try; it abandons remaining
touched lists. If a second Ctrl+C occurs while syncing on
a stop, it similarly interrupts remaining syncs (or changes
a PoolFatal to Ctrl+C). RAT-140 6.3 asks for flush before
worker cleanup, subsequent interrupt ignored while stopping.
Use the smallest safe interrupt-aware sync boundary: a first
stop during ordinary sync is remembered, finish attempting
touched syncs then propagate stop; on an existing stop do
not let another Ctrl+C interrupt that cleanup. Preserve
WorkersNotGone priority; no claim of successful disk writes
if sync failed. Test Ctrl+C raised by first sync with more
than one touched list, and a subsequent interrupt while an
existing stop is being preserved. No changes to work_pool.

## S2-R03: small lock / ending qualifications

The marker is good and the existing guard preserves exit5
even on failed output. marked_kept catches all OSError and
returns False; on an unreadable existing lock the holder
should conservatively leave it, not assume it lacks a mark.
Handle FileNotFoundError as absent; other read failures retain
lock with clear diagnostic if practical. Marker write failure
falls back to exit5; keep this dual path. No promise about
simultaneous failure of both channels or external process kill,
as design excludes such catastrophe. In real child gate
include marked lock with non5 child exit and re-entry refusal,
not just mocked code5; actual proof stays C05.

Late stop message now better but back_up_after_the_job returns
normally on a handled backup failure, after which run_locked
sets done to "the ... backup ... was made". If Ctrl+C at closing
lines, this is false. Return actual backup success status or
use conservative wording; also a Ctrl+C during pool-fatal
closing output after log wrote currently falls to generic
no-log message (only write_job_log guarded). Extend late
boundary to closing output and state whether backup failed or
was made; no need to alter policy, remove files or elaborate
new job statuses. Test backup failure followed by stop in
closing lines, and pool-fatal late stop after log.
Move the unittest.main guard in test_research_job_workers.py
to end (new tests currently appended below it; discovery
works but direct execution misses them). Keep C05 proof.

END.
