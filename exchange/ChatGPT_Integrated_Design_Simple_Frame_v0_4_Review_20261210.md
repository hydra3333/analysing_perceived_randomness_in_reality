# Independent reviewer turn 6 - simple frame v0.4

10 December 2026. Main a5f2d20fd2136b30d6530f1a88536bd13360f74a.
Reviewed actual frame f4ccbd08bbb838fc3f1a82be8ce19e15e24515db,
baseline v1.1 eb9cc73a, RAT162 entry961, H1v59 pointer entry962,
turns 1-5 (including amended 3), the actual joint proposals v1.1
6f999334, ZIP candidate v0.9 ae5188cf and its focused reviewer
confirmation (C1-C6), risk register v0.7 cd69f2fb (all risk
treatments), and relevant decision entries including 925, 928-931,
934, 938, 945/946, 950 and 959-962. Earlier joint/ZIP/risk
statements superseded by later owner decisions are not reinstated.
Static design review only, no site/results access or execution.
Supplied SHA-256 not independently recomputed; Git blobs checked.

## 1. Verdict

CONDITIONAL CONCURRENCE - the substantially simpler architecture
is accepted in principle. A few focused wording/interface
corrections before baseline v1.2 and S1. No new mechanism sought,
no new owner question on the intended approach. This is NOT a
part or whole-design approval. S1/S2 as previously written
withdrawn. No build/test/PC GO.

The frame is genuinely simpler. One ordinary hole/unsupported-work
reconciliation, one installed expectation record, no extra owed
note, pending marker, deliberate-change register, takeover/resume
binding or upkeep part. Existing whole-write, lock, reports
inventory, source checks and owner-chosen recovery are sufficient
in proportion. Preserve desired copy scopes, ordinary report
coverage and seed option. No artificial file count target. Eight
sections fine; use fewer words, not weaker requirements.

## 2. Focused corrections to frame and baseline amendment list

SF-B01 - first fill and receiving end; REQ20/23/24/25; Z05/08/09.
Points 8/9 and table must explicitly distinguish installing a
fresh tree from updating an established tree. An empty fresh
tree has no accepted history; an automatic --no-update job cannot
populate it, and must not be reported as failed receiving. The
installer completes the software/settings/environment readiness;
the owner's first ordinary job fills both histories, or catches
up from his checked manual seed, and establishes methods then.
No automatic website access by receiver or AI/runner. Keep owner
GO for live exercise. Make the optional seed's timing clear:
after the software installation and before that first job, not
an unrecognised nonempty folder passed to the installer. Existing
receiving ends with the target's own new-code job --no-update.
A completed software install with derived work still owed is not
half-installed and should not retain a receiving lock merely for
ordinary calculation/report failure; worker-not-proved rule is
unaffected. Point 9 lacks the explicit no-fetch wording. Simple
distinction, no state machine.

SF-B02 - complete approved software identity; REQ17/19/20/22;
Z02/04/05. Section 3's "no new ... fingerprint" and final
paragraph omit the expressly ratified installer fingerprint of
its own (REQ19). Do not drop this in v1.2. Distinguish the already
agreed installer-only approval/fingerprint (outside engine, no
science rebuild) from the withdrawn new upkeep part. If the
existing approval implementation meets the requirement, reuse
it; no new general fingerprint scheme. Make release and receiver
check exact approved parts/methods including installer and helpers,
not just whole ZIP transport checksum. Keep trusted DEV-made start
before any archive execution, safe paths and empty external stage;
never execute code from a backup. The plain installed record lists
expected approved/held/extra parts, never blesses whatever is on
disk. Explicitly retain unlisted-method/helper noninterference,
and safe refusal if approval of held/extra bytes cannot be
established. No approval by installer or software copy.
No requirement to add installer to the target's ordinary runtime
fingerprint if it is external.

