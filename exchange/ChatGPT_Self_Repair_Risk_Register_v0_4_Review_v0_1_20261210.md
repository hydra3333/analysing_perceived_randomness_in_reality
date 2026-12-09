# Independent review - self-repair risk register v0.4

10 December 2026. CONDITIONAL CONCURRENCE with requirements
and risk treatments, not a design approval.
Reviewed main 4293a63fc86c4a65599e5281457c37c465ce15ae,
register blob66b9d2e10dc7df6279a01f0760697bbb6d2056ed,
workbook blobe6ec338ae4674776a39098cac2ea1826f1bc2107,
decisions 906-908, prior independent review 009918d4.
Read workbook actual cell values directly; all 57 register
rows match MD columns except intentional expansion of layer
codes into names. Decisions sheet repeats section2 (including
the error below); checked glossary and group text. No workbook
format/formula execution test; no code or PC run, no GO.
Owner further asked independently whether decisions are GOOD
risk treatments, not simply whether made, and reminded us
that a new tree can regenerate everything needed. Addressed
explicitly below.

## 1. Overall risk judgement

The owner has selected a sensible and proportionate balance
for this recoverable home research system. I endorse the
uniform full-game remake after ANY actual repair of that
game's results file OR ledger; no distinction for ledger-only
repair now. Rare event, bounded accepted compute cost, easier
to reason about and qualify than several restoration branches.
Full validated official refetch as in v0.4, with source
coverage/availability and conflict safeguards; no automatic
network retry. This is not routine re-fetch of full history
on every catch-up, nor treating normal NO_CHANGE ledger append
as repair, nor doing a full game remake just because a harmless
leftover temporary file was removed.

A new tree is a credible last-resort control for most risks.
Official history, approved software and derived forecasts,
scores, OV1 and reports can be made again. The new tree is
scientifically usable but not a continuation of original
historical method cohort or original forecast timing. The
original start/retirement boundaries, historic timing,
report preferences, logs and ledger provenance may be gone.
Do not equate correct regeneration with recovery of all
historic facts or byte identity. The owner accepts the
loss of these facts where unrecoverable, not deliberate
fabrication or silent known conflict. Hence no PAR2,
blockchain, proactive backup ZIP integrity framework,
continuous audit, new service or recovery machinery for
every conceivable failure. Keep existing ordinary backups,
Git and approved distribution, qualification and lock rules.

Likelihood/impact values remain rough relative estimates,
not empirical frequencies. The low-likelihood/high-impact
cases deserve cheap preventative controls or safe STOP,
not necessarily automatic repair. With accepted last-resort
recreation, availability/retention risks are generally lower
than silent scientific corruption. Do not downgrade risk
merely because the proposed treatment exists; assess impact
if left unresolved, as register does.

## 2. Blocking corrections to the record before concurrence

D4-B01 - Current software-copy semantics misstated.
Section2 and Decisions sheet say Install AND Copy_From_PROD
never copy flags. False for software/both copies to QA.
deploy/tree_tools.py copy_software 137-155 explicitly copies
PROD src, including I_AM_RETIRED and IN_PLACE_SINCE, excluding
I_AM_INSTALLABLE; copy_from_prod 178-231 selects this for
SOFTWARE/BOTH, and data-only replaces source_data and
results/research, not flags. Install preserves the
destination's own three small files (install_tools.apply_plan
239-255). DEV data-only copy likewise preserves its own
software/flags, but brings PROD's science identity with data.
A copied identity is not necessarily evidence of the
destination's old local start/retirement. This is a material
distinction for recovery; preserve intentional approved copy
semantics, not silently redesign them. Correct owner answer
and glossary/row40 wherever needed.

D4-B02 - Known conflict must not be "resolved" by deleting
evidence. Row10 says if owner judges website right delete
results file, and row51 advises deleting when suspected.
Owner-authorised correction following investigation is valid,
but deletion alone cannot waive the standing no-silent-known-
conflict rule (surviving credible copy can contain conflicting
accepted draw; arbitrary deletion is not authorisation to
overwrite it). Keep relevant evidence before change. For
mere suspicion without a known conflict, safe deliberate
deletion of derived results file to trigger refetch/remake is
agreed. For a known conflict, require explicit owner decision
on the conflicting values and approved recovery procedure;
no automatic overwrite, no new command assumed, no suggestion
to destroy the evidence to bypass the check. Preserve source
manners, no automated retries/evasion. Amend rows10/51.
Also restore overarching safeguards from v0.3 principles:
validated source, separate games/N-1, truthful provenance,
approved software, preserve meaningful abnormal evidence,
no website work in --no-update or reports, locks/owner STOP,
no automatic retries, non-clean ending if unresolved. v0.4
omits explicit principles sheet and message intent column;
include the agreed principles and warning intent (can be
short common section, not 57 new warning codes). Avoid
accidentally losing requirements while simplifying register.

