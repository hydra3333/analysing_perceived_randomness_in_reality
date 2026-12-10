# Independent B1 batch 1 code review - 11 December 2026

Pinned main a01ae0ec70e317d9a60e56d0fea6ae56745284bd. CONDITIONAL BATCH PASS.
Owner GO entries995/997: writing and committing code only. No PC,
site, installation or local runner GO. Review on Opus work with
extra vigilance. No production code modified by reviewer.

## 1. Evidence and disposition

Actual note v0.2 567f2fbe, log995-998/H1v76, RAT163 index and
ratified S2 v0.5, S4 v0.4, S5 v0.4, prior S3 v0.5/readings.
Examined actual patches of four commits, full new method_status
module 122321d5 and its 19-test file 27e1b3da, reporting recovery
tests, all changed updater test hunks including 24-case ledger
matrix, PC comparison tests, relevant surrounding actual code
(reader, method_flags/find_variants interfaces, report inventory/
writer, updater Store/validation/write/fetch/cleanup, job log
and update wrapper). Static only. No execution or SHA256
recomputation; Git refs checked. Claude reports cloud suite
1272/1283/1286 OK, 7 skipped, Linux Python3.13.18, not independently
rerun; no Windows/Python3.15.2 proof. Not an audit of untouched
modules or pending sections. No B1 final acceptance.

| Commit | Verdict |
|---|---|
| 848ed8f6 S5 | CONDITIONAL, B1-B01/B02 below; architecture stands |
| e17c0cc2 S4 items1/2 | CONDITIONAL, B1-B03; recovery plan otherwise sound |
| 6ca3c129 S2 | CONDITIONAL, B1-B04..06; shared ledger split and repair architecture stand |
| f092b1c2 S3 PC | PASS for this slice; S6 old-settings comparator adaptation still owed as declared |

No new persistent state, architecture or speculative recovery
campaign requested. S1 pairs/installed checks, S3 rest, S6, S7,
manual and S4 item3 expressly pending, not defects of this
partial batch. Ordinary new tests within existing suites only.

## 2. Numbered blocking findings for batch 1

B1-B01 S5 - exact absence versus inaccessible, and whole family.
method_status.read_retirement uses Path.exists then read_flag;
read_flag internally uses Path.is_file and returns {} if false.
next_draw catches ResultsRefused and uses Path.exists on both
results paths. On target Python3.15 pathlib exists/is_file
suppress OS errors, so a permission or inaccessible-parent error
can be treated as no file/empty valid flag; directory at flag
path also reads as {}. This contradicts S5 steps2/3 and REQ28.
Use a direct read/stat or existing strict path reader, catching
FileNotFoundError alone as absence, and distinguish wrong kind
or OSError as refusal BEFORE changes; parse readable garbled
text normally. Do not infer absent from failed accepted-pair
read. No new filesystem layer. Ensure invalid existing flags
that cannot be accessed cannot be overwritten or reinstated as
if absent. Do not broaden to speculative link handling beyond
standing rules. Also methods_named discards find_variants'
refused list. Family with valid A and broken B silently plans
A alone, contrary to whole-family refusal before changes.
Use already returned refused identities for requested family
or named variant; refuse matching refused member with reason.
Unrelated refused variant outside request not a new gate.
S1 later checks actual receipt. Catch relevant OSError as named
refusal at planning boundary. One ordinary mocked PermissionError
test (portable, no chmod/root dependency) and family valid+refused
member test, no exhaustive path campaign.

B1-B02 S5 - reason preservation. plan_retire computes own_reason
= pairs.get('reason','') then uses own_reason or reason, so a valid
deferred retirement without a reason acquires the newly supplied
reason when another game settles. WD-B11/entry913/S5 v0.4 require
valid file's own reason kept, including no reason/empty reason.
For state=='valid', preserve reason key/value exactly if present,
leave absent if absent; otherwise new/garbled gets supplied words
or existing default. No reason-only change. One small extension
of deferred boundary test with missing/empty reason. Plan/apply
separation suitable for receiver: no locks/backup inside functions;
caller already holds both. Preserve future preflight and receipt
scope (S7 handles newly installed methods, S1 receipt as agreed).
No second status mechanism. Optional reason with no line fine.

