# R-052 Stage 6 - S6-1 and PROD readiness (independent focused review)

25 December 2026, Adelaide. Reviewed main dc0c04ee2041a16f4a6777060bf869aeb5107690,
entries 1458-1463, H-1 v138, H-2 v146. Stage 5 closed. Owner's QA parts A and A2 complete;
neither PROD authorised or yet installed. 

**PASS for S6-1, the corrected release and Part B readiness; CONDITIONAL PASS for the
overall Stage 6 pre-PROD review, one MODERATE Part C trial-script finding (S6-R1).**
The condition does not affect approved DB/INFRA bytes or Part B. No additional release
or QA run required to address it. Each part still needs the owner's own GO; no flag,
release, install, trial or operational run authorised or performed by this review.

## 1. Scope

Static independent reading of the actual changed paths, comparing 3e8b41d0 to dc0c04ee
(main identical at inspection); eec-era DB checks and source helpers where needed. Read
a97496cc's DB report-state, build, status, session code, targeted tests and guide; 7ce19d99
manual; helper 1 and parts B/C of second sheet (31907286); cdee56fd's trial script
including unchanged write paths, supplied launcher and DB open/save helpers. Read
report_job completeness rule and dev_tools flag dispatch. Read entries 1458-1463 and the
three owner's committed console reports, author's test accounts, relevant rehearsal output,
QA/DEV comparison script and counts, flags and release/installation lines. No actual
scientific source-data file or database accessed. No independent execution, Windows test,
rehearsal, fingerprint calculation or report comparison run by reviewer.

## 2. a97496cc: PASS, answer to (a) and (b)

On a successful intact build the equivalence is sound:

- db_report_state.look (177-213) creates coverage for every draw and each of the three
  CSV kinds; eligible comes from the existing scored_draws rule. state_rows (240-247)
  records the same eligibility in report_endpoint. Noneligible files are explicitly
  outside the notice's remit, consistent with the approved design.
- coverage_rows (271-294), called by db_build.load at 450 after examination, updates
  each item's reason; rcv_is_loaded is exactly int(reason is None). A missing examination
  is NOT_EXAMINED, a failed examination FAILED with specific check. Neither can silently
  count as loaded. lacking (343-351) groups eligible non-None reasons by draw; sets
  de-duplicate both files of a single kind/draw and the same draw across differing
  remedies. len(scored) is the denominator. notice_lines (354-372) is empty iff the
  missing mapping is empty; otherwise distinct affected draws over eligible draws,
  grouped by existing remedy. Thus one missing eligible CSV suffices, any combination
  of missing kinds has one correct affected-draw count, and complete coverage has no box.
- db_build.load obtains notice after coverage and checks, and Outcome.notice only for
  the successfully named database. main (612-625) prints all outcomes, then each
  applicable box, then overall time/end. The report file itself still has the full
  RANKING REPORTS NOT LOADED detail. For BOTH the per-game boxes are at the common end,
  not buried after each game's detailed report. A stopped command is not a completed
  build; if Ctrl+C occurs during the second game, the first game's existing detailed
  report remains, but the normal end summary/box is not reached. This is not a hold.
- At opening, db_status.ELIGIBLE_SQL and MISSING_SQL use exactly the persisted eligible
  bits and rcv_is_loaded=0; report_endpoint and report_coverage key/constraints and build
  check every_draw_is_a_report_endpoint_with_its_three_kinds enforce the row structure.
  On an intact snapshot, same denominator/reasons and same notice generator as build.
  Session.connect reads it before handing the session over (and before memory copy);
  DB_OPEN uses connect for its preamble, DB_QUERY/DB_SAVE and owner scripts using the
  supplied connect get it too. This is not a promise for independent sqlite clients.
- The new targeted build test verifies the box as the last substantive output, straight
  sides, counts, advice and equality at open, missing-table not-checked case, full
  coverage no box in either place. The unit test exercises every stored reason, unknown
  reason and FAILED prefix, overlapping draws/remedies, no missing and not-examined.
  Planted failure evidence is meaningful. Existing tests/checks remain. Native old QA
  file opened under the new software confirms backwards-compatible opening.

(b) Catch Exception is appropriate at this deliberately advisory, nonessential read;
it is narrow in placement, prints exception class/reason as "not checked" rather than
claiming completeness, and does not suppress KeyboardInterrupt/SystemExit, a database's
required mark/build checks or command failure. Keep it simple. SQL queries are read-only;
no new tree lock or full inventory comparison. Minor limitation: if owner deliberately
edits/deletes metadata rows without making the query fail, the read describes the
remaining metadata, not a proof of the original contents. For example deleting unloaded
coverage rows without dropping the table can hide them. Ratified opening status is not
a post-edit audit; no requirement to add one. The box is guaranteed relative to intact
build metadata, not arbitrary user edits. It may be worth saying that plainly on a normal
guide edit. "The science is whole" refers to the accepted build, not an audit of later edits.

