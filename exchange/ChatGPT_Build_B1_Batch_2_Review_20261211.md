# Independent B1 batch 2 review - 11 December 2026

Pinned main c6fcab9805f205b85e066cbfebd4cbc2d1901b75. CONDITIONAL PASS.
Owner GO1006 coding/committing only. No test/PC/site/install GO.
Review proportionality entry1004 and mutual examination999 applied.

## 1. Evidence and disposition

Actual note v0.1 blob3bfcc648, log1016/1017 H1v80. Ratified S1
v0.5, S3 v0.5, S6 v0.3, S8 v0.5, baseline v1.2 amended RAT164,
binding readings SF-C01..06, WD-B07/B11/B12, X01/X02/X04/X07/
X09/X10/X11, prior B1 reviews. Examined changed-file inventories
for all ten commits, actual final startup, launcher handovers,
environment scripts/package reader, installed record, identity/
flag/list readers, look_first and research_job changes, settings/
backup, comparator and former backup checker, DEV tools/
retained planner interfaces, reporting recovery delta, affected
manual passages, relevant changed tests and T049 expected lines.
Risk-based static review, not every line of every deleted test
or untouched manual/engine module. No SHA256 recomputation,
no independent execution. Reported Linux Python3.13.18 suite
1258 OK 7 skipped, not Windows/Python3.15.2 qualification.
No method/calculation module changed by listed commits.
Formal full DEV SAME proof still required.

| Commit | Disposition |
|---|---|
| 761a1463 | PASS launcher pairs and handovers; B2 new commands still owed |
| 4da167ec | CONDITIONAL B2-B02 |
| e3d6a7cb | CONDITIONAL B2-B03 |
| ee74d7fa | CONDITIONAL B2-B01/B06 |
| 34b91174, b3377405 | CONDITIONAL B2-B04/B05/B06 |
| b5f6192e, d5619aa3 | CONDITIONAL B2-B07; early removal/role-only comparator accepted |
| ab9dc9db | conditional narrow B2-B06 evidence/recap issue |
| 14a6e12d | CONDITIONAL B2-B08 |

Finding prefix B2-Bnn here means B1 *batch 2*, NOT build stage
B2/S7. No new persistent records, validation framework,
installer architecture or broad design review proposed.

## 2. Findings requiring correction before batch2 PASS

B2-B01 - S1 step 3 before step4/5/6 (choice1).
Not equivalent merely because checks read. Actual
research_command.run_command checks installed/environment/
definitions and then calls the_command; each job acquires
lock later (research_job.run/report_job.run/method_status.main/
update_alone). A receiver can acquire lock, replace approved
software/receipt and release it between the check and the
ordinary command's acquisition. A command may start using
different bytes from those checked (and already-imported
definitions from old bytes). This defeats the purpose of the
same lock for receiving and ordinary work. If receiver is
already holding lock, a partial software state may also be
reported instead of the agreed lock refusal.
Use the existing lock and key once, in the ratified order;
do not add a second lock, preflight retry, generation counter
or state. Prefer smallest adaptation: common launcher takes
lock before checks and dispatch under existing held-key
mechanism (or common start callback in existing lock scopes
if it really prevents changed imports/reads). Receiver's
--under-lock path must borrow its verified key, not reacquire.
Preserve existing direct test entry points, exit codes,
owner-only stale-lock removal, RAT154 unproved/kept mark:
if an outer owner of lock dispatches a child using borrowed
key, explicitly keep on EXIT_LOCK_KEPT even if marking failed,
as existing receiver contract requires. No changes to pool
or worker lifecycle. Backup only settings/own Python/lock,
no installed/env/definition gate. Read-only Who_Uses,
comparator/file-form tool remain read-only (do not wrap
them in ordinary mutating startup). Existing Make_Installable
DEV lock and approval checks preserved. S1 startup warnings
repeat as agreed (ordinary endings, don't complicate fatal
worker endings).
One focused test proves check while correct lock held and
held/foreign lock refusal before check, existing under-lock/
worker kept tests reused. No timing race campaign.

