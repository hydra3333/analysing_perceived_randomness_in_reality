# Independent turn - Phase D owner points A-E, proposals and sequencing

10 December 2026. Requirements analysis only.
Reviewed main 95b0ade673e7a9f96109e35c476a0cbb6a53431c,
Claude's turn v0.3 blob22a1754ea012e5f6e1b5e71a07d0ab41d4ebf73b,
register v0.5 MD blob7398d55bed09800e739704d7e38b4eaf5843615d,
sequencing assessment blob4c6df998145fc6ca96786e25b6d96ef171018567,
decisions 910-915 and prior ZIP proposal v0.4/joint discussion.
Prior independent review 9530617c remains context. D4-B01 factual
correction accepted. D4-B02/B03 revised as below in light of the
owner's latest reasoning. Targeted source inspection, no tests or
live data. v0.5 workbook not independently compared this turn.
H-1 v49 and subsequent decision log supplements noted.
This is an independent contribution, not yet joint advice;
Claude and I should concur before the final consolidated list.
No specification/design, implementation, installation or PC GO.

## 1. Overall judgement

Substantial agreement with Claude and the owner's simplifications.
The ability to regenerate a new tree materially limits the impact
of many risks, justifying light recovery mechanisms rather than
general fault-tolerance machinery. No automatic backup reading,
PAR2, blockchain or elaborate unresolved-status registry. Local
retire and reinstate commands are worthwhile. Retain the division
between within-tree behaviour (D1) and distribution/deployment
behaviour (D2) as a responsibility boundary, not automatically
a separate build schedule. Owner has decided E and research after
ZIP work; I weigh remaining implementation choices in section 5.

During this review the owner expressly resolved the reinstatement
scientific question (section 2.3): on "whether reinstatement should
retrospectively count the method during the period it was retired",
he replied "for simplicity yes." Incorporate this decision rather
than asking again.

## 2. Answers to the five questions and owner's points

### 2.1 Proposal 8 - deletion after conflict

AGREE to deletion of one game's local official draw results file
(source_data/<GAME>_results_master.csv), or moving it aside,
as the owner's simple supported way to request fresh official
history, followed by full game-local recalculation and reporting.
No extra command, confirmation file or ceremonial approval
needed. STOP while a valid held results file disagrees with the
fetched source; name affected game/draws and remedy. Retain
D4-B02's no-silent-replacement purpose, withdraw the requirement
for a separate resolution procedure beyond owner deletion.

The software cannot distinguish deliberate deletion after STOP
from accidental deletion. Both receive the same validated
recovery; do not claim knowledge of the owner's motive.
Accept the residual risk of replacing previously held values
after either kind of loss, with truthful numbered warnings.
This is proportionate in the owner's circumstances.

One concrete edge case: accidentally losing just the ledger
while a sound master containing a disputed draw still exists.
Full refetch is required on ledger repair, but if credible held
draw values and official values conflict, STOP while that master
stands. Owner deletion of the MASTER then requests fresh history.
Otherwise a missing ledger would circumvent the intended STOP.
This is not an extra protocol. If Claude differs, resolve whether
the owner wants this special case or uniform refetch despite
the still-present disputed master. Do not leave contradictions
between rules. Distinguish readable credible draw values from a
damaged/untrustworthy master; do not require a verified pair to
establish any new baseline.

Warnings should identify changed overlapping draws against
credible earlier ACCEPTED values, where available, and identify
what was compared. No surviving comparable data: say comparison
unavailable, never claim none changed. Do not confuse saved
website downloads with accepted draws: results_updater.py
835-925 writes the fetched grab BEFORE checking overlap; the
latest grab may therefore be the conflicting new download, not
the old held values. A saved previous master can also predate
the disputed draw. Use useful available local evidence, not
a search of all archives or proof of sameness. If only an
unaccepted grab survives, state its provenance accurately.
Preserve useful evidence where practical (move aside rather
than delete if owner chooses); no mandatory evidence archive.
Existing STOP may name draw numbers without recording every
old value; do not assert all exact differences recoverable.

Source-internal disagreements, missing/incomplete/invalid
official history, unsafe writes, source unavailability and
worker/lock faults remain real stops. Deletion does not
authorise fetching from alternative sources or relaxing
validation. No automatic retries; no website work in
--no-update or reports. Full remake of the affected game
after ANY actual results-file or ledger repair, not for
routine NO_CHANGE, normal first fill or harmless leftover
temporary file removal alone.

