# R-052 stage 4 - slice 7 and delivery recheck

24 December 2026. Reviewed main 32c921b4. H-1 v135 plus entries through 1439, RAT-195 to RAT-197.

**Delivery PASS. Slice 7 CONDITIONAL PASS for documentation.** No further installer correction identified
before INFRA. Make the short manual correction in G1 first so the owner need only approve INFRA once.
The other wording belongs with DB approval. No new owner choice, software control or change to research
is requested. This review authorises no flag, release, install, run or trial.

## 1. Recheck of a2656578

- S6-1 closed under RAT-197. installer/db_delivery.py reads JSON with each_name_once at every depth.
  removals_of protects arriving and skipped names. For an obsolete project file, intact membership
  permits normal removal. With a doubtful set only matching bytes permit removal. The changed file
  stays and is named. The identical-copy residual is the owner's accepted trade-off. Do not tighten it.
- S6-2 closed. meet uses slash boundaries in both directions. With no arriving project the plan
  retires only conflicting old claims, keeps the approval and checks record_problem on the proposed
  record. A real obstruction still refuses. The delivery tests include both directions, onward copy,
  readback and forced failure of that last check.
- S6-3 closed for the supplied arrangement. deploy/db_lists.py requires coverage of the list and flag
  location. The supplied system folder covers the flag before first approval. release_problem requires
  the flag itself in a project payload. Distinct case twins are rejected. Same-file references coalesce.
  The five documents are named in DB_INSTALL_PROJECT.ini.
- S6-4 closed. The revised test_research_db_save.py uses a fresh target, identifies the parent's INSERT
  and the actual mismatch, compares the before and after state and replays with only the index moved.
  I accept the refusal where the separate index is needed and either table has rows. Keep ALL available.
- The absent-record wording and ordinary-install downgrade notice address the other two notes.

## 2. Corrections before stage 4 closes

### G1. File names and preservation - manual section 13, guide 2, 5-7, 13 and 15

The manual says "Nothing overwrites or removes an earlier one". Narrow this to the build. Suggested text:

    Each build makes a new file and leaves earlier databases alone. Your own SQL can change one.
    DB_QUERY --memory --save can replace the original. Use --save-as with a fresh .sqlite name
    to keep both. Keep every database name ending in .sqlite.

Do this before INFRA for convenience. OPERATIONS_MANUAL.md is in installer/layout.py ROOT_FILES.
The wording is the only reason I suggest waiting. A DB guide edit alone needs no new INFRA approval.

The guide should explain why the ending matters. DB_SAVE ALL with an explicit destination and
DB_QUERY --memory --save-as accept other endings (db_save.asked_for, db_session.refuse_name).
For example, ALL kit/copy.db in an existing listed kit folder creates a real database that the Git
and release filters do not recognise as one. It can be committed and sent, then replaced on another
tree. Use .sqlite for custom saves and renames. Review staged names before committing. Only the
recognised endings are protected, as B 3.2 already says. No content scanner or new naming gate.

Guide 7: for moving a live or uncertain database, make a successful ALL copy with a new .sqlite name
and move that finished copy. Do not detach the original from a remaining WAL or journal. ALL protects
the committed snapshot, not uncommitted work. Keep the backup warning. In 13 distinguish a missing
owner list (none) from a missing project list (release fault). A previously delivered owner file can
still travel from a backup whose own record names it, even after the DEV selection changes.

### G2. Outcome and recovery - guide 2, 5, 6 and 15

Remove "Neither saves after an error" and qualify "If a save fails, the original is untouched".
db_query.py run_to_csv can return 4 after commit when the CSV cannot be renamed. main still calls
keep_from_memory. A requested save can succeed. An interruption or output failure after replacement
can also give 4 with the work already saved (R07). Use:

    A failed SQL transaction is not saved. After exit 4, check the named database, any new copy
    and the CSV message before retrying. The database save and the CSV delivery can differ.

Keep the explicit-filename advice. For important work take ALL before repair or migration, keep the
source until verified, and explain MINE can refuse a virtual table or a reference requiring a separate
unique index before rows. ALL preserves a whole snapshot. It does not merge one's work into a new build.
The guide's own watch example uses a supplied primary key and is appropriate.

### G3. Report currency and coverage - guide 2, 4, 8 and 15

- Restore A 2 N3(a)'s required guide warning. Use the substance of db_report_state.CURRENT_WORDS,
  already in validation. Current by inventory and settings, with selected counts checked, cannot
  prove origin. A reporting run interrupted with CSV off can leave old files accepted after it is
  switched on. If suspected, close open reports, complete Run_Reports.bat ALL with CSV on, then
  build a new database. No routine refresh requirement. R-053 stays parked.