SF-B03 - ordinary receiving safety and semantics; REQ18/20/21/25;
Z03/05/07/15 and C1/C2/C4. Points 8/9 and REQ25 summary omit
several ordinary safeguards. Add a short common receiver contract:
validate selected source, target, scope, usability, both games'
accepted pairs, relevant science, and expected software BEFORE
destination changes; show both horizons, any same-draw difference,
older/uncertain release or data, and planned work; look-only writes
nothing to target; lock and recheck, own backup before meaningful
change, refuse if backup fails; replace selected scope only; own
job without fetching. For software/both copy the same environment
pause applies (using snapshot's exact package list and four pairs),
and a failure after change keeps lock; the owner clears safely,
reruns/restores/fresh. No automatic takeover or retry. These are
the already agreed ordinary rules, not crash-point protection.
Source checks use the external staging copy, not live source tree;
keep original computed origins, receiving report preferences,
settings and logs. No copying DEV/QA data into PROD. For the
software-only case preserve destination data. For data-only copy
preserve destination software/status, carry source science record
for comparison without treating its boundaries as evidence of
local loss. A clean snapshot cannot be inferred from ZIP existence.
No new compatibility or resume framework. Point 8/9's repeated
short steps may just refer to this common contract.

SF-B04 - baseline v1.2 exact RAT162 scope. Section 6 substantially
right, but REQ33 must also be amended narrowly. Its existing
unresolved-evidence retention text would contradict latest-only
download retention (REQ07). Say previous unaccepted/conflict grab
may be replaced by next download; keep credible earlier accepted
masters, no archive, no invention. Do not remove the broader
look-before-overwrite or owner-original protection. REQ09:
ordinary commands reconcile within their authority; "any run
finishes what it finds" is not a guarantee that every fault is
repairable or every interrupted job resumes. It must refuse or
report unfinished work, never clean over unsupported science.
Keep report-only restriction. REQ21 explicitly remove the former
software exception and pending guard, replace with owner tasks
OFF and no ordinary runs during receiving maintenance (including
copy/environment pause). Still require precise owner instructions,
four pairs only, not-finished ending, correct Python and exact
required packages, no unattended pip, lock retained for failed
receiving after change, independent receiver even without .venv.
The planned pause is a deliberate exception to half-install lock
retention, not a contradiction. REQ36 change only interruption
campaign scope, not all other ordinary qualification cases.
REQ05/06 remove obsolete blanket full-remake language throughout,
including first-fill/repair distinction, affected crossreferences,
appendix C and risk treatment supersessions. REQ05 headings and
section1 NEW descriptions updated; REQ10/15 only remove
deliberate-change tracking and causal inference, not compare
before invalidation, no put-back, version/status rules. REQ18
facts wording is authorised as agreed design; REQ27 same shared
path+CRC check, no restore helper. REQ23 manual seed unchanged
scope; REQ34 owed-note reference removed. REQ06 confirmed
official change in PROD -> owner fresh choice, a discrepancy
alone is not proof. Do not infer automatic disposal. Include
RAT162 in owner decisions and add accepted limitations: failed
receiving may need restore/fresh, earlier grab lost, plain notice
of deliberate change, no enforced pending guard while owner
maintains tree. Keep historical source docs unchanged; identify
supersessions once in baseline mapping rather than reissue all
old papers. No material owner decision beyond RAT162 is needed
for these corrections.

## 3. Short reading/coverage notes, not further gates

The frame is not the entire design; details below may be one
sentence in the relevant section and existing baseline text
retained. Do not expand the frame into the old state tables.

SF-C01 REQ03/04/28/34 (proposals17/25, Z06 invariants and
risk rows9-12/23-25/27-36/47/51/56): "safeguards unchanged"
must not conceal the important cross-game source STOP: stop ALL
further fetching in that job; accepted local data may still be
worked; nonclean end. Owner STOP, only own workers, exit codes
and worker proof, CRLF UTF8 no BOM/NUL and canonical JSONL LF,
configured workers/spread, AI/runner no sites/results, owner-only
live separate GO. Science includes N-1 metadata/seed/digest,
same frozen ranking TOP/WORST, no new holdout, no OV1 error
bound, no method changes for ZIPs. Timing wording apply "made
after" only when target result already on file; a next-draw
forecast is not made-after. Retain all existing rules, not new
tests of already qualified worker controls.

SF-C02 REQ05-12/15/33 (joint proposals2-8/12/16, risk rows1-8,
14-22,26-30,37-43,46,48-51,57 as superseded): explicit whole
official fetch complete/in order from first draw, ordinary overlap
extends further if needed; valid held pair/conflict checks,
including ledger missing; matching held history allows acceptance,
not just "otherwise". True first fill requires no credible trace
of earlier game, not merely no pair; leftover temp alone not
accepted history. Compare warning names credible prior accepted
file and comparison limit, including no available comparison,
never "nothing changed" or grab as acceptance. No proof of
historical equality requirement. Keep existing last-line check,
truthful repair entry, no reconstructed history. A verified
missing score list fills without discarding good forecasts.
Do not blanket treat OS/permission/software faults as list data
damage. REQ10 compare before ANY destructive invalidation,
including engine-wide rebuild, not just before writing record;
read earlier boundary evidence before settling flags. Keep
ordinary method/version/engine invalidations and explicit rebuild
scope (engine change/--rebuild-all both games); no precise new
prefix salvage. Ordinary evidence checks make the intended
mechanism safe; nothing retained merely because unknown old
history has no comparison, whole method/game if needed.
Use each method's permitted-view digest (not literal all raw
fields; draw dates not scientific inputs, views may differ),
scores from target outcome, both OV1 series. No promise of
arbitrary mixed/tampered list detection, no merge. Foreign
uninstalled lists excluded and checked before reuse on approved
installation. Reports from certified current science, retain
held/requested and normal new coverage, applicable workbooks;
lost coverage ALL only for previously worked game, not fresh.
Status file rebuilt from valid evidence not presence alone;
known residual damaged report under same name, manual ALL;
Excel-held workbook stays owed. No new report dependency engine.