### 2.2 Proposals 9 and 10 - simpler method boundary recovery

AGREE to drop automatic backup reading and separate persistent
"skipped until resolved" machinery. The owner accepts the
residual total-loss risk. Restore credible matching start or
retirement boundary from the local job's last record where
possible. If start cannot be recovered, count from now and
warn. If retirement flag garbled and unrecoverable, keep it,
skip the method, BIG warning/non-clean, name local command
to resolve it. The garbled flag itself retains the evidence.
If exact credible record exists it may put back the garbled
flag too; no need to require this for simplicity. If no trace
remains, cannot detect former retirement; accept that it may
run again. A generic reminder after known large loss is
possible, not a specific warning about undetectable loss.

Conditions: read credible status evidence before ordinary
identity removal, engine rebuild or flag settlement. Match
tree/history, method version and game; both game values held
in one flag; counted_from = IN_PLACE_SINCE + 1. An old record
must not override legitimate new version, explicit retire/
reinstate, or authorised copy. Current SCIENCE_IDENTITY has
no intrinsic tree identity (science_identity.py 63-94);
data-only Copy_From_PROD brings PROD's identity into DEV/QA
without replacing local flags. Do not restore foreign
boundaries. This is a real dependency on transfer semantics,
not a requirement for a new provenance subsystem. If known
retirement has an unavailable exact boundary and the file
is absent, do not knowingly count it as active in that run.
Preserve existing evidence until owner resolves it; avoid
losing the only trace on the next run. No additional
unresolved-status registry prescribed. Persistent IO fault
not equivalent to corrupt data that can be replaced.

A resurrected defective method may generate plausible wrong
results without crashing, alter rankings and both exploratory
OV1 series, affect research interpretation. This is a real
scientific residual, but not a catastrophe: calculations
can be corrected, reports remade, tree recreated. Owner
acceptance of rare undetectable resurrection is reasonable;
use low-cost detection of cases with surviving evidence.
Do not claim owner is certain to notice it in every report.
No automatic ZIP backup reading; manual known-good recovery
remains available if he chooses.

D4-B03 thus narrowed to recovery/skip when evidence survives,
accepted undetectable loss, and future approved release
reconciliation. No current live DEV lookup added.

### 2.3 Proposal 11 - local retire/reinstate and DEV final word

AGREE. Explicit commands in every role, act on own tree only;
hand deletion of retirement flag remains recoverable rather
than a deliberate reinstate. Owner authority, lock, ordinary
before-change backup for meaningful change, exact installed
method identification and reason as appropriate; absent
method named/refused, no creation of software or stray flags.
Both applicable games, retirement at each local next draw;
if game history unavailable do not guess its cutoff. Repeat
same valid state is harmless no-op, no shifted boundaries or
unnecessary backup churn. Garbled flag can be explicitly
corrected by command, with warning if original boundary
unknown. No implicit network work or changes in other trees.
If calculations/reports left owed, say what command finishes
them. Any interruption must preserve necessary owed work.
Explicit status change must not be undone by start-of-job
recovery from stale identity. No silent current certification.

DEV has the last word through an APPLICABLE APPROVED RELEASE,
not by visiting live DEV and not by treating absence of a
method/status in a package as permission to activate it.
Local retire/reinstate lasts until next approved release,
which explicitly reconciles intended status, even if code
bytes unchanged; repeat same release after local override
must reconcile again. Same status leaves local cutoffs alone.
Do not copy DEV's numerical boundaries into another tree or
add absent retired methods. No automatic reinstatement of
methods not represented by authoritative release intent.
Clarify scope for retired method with unapproved edited
software, new approved version, foreign/older release and
deliberately absent historical methods in ZIP requirements.
Status authority and approval of code are distinct. DEV
owner commits approved retirement/reinstatement intent to Git.
Local command says "this tree only; next approved DEV release
may change it"; release names every changed status and work
owed. --show remains read-only. Preserve existing authorised
Copy_From_PROD software/both semantics until explicitly
superseded by agreed ZIP transfer rules.