B2-B02 - exact list genuinely exact (S6, REQ21, X02/07).
Actual package_list.differences explicitly ignores any
installed package not listed. Dependency script not_listed
says extras but never puts them in failed; SUCCESS claims
"exactly the list" despite unrelated packages. Contradicts
ratified exact short list, explicit clean-venv remedy and
prior X02 reading. Also receiver would miss an environment
difference if it reuses this function. Both readers/checkers
must apply same simple policy: missing/wrong version/extra
non-bootstrap packages are differences (W6 ordinary command,
failure INSTALL/VERIFY, release/receiver qualification).
Agree explicitly only necessary bootstrap tooling exception
(e.g. pip supplied by venv; if setuptools/wheel genuinely
required, name and pin as appropriate), no blanket allowance
for arbitrary extras or hidden general-purpose package list.
Do not auto-uninstall, manage environments, or add extra
dependencies. If extra packages, say delete/recreate .venv
by owner; running installer again alone does not remove
them. Reuse plain list and same small comparison logic in
self-contained scripts; no demand new shared bootstrap
module (fresh tree has four pairs only). Keep pip check;
failure of pip freeze/snapshot must not say exact success
with empty evidence. Retain existing minimal required
package import checks/ordinary suite as applicable (X02);
no import-all scanner. TEST_LIST form ordinary malformed
literal refusal, not execute data. Actual exact pins/
transitive closure and wheel availability deliberately
unproven until owner's environment step; do not upgrade
now or query site/PyPI from runner. Existing scratch
venv test uses ensurepip locally, no install/network.
Small tests of extra package, normal bootstrap allowance,
and failure result; no second full suite for these alone.
Note choice2 accepted: unreadable list W6 in ordinary DEV
(or where installed check legitimately passed), QA/PROD
altered script first STOP by software fingerprint, release
or receiver must refuse unreadable list, VERIFY/INSTALL
cannot falsely succeed. No new startup gate.

B2-B03 - installed record plain STOP and full approval
scope (S1/WD-B12). Actual installed_record.check calls
parts_now/methods_now; read_bytes/iterdir faults propagate
OSError out of installed_refusal (only SoftwareDiffers/
DefinitionsRefused recognised), traceback instead of
ratified STOP2 with remedy. Catch ordinary unreadable
software/part fingerprint fault in existing check boundary,
name path and remedy, do not attempt repair or add scanner.
Malformed/unreadable installed record already refused;
basic required fields (including release provenance) as
defined when CP1 reissued, not a new full schema audit.
Runtime check intentionally narrower than approval, good.
Actual tree_parts.ROOT_FILES = LAUNCHER_FILES +
('OPERATIONS_MANUAL.md','REPORT_SETTINGS.example.ini'),
omits ENVIRONMENT.example.ini. New example must be shipped
and covered by DEV infrastructure approval per WD-B12/S6.
Add it to existing root approval membership, ensure required
shipped files not silently missing on release (B2 preflight);
leave runtime launcher scope unchanged. One existing approval/
installed-record test extension suffices. No extra hash list.
record_of is callable only by future receiver from verified
plan/bytes, never trust whatever on disk; installed record
release.zip_sha256 old schema is pending CP1 consequence:
with only unpacked release the original ZIP SHA cannot be
known; at B2 reissue specify truthful release identity
from approved manifest, no fabricated archive digest or
new sidecar. Do not change schema twice or require separate
owner decision beyond existing RAT164; check exact CP1 delta
before B2. No code currently writes live record, okay.

