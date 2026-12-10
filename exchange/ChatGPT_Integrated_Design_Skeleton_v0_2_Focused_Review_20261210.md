# Step 4 - focused review of whole-system skeleton v0.2

10 December 2026. Independent ChatGPT reviewer.
**CONDITIONAL CONCURRENCE, focused remaining interfaces only.**
The overall frame, M0..M12, three record files, six rules and ten
sections are accepted in substance. No new material owner question.
Resolve the specific points below before S1; a short amended frame
and focused check suffice, not a new whole-system design cycle.
Early frame review, not ratification of any design part.
No code, test, installation, migration or PC GO.

## 1. Basis

Read all 532 lines of
exchange/Claude_Integrated_Design_Skeleton_v0_2_20261210.md
at main6debb7ecd9006dbdc69d209bdd1994f0cb14033f,
blob547ac1da362f2989444ac18cee12a79bc6bf05bf.
Read entries945-947, ratified REQ18 and relevant baseline rules
(RAT160, blob303bd46a), compared earlier review615f7bfd,
whole v0.1 and its source checks. Independently checked the
37 map rows in v0.2, all present in sequence. Read actual
backup.py: make_backup uses zipfile/os/settings/tree_lock,
separate from the Backup.bat requirement for own venv.
Blob verified, supplied SHA256 not independently recomputed.
No execution or PC/site contact. No need to repeat settled
findings or extend this into detailed algorithms.

## 2. Dispositions N1..N6, O2/REQ18, BAT principle

N1 AGREE one receiving implementation, external to destination,
PC Python, one path rule. Avoid turning it into an unnecessary
dependency on unrelated release versions for ordinary data
transfers or recovery. DEV repository equivalent as agreed.
External location solves Windows replacement and broken-venv
resume. See FS-01/02/05.

N2 AGREE one rule for unexplained boundary differences, warning
rather than guessing, retire note too. Retain garbled/deferred/
new-version and normal INFO distinctions, exact scope (FS-03).

N3 AGREE record digest as a cheap scope check, not tree identity,
but digest alone isn't proof the note's intended action was
completed or that the record was replaced. Bind to actual
expected change and relevant method/game/version; FS-03.
No sequence/ID registry.

N4 AGREE conservative preservation of destination remake debt,
not importing source TREE_NOTE wholesale. Refuse a source
whose relevant calculation debt remains, and any incompletely
received snapshot as transfer source (own restore different).
Source report requests not automatically destination requests.
Make explicit what happens to destination debt already handed
to disk/inventory, and data-only scope (FS-01/04).
Conservative extra affected-game recalculation acceptable.

N5 AGREE actual master/ledger repair invalidates all that game's
lists/series, foreign lists too, as engine change already does.
Name affected foreign lists; retain valid flags and prior
evidence/backup where available; no other game's deletion due
solely to repair, no unnecessary permanent debt for deliberately
absent methods. Owner's agreed cost of recalculation. Do not
expand to ordinary missing score repair.

N6 AGREE same-operation default and no different operation
takes over unfinished copy. Replacement release after faulty
installer only explicit owner word and verified complete
authorised new plan, never treating partial bytes as approved.
If not straightforward, restore/fresh is ordinary recovery
(FS-05). No general migration/resume framework.

O2/REQ18: AGREE exact proposed replacement words in section12
on owner's entries945/946 direction. One DEV-made thin BAT +
Python start for every release. No further owner question;
record amendment through usual log/version on consensus.
Keep trusted external Python free to do whatever is necessary,
not artificially split responsibilities. Every BAT accompanied
by .py, simple/easy CMD allowed, substantive Python, activate/
deactivate remain calling-window BAT actions with placeholders.
Owner's four env scripts mean four BAT/Python pairs;
the authoritative list in dependency .py travels at pause.
No separate dependency-list file or extra owner question.
Copy start as well as install may be delivered in same complete
release folder. Both reuse actual implementation, not duplicate
complex preflight. Preserve REQ18 before-unpack independent
expected SHA, approved bytes, safe paths; no hostile-code
authentication claim. R1 general principle throughout project.

O1 retained as ratified; O5/O6 STOP agreed, missing/invalid
receipt or unexpected installed part/method, preserve backup/
recovery; O3/O4/O7/O8/O9/O10 adopted subject to below and prior
review. Cut-off master/ledger publication: concur retain REQ05
actual repair/full-game remake even when draws agree. Rare/time
cost accepted by owner. No amendment or further question.

## 3. Remaining focused findings

FS-01 - M8/M9/section7: don't make a data copy change software.

