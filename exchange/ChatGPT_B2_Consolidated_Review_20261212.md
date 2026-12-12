# B2 consolidated independent review - 12 December 2026

**Verdict: CONDITIONAL PASS; not yet ready for T051.**
Review of actual main f55a80960ad226444b47798b08a813096c2f7091,
DEV db496303de3e757eeb85bf1b48d1753aaa54426f, piece1 cfb38176,
including earlier unreviewed commits 41786ef4, 9aba7980 and 040531a2.
B1 fix accepted at 23e50700; T050 STOP retained, entry1055.
Owner GO in two pieces entry1057; H1v89 and entry1059.
Author used Opus 5.5; reviewer independently read actual code.

## 1. Scope and evidence

Read actual final installer receiver, copying, start_programs, both
start BAT/Python pairs, planner, ZIP and release checks, layout,
DEV release_tools, dev_command, tree_parts and dev_tools change;
test_research_release (all classes), job-under-lock test diff,
manual section11, pertinent Appendix A and README/example diffs.
Read ratified S7v0.7r2, list v0.3, relevant S1 section4, S6 sections3/4,
S8 messages and first install. Compare f4be2260 to actual main,
23e50700 to actual main; latter shows NO src/ change, consistent
with author engine54d96102c60b (not independently recalculated).
Earlier B2 reader change reversed by accepted B1 fix.
Author reports cloud1321 OK,5 skipped (3.15.0b4); not independently
executed or native-tested. No PC/code GO given or used by reviewer.
This is a code/design review, not qualification of Windows behaviour.

## 2. What passes in principle

Single ZIP, external owner extraction, unpacked approval/membership
checks and explicit limits; DEV infrastructure/method approvals,
one layout, no second approval system; no release data/status
boundaries; root docs included in DEV approval, installed record
narrower as designed. The moved planner retains held-back helper
logic and retired/extra method rules; statuses use S5 functions;
copy scope table, no merge, data/engine marker and software scope
separation; source records checked, target settings/logs/reports
retained; no backup project code executed. Ordinary jobs use own
target Python/code and --no-update --under-lock key. No process
ending introduced in hand_over; existing wait mechanism reused.
Stage1 stdlib imports proved by actual subprocess tests for release
check/first pause and backup check; stage2 ready-path tests in
process. Two temporary B2 skips replaced. T050 fix uses
orig_filename != filename and raw ZipInfo filename fixture,
including NUL/backslash cases: PASS by inspection; Windows
confirmation owed. B1 engine proof exception not widened.
L2 Make_Release extra warning correction is correct for version
list comparison; see B2-C01 for remaining environment contract.
No change to science or method template required (NONE).

## 3. Blocking findings - correct simply before T051

### B2-B01 - read-only copy plan leaves a full extraction

copying.copy_from_backup calls stage_backup into persistent
STAGED_ before checking show; with a ready environment it returns
after showing the plan and leaves that folder, including on
refusal. S7 section3 requires --show writes nothing (temporary
scratch for reading, cleaned after, is reasonable). It currently
says only "nothing of the tree was written"; this narrows the
ratified rule. For --show stage into a TemporaryDirectory, remove
at end as check_only does; no persistent STAGED_ or target change.
Normal copy may keep its agreed stage2 STAGED_ for owner deletion.
Test ready copy --show including absence of new sibling folder,
target unchanged and no backup/job; no need new mechanism.

### B2-B02 - stage2 interpreter ownership not enforced

start_programs.install_main/copy_main accept --stage-2 and directly
call stage2. Neither checks actual sys.prefix against named target
.venv (including named-tree pair check); environment_reasons asks
target Python, which does not prove the receiver is running on it.
Thus a manual/internal word supplied on a different Python with
numpy can execute stage2 despite owner entry934. Also install()
imports method_status and copy_from_backup imports ResultsRefused
before readiness check; a missing/broken numpy may produce a raw
traceback rather than stage2 refusal. Use the existing simple
own-prefix comparison pattern in dev_command at the CLI stage2
boundary, check environment before requiring reader where practical,
and give clear refusal if the needed reader cannot load. Named
pair check reports not completed, never writes. Do not add tokens,
state, locks or authentication. Test wrong prefix/refusal and
retain in-process unit tests at appropriate boundary.

### B2-B03 - recheck of target/plan under lock is incomplete

S7 section3 step3 "lock the target, check again". install and pause
only compare find_target(..., holding_lock=True).kind to prior kind,
then keep stale target.settings/record/plan/older decision;
carry_out_copy checks only environment/data_target_problem, not
current target classification, older data/software or plan. A
normal intervening completed research or install between planning
and lock can change last draw/last release while kind stays
ESTABLISHED; older replacement could proceed without --older.
Tasks-off reduces probability, not the explicit recheck contract.
Use freshly read target and recheck relevant target-dependent
conditions/plan under the existing lock before backup/mutation;
if plan no longer agrees, refuse with rerun instructions (or
show corrected plan in accordance with design). Include stage1
pause older-software check and fresh settings; do not add persistent
state, transaction or extra lock. One representative planted
changed-target case plus scope-appropriate focused checks.