B1-B03 S4 - recovery input basics, not a new validator framework.
without_a_record uses every *.xlsx under rankings and blindly
draw_of_name(name) (int of directory suffix); unrelated file at
rankings/notes.xlsx or rankings/misc/foo.xlsx can crash a
lost-inventory run, or Excel temp file can be mistaken for a
requested workbook. Recover only actual expected game workbook
names for scored draws (ranking_reports.workbook_name), easy
set intersection; no heuristic parser or new index. Existing
report removal scope not widened. read_inventory returns None
on is_file false (same pathlib error suppression); distinguish
true absence/readable malformed inventory from inaccessible
IO/wrong kind before overwriting, in ordinary read path. Also
valid JSON with plainly wrong field types (e.g. made_from=null)
passes read_inventory and fails staleness, not InventoryFault.
Basic existing schema fields' types/usable set members checked
when reading, so obviously malformed inventory takes agreed
fallback; do not build full semantic/tamper validator. One
small malformed-inventory case and ordinary workbook-name
check, reuse tests. Notes for recovery should explicitly say
WARN/W4 (S8), not just ordinary note; wording grammatical,
actual coverage and enabled format; status-only evidence
should not claim ranking reports are on disk. These are
bounded S4 item2 corrections, not report rewrite.
Latest automatic workbook not made permanent requested:
ACCEPT note3.4. If former inventory is gone an explicit request
for latest cannot be distinguished from automatic; this is
part of accepted lost selection limit. Explicit DRAW/latest
or ALL --workbooks on THIS run still recorded. Evidence
fallback and ALL coverage otherwise correct. Move test
preserves actual ranking bytes; role still compared; other
ordinary printouts as today. No per-draw origin inventory.

B1-B04 S2 - read before fetch/replace, accepted pair boundary.
Store.condition checks kind/link count of both files, then reads
ledger only when both exist. With missing master and inaccessible
ledger, it returns REPAIR_NOTHING_HELD, fetches, writes a new
master, THEN reads ledger in repair; permission fault is no
longer row1 STOP before fetching/writing. Read present files'
bytes at condition check, distinguish OSError from malformed
contents; determine structural ledger continuation before
writing replacement master (same shared check, no new state).
No swallow of true path faults in a broad VerifyFail catch;
use explicit reads and reuse their data within lock. A
malformed file is repair row4, not an unhandled UnicodeDecodeError
if ledger happens to name it. Retain credible draws comparison
first, even if master text itself has formatting that would
not be accepted by engine reader. Specifically, from_csv_bytes
uses int/CSV normalization, while reader.check_results_bytes
requires plain draw fields and ASCII/no NUL; a held file with
an interior draw number written with leading zero or whitespace
may pass updater series and endpoints but not reader. If held
draws are credible and agree, use canonical fetched bytes
when needed to make a valid accepted pair, never bypass conflict
on the basis of mere textual formatting. Reuse existing
reader byte check in accepted pair verification; preserve
normal unchanged master bytes when actually acceptable,
no new independent science check or audit of old ledger.
Test missing-master/unreadable-ledger before fetch (mock),
and one agreed-but-noncanonical held file; no crash campaign.
Existing first/last/field/count/hash structural checks in
sound_last_line/accepted_last_line retained (R157-B01).

B1-B05 S2 - only own generated files; cleanup not a failure.
temporary_leftovers, earlier_accepted_files, downloads select
via startswith alone and call kind_of which raises on links/
unreachable candidate. E.g. GAME_master.csv.part-notes or
GAME_grab_draws_my_notes.csv can be treated as updater's own
and deleted; a symbolic link matching prefix raises VerifyFail
during post-acceptance tidy or after new download, contrary
to S2 section6. Use exact existing generated name forms
(numeric PID for temporary, valid generated span and timestamp
shape for backup/grab, no need datetime parser); do not delete
unrelated or nonordinary paths. Retain old broad evidence of
earlier history where appropriate, not authority to delete.
Existing code now stages ledger replacement too: clean its
own numeric .part files after accepted line using same simple
rule if present. Do not introduce a temp registry or retry.
Leave unremovable/unlistable tidy items and say what happened;
do not turn accepted pair into failed update merely through
optional cleanup. Actual input folder/path checks before
fetch remain strict as ratified; only optional tidy nonfailure
scope. Newest download kept, five earlier accepted files,
other game untouched, ZIP untouched; no auto retry. A small
test extends retention with unrelated prefix file and unremovable
candidate; no test per filesystem possibility. Existing
same-PID leftover conflict may still name owner's manual
remedy (accepted rare fault); no elaborate staging scheme.