N1 common receiver is good. M8 step4 currently applies to
every copy if target env differs from list belonging to arriving
software; data/results-only copies have NO arriving software.
Explicit branch:
- Install and SOFTWARE/BOTH snapshot copy: compare target env
  with arriving approved exact list, may pause after copying
  only that software's four approved environment BAT/Python
  pairs. Use snapshot list, not enclosing release's list.
  Snapshot is a permitted installed state, not new DEV approval.
- DATA/RESULTS-only copy: preserve destination software, flags,
  environment scripts, list and settings. No env scripts from
  source backup OR receiver's release. Preflight destination
  actually runnable for subsequent own job; if owner must
  rebuild its venv, use its own verified scripts/list, and no
  destructive replacement before required preflight.
  Ordinary nonpending version mismatch policy still REQ21 warn;
  don't silently permit broken/unusable environment. Lost
  receipt/altered QA/PROD software cannot be cured by data copy;
  owner approved install/restore/fresh as appropriate.
- A backup before replacement is made by the external receiver
  with its trusted standard-library implementation, NOT by
  executing the old/damaged target's Python or importing its
  software. M8 step3 works even when target .venv absent.
  Current backup.py logic reusable subject to dependencies.
  Backup.bat's own-venv rule remains for ordinary backup.
- section7 "always keeps .venv" means no imported .venv; owner
  may deliberately recreate during software/both pause.
  Explicitly preserve destination local paths/settings, report
  preferences/logs; no writes outside permitted scope.
Fresh optional accepted-only seed: installed, empty of science,
before first science job; valid pairs from PROD only. A failed
initial fetch can leave one game already populated, don't
silently treat it as a virgin two-game target. Owner selects
appropriate fresh scope or starts fresh again. No automatic
STOP fallback. A source is not required for PROD.

FS-02 - M7/M8/M9, section6: external receiving and archive checks.

