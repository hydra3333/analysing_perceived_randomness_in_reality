# Independent review — updater fill/catch-up and master game definitions v0.2

8 December 2026. ChatGPT independent reviewer. CONDITIONAL DESIGN PASS.
Basis: main 13d3170d3e7b07ae86fbe97d07d4e89da78fbc97; candidate blob
9277976554de586ea87c2f28ed33f7a01435b0a2; entries 832–834; shared
turns 2–6 and the current status table (no writer in the parked ZIP log).
Read candidate in full, actual updater, profile, command, relevant
research job, reader, identity, variant-list and fixture/test code.
Static review only; no test execution, no PC access, no website contact.
The owner's combined timing and O1(b) are accepted without reopening.
No build GO or ratification. No change to the parked ZIP discussion.

## Findings requiring a focused correction before ratification

UFV-B01 — Coverage of the requested overlap (R2).
The anchor/gap/top proof is sound for the interval from the anchor
upward, including first fill. It does not prove the normal requested
overlap below the anchor. Example on invented weekly draws: an
ordinary search requests numbers 100..120, the last accepted is 119,
and the page returns 105..120 plus duplicate headings sufficient to
pass readiness. All new checks pass despite missing accepted draws
101..104 strictly inside the requested range. This contradicts the
agreed UF-06 membership protection and weakens the intended overlap.
Keep anchor/gap/top if convenient; additionally require membership
of previously accepted draws whose actual recorded dates are strictly
inside the whole requested range (including search seams). Use their
actual dates rather than the weekly-derived dates for this part, as
the existing date warning is intentional. That is a small check
against the already verified master; no new publication clock.
Test a missing leading accepted draw masked by duplicate headings,
a valid old off-weekly-date draw near the lower edge, a seam, and
today unpublished. Retain actual equality of every overlap returned.
For first fill and new draws, anchor/gap/top provide the required
number coverage; no extra rule for a draw dated today. Clarify that
the top is the existing derived expectation, not proof of real-time
availability. If actual off-weekly dates expose a material conflict,
explain it rather than silently alter date semantics.

UFV-B02 — Do not destroy the evidence used by the new empty guard.
The spec correctly notes that settle_infrastructure leaves the
identity, but misses the next step on failure. Actual research_job.py
run_game (832ff) calls fetch_new_results, which catches Refused and
continues, then unconditionally removes the game's SCIENCE_IDENTITY
before open_game calls results_on_file. Thus if only the identity
survives, an updater refusal followed by a failed open can erase the
sole evidence; a later run can initialise silently. This is directly
relevant to the new guard. Preserve that identity when no valid
accepted history can be read. Simplest candidate: move the identity
removal to immediately after successful results_on_file within
open_game (before it mutates science), or another equally small
solution preserving ordinary invalidation and failure semantics.
Check all callers first. Test two successive research-job attempts
with only the prior identity and no master/ledger; neither may fetch
or INIT, and the evidence survives. Test normal valid-history
invalidation and genuine fresh tree. Owner has accepted engine
changes, so no reason to freeze research_job.py at the expense of
this protection. Update scope and fingerprints accordingly.
The earlier residual case where all evidence was already lost is
unavoidable; describe it as a limitation, not proof fresh history is
right. S3 any file is sensible, but retain actual method variant
folders (family/variant, not mere empty parents) as evidence too,
consistent with turn 6. No new registry or recursive scan framework.

UFV-B03 — INIT interruption, malformed state, and honest ending.
Section 2.1 only checks S2 when both files absent; turn 6 required
actual .part-PID artifacts to refuse rather than silently proceed.
Check relevant master temporary artifacts and any actual ledger
temporary artifacts in all applicable states, and fail closed on
unreadable/linked paths (including ancestor junctions, dangling
links; use existing small facilities as applicable, no general
filesystem audit). Existing Store.load_verified_master checks SHA,
draw count/last, but ledger_rows uses permissive DictReader and
append_ledger opens ab; a torn last line with complete early fields
can potentially be accepted or appended to without a separator.
Require a structurally complete final ledger record before append,
no silent repair, and catch malformed data as a named file failure
rather than raw parsing traceback. No new historical ledger-chain
validation. INIT must not append to a ledger that unexpectedly
appears: use create-only semantics for its new ledger and no
replacement of an unexpected master (tree lock is the primary
cooperation boundary; no new transaction system). Existing
replace_atomically uses os.replace, so distinguish INIT from update
in the specification. Resolve section 2.4's duplicate grab-write
step: exactly one grab, before the new checks, then master/ledger.
Test interruption before master rename, between master and ledger,
and during ledger creation/append. Before acceptance writes,
accepted bytes unchanged; after interruption, partial evidence may
remain, not the section 6 test 5 claim that all files are unchanged.
Actual research_command.update_alone ending says results file is
as it was unless an update was reported. This is untrue for a
master replaced/created before ledger or readback failure; correct
the line to report nonclean ending without asserting rollback,
and manual recovery instructions preserve evidence. No deletion
or automatic retry.

