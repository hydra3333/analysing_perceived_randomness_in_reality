# R-052 stage 5 - final independent focused recheck

25 December 2026, Adelaide. Main at review: 3c4246ce340be88866c9a18a8b76954801f0596b.
Decision log 1455-1457; H-1 v137 plus subsequent entries; H-2 v145. Read with the original
trial and corrections review (e59e6f3b045e075dfd0ed40a56181cab839aa04d).

**FINAL PASS. S5-R1 CLOSED. Stage 5 is fit to close.** All remaining owner decisions and
diagram inspection recorded at 1456. No blocking finding or further test/run requirement.
Stage 6 awaits the owner's own separate GO. The DB bytes reviewed are fit for DB approval
in DEV on that authority. No flag, release, installation or run authorised or performed.

## 1. Scope and independence

Compared main against 8e6bc71c and the individual three changes eec0e4e8, c05eece1 and
0d2794b6; also checked main against 3c4246ce (identical at review). Reviewed actual changed
code, tests, SQL, dictionary sources, generated field reports and diagrams of both games,
generator changes, shared reader/identity/acceptance passages, Claude's evidence scripts and
committed test accounts, and decision log. Extra care given to negative cases, role of
predictions vs drawn numbers, and table/view row grain; the author's model tier does not
substitute for evidence. Static review only: no tests, diagram render, fingerprint computation
or actual results/database access by reviewer. No operational work.

## 2. eec0e4e8: S5-R1 PASS, closed

db_rows.py:485-502, 533-557. Both actual forecast and score paths are supplied from
variant_list_paths. The empty carrier is made only when both list reads gave None, the
identity exists, both file identities are None, the first target strictly exceeds N+1, and
neither of those paths lexists. The explicit path test is appropriate (also refuses a dangling
link at the list name); it does not introduce a new path traversal scheme. The shared reader
can return None for a file without a complete line, so neither its answer nor either identity
alone is enough. The guards close exactly the earlier issue. An absent list when due still
refuses, and the rejection names the variant with advice to repair through the research job.
No synthetic TARGET, SCORE or source_file row. The empty header is an in-memory carrier;
make_header uses the current format, variant's software fingerprint and recorded first target.
Existing accepted-science comparison covers the declaration/first target, and variant_rows
checks fingerprint and header. No engine or schema change.

Tests at test_research_db_rows.py:130-150 independently negate each required guard, including
non-null score identity, either present empty path, absent entry, pending-draw boundary, and
a restored positive control. test_research_db_build.py:642-689 preserves the positive late
variant and pending-draw-first forecast, checks no source_file row for the former, and adds
empty score, incomplete score, empty forecast, each with unmodified and matching recorded
identity, followed by success when files are removed. Test recipe is meaningful: it edits
the actual science identity to size/SHA of the planted bytes rather than merely testing
staleness at acceptance. The committed diagnostic output shows six refusals (three at
acceptance, three in loader) and one success. Both one-guard mutations fail the helper test;
both guards removed fail the full build test (the two score cases); one guard is sufficient
for the deliberately overlapping end-to-end cases. No requirement to add a contrived extra
mutation, repeat a real-results build or obtain filesystem-specific tests for lexists.

Both dictionaries and field reports explain fingerprint, list format and first target where
no list/header was read. Correct exception to the ordinary provenance, no change to rows or
keys. DB_SAVE now prints its clock on a DatabaseRefused/SQLite failure after START; targeted
test distinguishes a begun save from a refusal before it. Guide's long loops/checks wording
and no purchase recorded/implied wording are taken. PASS.

## 3. c05eece1: PASS

Entry 1456 records the owner's actual rejection of the >100-statement timing suppression.
db_query.py:280-324 now prints elapsed for every completed statement: both no-answer and
answer branches; no old thresholds remain in the changed code. The 302-statement test checks
exact statement numbers, in order, rather than just a count. Timings remain screen-only; rows
still use the original output/CSV path, transaction, fault/refusal paths unchanged. Guide
explicitly warns of one line per row when loading saved work. A statement that itself fails
or is interrupted has the run's ending and elapsed, not a separate successful-statement
elapsed line. The owner's choice was about suppression by file length; this is not a hold.
If he wants elapsed individually even for an aborted statement, clarify that separately at
normal convenience (do not execute anything after a refusal). No new controls needed.

Owner accepted pre-check ANALYZE; paper A 7.1 step 7 gets the line on its next ordinary
revision and step 8 stays (1455-1456); no fresh design debate. Owner has viewed the diagrams
on GitHub and finds them fit for purpose. New annotations are short and separate from the
physical identifiers. FIELD_WORDS and TABLE_WORDS feed the generator; added tests check the
labels correspond to actual keys/boxes in both games. No new database objects, columns,
joins or restrictions. Mermaid evidence is author headless Chrome, not independent GitHub
rendering. No need to require another diagram acceptance of wording already requested.

## 4. 0d2794b6: PASS; owner terminology and concise descriptions

