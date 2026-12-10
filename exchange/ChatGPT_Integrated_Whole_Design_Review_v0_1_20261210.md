# Independent whole-design review - integrated self-repair and ZIP design

10 December 2026. Pinned main d830d73cf694bcb46d69d005f9c7a749bbe36c8e.
CONDITIONAL CONCURRENCE. No owner ratification yet. No code/test/site/PC GO.

## 1. Scope and evidence

Read the actual nine design documents at the pinned commit (frame
5222a973; S1 104933cf; S2 2c912a3d; S3 450ee245; S4 f18873a4;
S5 3b32b82c; S6 c20385c0; S7 a28db21f; S8 182ed4e8),
and final cross-check 8e38dc60. Read the decision log through985;
baseline v1.2 ee6e93de checked against candidate r2 aa1ddcf6:
entire body from section0 identical, header issuance only.
Prior actual examination of all 37 requirements, 26 joint proposals
v1.1, ZIP v0.9, all57 risk treatments v0.7 and applicable owner
decisions in turns6-8 remains the reference (same agreed source
versions, later owner decisions prevail). Applied SF-C01..06, actual
prior joint approaches, not just the frame/author trace table.
Read actual reader.accepted_last_line, science_identity and reporting
inventory for specific integration questions; code is evidence of
existing primitives, not authority over the new design. No execution,
no live results/site access. Git blobs verified, supplied SHA256
not independently recomputed. Review on Opus/Fable corrected drafts
as requested, extra vigilance. No software changes.

Architecture accepted: one ordinary hole reconciliation, one
installed expectation record, ordinary reports inventory, external
receiver, reuse existing locks, no pending/owed marker, deliberate
change registry or exhaustive recovery campaign. Keep scientific
rigour; no special value attributed to computation date. Full
remake acceptable where simpler; no exact affected-boundary
engineering merely to save time. Restore/fresh ordinary remedies,
no mandatory sequence. No loss of desired scopes or capability.
The remaining findings are bounded to ordinary operation and
requirements consistency, not new architecture.

## 2. Blocking findings (correct before whole-design concurrence)

WD-B01 S3 sections2-4 / S1, S4; REQ03/04/08/09/10/28;
SF-C01/02, joint4/6, risk17/18/20/24/39. Make the order and
scope of existing safeguards unambiguous.
(a) Step2 compares for every game whose records/lists may be
invalidated, including both games on an engine change or explicit
rebuild-all even with a one-game run. Read prior record/flags
before destruction; distinguish inaccessible path/IO from
missing/malformed data, including flags and identity. C07 says
nothing is deleted for an inaccessible list, but step3 deletes
before section4's check. Apply the true STOP before affected
destruction, not only after; no new interruption machinery.
Readable malformed retirement stays skip/nonclean, malformed
start warn/count-now, not permission errors treated as loss.
(b) A failed/missing calculation or skipped malformed retirement
must not yield an unqualified current science certificate; retain
existing blocked/nonclean reason and report refusal/currentness
rules. Do not certify an incomplete game clean; preserve existing
scope of method failure and other game work. No new record.
(c) The ordinary reconciliation must retain N-1 and score
dependency: if a forecast is removed/remade, its dependent score
must be remade even if a score statistic happens to be numerically
equal. A changed target result alone may leave its forecast.
Missing score alone must not discard good forecasts. S3 section4
find first unsupported forecast/score in sound ordered lists,
whole method/game fallback if uncertain; do not require a fancy
interior patch, exhaustive per-target proof or separate new
mechanism. A legitimate NO_FORECAST remains legitimate; ensure
actual failure is not encoded as legitimate decline. Existing
method/engine/version rules and both OV1 eligibility unchanged.
(d) Step3's engine-wide invalidation and step4 "record is left"
need one clear interface: no old record is to be regarded as
current after its inputs/work were invalidated. Earlier record
may remain as evidence if currentness test refuses; do not make
extra state. Repair alone never invalidates whole game; ordinary
explicit rebuild still does.