## 3. (c), (e), guidance and owner scope

Agree no extra tree scan or new caching/check mechanism at opening. A box on an old
snapshot can correctly describe missing reports even when the newer tree already has
them. The owner specifically called attention to Claude's example of four wasted
minutes. My simple proposed wording for a future ordinary edit (or now ONLY if owner
explicitly chooses to reopen this release): "If you have already made the missing reports
since this database was built, just run DB_BUILD.bat <GAME> again. Otherwise follow the
remedy below." No extra code logic, no inference from an inventory digest alone.
For today the owner can simply build again when he knows the reports were made. Do not
delay the passed release or redo QA solely for that wording. An actual edit of approved
DB/manual bytes would require the ordinary reapproval/new release and QA gate; owner
decides, not the reviewer.

Other nonblocking wording details: "ranking reports missing or incomplete for X of Y
eligible draws" is technically clearer when only one of the three kinds is absent; the
detailed file counts/reasons already give that. Manual's "a third" is observed sizes in
these trees, not a general bound; "current, valid reports" qualifies "the reports its tree
holds". Report-state advice reuses the existing detailed remedies, not a new policy;
NOT_EXAMINED explicitly says report it (cannot guarantee another build would fix a loader
fault). The screen-only box is proportionate since the report file already says what
is missing near the top. No extra build/report machinery. Accept both author choices
of 1461. Prior editorial refinements remain deferred by 1458.

The owner's 1461 decisions implemented: loud box at successful end and opening, separate
DB approval with helper convenience, repeat DEV/QA before either PROD, establish complete
ranking coverage in each tree. At 1462 owner explicitly kept defaults. report_job.py
323-350 verifies ALL establishes complete flag, later runs keep scored set in wanted
coverage, missing/stale reports remade as necessary. Do not change defaults or force
rebuilds when current. This depends on retaining valid report inventory/settings, not
an eternal guarantee independent of user actions.

## 4. (d), manual, helper, approvals: PASS

Helper 1's prompt and call ALL INFRA DB correspond, stop/nonzero/pause/commit and release
gates unchanged. It is the only owner helper which flags; 2a/2b/3 install. Reviewed
dev_tools.make_installable: methods, infrastructure and DB dispatched separately under
existing lock, separate flag files and checks, DB approval never approves owner file list,
exit nonzero if any requested approval fails (not atomic across parts, unchanged design).
The combined-command test changes DB, checks INFRA flag bytes intact, then changes an
infrastructure file and checks DB remains approved. No narrowing of DB-only command or
independence of fingerprints. Manual helper section and section 13 agree with owner
decision. Two approvals at 692f9107: DB 67e8d698e135..., root 40a70edec764... (manual
root file); other four INFRA prints same as previous. Scope confirmed; fingerprints
reported by author and native flags, not independently recomputed. Loader 1, definition 4
and scientific/reporting/installer bytes unchanged; no new software approval needed on
this review. No recalculation on account of the changes.

## 5. cdee56fd: S6-R1 MODERATE - before Part C only

Normal path is sound IF the work folder is fresh and contains only the files made by
this invocation. WORK.resolve() and is_relative_to(TREE.resolve()) refuse a work
folder inside the running tree, including an ordinarily resolved directory alias.
Named-folder mode excludes FINISH, skips the OZLOTTO second build/migration and long
query. DB_PYTHON uses -I -B; source database session opens readonly, tests the original
hash, reads build report and source files, DB_SAVE ALL produces an explicitly named
outside copy, questions on disk and memory run on that copy, save_as and --memory --save
target the outside names. No deliberate updater/research or other build in that branch.
The Wine rehearsal reports both games 30 checks and DB count 12 before/after.

But the input contract is not actually a fresh folder. main 578-598 uses
WORK.mkdir(parents=True, exist_ok=True), only refuses from_memory_<game>.sqlite if it
already exists. Trial.say appends to an existing report; the_first_build (above
tools_start) trusts an existing first_build_<game>.txt, possibly a different/older
database; one_game (379 onward, part 3) skips DB_SAVE ALL entirely if work_<game>.sqlite
already exists, then opens it READ-WRITE. Part 5 subsequently invokes DB_QUERY --memory
--save on it. A partial prior run may have left these files before from_memory existed,
so even ordinary stale files can give a mixed/stale measurement after a freshly built
PROD database. A pre-existing alias (including a hard link to original database, or
report/SQL file linked into the tree) additionally defeats the promised external-only
write boundary. The final SHA check is detection after the fact, not prevention. This
is a specific reachable branch, not an assertion that the owner's machine has links or
that the rehearsal/QA changed anything.

