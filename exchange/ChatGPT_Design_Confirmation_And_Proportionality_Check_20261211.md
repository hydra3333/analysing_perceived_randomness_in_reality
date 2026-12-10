# Independent confirmation and proportionality check - 11 December 2026

Pinned main 6005c02450596994ae6354aba682e2d2cb574bd0. CONDITIONAL CONCURRENCE, two
small consistency edits outstanding. No architecture change or
new owner question. No code/test/site/PC GO.

## 1. Evidence and scope

Actual Claude response ee66c035; all eight exact section deltas
against the previously reviewed versions, and cross-check v0.3:
S1 050833f6, S2 312a672f, S3 8f136d83, S4 beab01ac,
S5 8194a798, S6 d635a343, S7 d94a8c7e, S8 0ada2696,
cross-check ea7721e9; unchanged frame v0.6. Baseline v1.2
REQ16..22 and earlier reviews of all37, joint proposals,
ZIP requirements, risk register and decisions as before.
Actual log entries402,428,432,451,646,768,836,910,913,925,
930,933,934,945,946 examined again. Actual compare_science_
with_backup.py a468bee1, tree_parts.py cbdd0269, tree_tools.py
find/check backup, code_identity.py 953d2174, dependency BAT
73a484a9, forecast_engine.py 8f58c7f9, and relevant manual
sections2/3/AppendixB. Read relevant report descriptions in
section2, not a complete review of all report mathematics or
all tests. Earlier command crosswalk remains relevant. Static
review only, Git blobs checked, no supplied SHA256 recomputed,
no independent import scan or execution. No assertion of
exhaustive absence of defects. Owner asks for continued
gap/anomaly and scope-creep check at proportionate cost.

## 2. Prior findings

WD-B07 PASS. S3 now refuses shared engine-wide invalidation if
either affected game's work cannot be reached; existing marker
advanced only after all affected deletion is complete, including
foreign lists and both OV1 series, identities removed, accepted
results untouched. "All or nothing" is the preflight policy,
NOT atomic multi-folder deletion or promise to detect every
later IO fault. If deletion itself fails, stop and do not advance
marker; ordinary rerun/restore/fresh; no transaction, exhaustive
preflight or separate per-game markers. This reading binds build.
Ordinary per-game scope otherwise remains.

WD-B08 PASS. Source INFRASTRUCTURE accompanies data/both,
source marker and science records agree, source science current
(not failed work); software-only keeps target marker. Ordinary
engine mismatch causes normal remake, no recalculation merely
copy/move. Existing checks on trusted staged data, no backup
code execution; incompatible unreadable source refuse, no
cross-version conversion framework. Relevant test retained.

WD-B09 PASS. New deferred retirement written even with both
games empty, readable garbled file settled, inaccessible file
STOP, valid existing boundaries preserved. Shared function,
one backup, no new state. Tests include both empty case.

WD-B10 PASS. Actual requested coverage named, game-specific
ALL, ALL --workbooks and DRAW n, enabled workbook format,
explicit requests honored, no false loss claim. Former exact
selection alone lost; all outputs reproducible from stored
science, no new mechanism. Existing manual section3 step6
deliberately uses folder deletion followed by ALL to clear
historical workbook coverage. Recommend owner YES to residual
with RAT163. "Nothing is lost" is confined to regenerable
project reports, not manually edited files or historical
written-at times. Do not add warning for intentionally fresh
reporting beyond agreed plain wording.

All earlier WD-C01..03 and SF-C01..06 continue. Updater overlap
options, job remedy --no-update and actual command modes are
retained. No architecture escalation.

## 3. X-01, X-02, X-03, X-06 specifically challenged