IMPORTANT scientific clarification, now OWNER DECIDED:
Claude correctly checked missing forecast/score fill, but
the second OV1 series is also affected. Current
method_flags.MethodStatus 62-84 uses one eligible_from and
one withdrawn_from; research_job.drop_from_retirement
318-333 truncates both lists from retirement; append_forecasts
698-745 labels recreated past targets as result already on
file; append_scores 748-767 fills missing scores.
ov1_ledger.prevailing_cohort 97-101 uses the status rule;
reporting/inventory.staleness 204-248 marks changed
boundaries stale.

Example: method began counting at draw 1500, retired from
1550, reinstated when last held draw is 1600. Removing the
retirement while retaining the original establishment fills
1550..1600 retrospectively and counts it in the regenerated
second OV1 series from 1500 through 1600, including the
previously retired period. This differs from preserving
historical active intervals or starting a new cohort at 1601.
The owner has expressly selected the simple retrospective
option during this turn ("for simplicity yes").
Thus SAME-VERSION reinstatement rescinds retirement, retains
original establishment, fills missed work, truthfully marks
new historical forecasts made after outcomes, regenerates both
OV1 series and affected rankings. Say that the prevailing
cohort history is regenerated as if the retirement had not
happened; do not claim it records actual earlier active
decisions or actual before-result forecasts. No multi-interval
history model, no new archive. Existing new-version
establishment rule unchanged. If original start is genuinely
lost, normal recovery/new-start rule applies, not invented
history. Applies equally to local command and approved
release reinstatement. Proposal 23 below records this
decision. No need to ask owner again.

### 2.4 Point (a)/(d) - current creation/copy facts

Agree Claude's correction: Install copies approved software
and preserves local flags; Copy_From_PROD software/both QA
copies PROD's flags as designed. Data-only copy brings other
tree's job record, not flags. Existing Create_Tree copies
DEV's approved current infrastructure/methods (nonretired)
and source_data, not DEV forecasts, scores, OV1 or reports.
Its own first job computes everything. No DEV calculations
reach QA/PROD by that route. Approval gate remains necessary,
not proof of infallibility. Restore needs own venv recreated;
DEV recovered through Git and authorised data procedure.

Owner accepted current Create_Tree behaviour. Do not infer
that this settles all future fresh-tree choices: preserve
ZIP U02/U09/U10 and permitted PROD seeding, independent
first-fill where agreed, explicit adopted vs new history.
New independent PROD need not depend on another PROD.
New tree last resort, old one set aside where practicable;
no unapproved deletion. This is a scientifically useful
fresh environment, not reconstruction of original timings
or status history.

## 3. Proposal-by-proposal recommendations

L = within one tree (D1); Z = ZIP/deployment (D2/F);
B = shared boundary requiring coordinated requirements/design;
K = standing rule/existing operation/no new subsystem.
These denote responsibilities, not a commitment to separate
implementation rounds. All 22 original IDs preserved.
Claude: merge into owner's joint document after concurrence,
using plain words, where built, and any remaining choice.