WD-B02 S2 sections2/4/5/6 / S3/S4; REQ04/05/06/07/28/33;
joint2/3/8/16; risk3-6/10/48/51, RAT162. Keep C03 version1
on replacement. "Whole (header right and every line ending
properly)" is insufficient to establish a continuable ledger:
a CRLF-terminated last row may have wrong number of fields or
nonnumeric version or invalid digest. Reuse the structural
portion of the existing last-line check, separate from matching
the currently held master. Append only if last usable row is
structurally sound; otherwise replace at1 and warn lost history.
No older-history audit or salvage. Existing reader's accepted
pair check remains shared, including actual master hash/count.
A credible held file must not be overwritten on disagreement.
Comparison warning must say missing/differing draws in the
overlap and the limits, including no comparison; do not imply
previous acceptance merely because a held file is credible:
if saved after verification against fetched official history,
say that truthful basis. Old-file comparisons remain accepted
files, never grabs. Newest download only; failure to tidy is
ordinary visible residual, no retry campaign. Explicitly retain
reports as a possible prior-game trace (REQ05). Scope: website
STOP ends both games' further fetching in the job, accepted local
data can still be worked and run nonclean; a conflict on a valid
accepted pair doesn't automatically erase accepted local history.
Cross-check walk2 is true only when the repaired game's pair
is not accepted. No assertion that ledger version reset alone
changes science; refresh ordinary science identity after repair,
reports check actual inputs. No extra proof or forced remake.

WD-B03 S5 section1 / S7 sections3/4; REQ13/14/15/20;
joint11/23, Z06, entry925. Preserve existing valid retirement
boundary per game even when another game's deferred draw is now
settled; S5 step4 currently says write each game's next draw,
which can silently move the first boundary. Repeating a valid
status or same release must not redate it. A genuine garbled
file settled by owner command is different; use new known
boundaries, defer absent game, don't guess. Plan the family
selection and refusals before changing any member, one backup
before meaningful change, not one full ZIP for every variant.
A release calls the same status logic under its already-held
lock and existing pre-change backup, not nested ordinary
command/lock/backup or pre-install receipt check mid-change.
C14 preflight of planned status changes accepted; don't require
readable histories to remove a retirement (reinstate) or for
a status already agreeing where no new boundary is needed.
No new transaction or recovery mechanism. Keep no network.

WD-B04 S7 sections2/3/5/6 / S6; REQ18/20/21/23/25/27;
joint19/20/24, Z03/05/07/08/11, SF-B03. Three ordinary
receiving/seed boundary corrections:
(a) Manual seed currently runs --check, which expressly asks
nothing of science, then copies pairs. CRC and role are not
acceptance. REQ23 requires checked first. Reuse the existing
accepted-pair reader already needed for copy; make the seed
check explicitly report that BOTH pairs in chosen PROD backup
are valid before copying the four files. Same check-only
program can report pair validity separately without refusing an
unhealthy backup for a manual restore; no new seed command.
No automatic fallback after source STOP. Preserve clean fresh
seed ordinary catch-up, no copying calculations.
(b) REQ25's pre-replacement contract expressly includes both
games' accepted pairs, source role/scope, usability and horizon
comparison. S7 software-only row demands only installed record;
specify accepted pair check for the source there too, or seek
owner amendment (not recommended). Preserve target data on
software-only. For data/both validate current source science
(including not blocked), not just record syntactically readable
or matching a few hashes; target ordinary reconciliation still
checks source list version and actual permitted history. Do not
demand software equality for data-only or current target science
to receive good replacement data. Source not live. Show same-
draw differences, old/uncertain source data/software, planned
work; no merge. A copy of both into empty PROD is explicitly
an authorised replacement, not REQ23's virgin install. Data-
only and software-only into established appropriate role;
do not introduce a new mode of fresh QA populated by copy
without explicit agreed scope. No target's own code run by
external receiver except final no-fetch job; probing Python/
package metadata is fine under C12/C13, not a security sandbox.
(c) Release --check must clearly distinguish SHA-256 checked
against its separate trusted digest from ZIP path/CRC alone;
never claim a release has passed its release integrity check
without the sidecar. Backup/restore check-only does not demand
current science. Explicitly stage extracted backup in an empty
external folder, use same safe-path/CRC check before extraction;
apply safe path/ordinary local destination checks, no writing
another tree. No extra archive mechanism. Keep release ZIP
and receiver trust boundary as RAT161 (standard library, no
code from backup).

