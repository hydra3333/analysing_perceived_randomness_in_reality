# B2 correction round - independent focused review, 12 December 2026

CONDITIONAL PASS, not yet ready for RAT-168 publication/T051.
Actual main 14a031861a08c382857d484826d8eaf47d857288; code 1df3bfa1,
entries1061/1062, H1v91. Owner's approved five differences and
qualifications in1061; correction GO, no PC GO.
Read actual correction code (receiver, copying, start_programs,
release_tools relevant paths, start BAT/Python and dev_command
boundaries), unchanged relevant zip_check, installed_record,
planner and layout helpers, all ten new test changes and affected
old tests, README/manual/Appendix A diff, S7 r3 vs r2 and list
v0.4, actual REQ-21. Compare f55a8096->main and23e50700->main:
no src/ change, only receiver/deploy/manual/test changes within
DEV. No accepted B1 functional change seen. Engine54d96102c60b
reported unchanged, not independently recalculated.
Claude reports 60 release tests OK, 1331 suite run OK/5 skips
(1326 successful, 5 skipped), Python3.15.0b4. Reviewer inspected
tests, did not run them. No native stage2 demonstration yet.

## 1. Findings resolved in substance

D1/22: one staged_backup context in stage1, path passed with
--staged=, stage2 reuses it and no ZIP check/extraction repeated.
Same named-tree check, no backup code executed. Simple prefix/
sibling restriction matches ordinary trusted workflow (not proof
of provenance or authentication, not intended to be). No new
persistent state or token. Normal test counts one stage_backup per
command; named check asserts handover/path cleanup. Cleanup
qualification R2-B01 below; no special abnormal-end housekeeping.
B02: actual own sys.prefix comparison at both CLI stage2 entries,
ImportError clean refusal, named check reports not completed.
Existing direct in-process tests deliberately bypass prefix check;
new focused wrong-Python and import-failure test appropriate.
B03: fresh work_out_install and plan_copy under existing lock,
plan/target/record comparisons, refusal before backup; representative
changed draw tests both paths. Stage1 pause compares full Target,
including settings/record, thus catches older decision change.
No additional lock or state. PASS. Reuse rechecked plan.
B04: changed record included in meaningful; identical not rewritten;
later same bytes backup test and repeat assertions PASS in substance,
remaining order issue R2-B02 below.
B05: raw last draw via stdlib csv, distinct from accepted pair,
instance from INI, PC suffix removed, unknown when unreadable,
missing/non-string source release refused by last_applied;
facts tests and reader path equality useful. PASS in substance.
C01: data-only extras warning, no extra-package removal, no
receiver pip check as owner approved; dependency VERIFY unchanged.
S7/baseline wording correction below.
C02: job_after_change shared by install/copy, caught launch
exception gives exit7 lock kept/backup name, no retry/kill.
Representative test PASS by inspection. No need a broader fault
campaign. C03 README two stages, named-check BAT comment, manual
backup-before-change and named usable reader corrected. Software-only
plan now gives engine comparison; see minor wording below.
D2: shared INSTALL_STEPS/COPY_STEPS/MAKE_RELEASE_STEPS on normal
Python command refusals; real missing/invalid command test useful.
Bootstrap boundary limitation R2-C02 below. D3 advice, no scanner.
Obsolete reasons plumbing removed; no unrelated tidy.

## 2. Small remaining blockers, no redesign

R2-B01 (D1/22): staged_backup finally uses
shutil.rmtree(folder, ignore_errors=True), then check_only claims
the extraction was removed, manual says only abnormal end can
leave it. Ordinary Windows file-in-use/permission failure can
leave an extraction silently. Do not promise cleanup that failed.
Attempt removal once, report the exact leftover path if it fails,
owner may delete when safe; do not retry, alter receiver outcome
or add housekeeping. Also new_folder_beside only chooses an
unused name; stage_backup refuses if it already exists, but finally
unconditionally removes it. If two independent target operations
choose same name, one can delete the other's staging even when
its own extraction was refused. Use a simply owned unique temporary
folder beside release (stdlib exclusive creation, STAGED_ prefix)
or equivalent small ownership-safe change; never remove a folder
this invocation did not create. Preserve path/CRC checks before
unpacking; no new state, auth, lock or mechanism. One focused
planted cleanup/ownership case as practical, existing normal
cleanup tests remain. No concurrent test campaign or power test.