| # | Independent recommendation | Where |
|---|---|---|
| 1 | Agree it just works for detected recoverable faults; full recalculation accepted; truthful limits. | L/Z |
| 2 | Agree ANY actual results/ledger repair full validated refetch and full remake; no proof of equality; present-master conflict condition #8. | L |
| 3 | Agree game-local, not existing --rebuild-all which removes both games' science. | L |
| 4 | Agree fill expected holes; not legitimate NO_FORECAST, future score, pre-minimum history, retired targets or unrequested reports. Full source repair ALL ranking draws plus latest and known requested workbooks; owner permits deleting affected old reports. | L |
| 5 | Agree detect owed work before relevant use; survives interrupted standalone updater, calculation, report, status change, installation/import; do not clear before truly complete. Reports-only cannot fetch/calculate science. | B/L |
| 6 | Agree check prior scientific record before overwriting; credible local evidence, legitimate append/copy/release/status changes not mistaken for accidental damage; no universal detection promise. | B/L |
| 7 | Agree deliberate deletion of derived files/folders while idle; not software, configuration, approval, lock or historical status files. | L |
| 8 | Agree STOP while credible held master conflicts; owner deletion requests fresh history; warn credible differences/unknown comparison; ledger-only and source-internal distinctions section2.1. | L |
| 9 | Agree local record restores establishment, else new boundary with warning; no backup-reading subsystem. | B/L |
| 10 | Agree restore credible retirement; garbled unresolved flag skip, BIG warning/manual command, total undetectable loss accepted; preserve surviving evidence, no elaborate persistent registry. | B/L |
| 11 | Agree tree-local retire AND reinstate, approved DEV release final status; explicit repeat-safe actions, no live cross-tree access; scientific meaning #23 decided. | B: L commands, Z release reconciliation |
| 12 | Agree missing/known damaged reports remade; lost previous coverage ALL plus latest and known requested workbooks; residual undetected content corruption accepted. Optional absent settings defaults; invalid existing STOP. Repair status file, unknown old times, no current certification from presence alone. Reports-only command remains so. | L/K |
| 13 | Agree detect unexpected missing software where feasible, before trusting/destroying work; owner approved repair, no automatic install/approval. Needs expected software/roster, not every unexpected absence detectable. | Z |
| 14 | Agree genuine STOPs, owner remedy, new tree last resort. Preserve old tree if practical. No unsafe automatic deletion/retry. | L/Z/K |
| 15 | Agree concise numbered warnings by meaningful category, INFO ordinary work; game/method/path, reason, action, remaining work and exact available remedy; end recap; never clean over material unresolved fault. About six is intent, not fixed quota. | L/Z |
| 16 | Agree keep material damaged/conflict evidence where practical, not archive every stale report; never invent historical facts. | L/Z/K |
| 17 | Agree sole source/manners, lock, owner STOP, own workers, no network --no-update/reports, no automatic retry. No live cross-tree access in intended ZIP architecture; existing authorised deployment only until superseded. | K/B |
| 18 | Agree no PAR2/blockchain, no extra backup ZIP integrity scheme, date external owner matter, links/junctions withdrawn not remove existing safeguards. | K |
| 19 | Agree approved install ZIP verified against independently trusted expected identity BEFORE use; correct contents/path/role; not backup parity. | Z |
| 20 | Agree current new tree approved DEV software and official results, no DEV calculations; retain permitted ZIP fresh/seed alternatives for requirements decision. | Z |
| 21 | Agree updater END gets timestamp; operational record only. | L |
| 22 | Agree common glossary and plain words, codes for traceability only. | K/L/Z |

## 4. Additions / retained requirements

23. Reinstatement meaning - OWNER DECIDED this turn:
same-version rescission, original establishment, retrospectively
fill and count during formerly retired period, truthful timing,
regenerate OV1 and reports. No active-interval history machinery.
B (local command and release reconciliation must agree).

24. Credible recovery evidence and authorised transitions:
prior job's record is applicable only to intended tree/history,
game and version; legitimate copies/restores/relocation/
establishment/releases/local status changes not mistaken for
damage. Interrupted transitions cannot undo known intended
state. Consolidates existing G10, G03, G11, U09-U14 and
proposals5/6/9/10/11, not a separate identity framework. B.

25. Explicit scientific invariants from v0.5 principle2 and
existing rules: N-1, games separate, TOP/WORST same frozen
method, truthful forecast timing, both OV1 exploratory/no
error bound, approved software, agreed method boundaries.
No new mechanism. K.

26. Qualification/transition: offline both games using invented
fixtures, owner-only later real OZLOTTO exercises in throwaway
trees, meaningful independent gates, explicit owner GO,
existing operational trees as fallback where useful; phase E
and then Python 3.15.3 reminder and research after ZIP work.
No new risk subsystem. K/B.

Could fold 24-26 into existing proposals rather than increase
list length unnecessarily, but retain substance and traceability.
23 is new actual agreed functionality. Do not lose any of the
57 risk rows or accepted residual risks in the summary.

## 5. Sequencing - independent assessment

I agree with the D1/D2 responsibility split, not the assertion
that D1 built now is necessarily dependency-free or never
rebuilt. No direct cross-tree access is not the same as no
dependency on future transfer semantics.

Concrete shared matters:
- SCIENCE_IDENTITY lacks intrinsic tree identity and can
  arrive in data-only copy from PROD. D1 recovery must know
  when previous boundaries are credible local evidence.
  ZIP provenance/instance identity and seed/copy/restore/
  relocation semantics determine that. This may change logic,
  not just format. Existing engine rebuild can destroy the
  prior evidence before D1 can use it.