B2-B04 - S3 preflight scope (WD-B07). Actual
look_before_change->look loops job.variants supporting game.
Whole-tree invalidation deletes ALL variant folders including
foreign/refused methods and both ov1 series, but preflight
never reads those foreign lists/series. E.g. a foreign
forecast list in OZLOTTO held unreadable, while job is
--game POWERBALL --rebuild-all, is not examined; prior
identity/lists can be deleted first, marker advanced if
deletion succeeds without reading the inaccessible file.
Ratified S3 step2/3 requires read/check affected deletion
scope before any delete, not just installed methods.
Use same existing strict file reads/ordinary folder walk
for actual stored lists/series due to whole-tree deletion,
including foreign ones and refusal if a folder in that
scope cannot be listed. No scan of unrelated files/reports,
no extra transaction or rollback, reuse already-read work
where convenient; actual later delete failure still stops
without marker advance. The existing stored_fingerprint
reader uses read_flag/is_file and may turn an inaccessible
marker into missing (Python3.15); distinguish actual
absence/garbled from I/O before choosing global invalidation.
whole_tree_rebuild's glob/is_dir likewise must not silently
decide no stored work from inaccessible deletion folders.
Ordinary one-game run only checks relevant scope and does
not touch foreign work, preserve other game except global
rule. One extension of existing global preflight test
with inaccessible foreign list or series (mock), marker
unchanged and no game work; no exhaustive fault campaign.