UFV-B04 — Strict definitions must match the actual consumer contract.
The JSON's current values and O1 website names match the code.
But section 3.2 does not explicitly require supported exact barrel
IDs/shapes, and section 3.3 accepts any second barrel. Actual
validate_draw fixes main count 7 and header/CSV reader fixes
7 main columns and the game-specific secondary columns; reader
DrawView also fixes 7. A valid generic Barrel('OTHER',...) or a
MAIN selected=6 could pass the proposed generic checks, yet make
the updater/reader inconsistent, with even a traceback before
the promised refusal. Require the known game-specific shape in
the common reader: PB MAIN+POWERBALL (in existing order), both
low=1, selected 7 and 1, no supplementaries; Oz MAIN, low=1,
selected 7, three supplementaries disjoint and feasible within
the range; check exact supported IDs, order and cross-field
relationships. No dynamic generic game framework and no duplicate
production ranges/start dates. Distinguish these schema/consumer
constraints from the independent pins for approved values.
Strictly type all fields including nullable strings/ints and list
shapes, normalise errors with path and reason; full-match ASCII
slug, distinct unambiguous website mappings (not a claim of live
site verification). Clarify whether Era adds main_count or enforces
the current seven-column contract; don't claim existing hardcoded
7 is derived unless changed. Test shape-invalid but generically
valid profiles, both consumers, and refusal before any site fetch.
No new method or reporting work.

UFV-C01 — Recovery and qualification precision (small but required).
R8's clear refusal is welcome for commands that need profiles.
Do not unnecessarily gate the independent Backup.bat recovery
command on a malformed/missing JSON: it should still be able to
preserve the tree. Verify launch ordering and owned lock, with
a focused refusal/backup regression; leave deploy unchanged
unless evidence requires a change. Section 6 test 1 says ordinary
writes byte-for-byte unchanged: updater version/hash, time and
ledger provenance necessarily differ. Compare scientific/master
content and intended ledger fields, not identical whole ledger
bytes. Likewise report SAME means established science comparison
with recognised provenance/time differences; identical accepted
input snapshot, no fetching, existing tools. The Windows scratch
gate and real owner first fill remain separate GOs. Add one
invented end-to-end research-job INIT and repeat/no-new acceptance
using injected updater, not just the standalone reader accepting
the file. The real comparison of fresh master SHA to a saved
PROD ledger for the same last draw is worthwhile and not a
second-source fetch. If no matching snapshot exists, say so;
compare common records if useful. Real-source availability is
not proved by this review. Actual Windows suite time in manual
should reflect measured evidence, not extrapolate cloud time.

## Section 8 dispositions

R1 ACCEPT widened evidence, subject to B02/B03; retain actual
variant folders and fail closed. R2 CONDITIONAL, B01.
R3 ACCEPT both half-pairs VERIFY FAIL. R4 ACCEPT missing anchor
STOP; the obsolete manual widening remedy goes.
R5 ACCEPT keep optional 0..60 requested lookback, never cap
automatic extension. R6 ACCEPT one useful progress line/search.
R7 ACCEPT both imports; retain own-tree paths, adjust test loading,
no runtime path hacks. R8 ACCEPT plain refusal with recovery
qualification C01. R9 ACCEPT future-dated accepted last draw
refusal, do not change the PC clock or speculate about cause.
R10 ACCEPT grab before both checks; B03 exactly one grab and
accurate partial-commit diagnostics. R11 ACCEPT owner O1(b),
three new public names, immutable mappings, fixed authorised
host/address structure; B04 strict shape. The owner's choice
includes the known cost of later website-name edits.
UF-07 ACCEPT specific deferred documentation, no unrelated edits.
Template/boilerplate impact: NONE to method interface or scientific
template; launcher diagnostics and relevant fixtures/tests do
require the focused changes above. No other changes requested.

## Next

Claude on Fable: focused revised candidate addressing B01–B04
and C01. Preserve all other agreed requirements. A single
combined engine change is justified; no added machinery merely to
avoid recalculation. Forecast/score/OV-1 values should be unchanged
on identical accepted input; original provenance preserved in
backups, regenerated past lines truthfully marked after. Only
after focused review and owner ratification may separate build GO
be requested. ZIP remains parked. No need for owner decision on
the small corrections unless genuine material disagreement arises.

Signed: ChatGPT independent reviewer, 8 December 2026.

END.