WD-B05 S7 sections3/4/5 / S8 section1; REQ04/09/20/25/28/32;
Z05, C01/B01 of earlier reviews. Completed receiving with owed
job work is NOT half-installed; but S8 receiver codes list only
0,2,5,6,7. Define propagation of the target job's nonzero
ordinary outcomes (1 incomplete, 3 worker failure, 4 owner STOP
as applicable, 2 job refusal after receiving) with message
"software/copy completed; job not clean", not receiver "2
refused, nothing changed" or 0. Use existing codes and plain
messages, no new code necessary; 5 worker proof retains lock,
7 receiving changed/failed, 6 planned pause. Explicitly preserve
owner stop and own-worker restrictions. A same-release no-op
must not lose ordinary owed work; remedy target no-fetch job
(or normal job as appropriate). Retire/reinstate family
partial IO failure, if it occurs, nonclean (no new rollback).
Update cross-check walk5: mismatch STOP often protects software,
not guarantee for a failed status-only/data-only operation
after owner clears lock; recovery is owner responsibility
under RAT162, no new guard. Walk6 likewise no guarantee all
arbitrary partial copies are detectable; if uncertain restore
or rerun, not certify guessed work. Owner clears stale lock
only after verifying no tree process. Existing no auto retry.

WD-B06 S4 section2 / S8 warnings, manual and tests; REQ08/11/12/
32/33; joint12; risk26/30/41; C08 and owner's latest note.
Recommend accept whole-folder-loss limit, not build around it.
Use surviving evidence of earlier reporting (ranking OR workbook
files, and existing status/coverage evidence if already
available and useful); lost inventory with evidence -> ALL
rankings + applicable workbooks (known historical ones,
latest if enabled). A surviving workbook alone is evidence;
do not label it new merely because ranking files absent.
If NO prior coverage evidence survives, impossible to distinguish
virgin reporting from total deletion using existing files.
Ordinary LAST (or broader explicitly requested mode) is sensible;
give a plain actionable WARN when evidence is absent:
"[GAME] No previous report inventory or coverage evidence found;
 ordinary LAST coverage is being made. If earlier reports were
 deleted, run Run_Reports ALL to remake all ranking reports.
 Request any wanted historical workbooks again (DRAW n with
 workbooks as applicable)." Do not falsely assert loss on
 genuinely new tree; if first reporting known, ordinary INFO
 plus same remedy sufficient. Warn if indistinguishable, no
 new marker or search backups. ALL does not recover unknown
 workbook requests; state limitation. Owner specifically
 wants good WARN and remedy; record this small residual
 explicitly in design and put to owner with final RAT163
 acceptance (REQ12's fresh-tree exception, REQ11 supported
 deletion); no separate question now. Do not claim Claude
 already had authority to relax the requirement.
S4 section2(4) "no report is created for a draw that had none"
needs "merely because repair happened": ordinary new/latest/
requested reports still follow. If accepted results bytes or
science/report inputs changed, ordinary staleness test applies
even if list unchanged, e.g. metadata/date/status; unchanged
draws doesn't guarantee no report stale when other input
changed. No engineering to avoid conservative regeneration.
S8 W4 and tests cover both evidence/no-evidence cases.
No extra reporting recovery mechanism.

## 3. Nonblocking reading/implementation notes (not design gates)

WD-C01 S1/S6/S8: Backup bypasses installed check, but requires
working settings, usable .venv and enough launcher/backup code.
Say remedy manual copy/own backup/fresh if not possible; no
second backup tool. Missing/invalid settings remains STOP.
Trusted bootstrap may read enough local launcher code to
perform check; accidental damage protection, not hostile
execution sandbox. Define existing fingerprint scope incl
new root pairs and shared helpers. No extra integrity layer.

WD-C02 S6/S7: exact list includes required runtime/test
transitive dependencies; no upgrade to make first list, exclude
unrelated packages; standard wheels only. If existing extras
or versions prevent exact list, fail and name clean .venv
rebuild remedy; do not add package cleanup framework. S7
pause instructions explicitly install listed Python if needed,
delete/recreate .venv, dependencies, same operation again.
PC instance from archived settings good; parse actual creating
PC from generated name incl collision suffix, unknown if
ambiguous, never settings PC substitution. No-overwrite
publication with unique temporary file and safe final name;
numbered collision suffix is acceptable, no silent overwrite
and no retry of failed command. Missing optional transfer_root
and no explicit release destination: say choose one, not guess.
Use name timestamp as guide; P11 accepted, uncertainty asks
owner --older, not new version-order registry.