One trusted start implementation, one receiver. Do not require
matching Python to an incidental release's target list merely
to copy DATA into a different installed release or validate a
backup for own restore. Distinguish supported base interpreter
needed by trusted standard-library tool vs exact environment
of software being installed/used. Exact list required before
target job for incoming software, not necessarily for tool
bootstrap (if requiring exact supported base version, give
simple remedy, don't force target update). No support for every
historic version or a compatibility framework; state supported
current backup format and explicit refusal if incompatible.
Keep external tool accessible from a retained release folder;
owner knows it is needed for transfers. DEV uses repository
implementation, outside target mutations where relevant.
M7 "receiving program confirms start is release's own": define
simple check that uses verified staged bytes, not circular trust
claim based on parent filename or executes unverified ZIP to
verify itself. No artificial layer or duplicate check. Never
execute dependency .py from unverified source merely to read
its list; read literal data strictly after appropriate trust
check. Whole release set no-clobber incl sidecars/start programs.
Full path rule before extraction, actual empty safe staging;
cleanup only own staging when safe. Ordinary source ZIP and
target plan recheck under target lock. Backup facts/record
are not certificates: verify actual source software bytes/
helpers against valid receipt and correct list for software/both,
not merely presence of receipt; reject unexpected/unlisted
software. Incomplete marker on ANY transfer source -> refuse
(incl data), owner own restore allowed. Data-only no need to
validate irrelevant source software; accepted-only seed checks
actual pairs not unrelated science completeness. Explicit
role from facts corroborated by contents, not archive name.
M1 backup name/size/SHA at first read is acceptable as a
transient selected-source resume binding, NOT extra backup
integrity scheme or requirement on creation; no stored checksum
sidecar or routinely hash every backup. Only cost where needed
for receiving; no claim digest proves original correctness.
M8 backup/restore validation should have a simple check-only
use of the SAME validator, not literal look-only copy plan:
own restore can select DEV/QA/PROD snapshot, unhealthy/owed/
pending, no eligible cross-role copy scope or existing target
required. Validate path/CRC/actual role, explain snapshot
condition; not demand sound science just to restore it.
No new restore helper or automated restore. Manual extract
only after trusted validation of same file, empty safe folder,
tasks off/no running job/old aside, review own settings/list,
no-update then ordinary unless pending or other true stop.

FS-03 - M2/M4/M6: exact flag-note scope and interruption.

N2/N3 substantially improve the frame, with three conditions.
(a) "any difference explained by kind and scope" must describe
the actual authorised expected change, not broadly permit every
difference for a method. Retire/reinstate notes apply only to
retirement state, never a missing start; software copy only the
actually adopted flags/methods; data copy only inference from
the imported record, never a genuine garbled file. Copy BOTH
has adopted record AND flags from the same source; no blanket
data-copied exception for lost flags in that snapshot (contrast
data-only). Unreadable retirement always skip/nonclean.
(b) Record digest distinguishes most old vs replacement records,
not necessarily all: record may be identical after a no-change
job, or a status command interrupted after note before file
change may leave an intent. Don't assert that digest makes
every stale entry impossible. Set note before actual status
mutation, bind to expected old/new status (or equivalent
minimal specific check); if no change occurred clear only
that unused intent when safely known; normal repeated command
can reconcile, no extra history system. A very rare ambiguous
loss across interruption is accepted residual as REQ15
already allows a missed/repeated warning. Do not claim
detection guarantee. For data-only copy, write imported
record binding under marker before releasing it, per game.
Clear after actual new record; if previous identical digest,
still clear normally, don't keep waiver for unrelated owed
reports. Need no persistent tree ID/sequence counter.
(c) M4 reads all records before engine invalidation, but says
comparisons AFTER engine check/owed deletion. Compare relevant
evidence before invalidating, or preserve observations and
explain intended deletion; don't report lists deliberately
removed by own engine/repair as damaged outside job. Use
record of relevant same version and game; read content/flags
before mutation. Normal interrupted science can leave no
record, valid lists checked by existing code. "record exists
only after job finished" does not necessarily mean clean or
all required methods successfully run; distinguish failed/
garbled retirement existing nonclean conditions from current
usable evidence. Keep old start vs counted_from correctly.
No claim exactly once on interruption. M4 "lists kept"
applies boundary change only, not genuine damaged list or
full-game repair. S3/S5 ensure no unwarranted loss warning
from first/new version/deferred game. Scope and timing,
not an elaborate note state machine.

FS-04 - M2/M5/M11, section7/8: preserve debt after hand-over.

M5 and full ALL report hand-over now sound in principle.
Clarify remaining actual acceptance/debt interactions:
- M11 repair begins only because the pair is not validly
  accepted (or invalid content); accepted_last_line is the
  shared last-line check, not sole complete history validation.
  A job --no-update/reports cannot consume a repair note
  while the pair is invalid. If note before acceptance and
  old pair somehow remains valid or is deliberately restored,
  don't claim repair accepted or silently clear required
  work merely by an old matching line. State invariant:
  actual validated accepted history is the basis of any
  hand-over, no pending acceptance silently treated complete.
  New actual repair re-arms both; no fetch/retry in no-update.
  Corrupt note O7 conservatively remakes from valid held
  pair, no automatic full refetch solely for corrupt note.
  Source STOP remains nonclean, no more fetch either game.
- N4 "no calculations owed" means actual unresolved affected
  calculation obligation, including after M2 has handed off
  to disk. A source can lack remake_owed.calculations yet
  have incomplete/obsolete lists and no current science
  record. Ordinary data/both copy requires usable coherent
  adopted science checked by existing rules; refuse source
  still doing a full remake or with missing/currentness
  failure as appropriate. Do not treat absent note alone as
  proof. For a simple rule requiring current usable record
  for science-data copies is reasonable; no global guarantee
  source clean, and accepted-only seed remains independent
  of source calculations. No new complete-history validator.
- Receiving destination debt may already be in its disk
  (calc trigger cleared) or report inventory (report trigger
  cleared). Preserving its TREE_NOTE alone is insufficient.
  Retain destination inventory wanted/complete/workbooks/
  pending (already intended); data replacement must not
  erase any relevant outstanding full-remake obligation
  merely by replacing its carrier. If valid adopted science
  demonstrably satisfies the needed calculation work, no
  unnecessary duplication; otherwise conservatively re-arm
  that affected game's full remake if prior outstanding
  repair cannot be shown discharged. Source report-only
  requests aren't copied; destination report coverage/owed
  remain. Ordinary holes from legitimate data replacement
  assessed against adopted history; do not mandate retain
  every obsolete hole of prior history. Decide simple
  proof/recognition in S2/S3/S8; reuse disk/currentness and
  inventory, don't introduce registry. R2 allows brief
  overlap; if avoiding even this edge is simpler, refuse
  copying when a destination full remake is incomplete
  until owner finishes it or chooses restore/fresh, rather
  than extra machinery. No new owner question needed.
- Report trigger transfers only with inventory wanting ALL,
  correct applicable workbook requests and pending, valid
  science. Do not publish clean incomplete report status.
  Failure and held workbook existing nonclean scope. Note
  missing intentionally is not supported deletion; no claim
  detection of all manually removed control files.
- Preserve earlier credible accepted masters and unresolved
  useful evidence; invalid master not routine archive, no
  needless duplicates. Actual repairs/normal append distinct.
  R6 "what cannot be verified stops" applies approval and
  true stops, not a blanket refusal of accepted residuals
  (unknown old report times, missing PC, lost record,
  intentional repair, ordinary package mismatch warning).
  Phrase accordingly.

FS-05 - M0/M1/M3/M8/sections5/6: safe resume and authorisation.

Keep incomplete lock behaviour, owner-only safe clearance.
M0 final phrase "install completed then job failed ordinary
failure" subject to kept lock if child workers not proved
gone; child propagates existing exit/key rules, no premature
parent unlock. Marker removal requires actual full verified
receiving scope and all relevant note/receipt updates, not
simply copied files. Ordinary backup can preserve unhealthy
state even marker pending; BAT exemption explicit, own lock
required. If .venv not usable manual owner backup or external
receiver's trusted pre-change backup, no new utility.
M8 step4 only planned pause after all four BAT/Python pairs
proved installed (and fresh example setup as appropriate);
interruption before verification stays begun/locked. Resume
under same source/phase/scope plan, not blind overwrite; if
additional backup of pending state made, retain original
pre-change backup reference for recovery. No indefinite chain
of redundant backups on same verified pause/resume; preserve
usual safe before-change requirement. M1 says different
release may take over failed install; N6 only if owner explicit,
no live work until completed authorised plan. For partial
earlier install with unknown extra/mixed bytes, cannot simply
approve from current disk; compare known old receipt and
new verified plan. If impossible to satisfy, STOP restore/
fresh, not expand to partial migration algorithm. Reinstallation
with missing receipt and unknown extras: don't mark clean or
start ordinary child when actual authorised inventory incomplete;
name exact issue and owner remedy before mutation where possible,
don't remove unnamed methods automatically. An installer may
restore known approved parts and leave unresolved extras blocked
only with explicit nonclean result and clear recovery, no
guessing their approval or endorsing corrupted old versions.
Receipt includes parts actually installed, NOT external installer/
start code absent from target (those remain approved release
inventory, not part of installed byte comparison); make
section11 last bullet consistent. Include root paired .py
and exact helper dependencies in approval and receipt.
Status command initiated via current ordinary preflight is
correct; explicit retire/reinstate and installer no change to
existing valid matching cutoff. O5/O6 recovery always allowed
from external trusted code even if receipt/check code itself
missing. No target imports before trust checks.

FS-06 - table, sequence checks, continuity.

All37 requirement homes present, prior map expansions good.
One table now readable; keep shared definitions binding,
add small corrections as above rather than widen indefinitely.
Make release/Make_Installable must take own lock as today
(or explicit read-only for Who_Uses, no mutation); release
coherent snapshot revalidated approval/status/list before
publication, no cross-tree reads. Ordinary updater/report child
borrow correct lock key; table says section5 lock but must
not attempt to take parent's lock again. Settings/role/paths,
workers/auto and owner safe STOP remain; outer backup folder
outside active roots as owner responsibility (M10 abbreviated,
REQ30 governs). Root from entry point, not CWD, own actual
Python. R4 exception owner manual move/restore/Git/env actions,
not prohibition on agreed manual recovery. REQ14 explicitly
both OV1 normal eligibility and same-version start retention;
REQ32 W1..6 nonclean only unresolved, first fill ordinary;
report move provenance and all other inputs preserved. Section7
note state exact as FS01/03/04. Section11 "every new tree fresh"
means transition QA/PROD, DEV not fresh; no need to re-ask.
Short additional counterexamples in walkthroughs: data copy
with different enclosing release package list must not change
destination; BOTH copy missing source flag not intentional;
data copy with prior report debt already in inventory; source
calculation debt handed to disk but record absent; pending
copy/restore with missing .venv uses external receiver/
check-only; incomplete pause before proof keeps lock; receipt
lost plus unapproved extra not clean. S10 tests representative,
not exhaustive. No new files required by these corrections.
Keep ten sections/order and dependencies; one shared frame,
revisit ALL affected sections if changed. This is framework
review, exact formats and algorithms remain section work.

## 4. Next

Please issue focused amended skeleton v0.3 or small new whole
frame incorporating FS01..06, not a competing design. I accept
the core architecture and owner BAT rule; no new owner
questions. REQ18 amendment wording agreed now in substance,
record on frame consensus as planned. Other ratified rules
unchanged. No need to narrow repair on interrupted pair
publication. Once interfaces consistent, reviewer confirms
frame, both refresh handovers, Claude prompts/keeps Fable
High for S1. Owner explicitly requests reviewer refresh
handover NOW after this review; do so even before concurrence.
No section before frame consensus; no individual part
ratification. Design whole review/owner ratify later.
No code, test or PC GO.

Signed: ChatGPT independent reviewer, 10 December 2026.
END.