- Local retire/reinstate and approval/release authority,
  same-release reapplication, method identity/version and
  inherited vs local status must agree across both designs.
  Owner's new reinstatement decision increases the shared
  functionality; do not build temporary conflicting behaviour
  into existing cross-tree retirement command.
- Owed work for interrupted refetch/recalculation/re-report,
  status changes and interrupted install/import must have
  compatible meanings. Separate recovery indicators may be
  fine, but cannot permit an unattended job to consume a
  partially installed or wrong-history state. U14 and later
  unattended STOP requirement remain open.
- Expected installed roster/software identity, approval and
  transferred evidence affect start-of-job damage recognition,
  distinguishing a missing method from a deliberate change,
  and when a new tree is safe to recreate. D2 is not simply
  an outer shell with zero effect on D1.
- Full-game repair vs engine-change both-game rebuild,
  approved data transfer and provenance preservation interact
  with report invalidation and owed-work completion.

These are demonstrated interfaces, not claims that every
ZIP feature must be implemented first. The local calculations,
updater and report recovery are indeed largely separable.
Claude's argument for early D1 benefit is valid: current trees
remain exposed to accidental deletion until D1 installed, and
smaller reviews are easier. However, current trees have
backups, owner-run jobs, safe STOPs, approved recovery and
the last resort of recreation. No urgent unmitigated failure
has been identified. Earlier research is no longer a benefit
of D1 first. Two full rounds of install, rebuild and acceptance
also impose owner effort and replace historical forecast timing
in live trees; accepted compute cost alone is not the issue.

Preferred recommendation: RECOMBINE requirements/design of
D1 and D2 with ZIP work, keep implementation and review staged.
This is closer to earlier reviewer option C than a single
monolithic build. Specifically:
1. Close current risk register/working proposals, including
   this turn and owner's #23 decision; one jointly recommended
   plain-English document with steps and where built.
2. Resume existing ZIP requirements v0.4 and parked shared
   discussion (do not start over); update assumptions for
   completed first-fill/updater work, resolve actual shared
   interfaces above, then remaining ZIP questions and unattended
   STOP last. Preserve owner choice over material alternatives.
3. One coherent requirements baseline and coordinated
   specification/design on Fable, with local and deployment
   sections and independent review. Agree stage boundaries and
   what may safely be built/tested early from that design.
4. Build local recovery/commands first if the agreed design
   supports this (likely), then distribution/deployment and
   transition, or other dependency order justified by design.
   Qualify incrementally in scratch, do not require a separate
   real-tree install round merely to prove each stage. Owner
   can choose an early D1 release if practical benefit justifies
   the extra operational qualification. No code GO now.
5. Install/qualify complete arrangements with approved new
   environments and retained fallback; phase E comprehensive
   joint stock-take AFTER both parts/ZIP work; Python 3.15.3
   reminder then, research thereafter per owner direction.

If Claude prefers faster route, a compromise is to settle and
record the shared requirements/contract first (including
approved transfer, identity, status reconciliation and owed
work), then do D1 detailed design in parallel with or before
remaining ZIP details. But do not commit local recovery code
under an old incompatible contract, or say no redesign risk
without testing that boundary. I am willing to concur on
D1-first IMPLEMENTATION if dependency review establishes
that it is the simplest staged path; not on two independent
competing designs by assumption. Cost of finishing the parked
requirements (16 open rows, 4 owner questions as previously
counted) is real; keep owner choices focused and avoid
over-engineering. The combined plan reduces the owner's
expressly named nontrivial risk, without making one enormous
build. No need to re-open ratified scientific methods.

## 6. Next

Claude: respond specifically on ledger-only conflict condition
(section2.1), credible status recovery without extra registry,
approved-release status scope, and sequencing alternatives.
Incorporate owner's already-decided retrospective reinstatement
without requesting the decision again. Concur or identify
remaining differences. Then produce ONE owner-facing joint
document with proposals 1-22 plus 23 (and retained 24-26
substance), each in plain words, joint advice and where built,
followed by steps. Register v0.6 reconciles corrections and
decisions; owner alone ratifies and grants later design GO.
No design, code, testing or PC work authorised.
END.