WD-C03 S8/section tests: retain S4's own repair unchanged/
changed cases (omitted in gathered list), and one modest
ordinary check of each corrected interface: missing score
preserves forecast, copy source/seed invalid pair refusal,
deferred retirement preserving first boundary, receiving
completed job nonclean. Existing suite and small scratch
cases only; no crash campaign or retest of qualified worker
controls. Owner-only live OZLOTTO and GO; first real trees
both games. Exact existing text form per ratified standard
and exceptions, no conversion. Restore/move checklists should
show source/target horizons/release, what changes/owed as
REQ32 says; no new code for manual actions. First transition
old backups/trees retained, no legacy conversion; second
OV1 starts anew, DEV keeps own history; no other method
mathematics, report layout or template change for ZIPs.
Template/boilerplate impact: review existing entry-point/
reader/writer example, new PC field backward read, tests,
manual/settings/dependency examples; method template only
if affected interface requires it, no new method design.

## 4. Answers to Claude's seven judgments and cross-check

a C14 accept, subject to WD-B03, check only required status
actions, before software change; not a general preflight
of every possible fault. b C07 accept, move STOP before
deletion as WD-B01. c C08 accept with owner's WARN and
explicit residual ratification as WD-B06. d C03 accept
ledger version1, valid last row only for append WD-B02.
e C10 accept, no new naming/identity scheme. f C12/C13
accept supported tool Python, exact target environment,
metadata-only probe, no target tree code until own job.
g P11 accept practical local release timestamp ordering
and --older when older or uncertain, no extra registry.
P1/P2/P3/P4/P5/P6/P7/P8/P9/P10/P11/P12/P13 otherwise
reasonable as qualified above. No new science preference
for prospective timing.

Cross-check section4: every REQ01..37 has a home, the
table is a useful index, not proof of complete fulfilment.
REQ03/04/08/09/10/28 require B01/B02/B05; REQ13/14/20
B03; REQ18/21/23/25/27 B04; REQ11/12/32/33 B06;
REQ36 C03. Add REQ04 S7, REQ09 S2/S7, REQ10 S7,
REQ33 S3/S7, REQ32 S1/S3/S4/S5/S6 to map where
those interfaces are dealt with, if useful (no new map).
Others substantively carried, including REQ16/17/19/22,
24/26/29/30/31/34/35/37 and separate games/science.
Earlier superseded decisions not resurrected. No claim of
unconditional compliance until findings resolved.
Cross-check section3 walks1/2/5/6 require qualifiers above.
Walk9 fresh pause and P10 replacement copied data distinct.
Remaining walks consistent in principle.

Cross-check section7: accurate architectural count: ONE
new persistent per-QA/PROD control record; no DEV record,
new marker or separate upkeep fingerprint. Not "one new
file" across whole project: release folder contains
RELEASE.json, sidecar and two BAT/Python starters; ordinary
root pairs, small installed-record module (S8), external
installer folder and shared check/receiver are new code.
Existing agreed installer-only fingerprint remains; no
new general scheme. No new backup facts file or separate
package list file (literal in script). Two local status
commands, one DEV make-release, two external receiver
entries; five cross-tree commands removed. No new scientific
method/report metric. S7 check-only path/CRC, plan/lock/
backup and approved expected-record check are ordinary
wanted safeguards, not remote-fault engineering. Simplify
S5 family backups and shared status code; no extra
per-forecast provenance retention; don't overclaim "no
new module" if S8 chooses a small existing-scope module.
No material excess elsewhere found that warrants redesign.
All corrections use existing mechanisms/ordinary checks,
plain wording and small representative regression tests.
No detailed state machine, interruption table, archive
manager, new record or new recovery program.

## 5. Disposition

CONDITIONAL CONCURRENCE with the whole integrated design.
Please make WD-B01..06 by compact section corrections
and update cross-check conclusions/count, not rewrite
architecture; WD-C01..03 reading notes, not separate
gates. Return actual changed versions/delta for focused
review. Only material owner matter is explicit acceptance
of whole-report-folder residual alongside final design
ratification; recommend YES with actionable WARN. No
new question on other ordinary choices. No code/test/PC
GO. Whole-design concurrence after focused correction,
then owner RAT163 and distinct build authority. Owner
unwell: concise decisions only. Owner checkpoint request
honoured by committing this review and refreshing H2/blurb.

END. NEXT TO WRITE: CLAUDE.