B2-B05 - S3 ordinary status and last-record interpretation.
Actual look_first uses science_identity.well_formed (only
checks methods' identities, not counted_from), then performs
last["counted_from"]-1. A valid JSON record with e.g. string
counted_from passes and stops job with TypeError instead
of treating malformed record as unavailable and using
ordinary readers. Basic local field checks for the values
look actually uses (nullable integer start/retirement, valid
list descriptor or null), as B1 inventory correction; don't
add complete schema validator. If last records a known null
list and one is present now, compare as newly appeared/
changed evidence, not skip merely because old descriptor
is null; if record malformed, don't invent comparison.
Use existing ordinary whole-method remake rule; keep missing
score alone fill, no forecast drop. No new science rules.
Actual settle_in_place treats readable empty/missing
fingerprint or malformed fingerprint as WRITTEN_CHANGED
without warning, even with no record; S3 garbled start
must warn and count afresh, genuine valid other fingerprint
is ordinary new version. Distinguish these in existing flag
reader/settler. Actual settle_retired fills missing game key
without validating other game's existing boundary and
adds default reason when valid flag had none, unlike
B1-B02/WD-B11. Garbled retirement must pass method over,
keep work, mark not clean and name retire/reinstate
remedy, no mutation until settled; valid deferred flag
preserves absent/empty/existing reason exactly, including
ordinary job settlement. Reuse existing B1 method_status
validity reading or simple common method_flags helper,
not parallel status system. One or two focused subcases
in existing flags/look tests; no exhaustive schema/corruption
campaign. Do not change existing legitimate first/new/
deferred information, no inferred cause/putback.

B2-B06 - complete actual warning/output continuity (REQ32,
S8, B1 batch2 reading). Job.warn supports kind but actual
settle_establishment/garbled retirement/calculation/report/
backup paths still unnumbered, ordinary unreadable list
rebuild not W2; W5 absent from manual warning list. Most
important: research_job's report helper calls make_reports
and never emits counts.notes at all (including W4 and
format/request notes), and when ReportsIncomplete raised,
doesn't emit its counts.notes either. Standalone reports
say notes as they go, but do not recap numbered warnings
at ordinary end. W1 repair summary in job.warnings, good;
standalone updater END lacks required local time, no
consistent end recap. User must see repair and owed-work
warnings in normal research run, not only separate reports
command. Use existing lists and Job.warn/notes, not new
logging architecture: emit/retain numbered W1..6 where
applicable, repeat at ordinary end including W4 successful
and incomplete reporting, retain normal ordinary info,
truthful actual statuses, time on standalone updater END.
No new requirements on worker contradiction/Ctrl+C fatal
endings, preserve existing exits and no clean result over
unfinished work. W3 notice alone clean, W4 repair alone
clean, W6 warning alone clean; W5 unfinished nonclean as
existing. In ab9dc9db reported_before only tests inventory
presence; if inventory AND status missing but actual
ranking files survived and ALL remakes them, known earlier
evidence is already available and undated may be zero.
Set reported_before from existing pre-write evidence
(inventory or actual prior report files as already used),
not additional marker. Avoid warn on virgin run. One
existing end-to-end invented-data W4 recovery test through
research job and ordinary standalone ending, focused
assertions for W3/W5 and timestamp; no new message harness.
Precise wording not a byte-for-byte gate except existing
contractual status/exit lines; don't repeatedly rerun
whole suite for wording alone.

B2-B07 - settings true faults, local folder guard (S6).
New role/suffix, optional instance, actual PC names, warning
and backup collision naming accepted. Existing settings
read_settings first uses is_file then catches only
TextRefused, so permission reading ENVIRONMENT.ini can
be traceback or false missing on 3.15 rather than plain
refusal; correct in same ordinary read boundary. Path
validation _real_absolute_path accepts an existing ordinary
file as backup_root/transfer_root and an absolute UNC
network location on Windows even though ratified real
local folder. Refuse plainly existing non-directory/
network path; preserve ability to create missing backup
folder where ordinary existing policy allows (no new
machine/drive registry, no scanning other trees). No
extra junction handling beyond existing code/owner
direction. Backup naming/no-clobber good: Windows rename
fails if taken, Linux link only as cloud no-overwrite
equivalent; owner no symlink/junction rule unchanged.
Whole-tree backup under lock excludes .venv, lock, caches;
don't expand to deleting owner files. S6's exclusion of
files being written means own temporary output files
as already identified, not arbitrary owner files with
similar names; verify ordinary backup scope and keep
useful unhealthy state. No new backup management. Actual
comparator role-only old/new form, relative/full backup
lookup, CRC/path test and exact science comparisons
acceptable; no additional scientific allowance. Reuse
shared backup check when B2 builds receiver as previously
agreed, not two competing implementations. Small settings
test for existing file and plain permission refusal, no
cross-PC/path campaign.

B2-B08 - manual not yet safe to use as current instructions.
Actual manual lines154..159 still says a previously held
game that lost results "is never filled again by itself"
and updater refuses. Section9 lines1074..1117 says
"never repairs, rolls back or deletes", recommends moving
held results/ledger, and retains superseded RAT157 trace
guard/limit. Directly contradicts RAT163/S2 mandatory
self-repair and already-built batch1, can lead owner to
intervene unnecessarily. Replace affected passages and
message rows with agreed five states: ordinary accepted
pair, true path fault before fetch, credible held full
compare and STOP on conflict, unusable/no held with traces
full validated repair/basis, virgin full fill; sound ledger
append vs version1/history loss; no made-up results,
no auto retry, newest download/5 earlier tidy; conflict
not proof site change, owner restore/fresh choices.
Keep engine-reader refusal on --no-update/reports, ordinary
website STOP across games, owner approved website procedure.
Section9/1 old lost-history guard not current; no rewriting
history in decision log. Section3 proof table COMPUTED_IN
role/folder must include actual own PC, other allowances
exact. Full original steps criteria remain (SAME, distinct
engine fingerprints, zero missing/unexpected/changed,
TIME every forecast/score, no widening). Ensure one-off
DEV old-form settings transition and owner exact .venv
step appear at appropriate point after prechange backup/
pull and before new launchers/approval/job. Keep original
MEASURE procedure where applicable, no new performance
target. Update exact list extra-package remedy, numbered
W1..6 incl W5, S4 lost-inventory remedies ALL, ALL
--workbooks, DRAW n --game (historical selection unknown),
status times unknown; actual checks/exit words. No full
manual rewrite, retain existing reporting math, columns,
command options and scientific detail. B2 deferred sections
5/6/restore clearly not runnable yet. Correct only affected
passages and relevant README references if stale; no broad
documentation campaign. No extra tests for documentation.

## 3. Eight choices in note

1 CORRECT: before-lock read check is not equivalent; B2-B01.
2 ACCEPT as qualified B2-B02. No new refusal for ordinary
  unreadable list when authorised software passes; incoming
  release/list qualification strict.
3 ACCEPT single Job.warn numbering helper; actually use it
  and existing report notes, B2-B06. No new logger.
4 ACCEPT early removal of obsolete cross-tree commands.
  New settings cannot support them; no compatibility layer.
  QA/PROD remain on previous installed edition until
  separately authorised fresh transition; DEV not to run
  removed commands. Retained install planner is transitional,
  not proven at this point and not a release plan by itself.
  In B2 rework/test existing planner per S7, restore applicable
  retained protections from old tests (see below).
5 ACCEPT interim old Install record removed along with
  retired commands; only future verified receiver writes new.
6 ACCEPT role-only DEV backup comparison with either form
  settings, consistent no persistent identity and single DEV.
  CRC/path check retained, exact old/new field rules retained;
  use existing shared check in B2, don't duplicate mechanisms.
7 ACCEPT copied/moved role-suffixed folder allowed: independent
  tree with own settings/venv, relocation rules and owner
  responsibility, no original-root registry. Old test change
  intentional, role/own-Python/work-folder checks preserved.
8 ACCEPT source of pins (DEV9Dec log), includes threadpoolctl
  kept probe. Actual closure/wheels and exact install require
  owner qualification; no claim from Linux test. Correct
  exact comparison under B2-B02, do not upgrade.

## 4. Tests, proportionality and qualification

Changed old-line/reader tests remove SCIENCE_IDENTITY where
they explicitly test interrupted job/no record, so ordinary
readers alone should decide (ratified S3). Legitimate change;
new look_first test demonstrates changed external list
with record forces whole remake. No widening of comparator
allowances. Existing same-version/role tests appropriately
changed for relocation. Removed old install/tree_moves
tests reflected obsolete cross-tree commands, so 1301 ->1258
does not itself imply weakened scientific coverage. But
some tested still-binding properties (lock retention on code5,
wait without ending, backup-before-replacement, no-op vs
owed job, exact approvals/helper-mix, source read-only,
target settings preserved, scope, path/CRC checks). Actual
new test_research_job_under_lock retains key/wait assertions.
Use pinned old tests at 8fc7fe43 and agreed S7/S8 cases as
source for applicable replacement tests in B2; no obsolete
command resurrection, no duplicate tests or broad campaign.
Check planner during B2, not demand tests of presently
unreachable old command. No new mechanism identified in
launcher/installed record/look-first/setting architecture.
Corrections mostly direct fulfilment of existing contract.
Do not build general concurrency scheme, exhaustive file
validator, metadata journal or environment manager.
Priority lock ordering, exact list, actual deletion scope
and status/record correctness; other findings modest
implementation/output/document consistency.

T049 actual draft blob2e44b911 read key lines: intended
scratch run, pinned14a6e12d 503 files/1258 tests, expected
POSIX skip1, proper tail, no thermal/O01. Sound shape;
do not run current draft after corrections: repin final
DEV commit, actual count/files and expected skips. Review
only changed task lines before separate owner GO. Case-by-case
targeted tests during correction; Claude chooses broader
if shared impact warrants, no demand whole cloud suite for
each fix. Full local suite once after review PASS; actual
exact dependency install and full DEV SAME proof later
separate owner authority. No PC/site/test/install GO now.
RAT164 affected documents still owed before B2; CP1 delta
only, include installed record provenance consequence.
Checkpoint H2/blurb, NEXT TO WRITE CLAUDE.
END.