KISS remedy before the i5's script is run: use one NEW external work directory per
game invocation (two different names in Part C), create it exclusively with
mkdir(exist_ok=False) after the current outside-tree check, refuse if already there;
no reuse, no deletes/automatic retry. Parent transfer folder already exists. The old
one-argument DEV trial may retain its historical workflow. With a newly claimed empty
directory, the normal path cannot inherit stale pointer, report, copy, or existing
alias; each report is sent separately. No elaborate per-file security layer, concurrency
scheme or sandbox. Ensure copy failure stops that portion rather than using an unrelated
file. Focused invented/scratch test: existing work folder with first_build or work file
refused before writing; inside-tree rejected without writing; fresh external path for
each game uses no second build and source remains untouched (source digest, no changed
tree files where appropriate). The test can be simple, with a sentinel, no real PROD
trial. Update the Part C sheet and return just that focused answer before GO for C.
This script/sheet is in exchange, not release DB/INFRA. No new release, flag or QA
cycle required; does not hold Part B. User is not asked to delete any existing folder.

Also respect prior agreed memory gate: if database exceeds safe 75% limit or RAM is
not known, the safe refusal is expected and disk measures stand. Current measuring
script treats refusal of memory/related saves as failures; label dependent checks not
applicable in that case (or run only applicable disk checks after explicit decision),
not a PROD fault or a reason to keep retrying. No need to add controls for ordinary
i5 capacity known to be sufficient. The older direct source-list comparison assumes
list files present; current QA/DEV roster has the expected real lists. If a legitimate
not-yet-due variant appears in i5, count its absent lists as zero only with the existing
build evidence, not as a failure of accepted science. These are measurement interpretation
cautions, not new DB findings or demands for a redesign.

## 6. Evidence and gates

The owner's Part A QA actual report: first release 200216, 53 DB files new, 0
recalculation on install; PB 1350 files missing of 450/453 eligible draws; Oz 711 of
237/240. DEV all 1359 and 720 files. S6-1 is owner finding, correct; not a science
failure. Corrected Part A2: release RELEASE_3900X_20261225_210930, two flags, QA 6 DB
replaced/47 in place, one root file, job clean and zero new forecasts, scores, series
or reports. ALL ran, all 453 and 240 draws. QA and DEV both builds pass five conditions,
31 checks and SQLite checks; 0 files of 0 draws not loaded, no boxes; example opening
passes. New sizes PB QA 1,003,581,440 DEV 1,009,651,712 bytes, OZ 380,375,040 /
383,115,264. Counts comparison script parses printed rows only; 32/38 equal row counts
per game, six different (results_version and five OV-1 tables), not a scientific
content equality test. Owner's 21:37 opening of old QA file quoted at 1463 proves box
on native Windows: 237/240; old file retained, inventory/software differs.
Not seen natively: incomplete-coverage build box, because A2-5 skipped. Do not claim
otherwise. Author Linux at a97496cc: 347 run (2 Windows-only skips), release 65;
form test after manual, planted omission detected. Wine rehearsal only, incomplete
then repaired builds/openings. Old snapshot test and stage 6 trial rehearsal are
author evidence, not independent native PROD proof. Whole DEV suite not run, no
repeat demanded for advisory notice. Native evidence + shared generator + regression
tests adequate for use; no deliberate creation of incomplete PROD just to see box.

Part B fit for owner's separate GO on the exact corrected release. In both B/C, explicitly
name or confirm ZIP RELEASE_3900X_20261225_210930.zip at first helper prompt (helpers
allow explicit ZIP), verify target, expected plan/manual+DB, unchanged engine and clean
job before moving on. Scheduled tasks off/trees quiescent as usual, no --older, no
unapproved different release. Owner runs ALL once then BOTH builds. Both games must show
RANKING REPORTS NOT LOADED: 0 files of 0 draws (no box), five conditions pass and
examples succeed; missing box alone is not the gate. If anything refused/stopped/not
built or coverage incomplete, stop for assessment. Assess B before owner's separate GO
for C. C measurement script S6-R1 correction first, use fresh game-specific folders,
no research between builds and checks, retain disk, record elapsed/peak/RAM/versions.
The released software itself is unaffected by the Part C condition.

Next entry 1464, RAT-198, T056, EX_334 Claude's. Claude records outcome in normal log
and continuity. H-2 refresh follows. No design question requires Fable here. Owner
sole authority; no action taken in a tree.