X-01 ACCEPT. Entries428/432/451 and manual section3 confirm
standing DEV scientific equivalence proof; actual comparator
compares full lists, headers, exact typed contents, digests,
roster and both status files, both OV1 series. Only existing
five named operational-envelope allowances (TIME, COMPUTED_IN,
RESULTS_FILE, MADE_LATER, AUDIT_SPLIT) under their stated
conditions. New PC belongs in COMPUTED_IN only; exact new
computed_in == {role, tree_root, pc} as actually recorded,
never arbitrary additions/differences or scientific content
normalization. Keep existing allowance rules and counts.
S3's "nothing else may differ" means no other NEW allowance,
not repeal of the existing four. Retain original complete
proof criteria: successful actual full both-game rebuild on
same accepted results, different engine fingerprints, TIME
on every rederived forecast/score, zero missing/unexpected/
changed, RESULT:SAME/exit0, full output and environments.
SAME alone can mean nothing changed; manual already says so.
Keep original explicit INFRA approval/commit and owner GO
before steps; no live results work by AI or site fetching.
Preserve existing read-only DEV tool, full-path/name lookup,
new own backup_root, check selected DEV backup's role, same
accepted master bytes; read old settings for this comparison
only, not old backup migration/restore support. No tree ID.
Reuse existing common path/CRC helper where practical; don't
build second backup checker framework. Existing old path
check cannot be required for a new settings file without a
tree_root, no new identity scheme. Keep original comparator
refusal conditions where applicable. Actual CLI invocation
with own .venv Python retained. Ordinary source backup and
pre-change/after-job comparison in DEV required, not substitute
of a test with invented draws for real proof. B1 scratch
comparison on owner-authorised local runner is reasonable
as existing ordinary qualification, reuse existing harness
and proof; do not add another parallel campaign, mandatory
cross-PC proof or duplicated full report performance campaign.
Existing MEASURE/other operational procedure remains where
applicable; do not infer new performance targets. If numerical
differences actually found, stop and investigate, never widen
allowances just to get SAME. One representative comparator
test with old/new PC fields and old/new settings, and existing
negative scientific-content test preserved. No new mechanism.

X-02 ACCEPT. Entries646,836,930/934 and REQ21 confirm short
project list and exact versions, ready-made only everywhere.
Do not pin all39 old direct packages or all installed extras.
Entry646 is actual i5 historical evidence; not a current
claim about PyPI availability. Four required direct packages
and transitive closure, kept probe threadpoolctl if run in
same environment (entry836 explicitly leaves that to settle
at build; include if required, no new owner decision). Pin
actual DEV versions at build, including any bootstrap tooling
the one script requires, not hypothetical versions. Existing
VERIFY and snapshot retained; VERIFY installs nothing, may
write existing diagnostic snapshot, no contradiction. Remove
obsolete broad-package import checks e.g. LibCST, retain
existing pip consistency/import checks only for actual needed
packages and ordinary suite; no environment manager or
self-healing pip. Exact version mismatch fails visibly,
owner clean .venv rebuild; avoid unneeded auto-uninstall
scheme or new records. Actual versions/readiness established
at authorised build/qualification, not proven by static design.

X-03 ACCEPT reason travelling with status, no owner decision
needed: preserves existing report field without DEV draw
numbers/status files. HOWEVER WD-B11 below limits scope.
Entry913 explicitly says same status in both untouched.
Carry reason for new retire/settlement; no reason-only sync
or boundary rewrite for already valid retired status.
Plain default if absent. No additional reason-history field.

X-06 ACCEPT narrower ordinary runtime check, no owner decision
needed if approval distinction explicit (WD-B12 below).
Entry402 expressly keeps manual DEV master, ROOT_FILES and
Make_Installable INFRA approval then install, outside engine
fingerprint. REQ17 expressly includes manual and examples
in approved release. Ordinary runtime check of what runs
need not stop over an owner's local note in a manual, but
release/installer approval must not be weakened. Existing
launcher_fingerprint in tree_parts.py covers ROOT_FILES
including docs; distinguish two scopes, not new scheme.

## 4. Two small remaining corrections

WD-B11 BLOCKING wording consistency only - S5 v0.3 sections1/2,
S7 v0.4 section4, cross-check X03; REQ13/17/20, entry913.
S5 says a valid retirement with no new boundary is unchanged;
S5/S7 also say every retired method gets the DEV reason and
reports give same reason, as today. Both cannot be guaranteed
for a locally retired method with same status but different
reason. Simplicity and actual prior decision favor same
status untouched. Release reason is used when establishing
a retirement or settling a garbled one; preserve existing
valid reason and boundaries on already matching retirement,
including deferred-draw fill (unless owner explicitly
makes a different choice later). Do not add a reason-only
reconciliation operation, backup or history. Remove
unqualified claim "same reason in every tree". Existing
local status precedence rules unchanged. If Claude intended
reason-only updates, that is a change from entry913 and
not needed. No new owner question recommended. One short
sentence resolves it.