D4-B03 - Retirement protection must actually prevent known
resurrection, not just say so.
Agree section2 proposed credible local recovery and DEV
cross-check at already authorised deployment boundary,
subject to corrections in section3 below. Checking DEV's
retirement applies to methods present in target or known to
be expected there, not require retired methods never installed
to be added. Check before destination science uses missing/
inconsistent retirement, including no-change Install (today
returns before launching job) and after copy where appropriate.
No clean "nothing to install" or new active method calculation
if known missing retirement unresolved. Keep known uncertainty
across next run until resolved; BIG warning/affected method
omitted or stop relevant operation if safe omission not
possible. A console warning alone can be forgotten and next
job reactivate. No new dependency on DEV during ordinary
independent tree jobs; no cross-tree reads beyond existing
authorised operations. Fully undetectable total loss is
accepted; cannot issue a specific retirement warning about
a loss which cannot be detected. A generic reminder after
known whole-history/flag loss is feasible. Correct row40 and
group3 to distinguish unresolved retirement from unknown
establishment (latter may start anew, row21).

These are narrow requirements/accuracy corrections. No
fundamental disagreement with owner's choices. Resolve before
final register concurrence, not a new round of design.

## 3. Section2 answers - checked against actual source

retire, deploy/tree_tools.py 72-135: locks all existing
trees (even where method absent), backs up those newly to be
retired BEFORE writing any new retirement flags. Already
existing flag is left alone even if garbled. For each game
with readable accepted results, retirement boundary last
held +1. If game results absent/unusable, its boundary not
written until next game job settles it. Not a transaction
across all trees if writes fail partway. No research job run
by Retire; owner commits DEV flag to Git (not automatically
committed). Re-run same command for missing flag gives later
boundary if tree advanced, possibly same if not advanced;
does not fix existing corrupt flag. A later retirement is
not recovery of original retirement. Explicit owner approval
if accepting new boundary. If original reason known, use it;
otherwise do not claim it was recovered.

Install plan_install 183-215: only flagged approved versions
eligible, helper consistency may hold back, wholly missing
method retired in DEV not added; a present-but-refused folder
can be repaired even for retired method. "puts it back if
not retired" conditional on approvals/dependencies, not
guarantee. A method's start draw remains if valid flag
survives and same version; whole folder loss means missing
flag. Recover matching historical boundary where credible.
Old method version boundary must not be carried to genuinely
new version. Install and Copy from PROD distinctions B01.
DEV retired flag proves retirement decision, not target's
original draw. Do not copy DEV's numeric retirement boundary
into independent tree to fix missing local one. Copy software
from PROD intentionally adopts PROD flags in QA as existing
approved semantics, not a reconstruction of former QA flags.

Recovery recommendation, in priority:
- Current credible local flag; compare to surviving evidence
  where appropriate, distinguish legitimate authorised changes.
- If missing/damaged, credible matching local last scientific
  record before normal removal/settlement; else selectively
  read relevant member(s) of credible same-tree backup.
  Both game values and provenance, version, actual authorised
  changes matter; no blind newest selection or whole archive
  restore. Current legitimate newer state must not be
  overwritten by older record; data-only copy may carry
  another tree's identity. A science identity can be missing
  after interruption and can omit failed methods. A backup
  may reproduce corruption or predate actual retirement.
  Validate before relying. Backup ZIPs read-only, no proactive
  archive checks, no new backups solely for this. Owner
  accepted the use of copies in decision2; clarify selective
  backup reading as part of same recommendation.
- At install/copy, DEV as additional witness to retirement
  fact; where expected retired method present with unknown
  boundary, recover credible local/copy-context evidence or
  prevent use as above. No automatic reinstall of retired
  methods deliberately absent. No ordinary job visits DEV.
- If unknown original retirement detected, omit affected
  method and BIG warning/non-clean; preserve other science
  where safe. Owner can choose last known-good full restore
  and roll forward, or explicit later retirement (Retire
  again only if flag absent; corrupted existing flag requires
  an approved correction). Unknown establishment can begin
  anew, with truthful warning. Do not invent dates/values.
- Last resort new tree, with loss of old historical facts
  accepted. Retain affected original tree/backup if possible
  until owner decides; no instruction to delete live tree.

Restore.bat QA/PROD (tree_tools.restore 280-340) restores
whole backup, sets existing tree aside, no venv. Before roll
forward, recreate its own venv and install dependencies,
Run_Research --no-update as printed; then owner normal
updater/job. If backup predates approved software or later
retirement decisions, reapply approved changes and check
status before claiming current. DEV cannot use Restore.bat;
recover approved Git software and data by authorised
procedure. No auto Restore/re-install; owner acts.