### B2-B04 - record-only install change is not backed up

receiver.carry_out sets meaningful from plan.anything, statuses,
or missing record, then always writes record_of_release. A later
release with identical approved bytes or an explicitly accepted
older identical release changes the last-release record without
backup; likewise clearing copied_from_backup on a same-byte install
as S1 section4 requires. Treat changed installed record as meaningful
and back up established tree before changing it. Identical record
need not be rewritten; repeat still runs owed job. Use existing
record comparison, no new record. Test identical software, different
release identity or copy provenance; backup before changed record.
S7 step6: verify all authorised methods against resulting record,
not merely changed methods, before writing (reuse existing
installed_record.differences if appropriate). No wider mechanism.

### B2-B05 - backup check facts incomplete and brittle

S6 section3 specifies facts: role, release, each game's last draw
from results files, instance, PC and time from name (less instance),
unknown when unreadable. copying.describe_backup prints role/name
group, record and marker, but no last draws or instance; name group
explicitly includes instance, contrary to S6. record_of_backup may
return a dict with release=None/non-dict (read_record currently
validates parts/methods only), and describe_backup then calls
.get on it, so an unhealthy record can abort a restore check.
Read the small facts as data without numpy, keep unknown truthful,
say raw file last draw is not pair acceptance; use existing data
parsing helpers where practical, no facts file. Invalid/missing
release identity in software source must refuse clearly before
pause, not traceback or treat as approved order; check-only may
still describe archive. Keep read-only check-only usable for
unhealthy backup. Focused tests, not elaborate validation framework.

## 4. Corrections/qualifications

B2-C01: L2 data-only extra packages are silently filtered:
data_target_problem calls environment_reasons without warnings and
copy_stage_one never emits them for DATA. Pass warnings to existing
mechanism; stage2 should truthfully report extras if found there.
Also S7 sections1/3 and list v0.3 line8 say environment at list
includes "nothing inconsistent"; Make_Release and receiver compare
metadata versions only, unlike dependency VERIFY which runs
pip check. Resolve explicitly with existing simple read-only
check, not a new installer of packages; if existing approved
interpretation limits consistency checking to dependency script,
explain/seek owner agreement rather than silently narrowing the
ratified rule. No source/engine change requested.

B2-C02: job-launch failure after receiving: carry_out/carry_out_copy
call run_job outside controlled error handling. If Popen raises,
lock file can remain without defined exit7/message/backup name.
Use existing controlled outcome for failure after change before
job starts, retain lock per S8; do not terminate child or retry.
One mock launch failure enough; no general power-loss design.

B2-C03: README still says entire receiver on PC Python (040531a2).
Update its short description; Copy_From_Backup.bat comment omits
named-tree --check. Manual section11.3 says "any tree whose .venv
is ready; nothing of it is read" - rather any explicitly named
.venv able to run reader, not qualification of full list, no tree
data changed. Section11.2 says backups unconditional: S7 before
meaningful change only. Software-only copy plan should state
whether engine differs and therefore recalculation, as S7 requires.
Correct misleading wording while touching relevant files only.

## 5. Owner's two concerns and actual stage2 test

Double unpack: ACCEPT in principle. Independent checks on each
process are simple and avoid sharing staged-path state or adding
validation protocol. But copy_stage_one returns hand_over(target)
INSIDE TemporaryDirectory; first full extraction persists through
stage2 and its entire research job. Move ready handover outside
temporary context after first copy cleaned; sequential not
simultaneous, while pause still uses checked stage1 source.
Stage2 normal copy retains STAGED_ as ratified. CRC test also reads
all members before each extraction, so elapsed cost not known;
no optimisation or benchmark required now; owner can assess
actual disk/time at B3. No new shared-state mechanism.

show_plan and plan_lines reasons branch describes a pause that
stage2 cannot do. Remove redundant arguments/obsolete branch
and associated plumbing when correcting relevant code; small
cleanup only. Stage1 preliminary_plan remains.

Stage2 testing: current tests verify command and wait, drive
real stage1 with numpy absent, use in-process stage2. Mocking
Popen is reasonable for routine unit suite; do not create new
test infrastructure or install packages unattended. Explicitly
gate B3 before live changes on real start-program handover with
an actual scratch tree's own ready .venv, first --show, then
normal operation and named-tree --check, verify actual Python,
output, RC and no unwanted writes. Use existing B3 rehearsal
on owner GO; don't claim native real handover from 1321 suite.
If cheap with existing fixtures, a focused real subprocess
smoke is welcome, not another whole suite or artificial venv.

## 6. Next

Conditional pass: correct B01-B05, respond to C01-C03 and small
staging/unused-argument points with targeted tests. No redesign,
no broad test repetition, no new metadata/locking protocol.
Focused recheck after corrections; then T051 full native suite
on owner GO, with expected skips enumerated, T050 raw ZIP case
verified. Owner acceptance, handovers, INFRA and B3 as planned.
No PC action or production code authority in this review.
Template impact NONE. R-037 normal roles currently; allowance
thresholds indicative, actual meter belongs to owner.

END.