- A rejected individual CSV is omitted. Pending draws supply no CSVs. A software/definition mismatch
  or a failure inserting checked rows can stop the build. Remove "never fails a build". Excel changes
  can be detected, not invariably. Exact spelling is checked for specific reference values, not all
  numeric cells (db_report_files.py 302, 350-365).
- "No row at all in track_result ... means that no track report was loaded" is false. rows_of
  (db_report_files.py 393 onward) keeps file facts separately and filters detail to included variants.
  Even zero survivors can leave a loaded file. Check report_coverage.rcv_is_loaded and rcv_reason
  for the draw and rcv_kind = 'TRACKS'. Likewise METHODS and HIT_RATES. Example:

      SELECT rcv_drw_number, rcv_is_loaded, rcv_reason
      FROM report_coverage WHERE rcv_kind = 'TRACKS' ORDER BY rcv_drw_number;

- The wide tables do not each hold every CSV field. File facts are stored once, some fields only
  validated, foreign_lists_ignored excluded, and hit rates separate (db_report_fields.py). OV-1 is
  whole and may mention former members. Ranks retain the original population, which can include
  retired methods. A first target is the first due line, possibly NO_FORECAST. E may be unknown.

### G4. Meanings and DMD - regenerate both games after correcting dictionary sources

- The method pattern for P_up_high, P_lo_high and their logs gives "only an upper bound is known"
  as a reason for NULL. That is precisely when the known upper end matters. See method_reports.py
  156-167 and ranking_reports.chance_and_log. No figure means no cells. Approximate measures have
  no tail cells. An unknown lower end loses that probability and log. A positive chance too small
  to display can lose the number while retaining its log. A defined upper bound stays. Include the
  no-figure case for Z and Z_note. A missing note alone does not establish a defined Z.
- State units explicitly. Track observed/expected are totals or the measure's statistic over the
  scored history (MR8 longest run, MR17.EQ score E). MR1 total bits also appear in the tall observed
  field. Its dedicated per-draw fields are wide. For methods MR5 excess is expected minus observed
  rank sum over all picked numbers, MR10 is total gain minus total fair gain, MR11 excess is TOP
  wins minus WORST wins. MR11 observed_a_draw is mean hit difference. Example: TOP wins one draw by
  three hits and loses one by one. Mean hit difference is +1, win balance 0. See method_table.py
  290-329. Keep the distinction between mid-rank and frozen place, the game-wide tests in scope,
  division zero and an unscored ticket, as well as the separate supplementary role.
- Guide 10: DB_PYTHON runs the user's script. db_session.connect enables foreign keys. An independent
  connection must set them itself. For an ordinary view update its underlying table explicitly.
  Guide 4's prefix aid does not remove the need for aliases in self-joins.

The implemented DMD approach passes. Both games have generated field reports and diagrams. The
composite R12 label is a useful example of paired keys. Declared constraints and additional build
rules are distinguished, and views have separate dependencies. Keep the deliberate-repetition notes.
Frozen place is not derivable from a tied score alone. Do not imply all deliberate repetition violates
3NF. No extra pictures or compulsory example row per table. Example 10 is adequate (ALL for every
field, empty objects say so). GitHub rendering and actual readability remain unconfirmed by me.

## 3. Native evidence and closure

Fold these cases into the existing authorised scratch task when the owner permits it. No new suite.

1. Use a path with spaces and an owner file several folders deep. Check a case-only spelling of one
   physical file, withdrawal and relisting. Confirm no duplicate record and the local copy survives
   withdrawal. Include a junction on the path to an obsolete file with a sentinel outside DB.
2. Combine the held CSV with a memory change, --save-as and one returning statement. Force failure
   at CSV rename. Verify exit 4 reaches CMD, one insertion in the new database, none in the source,
   the earlier CSV intact and the temporary answer named. Do not retry the insertion.
3. In the existing WAL test also open the successful ALL snapshot alone and check a committed row
   still in the source WAL is present. Include the first DB approval from a clean scratch copy
   without its flag, then repeat after a guide-only edit. INFRA must stay unchanged by that edit.

Stage 4 can close after the guide/manual and field corrections, regeneration with focused tests,
a focused recheck of changes and satisfactory native evidence with any failures resolved. No new
ratification proposed. Stage 5 remains a separate owner GO.

Static review by ChatGPT only. Read the covering note, guide, correction patches, relevant tests,
manual changes and selected generator, SQL, reporting, loader, working-tool and field-report passages
for both games. No claim to have verified every generated field, rendered the diagrams or rerun tests.
Claude's recorded Linux evidence includes 2,033 tests run with 9 skipped before 19c89220 and 16/16
slice checks after. Delivery 83/84 then 1/1, lists 26, and documents 35 across the reported rounds.
These are not native results or a single final-revision run. No owner data read.
