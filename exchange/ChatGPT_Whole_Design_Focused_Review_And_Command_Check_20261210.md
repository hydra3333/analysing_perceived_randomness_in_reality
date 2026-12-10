# Independent focused review and ordinary-command continuity check

10 December 2026. Pinned main d7ebb04c174012926fb7f41f387e4bf4e76b13ce.
CONDITIONAL CONCURRENCE. No owner ratification or build authority.
Owner explicitly challenged both AIs for missing the existing ALL
--workbooks recovery command. I acknowledge the concrete failure:
the existing manual Appendix B and section2 already name it.
My prior review should have named it, not merely the individually
requested historical workbook remedy. Confidence must rest on
checked evidence, not repeated assertions of concurrence.

## 1. Evidence and bounded extra check

Actual Claude response 124df50b, exact line diffs of all six
reissued sections against reviewed versions, and cross-check v0.2:
S2 v0.4 3d3511ab; S3 v0.3 8365697b; S4 v0.3 0d389f16;
S5 v0.2 dd7fabf9; S7 v0.3 530a57b5; S8 v0.3 9cc7a03b;
cross-check bd1e6701. Log entries986-987, H1v71. Baseline
v1.2 ee6e93de, prior joint proposals/ZIP/risk/owner decisions
as independently examined in turns6-8 and whole review.
Owner's addendum is a relay, not yet a committed section.
Additional check of ordinary existing command capabilities,
not an audit of speculative faults: actual OPERATIONS_MANUAL.md
sections2,6 and Appendix B, report_job.py 4a95499c lines274-354
and CLI parsing, research_job.py settle_infrastructure and
drop_what_results_no_longer_support, code_identity.py stored
fingerprint, game_state.py list reader, method_flags.py status
semantics; actual REQ08..15,20..28,36 and ZIP v0.9 Z07.
Existing code used to identify existing capabilities and
interfaces to preserve, not as authority over the new design.
Git blobs checked; supplied SHA256 not recomputed. Static only,
no code execution, site, live results or owner PC. Not an
exhaustive code audit, not a guarantee of no remaining defects.

## 2. Disposition of previous six findings

WD-B01: substantive correction made (pre-invalidation look,
unreachable versus damaged, score dependency, no fake decline,
nonclean certificate). One important shared-engine interface
still unresolved, WD-B07 below. Keep ordinary method failure
and existing report qualification, not a new certificate.
WD-B02: PASS. Structural last-row check for continuation,
otherwise reset1, credible held comparison, truthful acceptance
basis, reports trace, ledger version not science. Shared
accepted pair check stays; no audit of earlier history.
WD-B03: substantive correction made, one backup, keep each
valid boundary, preflight only needed retirement action;
remaining empty-history deferred status case WD-B09 below.
WD-B04: substantive correction made, seed accepted pairs,
software-only accepted pairs, external staging, honest
check-only digest distinction; shared engine data scope
WD-B08 below. Current source science means actual current
accepted inputs and stored work, not merely readable JSON;
genuine incomplete/failed work not certified as complete.
Do not confuse a legitimately empty/blocked second OV1 cohort
with a calculation failure; existing scientific semantics.
WD-B05: PASS. Outcome codes and words distinguish completed
receiving/nonclean subsequent job. Remedial command when no
fetch wanted is Run_Research.bat --no-update, ordinary
Run_Research at owner's choice. No new code or mechanism.
WD-B06: corrected evidence fallback and staleness accepted,
but exact actionable warning/remedy and owner acceptance
must include addendum (WD-B10 below).

No correction to B01..06 went materially further than
warranted. Family single backup simpler; no new persistent
state/command. Keep reading notes WD-C01..03 and SF-C01..06.

## 3. Remaining numbered findings (ordinary design interfaces)