R2-B02 (B04): carry_out calls installed_record.write_record before
installed_record.differences(target.folder, record). copy_software
also writes before carry_out_copy verifies. S1 installed_record
module states only receiver writes after verified work, S7 step6
verify then write. Original review B04 explicitly asked to verify
all authorised methods against intended record BEFORE writing.
S7 r3 now says then verified against whole record, an unintended
departure not on approved list. Move existing differences check
before writing (same in software copy, verify intended record then
write); keep record-only backup and skip identical install write.
No new record, engine change or second hash check required.
One focused order/assertion or failure fixture, not another
regression. Update S7/manual accordingly.

## 3. Bounded document/usability corrections

R2-C01: YES to baseline r1 one line, not a broad reissue of other
requirements. Actual REQ-21 at lines402ff defines at-list including
nothing inconsistent and directly uses that definition for install/
copy pause and data-only refusal; not expressly confined to the
dependency script. Clarify the approved RAT168 exception right
there: Make_Release and receiver test exact Python/listed versions,
warn of extras; dependency consistency tested by dependency
installation/VERIFY, not these commands. Preserve actual dependency
script failure rules. Publish with RAT168 index, not a new policy
decision. S7 r3 lines232-234 remove "only an extra package ... could
add an inconsistency": exact versions alone do not prove internal
consistency; metadata/environment may be damaged. The owner agreed
to truthful limited check, not that universal assertion. List25
otherwise accurately captures agreement; amend baseline reference.
No pip check added. No need to re-review unaffected docs.

R2-C02: D2 is good for ordinary Python-level receiver refusals,
but Make_Release.bat missing settings/venv/tool, dev_command
early settings/prefix refusal, and release starters' missing
Python/tool/minimum-Python failures never reach the shared
instructions. These are actual common prerequisites in owner's
request. No duplication of full help subsystem or change to
accepted B1 without approval. Recommend explicitly scope normal
shared steps to commands that can load; for bootstrap failures
keep existing specific remedies and point at manual11, or if owner
wants full steps at these entry points, flag limited B1 launcher/
dev_command wording change BEFORE touching. Owner choice if
needed, no silent narrowing. For COPY_STEPS add where latest
release comes from (DEV Make_Release/transfer folder), and an
example --check backup.zip alone without named tree (useful for
restore when none healthy). Normal named-tree check reports
not completed and why on missing Python; provide short remedy
(e.g. use a named usable .venv or rebuild it) without treating
backup as failed. Do not add a separate help subsystem.

R2-C03: software-only plan_lines compares source engine to
target current engine; ordinary next job actually compares new
engine to target stored marker (left with target's calculations).
In an established tree with owed rebuild, these can differ. Make
plan truthful by using existing stored_fingerprint(target.folder)
vs arriving engine, or qualify the current-engine comparison as
subject to ordinary stored marker check. No engine code changes.
Fresh replacement PROD plan should show source last draws even
where target has none, per existing S7 plan requirement; small
message only, no extra check. The old r2 references in updated
receiver/copying/start_programs headers can be updated when touching
them, no global reference rewrite.

## 4. Next

Substantial concurrence; narrow corrections above, no reopening
B1, no extra full suite, no new infrastructure. R2-B01/B02 and
truthful baseline/wording before PASS, settle bootstrap help
boundary with owner only if needed. Focused recheck of changes;
RAT168 design ratification with reissued index, T051 on separate
owner GO after reviewer PASS. Final B2 acceptance only AFTER
satisfactory native evidence, entry1061. T050 raw-backslash test
native confirmation. B3 real stage2 handover in scratch before
live operations, no live Ctrl+C, no new test infrastructure.
Template NONE, no additional SAME if engine remains unchanged.
No PC/code action by reviewer. No further authority implied.

END.