Exact old/new SQL line comparison for both games: 22 changed lines in each, all changes are
solely to trailing comments on CREATE TABLE/VIEW lines (10 tables and 12 views). Identical
line counts (PB 1921, OZ 1541 including final empty line); no other changed SQL. The same
description/provenance/comment changes are present in both games, and generated report and
diagram text additions also agree between the games. Definition remains version 4.
The changed DEV generators (db_definitions.py's TABLE_WORDS and VIEW_WORDS, db_documents.py)
produce the supplied descriptions, not a change to scientific formulas or data path. No
renamed object/field, no new template/boilerplate requirement.

- draw/drawn_number and v_draw_* explicitly official as-drawn; draw record can be pending
  and its drawn numbers absent. forecast is each variant's answer/status; forecast_number
  ranks every barrel label, not only the picked numbers. ticket_number and v_ticket_number_hit
  explicitly predicted numbers, and scoring/ticket_result are the comparison to the official
  draw. A predicted label can match a drawn label; the roles are different, not disjoint
  numeric ranges. Supplementary vs main distinctions and pending null meanings remain.
- track_result: one variant, one TOP or WORST track, as reported THROUGH an endpoint draw,
  wide. Its key still draw/variant/type; trk_drw_number expressly not the draw being forecast.
  method_result: one variant considered as a whole through the report endpoint, wide; key
  variant/draw. mth_var_identity says its ranking, not one ticket. TOP and WORST together
  does not mean pooling the two tracks or that whole-method measures only use selected
  numbers (e.g. MR5 uses ranks of actual drawn labels). Guide 4 and the field descriptions
  make the distinction. The tall measure views multiply wide rows by measure; rank views by
  SORT (not measure); as-reported rank/ties/gaps, tags, exact/bound/bracket and null meanings
  still explicit in fields. Tall whole-method views do not have a TOP/WORST key. Their
  scientific grain and semantics are retained.
- Minor wording refinements for a future ordinary edit, NOT release holds or requirements
  for another review: in the standalone one-line descriptions, prefer "one variant as a
  whole (its ranking, TOP and WORST)" over just "TOP and WORST together"; retain "as
  reported" for wide result rows and tall rank descriptions if space allows. For
  v_target_coverage, the new short list of states is not exhaustive: explicitly mention
  recorded NO_FORECAST distinct from a missing hole, or simply say "every variant at every
  draw: forecast/score coverage and state". Its detailed state field already gives all
  states, including scored, pending, not due, NO_FORECAST/reason, hole and contradiction.
  For v_track_division_running restore "scored draw" in the short description; for
  v_at_a_glance_counts restore "counts of tests with Z and at +2 or -2 or beyond" rather
  than "its tests at 2 or beyond". The complete Rows and field descriptions retain those
  facts, so no material loss from the documentation set. Use the narrower, explicit
  wording on the next ordinary terminology edit if wanted. No reason to keep the owner
  waiting, to reopen the design, or to insist on these edits ahead of approval.

## 5. Evidence assessment

Read what_was_run_S5_R1.txt, see_cases.py, what_was_run_1456.txt, draw_diagrams.py,
what_was_run_1457.txt under exchange/CLAUDE_WEB_TOOLS/r052_stage5_corrections/.
The 17-file final Linux test counts sum to 344 run, 2 Windows-only skips (open and session),
no reported failures/errors; earlier suite 343 at eec0e4e8, 344 at c05eece1. Author's
render script and evidence report both games 17/17 diagrams without error; owner separate
visual acceptance at 1456. The small invented two-game build has the new supplied_object
description text per the author; not an independently executed assertion here.

Earlier native T055 at 93f8cee0 (117 run, 1 named skip) and owner real-results evidence
through 7b9dac49 stand as accepted with their recorded limits. No native Windows test or
real-data build after these latest three commits, and no full DEV suite repeat; no claim
otherwise. The previous trial's 67/70 then 30/30 are cumulative passes, not a single 70/70
run. Real backup and manual Ctrl+C results accepted, disk everyday and memory retained.
Current regression scope and evidence are proportionate; no extra run solely for these
corrections. Final latest software will first be operationally exercised under Stage 6
authority. No scientific owner data accessed.

## 6. Closure and Stage 6

All S5-1 through S5-5, S5-R1 and owner-directed terminology/timing changes now passed.
Stage 5 may close on this FINAL PASS; Claude records closure and H-2 update in the
owner's decision log/continuity. No more decision or evidence required for stage 5.
The diff since the approved INFRA consists of DB software/docs, related DEV generators,
tests and records; no engine, reporting, launcher or installer byte changed in the reviewed
corrections. Author's five INFRA fingerprint calculations reported unchanged; I checked
the file scope, not independently recalculated the five hashes. No repeat INFRA approval.
Final DB fingerprint differs from prior builds; one Make_Installable.bat DB on owner's
separate Stage 6 GO for exact final DB bytes, followed by one release, QA first; assess
QA before proceeding to 3900X PROD, then i5 PROD on ordinary authority. Do not conflate
DB software release with copying/running a real database; build/use in each tree by the
owner's commands. Measure i5 for both games: build sizes/time, peak memory vs 75% of
installed RAM, same timed disk/memory questions where allowed, Python SQLite and standalone
shell versions/startability. Disk remains everyday; memory refusal when over its limit is
correct, not a release blocker if disk works. Observe the normal stage gates.

R-051 closed; R-053 deferred; no other work or operational action authorised. No design
matter needs Fable to resolve this review. Next at cutoff: entry 1458, RAT-198, T056,
EX_334 Claude's. H-2 to be refreshed with this result.