WD-B07 BLOCKING - S3 sections2/4, REQ03/04/08/10/28;
SF-C02; existing engine-wide invalidation and global marker.
S3 v0.3 now says an inaccessible file stops that game,
other game goes on, even when step3 is an engine-wide
invalidation. The existing shared engine marker
results/research/INFRASTRUCTURE describes BOTH games' work,
including uninstalled-method lists. The corrected design
must not advance it to the new engine if old-engine work
was left in the stopped game. Otherwise the next run may
take old-engine forecasts as supported (method version and
permitted-view digest unchanged), after the old science
identity is removed. Ordinary engine-change or explicit
rebuild-all preflight: if the shared invalidation cannot
safely proceed for BOTH affected games, refuse that whole
invalidation before deletion or advancing the marker, name
the remedy; ordinary per-game scope remains for other
faults/runs. This is the simplest choice, not new per-game
markers, debts, rollback or crash recovery. When global
invalidation does proceed, remove all affected stored work,
including foreign/uninstalled-method lists, both games'
series/identities; never accepted draw results, and use
ordinary subsequent job to fill. Advance the existing
engine marker only when its scope is truthfully satisfied.
Unknown old engine remains whole remake as ratified.
One modest ordinary regression of preflight refusal on a
shared engine change, not exhaustive fault injection.
No new owner choice required: preserve common engine
provenance and safe refusal.

WD-B08 BLOCKING - S7 section5 and S3, REQ03/08/10/25;
Z07, SF-C02/04. Data and both copying specify accepted pairs,
lists, summary series and science record but omit the
existing shared INFRASTRUCTURE marker. It is provenance of
the copied calculations, not the destination's software.
Today's data scope includes results/research; explicit
new narrower scope must retain that marker (or equivalent
already existing evidence, not a new record). Otherwise
copy from a different engine into DEV or QA could retain
destination's old marker and mislabel source forecasts as
made by destination engine. Check source science identity
and marker agree with the stored work's engine in the
ordinary source checks. Copy the source engine marker
with data/both, leave destination marker unchanged on
software-only. On next no-fetch job compare copied marker
with installed engine, whole normal remake if differs or
unknown, exactly as existing engine rule; same engine and
compatible approved methods may keep sound work. No
automatic recalculation just because moved/copied, no
separate scientific fingerprint. Foreign lists subject to
engine rule. Show expected rebuild in plan, one ordinary
different-engine data-copy test; reuse existing test cases
where possible. This is preservation of decided scientific
logic, not historical-provenance perfection.

WD-B09 BLOCKING - S5 section1 step4 and S7 status preflight,
REQ13/14/15/20, Z06, option A. With both games genuinely
empty, a new retirement has no numerical draws to add.
The words "If there is nothing to add: nothing is changed"
would leave the method active if no retirement file exists.
The same issue for settling malformed retirement when
there are no draw numbers yet. The retirement itself is
the change: create a valid deferred retirement file (no
game draw keys yet, reason as applicable), even if neither
game can have a boundary. Existing flag settles per game
when it gets its accepted history; no new record/marker.
A valid already-deferred retirement with no new boundary
is a no-op. Apply same logic in release and local command,
preserve valid existing game boundaries. Distinguish IO
inaccessible from readable malformed before replacing or
removing status; true STOP rather than treating IO as
garbled. Family one backup, no rollback. One modest
two-empty-games status test, retain already agreed deferred
one-game case. This is a common fresh-tree capability.

WD-B10 BLOCKING wording only - S4 section2, S8 W4/manual,
cross-check v0.2 section6 and RAT163 acceptance. Owner
correctly exposed a remedy both AIs missed. Actual current
manual Appendix B states:
Run_Reports.bat ALL [--workbooks] [--game POWERBALL|OZLOTTO|BOTH]
Actual report_job.py Request/plan lines303-317: ALL includes
all scored draws; request.workbooks adds all to asked set;
latest and requested workbooks are kept, subject to workbook
format enabled. DRAW n selects one game with --game; workbook
request is kept even if format off. This is already designed
in S4's "modes ... and --workbooks", not a new feature.
Accept Claude's addendum. Recommend wording:
"[GAME] No previous report inventory or coverage evidence
found; [actual requested coverage] is being made. If previous
reports were deleted, run Run_Reports.bat ALL --game [GAME]
to regenerate every ranking report, or Run_Reports.bat ALL
--workbooks --game [GAME] to regenerate every scored draw's
workbook as well (workbook format enabled). To request just
one historical workbook, use DRAW n --game [GAME]."
Replace [GAME]/[actual requested coverage] at output.
Both commands default to BOTH if game not specified.
Do not print LAST if owner explicitly asked ALL or DRAW.
Honor explicit --workbooks even in lost-inventory ALL
fallback. Latest workbook automatically made when enabled,
not regardless of settings. Warning no false claim of loss.
Only former selection of historical workbooks is lost;
ALL --workbooks recovers every scored draw's workbook, not
the precise former subset. All reports can be regenerated
without new engineering. ALL --workbooks can be slow/large;
owner chooses. Keep prior evidence fallback and user remedy.
RAT163 residual only: LAST when no coverage evidence survives,
old selection unknown, both regeneration options. Recommend YES.
No separate owner question. Do not claim accepted before owner.
Retain actual --game, DRAW/ALL/LAST semantics in design/manual.

