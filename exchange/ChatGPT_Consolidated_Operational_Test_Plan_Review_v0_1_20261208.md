# Independent review of the consolidated operational test plan v0.3

8 December 2026. ChatGPT independent reviewer.
**CONDITIONAL TEST-PLAN PASS; focused v0.4 requested before joint agreement.**
Reviewed Claude draft a31c14e6691c633ea50adc7bb29fbb7eceb4c7bd,
blob 6e7dce42949f2fdb6e4edb4f9ddca6f2ced88df0, entries 849-855;
rulebook v0.10 (RAT-151), actual deploy/tree_tools.py, tree_parts.py,
install_tools.py, compare_science_with_backup.py, manual sections 3/6/7,
and evidence entries 382, 708, 777, 787, 800/801/806/812.
No PC work or source contact. Review only; not owner GO.

## 1. Agreement

Accept overall scope, living matrix and order A,C,B,D,E,F. C before
B improves qualification, explicitly owner's entry 854. Both genuine
first fill and long catch-up before any operational install.
RAT-158 accepted corrected build, not PC execution. No ZIP design now.
Phase D mandatory, includes all three installs; E mandatory joint
review AFTER D installed and qualified in DEV/QA/PROD. Reviewer opens
independently, Claude answers, usual single-writer turns until consensus
or differences stated, then owner; no auto-authority for further work.
This is exactly entries 853/855, R-035; carry into H-2 next refresh.
Preserve entries 848/849/851, self-repair principle and mandatory status.
Do not make old science the oracle of truth. SAME is required here
because this change should preserve science on the same inputs;
difference is a STOP for investigation, not proof which side is wrong.

## 2. Required corrections to plan

OP-B01: stale-lock rehearsal actor. A3's planted valid-tree lock refusal
is NOT within runner rulebook 2A.5's two permitted planted refusal
classes (harmless permission guard; launcher in a non-tree). The
rulebook says no task file can relax it; no new exception justified
for a short manual exercise. Move F24 to owner-only scratch step
after the runner, e.g. C0/C5 or separately authorised A5. Owner may
approve skipping it if prefers existing suite/proof; do not ask the
runner to perform it. Use only deliberately created known stale
scratch lock, prove no live job/worker, demonstrate refusal and
owner's manual procedure; no real-tree lock modification, no Ctrl+C,
no ambiguous/kept lock deletion. Runner can prepare inert scratch
fixture, not execute a prohibited refusal. T030/T038's older refusals
do not expand current permissions.

OP-B02: Phase B comparison and recovery must be executable.
Actual compare_science_with_backup.py compare() calls enter_tree
(must_be='DEV'), find_backup(settings,'DEV',...), check_backup(...,'DEV');
manual explicitly DEV only. There is no QA/PROD compare CLI. Entry 800
DEV SAME is real; 806/812 QA/PROD qualified by counts/observations and
existing scratch equivalence, NOT per-tree direct SAME result.
Do not invoke it against QA/PROD or edit settings/backup roles to
pretend those trees DEV. Plan explicit distinction: A2 full independent
scratch science SAME, B DEV direct SAME before any update, QA/PROD
same-input installation checks (own pre/post master/flags, expected
counts/OV-1 boundaries, fingerprints, job/worker/lock/backup evidence)
as in T044/45. If owner wants exact per-tree comparisons, propose a
separately reviewed read-only procedure supported by current contract,
not assumed existing or a new tool build in this plan. Label strength
and scope of evidence; F18 and F23 references corrected accordingly.
Also Restore.bat explicitly refuses DEV (tree_tools.restore).
For DEV specify manual recovery of its accepted Git software and
appropriate pre-install backup data, under separate checked owner
steps, not Restore DEV; preserve evidence and backup, no blind reset.
For QA/PROD Restore.bat then recreate venv and run --no-update as
manual section 7 says. Use actual backup check before destructive
operation, exit and recovery criteria. Restore is not complete just
because rename succeeded. Separate phase B installation --no-update
from later owner ordinary update; SAME before new draw acquisition.
Do not promise F3 new ledger row if source STOPs. All tree settings
and paths owner checked, worker 10/auto subject to actual settings,
verified placement and agreed thermal/STOP policy. No changes to
unattended policy without owner GO.