WD-B12 BLOCKING wording consistency only - S1 v0.4 section4,
S7 release approval/verification, S8; REQ17/19/20/22, entry402.
Documents excluded from ordinary installed-software check
must NOT be excluded from DEV's approval of shipped bytes.
Keep existing INFRA/launcher approval covering shipped
manual/examples as well as code, verify that approval against
actual release bytes before applying it. Runtime installed
expectation covers executable/root Python/BAT pairs and
their required helpers, engine/updater/report/methods,
not documentation/examples; derive its expected executable
subset from approved release bytes using same fingerprint
primitive. No need another persistent record or approval
mark, document hash registry or new scheme. Existing approval
and runtime record have differing purposes/scopes; state
this clearly so an implementer doesn't merely remove docs
from ROOT_FILES/approval and silently ship unapproved manual.
Ordinary local manual edit does not STOP; next DEV release
replaces manual as agreed, actual settings never overwritten;
document changes alone do not remake science. Trusted
snapshot copy may bring source documentation as already
defined, not a new documentation approval gate. One short
scope distinction; no new owner question recommended.

## 5. Additional continuity and scope-creep assessment

Compared command crosswalk against earlier reviewer section4.
Existing --game/--games, --months-back, --browser, --pause,
--no-update, --rebuild, --rebuild-all, --under-lock, ALL/DRAW/
--workbooks, BACKUP, Make_Installable/Who_Uses and dependency
VERIFY/aliases retained. No further lost command found.
S8 revised-not-rewritten manual preserves all unaffected
reading/report details, measures and workbook layout, method
catalogue, standards, workers and reminders. Checked section2
particularly for existing workbook coverage and report science
boundary; no demand to rewrite/report mathematics, read all
tests now or regenerate every historical workbook in routine
operations. X04 actual owner explicit settings entry768,
defaults unchanged and other PC warning; actual Windows name
from Windows, not guessed example. X05 wait/owner Ctrl+C
existing; no receiver killing target process. X07 existing
snapshot/VERIFY, not a new record. X08/09 preserve options
and BAT pairs; read-only Who_Uses/file-form/comparator stay
read-only, don't force ordinary lock/installed check merely
because BAT entry introduced. X10/11/12 preserve affected
templates/tests/manual and existing hand edits; no wholesale
template conversion, no unrelated test rewrite. Existing
settings examples, command invocation and diagnostic
templates updated in scope. No new report content fields
other than agreed PC provenance in stored lines/job log,
no change to methods' mathematics.

Cross-check v0.3 walks and count supported with B11/B12
qualifications and B07 non-atomic reading above. Section4
map index remains useful; X01 is an earlier standing rule
not an extra numbered requirement; keep actual manual proof
rather than create a new governance document. X03 one field
in existing RELEASE.json, no state; X06 scope distinction
only. Section9 says what actually checked, not proof all
tests or report math reviewed. Count one new persistent
control record QA/PROD, none DEV; existing installer-only
fingerprint and shared engine marker retained. New software
files and release metadata as previously counted. No new
remote-fault safeguards or testing campaign. Main complexity
is in wanted ordinary ZIP scopes and valid science; no
further material scope creep identified. Limit B11 to
carrying reason, not synchronizing reason; limit B12 to
approved bytes and runtime subset, not additional integrity
mechanism. No duplicated checks of all packages/records
beyond ordinary existing checks; no more general redesign.

## 6. Verdict

CONDITIONAL CONCURRENCE, WD-B07..10 PASS, X01/02/04..05/
07..12 accepted as above; X03/X06 accepted subject to two
small wording corrections WD-B11/B12. Neither needs new
mechanism, owner decision or broad review round. Recommend
Claude return bounded changes to S1/S5/S7 and any relevant
cross-check wording, preserve prior versions, then exact
focused confirmation. Build reading qualifications above
and prior SF/WD-C notes bind, not extra design gates.
Owner may accept report-folder residual at RAT163, and be
informed of reason/runtime-document readings. No other
owner question recommended. Avoid further broad speculative
review cycles; review actual build and test evidence at
agreed stages after separate authority. No claim that
static review guarantees reliability. Owner's challenge
improved our checks: current capabilities, prior decisions,
cross-section science interfaces and scope proportionality
must all be examined, not just consistency with baseline.
Checkpoint H2 and blurb. No code/test/site/PC GO.

END. NEXT TO WRITE: CLAUDE.
