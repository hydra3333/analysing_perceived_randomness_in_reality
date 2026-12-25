# R-052 stage 5 - independent trial and corrections review

25 December 2026, Adelaide. Reviewed main 8e6bc71c59caba0acb30b46930cb0242a87095c9, decision
log 1444-1454, H-1 v137 plus 1452-1454, H-2 v144. Stage 4 closed, DEV INFRA approved at
dd7379bf and owner's Stage 5 GO recorded at 1444. No Stage 6 authority.

**CONDITIONAL PASS.** Operational trial accepted. S5-2 to S5-5 PASS; S5-1's intended correction
accepted but one small evidence guard requires completion. Stage 5 can close after the focused
answer/recheck of S5-R1 below and the owner's GitHub viewing. No further real-results trial,
native task or full suite required solely for this guard. No flag, release, install or run
authorised by reviewer.

## 1. Three commits

Compared the DEV paths from dd7379bf through 28f66942 and read the changed code/test passages
against the shared reader and designs. The three corrections commits touch DB/ and four
DB test files only. The separate INFRA flag change is dd7379bf, not these commits. New
db_times.py is covered by the project list's system folder. No science, reporting, root
launcher or installer change identified. Claude's five fingerprint computations are his
evidence; I did not independently calculate them. Definition 4 stays; separate DB fingerprint
distinguishes the different builds. No need to reapprove INFRA for these changes.

### S5-1: S5-R1, MODERATE, correct before DB approval/release

The ordinary fix is right. Inclusion is by software/support/retirement, not by forecast
availability. A first target strictly beyond N+1 can legitimately have no forecast or score
yet. The synthetic empty ListOnFile is just an in-memory carrier for the existing variant
row path. The future first target is shown, no fabricated TARGET/SCORE/source_file rows
are made, and the not-yet-due/first-pending-target positive control is good.

But db_rows.not_due_yet (484-497) checks entry['forecasts'] is None and first_target > N+1;
science_parts (533-548) calls it when both lists *as read* are None. It does NOT check
entry['scores'] is None. This is not equivalent to 'no lists on disk and none recorded'.
research.variant_lists.read_list returns None for a nonexistent file **or a file without a
complete line**. research.game_state.load_variant_state returns an empty state without stale
when both reads are None; science_identity.file_identity records the bytes of an ordinary
file even if empty/torn, and report_inputs checks the identity against actual file identities.
Thus a score file without a complete line recorded by the identity is not necessarily
excluded by shared acceptance, but the new exception can silently disregard it and omit its
source_file row. Even a direct helper test with a non-null scores identity would currently
return a made header. This differs from the stated S5-1 rule. No claim this occurred in
the owner's real results.

Small remedy: require both forecast and score identity entries to say no file before
making the empty carrier (and no real list read). Match the existing evidence/refusal path
otherwise. Check the absence boundary on the actual paths as appropriate, not a new
filesystem scheme. Extend the existing negative test with a non-null score identity,
preferably an integration case of an empty/incomplete score file with matching recorded
identity; preserve the positive not-due and due-at-N+1 cases. No changes to engine or
acceptance model. Also explain in both dictionary sources (regenerate field reports)
that for a variant with no list yet, var_list_format is the current list format and
var_first_target_drw_number is the first target from the science identity/declaration,
not a header read from disk; var_fingerprint is from software/identity with no header
available to check in that case. Existing field names/types and no source_file row are
right. This is a small provenance clarification, not a schema alteration.

### S5-2 and S5-3 PASS

Stages uses local-clock timestamps and monotonic elapsed, flushes starts/ends and recurring
progress at existing per-variant/draw checkpoints. The check progress handler is set on
the loading connection, names its current query, returns zero to continue and is cleared
in finally. Actual third build demonstrates the roughly 20-second within-query progress.
The elapsed/counts do not control science. "Every 20 seconds or so" is an approximation
where checkpoints exist, not a guaranteed heartbeat across all blocking operations;
do not introduce a background task. The guide could say "in the long loops and check
queries" at its next ordinary edit. The stage 3 figure calculation is a single call and
did take 20.773 s without an intermediate word; starts and ends are shown. No block.

Validation wording now accurately says all 31 project checks plus SQLite's own two on
the complete database; only SQLite's own two and mark/version/build identity on reopening.
No check changed or removed.

### S5-4 PASS

Clock uses monotonic elapsed and local datetime only for information. Query timings
cover execution, result fetching and answer formatting/output; full-run timing covers
commit/CSV delivery/save. Printed to screen, not in CSV. >100 statement policy is a
reasonable, documented implementation choice to avoid a line for every migrated row.
It is an exception to the owner's literal each-statement direction in 1447; ask him to
accept this documented policy as part of closure, without a new setting or switch unless
he wants one. Small optional refinement: DB_SAVE's DatabaseRefused/sqlite3.Error branch
after START does not print elapsed, although success and Ctrl+C do. If readily fixed
with S5-R1, print the time for an attempted, started but failed save; do not require
a control or timing output from mere pre-start refusals. Not independently blocking.

DB_OPEN shell start file sets .timer on; guide and program explain turning it off before
.output/.once. This is a shell limitation, not CSV from DB_QUERY. Accepted. The native
shell test ran at 93f8cee0. DB_PYTHON stays silent by design. No timestamp scientific axis.

### S5-5 and 28f66942 PASS; answer to design difference 3a