OP-B03: A4/C boundary and truthful evidence. All scratch tree folder
names must end _DEV/_QA/_PROD, distinct separate roots/role sets with
all six configured paths under D:\DELETE_ME, own .venv, no accidental
cross-tree linkage; C-EMPTY and C-BEHIND are conceptual labels only.
Use a single coherent accepted DEV snapshot (owner not running
commands during copy; check source stable/appropriate fingerprint).
A4 plain truncation script in scratch only, code reviewed, preserve
canonical complete rows and draw order exactly, choose each game's
last recorded date before 1 June 2026, assert it actually lies before
ordinary five-month start on execution date and nonempty consecutive
history. The ledger is a synthetic test INIT, never a real historical
updater event: label note/source/test construction time explicitly,
no invented original timestamps, tool hash, grab or backup evidence.
Derive first/last/count/SHA, verify through shared reader; verify
cut bytes are exact prefix of copied accepted master. C-EMPTY no
source accepted or research signs. Never run updater by runner,
including local-only or --help. No real draw values in reports,
counts/dates/draw numbers/hashes only. Owner-only C commands, no
PC clock changes. Handoff retains both trees and task manifest until
owner C and review complete; nothing copied out into operational
trees. Check installed code identity and six scratch paths at C.
C1/C2 success includes readback/ledger INIT vs UPDATE provenance,
exact expected count/range/catch-up start and checks, no error or
unexpected warning, valid pairs and exact unchanged accepted prefix.
C3 owner supplies comparison of full common records incl dates/drawn
order/secondary fields or canonical prefix SHA and first/last/count
against PROD, not mere draw-number match; equal horizons full SHA.
Compare two C trees at same horizon; if today's draw appears between
sessions (8 Dec is Oz draw day), use common-prefix comparison and
document timing, don't call unequal full masters SAME. Prefer stable
between-draw window. No retry on site block/STOP, no alternate source.
If C1 fails for either game earlier completed game may stand; revise
"nothing is accepted" to failed game only. Both must pass for C gate
unless owner explicitly reassesses. Distinguish incomplete history vs
transient fetch/verification fault. Keep failed evidence until reviewed;
cleanup only approved scratch paths after PASS/review, never blanket
delete D:\DELETE_ME. Optional C4 is an owner-only half-pair test, no
search, no accepted writes; already suite-covered and later replaced
with self-repair. I prefer skip (see Q3).

## 3. Tighten operational coverage and evidence (bounded, no new build)

OP-C01 A2 report comparison: T039 proved byte identity on SAME scratch
tree and same report selection at different worker counts. For A2
copied DEV reports may have different settings/history, identity/path,
report set or previous freshness. Use known T042 gate protocol or
explicit like-for-like baseline report selection/settings and hashes,
account for documented metadata and expected stale files, no comparing
unlike scopes. Do not claim all reports SAME merely from LAST or counts.
Record actual required report comparison and allow only documented
differences, not normalise genuine content. Reuse previous evidence
where possible; avoid extra full reports solely to fill a row.
A2 must retain correct copied method flags and old stored INFRA, make
backup before rebuild, compare exact same accepted master bytes and
versions before/after, prove actual rebuilding (not no-op SAME).
Pin software commit/fingerprints, environment versions/own Python,
workers/spread, settings; verify no outside changes, backups and lock
release, outcome/time. Preserve original accepted results in scratch
backup; no update. Task A1 Windows suite actual skip counts and reasons,
no dedicated junction proof (C03 waived), no live Ctrl+C.
F20 label Q with explicit final-build live Ctrl+C waiver (777) and
joint proof-read (780), not "fully live qualified".