SF-C03 REQ10/13-15 (entries925/961 override old put-back
risk rows21/22/40 and joint9/10/24): notices quote readable
same-game/version record, not claim local history. A lost
retirement runs active and fills missed draws, rankings/both
series change; local retire establishes new boundary (does
not restore old), DEV release remedy, DEV itself retire/commit.
Known loss and normal changes plain truthful notices as agreed;
garbled retirement still skip/nonclean, garbled start warn/count
now even if no prior record; genuine first/new version/deferred
normal INFO; same-version valid start retained on reinstatement,
new version counts afresh; same status release repeat preserves
boundary. Neither local status command touches network/other
tree; deferred unavailable game's boundary, no guess, distinguish
absent from invalid results; report owed action, DEV commit.
No inference registry or automatic backup read. Warnings may
repeat/miss on interruption (accepted).

SF-C04 REQ16-19/29-31: release complete OFFER, includes status
of every method even software omitted; no incremental types,
unapproved work omitted, no exact-standard command. Backup
whole tree except .venv/lock/caches, unhealthy still allowed,
own on-demand and ordinary job backups. No-clobber publication
uses unique temp, complete then non-overwriting publish (not
just check existence); role from inside, actual creating PC
from name not settings PC; unknown facts not guessed. Existing
metadata/name sufficient, no facts file. Retain PC in job log,
each computed line alongside original role/folder, old readers
and unknown PC, copied origin unchanged; PC setting mismatch
warning only. Root derived from local launcher, folder role
suffix, backup/transfer outside own tree (owner keeps outside
others), no links/junctions, no automatic settings rewrites.
Game definitions in engine scope. No new dependency on live DEV.

SF-C05 REQ21/23/24/26/27/32: exact Python and full runtime/test
transitive dependencies, ready-made only, failure not success,
ordinary mismatch logs/warns, deliberate upgrade through DEV;
package change alone no automatic science rebuild unless
scientifically warranted; R036 3.15.2 until after E; no promise
bitwise equality across CPUs. Fresh target active approved
methods, no retired methods installed just to retire; first
valid history sets start; no copied calculations. Transition
QA first then PROD3900X and i5, last backups/old names refuse/
tasks off/keep old trees and old-format backups, no conversion.
DEV Git not fresh, keep its data/status/backups, owner new
settings and own venv, expected engine rebuild. Manual restore
own chosen backup (role alone not identity), tasks off/no jobs,
rename aside, empty right-name folder, verify paths/CRC, own
snapshot environment, review settings, job without fetch then
ordinary; DEV own backup+Git; move rebuild venv adjust settings
/tasks no science invalidation from location. Fresh choice even
first; section1 "run again; if..." is a suggestion, not an order
(928). All manual/live steps owner-only.

SF-C06 REQ32/35/36/37: keep meaningful ordinary regression
qualification cases in REQ36 incl two games, unsafe ZIP,
no-clobber, roles/scopes, older refusal, held-back helpers,
status and hole recovery, exact dependencies, ordinary pause,
one failed receiving representative, old reader/PC copy,
Windows new-code job, move/restore, no cross-tree reach. No
exhaustive interruption cases or repeat worker campaign.
Owner live OZLOTTO only with GO; first real trees both games.
Existing one glossary (make again/put back/re-establish), no
extra numbering or registry. No later installer running older
release, no scientific fingerprint/STOP marker, no automatic
backup access or legacy conversion. Explicit accepted risks
remain. Map these standing rules to relevant sections or
global definitions, rather than imply REQ01/34/37 lack a home.

## 4. Three departures in section 5

(a) Copy outside tree by same trusted release receiver: accept
as simple design choice, no material owner word needed. Preserve
all matrix modes including data into DEV, copy into QA, replacement
PROD; must not require target's functioning environment or
running backup code; owner selects project-made compatible
receiver/release. No new older-format conversion or newer-
installer/older-release capability. S7 describe how the two
commands use the same receiver and trusted external staging.
No extra preflight framework.

(b) Backup facts from contents/name: accept. Role inside, actual
creating PC/time/instance from name, installed receipt/accepted
files where readable, say unknown rather than guess; preservation
backup does not require readable science/receipt. RAT162 permits
REQ18 wording; no facts file. Keep actual PC in job log and
computed provenance. No checksum scheme for backup ZIPs.

(c) Planned environment pause no marker/retained lock: accept as
RAT162 requirement change (not merely a design departure);
owner maintenance procedure is the guard when installed bytes
unchanged and environment mismatch only warns. Ordinary failed
receiving keeps lock. No additional owner question.

## 5. Next

Apply SF-B01..04 as compact corrections, carry SF-C01..06 into
the relevant sections as reading notes. Turn5's notes remain
binding; the particularly important scope and first-fill/copy
distinctions belong in the frame itself. No reason to revive
the three-record or interruption engineering.

Request focused response showing these four corrections and
baseline v1.2 exact delta, then proceed to rewritten S1 after
review concurrence. No new owner decision sought; RAT162
authorises the changes already agreed, not any further policy.
Continue actual prior-source review at each section, whole
design owner ratification before build.

END. NEXT TO WRITE: CLAUDE.