gather_statistics calls ANALYZE and commits after the supplied rows and build record
are in, before check_findings. Errors fail this working build. check_findings unchanged
in substance, all 31 plus SQLite checks. finish still runs PRAGMA optimize, closes,
reopens read-only and validates before naming. SQLite's own schema objects are excluded
from supplied objects and counts (SQLITE_OWN); the stats describe existing indexes,
not added scientific rows or altered schema. This is an implementation performance
refinement, not a new scientific rule or a departure from an explicit prohibition.
I recommend the owner accept the recorded variation at 1452 as part of Stage 5
closure; no rewrite or fresh full ratification of paper A needed. At the next normal
revision, say in step 7: gather statistics with ANALYZE before the checks. Step 8 retained.
The new test asserts stats present before checking and retained. Exact query-plan text
and choice of index are implementation/version dependent: treat the plan assertion as
a useful observed performance-regression check, not a science invariant or a reason
to prohibit other valid SQLite versions/plans; no change required now. i5 measurements
remain Stage 6. 28f66942's 5-minute estimate is labelled with the PC, method count and
date, approximate and not a promise.

## 2. Language (3d) and prior wording

PASS. Both dictionaries and generated field reports distinguish drawn_number (official
result), forecast (variant ranking/status), forecast_number (score and place of every
number), ticket_number (selected TOP or WORST numbers), scoring/ticket_result (what
happened against result). Track is one side followed through draws; whole method one
variant rather than a single track. A ticket's number may of course match a drawn
number, but roles are separate. No rename or scientific restriction. Guide part 4's
"Nobody bought them" is unnecessarily categorical: the DB records no purchase, and
cannot say what the owner did independently. Optional ordinary wording "No purchase
is recorded or implied." MR1 bits per draw wording corrected. No further glossary
or template revision required. Template/boilerplate impact NONE outside the DB code,
dictionary, field reports, guide and targeted tests described.

## 3. Trial evidence and limitations

Read the owner's three committed reports and trial step sheets/script, not the owner's
actual scientific source files or databases. The first report's Powerball 27/30, Oz
Lotto 33/33, FINISH 7/7 = 67/70; the first report remains as printed. Decision 1448 and
the fresh comparison explain the three failures: a newer research run advanced the
source beyond the snapshot, and the warning lines gave the expected difference;
second report all 30 including per-variant counts and accepted draw comparison. These
are satisfactory cumulative passes, not all 70 in one run. Sampled comparison of
track/method CSV cells, not a proof of every report cell for every draw. Native manual
Ctrl+C code 3 plus the FINISH rollback and soundness check accepted as reported.
Backup extraction and hash equality, reopened sound, working snapshots and migration,
memory limit tests, RAM peak and answers on disk and in memory, sizes/projection
are evidenced. PC timings are cached/warm-workload measurements, not universal disk
benchmarks. Owner's disk everyday choice (1454) accepted, preserve --memory.

Third report: command elapsed 396.351 s at the second build versus 278.218 s at
the third; checks 155.782 versus 37.453 s. Same game/draw/roster, substantial
improvement and successful build; the third report records all table counts but the
second build's full count table is not reproduced in its transcript, so the claim
of equality of every table count is Claude's report, not my independent row-by-row
comparison. Invented comparison script compares ordinary tables (excluding SQLite's
own tables); not a proof of byte equality or a sorted multiset independent of plan,
but adequate supporting evidence with successful unchanged checks. No full suite
repeat needed.

T055 02f480ce is PASS: task pinned 93f8cee0; 117 run, zero failures/errors, one
predeclared skip for manual Windows Ctrl+C, shell test ok. 7b9dac49: author Linux
17 files/341 tests, 2 Windows-only skips, planted no-ANALYZE fault caught; real
third Windows build, **not** native unit test of that revision. 28f66942 author
focused build/docs tests, no whole DEV suite. Wine is rehearsal only. Recorded
evidence separated. I did not rerun tests, compute fingerprints, read actual scientific
source data, or render diagrams. No executed reviewer claim.

## 4. Closure and release sequence

One moderate finding S5-R1 before flagging DB; a focused test and focused recheck suffice.
No need to repeat valid actual-result trial since the correction pertains to variants
not yet due, absent in the actual trial. No extra native task or full suite warranted
unless a new changed shared path or failure merits it. Then the owner's GitHub viewing
and decision on the two minor documented implementation choices (statistics before
checks, timing suppression), and Stage 5 can close. No need for fresh design paper
or new RAT solely for these implementation choices.

Before stage 6: owner GO, a fresh Make_Installable.bat DB approval of the final
DB bytes and ordinary release checks; INFRA already approved, do not reapprove for
DB-only alterations. Make one release carrying the approved DB sets and INFRA,
QA first, then 3900X PROD, then i5 PROD on ordinary separate authorities. Each
tree builds its own databases only on user's command. Verify installed DB set and
first builds, science not recalculated by DB identity, check actual release evidence
before moving on. Measure i5 as agreed in B 12: both games size/time, RAM/75% and
peak, same timed questions on disk and memory where permitted, both SQLite versions,
two tools start. If memory refused there, disk remains good. No release or trial
authorised herein. No operational commands executed by reviewer.

Record this outcome and H-2 v145 in Claude's usual continuity documents. H-1 v137
plus entries through 1454 at cutoff. Next numbers entry 1455, RAT-198, T056, EX_334
(Claude's); check main and decision log afresh.