OP-C02 A3 scope and acceptance. Previous T030 (382) and T038 (787)
already qualify changed flagged method installation, unflagged change
not installed, child job, backup, no-op, role/env creation. User wants
new/add/changed/retired method software functions explicitly in matrix,
not solely diagnose (F22). Add subrows to F11/F22 for new method
addition, updated method, missing/out-of-date flags, retire/undo as
supported. Cite earlier qualification and actual suite coverage; if
new addition not established by prior evidence, include smallest
scratch install with a genuinely absent flagged method, prove local
IN_PLACE_SINCE, correct new method only and no unnecessary engine
rebuild. No full production recalculation just for this exercise:
T030-style toy/invented scratch trees suitable to rehearse deployment
lifecycle cheaply, with legitimate 17-column fixtures; use separate
A2 proof copy, not alter it mid-comparison. Existing changed method
Windows proof need not be repeated solely to add a row. A3 must have
actual scratch DEV, QA, PROD settings/roles, not DEV masquerading as
PROD in copy command. Need source/target distinct valid states; otherwise
Copy_From_PROD may do a no-op or pass without showing replacement.
Show scopes software/data/both QA and data DEV (as appropriate,
prior evidence counts), source unchanged except transient lock,
destination prebackup, correct flags/settings preservation per actual
command, child --no-update, successful close and no locks. Restore
scratch QA/PROD: archive verify, set-aside old tree, own venv recreated,
post-restore job and comparison to expected restored content/state;
never execute in renamed tree except permitted refusal. Retire:
each tree's own next draw, flag and application, no retroactive
science changes; use cheap synthetic fixture evidence as applicable.
A3's task needs explicit acceptance criteria per operation, not just
a list of command names. F14/F15/F16 mark R due to dependency on
reader etc, not necessarily actual code file changes; F15 retirement
operation also needs valid results; retain fixture regression evidence.
A3/F12 and F22 references in table should be A3, not A2. Keep Q for
qualified aspects of backup/creation/make installable, label affected
regressions and use checks during other tests, no needless standalone
tests. Full-project USB backup restore F26 out of scope (not qualified);
record separately as untested, no claim Q for restore, owner's choice.

OP-C03 phase D and E explicit gate: D depends on C+B, then its own
specification/review/ratification/build, scratch Windows qualification
and owner-only live repair exercises as needed, then all three installs
and post-install normal-operation checks. Use actual future fingerprints
to decide which SAME/rebuild tests needed; not automatically copy
B's full engine rebuild requirement if updater-only; avoid both
gratuitous work and unverified scientific equivalence. Add phase D
case matrix once ratified incl proof recovery, re-established baseline
(no checksum mandatory), known conflicting accepted draw STOP, warning/
evidence/flags/reader strictness and interruptions, no real tree damage.
Do not presume F7's all refusals removed: unsafe paths, site STOP,
conflicts etc still refuse when appropriate. E review all recent
aims/decisions, actual qualification and installs, gaps, operational
simplification, explicitly distinguish fulfilled/partial/deferred/
owner-accepted risk. Joint shared document as owner directed, no
authority from review, hold further work for decision. F21/F28 ZIP
references phase F not E; F24 use M or separate explicit status
"not yet shown, manual" (M currently means mandatory unbuilt self
repair); F26 blank evidence column fix. Make phase/status gates clear
that acceptance of plan is not blanket GO. Delete retired-system
reference in section 5 as irrelevant to this living plan (owner 849).

## 4. Six owner questions - reviewer recommendations

1. TWO tasks as proposed T046 A1/A2 and T047 A3/A4. Keep independent
   pass/stop evidence; plan task cleanup/handoff, exact runtime
   estimates only approximate. Owner stale-lock step separate.
2. YES if owner wants short rehearsal, owner-only as OP-B01; prefer
   avoid new rulebook or permissions changes. Can waive live manual
   exercise with recorded existing coverage if owner considers it
   disproportionate.
3. Prefer NO extra C4 live refusal; existing suite proves shared
   refusal, real half-pair rehearsal is optional and soon superseded
   by D. If owner wants it, owner alone after successful C evidence,
   preserve original files and show no searches/accepted writes.
4. YES wording-only with distinct owner GO, reviewed before T046 and
   re-pin actual final software. Two editorial notes and M65-03
   comment, no new behaviour. Manual final suite time after T046
   may itself change launcher/INFRA flag: sequence flagging AFTER
   final doc changes, record before/after fingerprints, no recalculation
   solely for docs. Don't assert final qualified bytes if changed.
5. YES outside plan; full-project backup creation Q, manual restore
   unqualified, no implied risk elimination.
6. YES C before B as owner chose; same-horizon comparisons and safe
   scratch handoff above. Prefer test after a stable draw horizon.

Recommend Claude revise v0.4 with the above narrow adjustments and
return for focused consensus, not expand into task files prematurely.
I agree the plan's design; three operational blockers above prevent
unqualified PASS until clarified. No new implementation GO.
H-2 refresh when plan agreed and presented, preserving latest actual
RAT-158/mandatory D/E/owner directions. Only this review doc committed.

Signed: ChatGPT independent reviewer, 8 December 2026.

END.