B1-B06 S2 - truthful conflict and repair evidence.
Ordinary overlap conflict still uses old message (draw numbers
only, no held/fetched values, no not-proof/owner remedies).
S2 section5 applies to both ordinary and repair; reuse
conflict_words for both, existing VerifyFail/exit1, not
website Stop or cross-game fetch suppression. Do not alter
fetch/coverage/ordinary acceptance rules. Include affected
draw numbers (bounded existing MOST_NAMED and total okay),
held and fetched values, no proof of site change, keep grab,
owner choices. Restore actual repair backup_sha256 in ledger
when write_new saves held file (currently return digest
discarded, backup_file set but sha blank; ordinary update
records both). No earlier acceptance claim. repair row note
includes absolute trace paths via condition.found, but ledger
line is ASCII-encoded; Unicode tree path produces
UnicodeEncodeError AFTER replacement master. Keep ASCII
ledger standard: relative safe ASCII/escaped evidence text
in ledger (human W1 may name actual path); form row bytes
before replacing where straightforward, no transaction.
Same issue if a malformed-byte fault's message has Unicode;
simple safe serialization of diagnostic note, not changing
ledger format. W1 row4 comparison with unavailable/unusable
earlier file should truthfully say no credible earlier file
available, not "none was left" if unusable ones exist. Missing
ledger version restart explicitly names earlier ledger not
available. No audit/history reconstruction. Existing START/
END local times/recap S2/S8 may be completed in S1/main wrapper
as planned; record still owed, not add command. Stale docs
Store.state / "nothing repaired" in load_verified_master and
update_game correct as part of local code comments/manual.
One test of ordinary message, repair backup digest and
non-ASCII trace path using existing fixtures; no new framework.

## 3. Existing tests changed, and evidence retained

S4 changed inventory LAST->ALL with evidence: legitimate,
new workbooks_asked assertion. Role-change message update
legitimate (not a second behavioural regression). Latest
automatic workbook not an explicit request as above.
S2 12 rewritten cases: accepted intended change in each:
(1) credible edited file now fetched/compared, unchanged on
conflict; (2) earlier traces repair, half-written alone INIT;
(3) one file missing repaired; (4) failed incomplete fills
newest grab only; (5) leftover ordinary file tidied after
acceptance, directory left; (6) between master/ledger repair
next run; (7) interrupted first fill repair; (8) malformed
ledger matrix reader still refuses each case; structural
sound vs unsound repair continuation/reset; (9) torn
UPDATE/NO_CHANGE refused reader until repair; (10) failed
readback still not success; next run repair; (11) job with
trace repairs then works; (12) job --no-update refuses
unaccepted pair unchanged, ordinary job repairs. All changes
in expected outcomes justified by RAT163; no weakening of
shared last-line reader matrix found. Several still-relevant
assertions unnecessarily dropped: restore in (6) old ledger
bytes unchanged and old accepted master backup present before
repair, and in (9)/(12) prove new master bytes in place before
reader refusal (so test isn't vacuous). In (2) explicitly
retain one other-game untouched proof; existing separate
other-game tests can count if equivalent. For (11), retain
representative job where repair fetch STOPs and no accepted
pair exists: existing identity/trace retained, no game work,
no other fetch on website STOP; old refusal itself obsolete.
Reuse existing tests if already cover exactly; no duplication
or new interruption campaign. B1-B04..06 tests as above
cover actual omissions, not rewriting tests to bless faults.
No arbitrary new acceptance thresholds. Explicitly distinguish
reported cloud evidence from Windows proof.

## 4. S4 item3 question and owner's addendum 07:50

AGREE Claude/owner. RAT163 S4 item3 specifically replaces
old refusal for this derived made_times.csv. RAT142's text
form still holds: no malformed text read as valid, no append
to it, replace/regenerate with valid CRLF UTF8 no BOM/NUL.
Keep valid evidence only; times for newly written files
actual, retained files unknown if old record lost; current
status from inventory/science checks and pending/not-current
evidence, not presence. W4 actionable warning. Missing and
readable malformed contents recover; OSError (disk/permissions)
or nonordinary path true operational fault, not silently
treated as bad text; don't auto retry. Implement once before
first write/append, reuse existing ReportWriter/tidy_times;
no new record or special journal. Existing RAT142 refusal
test for THIS derived file changed to assert regenerated
valid text, retained unknown time, correct status, warning;
retain refusal tests for original/required data/settings.
No change to text standard or science, no additional owner
decision. Do not change every writer's behaviour.

## 5. Scope and next

PC slice PASS: computed_in added via common Job.computed_in
to forecast/score/job log, old lines read unchanged, exact
own PC/role/folder comparator allowance only, other four
rules untouched. Test wrong PC and no rebuild for old lines,
future S6 comparator old/new settings still owed. Keep PC
actual host not settings; unknown as agreed. No change to
method math or reporting audit by role. No new proof scope.
New retirement commands' interim BAT form/valid folder
criterion accepted solely as phased build; S1 final pairs/
receipt remain owed. Common plan/apply good. S4 moved tree
and automatic latest decisions accepted. S2 half-written
alone not trace; no retry; newest download rule accepted.
Report item3 implement as ratified. No scope creep in
architecture found; proposed corrections are bounded to
existing ordinary interfaces, not a new recovery system.
Recommend focused corrections before owner local runner
scratch GO for this batch; no need restart whole design.
Then batch2 with separate actual commits, test suite, staged
proof. No code/test/PC GO from this review. Owner's overnight
GO for coding/committing only stands; owner decides testing.
Checkpoint H2 and blurb; no owner question beyond note
answered. NEXT TO WRITE CLAUDE.