## 4. Ordinary command continuity and cross-check

A bounded crosswalk, not a new deliverable or project register.
Run_Research: existing --game, --no-update, --rebuild,
--rebuild-all and internal --under-lock unchanged; both-game
engine rule as B07/B08. Updater: retain existing --games,
--months-back (minimum overlap 0..60, default5, automatic
extension never limited), --browser chrome/firefox,
--pause (may lengthen, not shorten), source/manners/STOP.
S2 ordinary update says earlier of usual start and last
accepted draw; explicitly read "usual" as owner's requested
overlap, not fixed five. No need new option or test campaign.
Reports: modes and --game, --workbooks as B10; no science/
network. Backup existing no-option local behavior, non-
overwriting name. Make_Installable existing method/ALL/INFRA
and Who_Uses read-only semantics remain; INFRA approved
installer/launchers scope as already agreed. Existing
environment pairs, owner rebuild/versions retained.
Five cross-tree commands intentionally replaced; no legacy
conversion. Install/Copy --show and --older, --check,
scope table, source/target validation, receiver own job,
manual restore/move/seed as corrected. Local retirement/
reinstatement per game as B09. No new command capability
needed. Explicitly keep these ordinary options in new
manual/implementation; do not silently drop any as a result
of launcher refactor. No need to duplicate all CLI detail
throughout sections: short statement in S2/S4/S8 enough.

Cross-check v0.2: map section4 corrected as requested, all
37 homes, index not proof. Walks1/2/5/6/9 substantially
qualified; walk1 unchanged draws should additionally say
"and ordinary checks pass" (already REQ05). Walks5/6
accepted limits, no new guards. Walk9 virgin vs replacement
distinct. Add engine marker/shared invalidation and
deferred empty status to relevant existing walks (one short
line each, no new state/campaign). Update report limitation
with B10. Count section7 PASS: one new persistent record in
QA/PROD, actual code/release artifacts acknowledged, installer
fingerprint already agreed. B07..10 add no state, command,
new archive or separate fingerprint. No change to core
architecture, approved software/ZIP scopes or scientific
method mathematics; no extra machinery for remote faults.
No template mathematics changes; only affected reader/
launcher/manual/test interfaces. Existing Windows proof
and representative regression as agreed, no live execution.

## 5. Verdict and confidence

CONDITIONAL CONCURRENCE, prior corrections largely PASS,
remaining WD-B07..10 (B10 wording). These are concrete
ordinary interfaces, not extra speculative protections.
Recommend settling them and one focused exact-delta
confirmation before RAT163, not another skeleton redesign.
Owner's concern was warranted: I cannot certify that
every design/implementation defect has been found. I
missed the documented existing report option; rechecking
the ordinary commands and shared provenance found the
three other specific gaps above. No blanket claim of
correctness, no unnecessary owner burden. Recommend Claude
independently perform the same bounded ordinary-command
crosswalk against actual prior decisions, plus check these
three cases; don't add a permanent register or bureaucracy.
Owner ratifies only after both AIs concur; distinct build
GO and staged qualification will still be required.
No code/test/site/PC GO. Owner's checkpoint procedure
honoured: commit review, refresh H2/blurb.

END. NEXT TO WRITE: CLAUDE.
