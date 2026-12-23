# R-052 stage 3 | Check of the v0.6 changes | 24 December 2026

**CONDITIONAL PASS. Paper A passes. Two interactions in B need explicit answers before joint
ratification.** I support all four owner directions, withdrawal of P6 and all eight recommendations.
No return to the earlier collision rules. No new register, approval, prompt or design round needed.
Short amendments and focused confirmation will do.

Static review at 49d6acdf, plus entry 1407 at fc36bba9. The owner has now seen the four additions.
Compared both versions, the covering paper and his words. Traced cases on paper against DEV sources.
No execution, data access or authority to build, install or run.

## 1. When a personal file takes a project path, what remains approved? B 6.2, 6.4, 7, 9, 13

QA has the approved project set including DB_X.bat. DEV drops X from its project list and the owner
lists X. The revised project set is unapproved, so only his X arrives. Replace it and give him the
path, as directed. This also applies if the bytes happen to be identical.

B 6.4 lines 599-602 and the test at 953-955 say the omitted project stays whole. Lines 617-623
remove X from it. The original approval covered X. All remaining individual digests can match even
though QA no longer has the approved set. A backup copy checking only those digests can propagate a
partial set as complete. Recomputing a new approval over the remainder would also be wrong.

**Proposed text.** With no incoming project set, retain the installed project paths except those
actually taken over by arriving owner files. Retain the original approved fingerprint. Compare the
whole recorded project membership and bytes, excluding the flag itself, with that approval for both
DB_BUILD and a software copy from a backup. Missing membership fails just like changed bytes.
Show in the plan when a takeover breaks the set. Install his file anyway. Until a complete matching
project set arrives, do not certify a build or carry the remainder as a project set. His recorded
files can still travel. Use the existing boxed warning. No check of his work.

This is a real consequence to tell the owner. A takeover may temporarily prevent a verified QA/PROD
database build even though the release succeeds. A subsequent approved set without X restores normal
operation and must not remove his X. Withdrawing his X in between leaves it local. No impact on science.

## 2. A skipped personal file can also be an obsolete project file. B 6.4 and 9

QA still has project X. The source PROD has a newer complete project set without X and its owner
section names X. He deleted X in PROD before backup. Copy SOFTWARE to QA.

B 9 says skip X, leave the QA copy alone, drop its owner listing. B 6.4 removes obsolete project X
unless the owner's selection brings it. A skipped file is not delivered. Applying the removal rule
to delivered names alone deletes exactly what the owner wanted left in place.

**Proposed text.** In a copy, exclude skipped owner paths from obsolete project deletions too.
When a complete replacement project set arrives without X, leave that skipped X on disk as local,
in neither section. If no replacement project set arrives and QA still owns X as a project file,
keep its project entry. A skipped owner path loses any owner entry, never a still-valid project
entry. No transfer without actual delivery. A copy that skips every owner file must still update
owner membership even if no bytes change. Apply the same rules to BOTH.

A local file in neither section is intentional. A successfully delivered file must be in exactly one.
Check both examples through a second backup and onward copy. Use one Windows path comparison throughout.
The box should combine failures if both sets are affected. Avoid "everything else was copied" in a
preview or if the project set was also withheld.

## Stage 4 and wording notes

- **No unlisted writes.** Do not use installer/planner.py 45, 85-93 unchanged in DB. For a delivered
  x.sql it writes x.sql.writing and renames it. A pre-existing unlisted x.sql.writing would be destroyed.
  Use a fresh exclusively created sibling and replace only the intended target. Respect path containment
  on the destination and any deletion as well as the source. Test both file/folder obstructions.
- **Stopped installation.** receiver.py 636-655 applies files before recording and keeps the lock on
  failure after change. If a takeover stops there, the old record may still call X project-owned.
  Complete the same delivery under the existing recovery procedure before any different removal plan,
  or restore the backup. Do not infer completion from file presence. Test a changed follow-up plan.
- **Records.** B 7 concerns the receiving tree. Its missing or damaged DB record confers no deletion
  rights. B 9 still calls an unreadable source record a fault. State the outcome: I recommend a boxed
  diagnostic, no DB transfer, preserve both target sections, continue otherwise valid main software.
  No trustworthy source selection is different from an explicitly empty one. Keep main software checks.
- **DEV recovery.** No logical deadlock found. A typo or overlap needs a line corrected. A missing
  project list, unreadable folder or missing required program can require restoring the file or access.
  Say "correct the list or restore what it names". Do not drop a required project file merely to ship.
  Renew project approval if the approved inputs changed and the project set is wanted. A valid but
  unapproved set still allows release. A list fault stops even a methods-only release.
- **Coverage.** No other substantive loss found outside A 13 and B 15. Mark the superseded v0.5
  bullets in B 15 historical, especially P6. Qualify "archived untouched" in B 13 as unlisted files.
  A's "all three" applies to surviving a subsequent ordinary reporting run. A loader invoked directly
  after switching CSV back on can see even one old file before that run (A 7.2A validates independently).
  src/reporting/report_job.py 342-356 describes the reporting run, not the loader. Keep N3(a), including
  that short window. No reopening R-053.

## Owner examples in covering section 6

N1, N2, P1, P3 and P5 read well as given. Three small wording improvements:

- N3(a). Say "an earlier draw with no other output due, not pending" and "can look current". If suspected,
  finish ALL with CSV enabled, then rebuild. One missing file triggers the trio on the next reporting run.
- P2. Say "his installed script named in PROD's backup record". An ordinary local script does not travel.
- P4. Say "when he requests --save and the tool detects a change". It does not automatically save every
  memory session or detect every possible change.

The shared-software assessment remains supportive subject to 1 and 2. The owner decides both papers and
the installer change together. Stage 4 still needs his separate GO.

END.