Create_Tree.bat is QA/PROD only and copies DEV's approved
flagged software (nonretired methods) AND its source_data
(install_tools.choose_for_a_new_tree 327-354,
copy_and_check_new_tree 356-375, create_tree 377-415).
Requires absent/empty destination, DEV accepted data and
approved software; creates settings last, no venv or own
science. It does NOT create an empty results file and then
normally first-fill from website. First job --no-update
computes own science; normal run catches up; fresh first
fill when genuinely no results in an authorised tree.
DEV rebuilt via Git and permitted data/venv procedure.
Correct rows2/55 and answer last resort accordingly.
This is material to the owner's recovery expectations,
not an objection to his last-resort decision.

## 4. Independent risk-treatment check, all 57 rows

Groups 1,2: ADDRESS. Highest value recovery work given
owner expects accidental deletions. Strong endorsement of
simple full-game remake for damaged results/ledger, and
draw holes across layers. Scientific validity and detecting
unexpected changes outweigh performance, but avoid redoing
normal catch-up/valid append. Full game repair does not
wipe other game; --rebuild-all is not its implementation.
Use prior identity for detection where meaningful, not
proof or absolute authority. Account for valid appended
data after interruptions, intentional install, data copy
and changed fingerprints; don't restore foreign boundaries
or incorrectly condemn legitimate changes. Unexpected
plausible scientific edits should be detected before reuse
where reasonably possible. No unconditional claim every
possible alteration detectable. Without credible prior
evidence, use sound inputs/checks, honest residual risk,
recalculate when appropriate, not checksum prerequisite.

Group 3: ADDRESS with B03. Small credible copies and
existing deployment cross-check are proportionate to
high-consequence silent retirement resurrection. Total loss
of all status evidence accepted; rare, replacement tree
viable. No parity/chain technology justified. Recover
actual fact, not merely copy readable bytes. Prefer
localized recovery over whole restore; owner whole restore
available when safe. No broad auto-stop of both games
solely for one method if safe omission possible.

Group 4: ADDRESS coverage/missing files/status damage;
ACCEPT rare undetected plausible report corruption and
lost optional preferences. Reasonable because reports
derived, can rerun ALL, science unaffected. Keep report
settings invalid -> stop affected game. ALL fallback only
for lost previous coverage, not every truly new tree;
preserve known requested historical workbooks, latest
workbook if enabled. Full re-report after source repair
includes ALL ranking files and known requested historical
workbooks; not automatically ALL --workbooks unless requested.
Owner's permission to delete surviving reports is not
permission to delete unrelated files or user settings.
Rows26/30/41: status must be truthful; do not certify
"current" simply from file presence; re-evaluate against
current science/coverage and regenerate as needed. Original
clock times unknown if lost, not invented. "Never block
reporting" means metadata content loss should not block
otherwise possible generation; persistent IO failure still
legitimate stop/incomplete. Row43 ALL regenerates requested
workbooks and all ranking draws, not every conceivable
historical workbook; good residual risk treatment. Keep
Run_Reports only reports, no hidden science/fetch.

Group 5: detect where feasible, owner corrects. Good
treatment of potentially high-consequence software damage:
no self-approval/auto-install. Detect before destructive
rebuild where prior expected software/roster available.
Missing launcher cannot run to diagnose itself; no promise
of universal detection. New tree and approved Git/install/
copy sources materially mitigate availability risks.
Do not make missing historical retired method installation
automatic; restore or owner choice.

Group 6: KEEP genuine stops. High impact but generally
outside system's control or protecting correctness/PC.
Row9/56 recover only once cause fixed, no implicit retry;
row10 explicit conflict resolution; row11 differentiate
website timeout/incomplete (owner may run later) from block
or repeated discrepancy (stop fetching/report, no routine
retry). Old validated pair may be worked non-clean; if
none valid, affected science STOP. Row12 detected wrong
clock can refuse query; no promise all wrong clocks
noticed. Row24 worker count configured, not always 10;
exit3 safe next run, exit5/uncertain process state lock
kept/manual safeguards. Row25 conditional continuation,
not automatically restart after power loss. Row32 full
existing manual section9 lock rules, not merely parent
PID absent. Row35 mixed state owner approved recovery,
not always backup named if stopped before output. Row47
accept rare deleted live-lock risk with existing owner rule,
STOP if known concurrent uncertainty. Row51 accept residual
old wrong draw not checked every time, owner-authorised
investigation/refetch; row52 tests/review reduce but do
not eliminate defects; row55 last-resort recreation as
above. This is a proportionate availability tradeoff.

