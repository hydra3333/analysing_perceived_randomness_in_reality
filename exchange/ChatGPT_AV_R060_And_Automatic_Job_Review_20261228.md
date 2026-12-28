# AV R-060 and automatic DB and AV steps | 28 December 2026

PASS WITH CORRECTIONS. Review of d2012c4e, 367cef94 and ae8ce2c8 against entries 1535-1537.
Main checked at 1038648a. No approval, release, installation or trial authorised.

## Before flagging and rollout

### A1. A pair of database rows is not evidence of a completed two-game report

DB/AV/av_run.py already_run and run. The two independent searches accept a file with just
a run row containing REAL, the draw digest and AV-1. The positive test in test_av_database.py
actually makes just that. The following are ordinary cases, even with genuine files.

- The owner's first REAL databases at 1597/1714 have AV-1. So does R-060. At unchanged
  endpoints DB_BUILD can rebuild for the changed software, then AV can skip, leaving only
  the old 50-place reports without next_forecast or the new text tables.
- Both databases are finished before av_report.make. If writing the page or text fails,
  the next clean job can announce nothing needed, indefinitely until an input changes.
  A manual unconditional AV run recovers, but the automatic check cannot see the omission.
- Two single-game runs can satisfy the check without a joint report. So can a previous
  --worst off run, although the ordinary job wants TOP and both WORSTs. Even a prior run
  for one game at an older counterpart endpoint can combine with an unrelated newer run.

Keep the scientific rules AV-1. Make the skip about a completed compatible output for the
requested games, input digests, rules and WORST mode together. One simple implementation
option is a small common header in the existing text report with a report format version,
both input identities and actual database names. Read only that header, require the matching
nonempty page and the study files, and use the existing study mark/one-row check where
needed. No separate register, no expensive rechecking of forecasts. Equivalent simpler
solutions welcome. If in doubt use the existing normal run. Do not overwrite the first pair.
If the owner wants deliberately deleted reports to stay deleted, distinguish that policy
from treating an interrupted or old report as complete. Do not infer a new scientific test.

Regression: old AV-1 outputs followed by R-060 at unchanged draws, failed report after both
DBs then retry, separate single-game runs, OFF then default, valid pair then quiet repeat,
one changed game and a same-end correction. A complete compatible pair should skip.
Until fixed, DB\AV\AV_RUN.bat REAL without --if-needed forces the new reports once the
input databases are current. No need to rebuild current inputs just to regenerate a report.

### A2. Keep the launcher rehearsal sensitive to double calls

exchange/CLAUDE_WEB_TOOLS/run_research_databases/rehearse_under_wine.py. The saved output
shows the intended paths, but the final checks use substring presence, not call counts.
Two identical AV calls still satisfy presence. That is the very regression entry 1537
mentions. Assert exact counts (zero or one) and order for studies, build, movie and AV as
applicable. Include the normal successful studies case too (the current stub exits 1).
Small test improvement, not a second production blocker.

## Other findings and accepted work

### A3. DB skip and practical limits

DB/system/db_build.py newest_that_matches uses the latest stamp by db_find, checks the
marked build row and uses the five comparisons in db_status. All five are currently returned.
The busy or unreadable cases do not count as matching. A missing/unloaded report inventory
also means a new build on every job until resolved, even with no new draw. This is consistent
with the doubt rule. Mention it if explaining disk growth. A clean job for one game still asks
for BOTH, per the owner's direction. AV chooses furthest draw, then stamp, and still checks
against the accepted results. Retain that refusal if an ahead-of-tree file remains after a
restore. Do not silently use it. The five comparisons establish provenance, not the contents
of user-edited tables. Keep the as-built instruction.

The skip decision is before acquiring the build lock. Do not move db_status.compare inside
that lock unchanged (it would see a busy tree). No additional locking requested for ordinary
single-operator use. DB_BUILD still calls DB_MOVIE after a successful no-build return.
A job with nothing new need not be free of writes.

### A4. R-060 calculations and report

DB/AV/av_database.py next_draw uses the last available origin, current pairing links or
TOGETHER, unchanged settings and forecast routine. The new seven stays separate from scores.
The short vs one-longer regression compares prefixes and all three selections in both games.
The SQL view ranks primary scores with ties. The text writer sorts by secondary score, setting
and selection. HTML uses the same ordered entries for both tables. Group means use the whole
group. The page evidence shows first 100, ties, filters and matched sevens. No change needed
to the first REAL conclusion. The new tables are descriptive.

Two small refinements:
- av_report.py and av_page.txt example SQL ends ORDER BY place_by_points, place_by_hits
  LIMIT 100. To reproduce the exact displayed order at a double tie add cmb_id and
  CASE selection WHEN 'TOP' THEN 0 WHEN 'COST' THEN 1 ELSE 2 END. Swap scores for hits.
- av_checks.sql check 28 counts recognised substrings and length, not seven canonical tokens.
  For example a TOP-only row '01,02,03,04,05,06,07' passes those checks but the page's
  whitespace parser cannot read it. Compare against the sorted two-digit labels rejoined
  with spaces or check equivalent canonical form. Add a malformed-separator case. The
  normal producer uses seven_text, so neither refinement blocks release on its own.

### A5. Command flow and deployment

Run_Research.bat saves the research exit code, skips help and failed jobs, calls studies,
then the DB helper even if studies warn or are absent. The helper's SETLOCAL protects the
outer CODE. It stops on build failure, warns on AV failure and returns its own status to a
manual caller. A movie-only failure remains a warning. The outer exit code does not certify
that either database step succeeded. Backup precedes them. The helper is listed for delivery.
The root launcher is in the root fingerprint, separate from the src engine file set. The
changed paths support INFRA plus DB approval for delivery, no scientific engine rebuild
from these edits. This is a static assessment, not a fresh fingerprint measurement.

QA must have both games within the calibrated spans (1597-1701 and 1714-1818). A lagging QA
can legitimately finish research yet refuse AV. Check endpoints before interpreting that
as a rollout failure. No assumption about current QA data. Before rollout I recommend a
native scratch rehearsal of success then quiet repeat, build and AV failures, exact nonzero
manual codes and preserved research status. The ten Wine cases use the real BATs with
stand-ins and distinguish zero from nonzero only. No Windows or owner-tree run by reviewer.

Static review only: changed paths and selected callers, tests, page evidence and Wine script
and output. No independent execution. R-059 remains separate. Entries 1532-1534 support a
chance explanation for group swings, without establishing a particular geometric cause.