Group 7: ACCEPT existing backup/log/approval treatment,
given owner's risk tolerance. Row31 warns and exit non-clean
today, not "warns only" if interpreted clean. Another backup
does not recreate the lost one. Rows45/49/54 retain existing
approval and restore checks, no new backup protection.
Recovering a flag from a backup does not change the owner's
lack of concern for backup ZIP integrity as a separate risk.
Row45 owner reapproves only checked intended code. Row46
no invented past logs. Backup failure matters before
destructive install/restore; existing prerequisite unchanged.

Group 8: DEFER implementation to F, retain requirement.
Approved install ZIP checked against trusted expected identity
outside archive before mutation. No conflict with accepting
backup ZIP risk; installation can propagate damage widely.
No PAR2/blockchain.

Ungrouped: rows1,2,14 normal expected events not risks needing
new treatment; row13 withdrawn. Row23 IS a fault, not
"normal work, not faults" (group '-' label misleading).
Existing isolated method failure handling plus prominent
warning and non-clean outcome proportionate. Other methods
and reporting attempted, not guaranteed full valid reports
or full prevailing series. Move to existing handling/fault
group or rename group "existing normal work and faults".
No extra retry framework.

Specific row qualifications to preserve:
3/4/5/6/7/37/48/50/57 full remake on actual results/ledger
repair as decided; original audit/forecast chronology may
be lost even when website holds full history. Row3 "nothing
of value" wrong; ledger details and historical before-result
forecast provenance cannot necessarily be recovered. Rows5/6
same, old proof not mandatory. First fill row7 can already
restart if no accepted state/part or other earlier signs;
distinguish site failure from partial local write, no retry.
8 leftover alone not necessarily pair repair, only stale
under lock. 15 affected full game after repair, normal
non-repair changed inputs existing behaviour. 16 torn
tail cut before append; no-work run may leave it, close
detected hole where needed. 17 "every kind of damage" must
mean detected recoverable DATA fault, not arbitrary code or
IO exception. 18 missing score file may be filled without
discarding valid forecasts; owner full-game rule is for
results file/ledger, not every method fault. 19/20/38/39
recompute affected derived data, preserve nonderived flags
and truthful timing. 20 unknown engine existing rebuild
both games, not a new game-local change. 21/22/40 boundaries
as section3. 26-30/41-43 as group4. 33/44 partial detection
as group5. 48 older ledger history not semantically checked,
no obligation to rebuild it if undetected; if actual ledger
repair then uniform full-game remake as owner decided.
50 all traces gone indistinguishable from first fill;
no fabricated warning about unknown prior state; if known
large loss give generic history/retirement reminder.
57 crucial durable owed-work requirement: normal job, separate
updater, interrupted refetch/science/report, held workbook,
owner STOP, game selection, --no-update and reports-only
boundary must not accidentally clear work before complete.
Report-only completion possible once science valid; cannot
claim clean if owed science not done. No automatic retry,
new complex recovery service or design prescribed.

Thus all row treatments substantially endorsed subject to
specific corrections/qualifications. No new fundamental risk
requiring a new protection subsystem identified.

## 5. Focused nonblocking glossary/wording corrections

- Results ledger records ACCEPTED updater operations including
  NO_CHANGE, not every failed invocation. Catch-up current
  month plus five preceding months, extended as needed.
- Job's record last completed scientific calculation, not
  necessarily last clean job or completed reporting/backup.
  Removed before work today. A copied record may belong
  to another tree's prior state.
- Retirement: from boundary no forecast OR score, nor OV1
  counting. Both series exploratory; start draw counted
  from next. Draw hole expected target/output only, not
  NO_FORECAST record, unscored future, pre-minimum history,
  post-retirement target, unrequested/disabled report.
- Temporary file reduces risk of half-written destination;
  not universal guarantee (ledger append separate, partial
  write or crash possible). Lock indicates active OR stale/
  intentionally kept state; never auto-remove.
- Clock times operational/provenance only, not science axis.
  Date for updater question and validation, not "only" PC
  date use in whole system. Report status file name useful,
  but do not describe Windows modified time as identical
  to actual recorded writing time.
- Include concise explicit "cannot recover original forecast
  timing" in rebuild rows (3-6,15,17-18,38-39 etc.) when
  forecasts recreated. Retain good prior forecasts where
  appropriate; recreated historical forecasts marked after.
  No claim all previously real-time history survives.

## 6. Next

Recommend Claude makes narrow corrections to register AND
workbook, then owner considers corrected section2 advice.
Focused recheck only, no unnecessary repeat of complete
risk exercise. If resolved and owner concurs, proceed to
design specification on Fable on owner's GO. No design
details or implementation authorised by this response.
Requirements for warnings, source manners and owner/lock
boundaries retained. No test or manual actions now. No
template change indicated at requirements stage; reassess
design. OZLOTTO-only owner live exercises later, offline
both games, separate qualification and install GO. Phase E
mandatory after D installed; F ZIP design remains parked.
END.
