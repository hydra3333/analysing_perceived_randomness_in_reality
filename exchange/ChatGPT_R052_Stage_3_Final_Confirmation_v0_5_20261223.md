# R-052 stage 3 | Final focused confirmation of A and B v0.5 | 23 December 2026

**PASS for joint presentation to the owner.** All four findings of 6f7f44dd are closed at design level.
No further design round requested. The owner can decide the nine points and ratify both papers together,
including his formal decision on the shared installer change. No ratification or build GO is implied.

Static review of the papers at bc1e047d on main 70108d09d6ae0c00ac14f94ce1c744c0cb23d5d1 through entry 1403.
Compared v0.4 and v0.5, read Claude's response and both new scripts and outputs, and traced the relevant
reporting code. No reviewer execution, Windows test or operational data access. In the response section 9
and A 14, read "tested the sequence" as "traced the sequence in the code". Neither reviewer nor primary
ran that sequence. The examples are illustrative.

## Four additions and the four closures

1. **Yes to current under the four conditions, and N3(a).** Say "current by the inventory and settings".
   This is an operational classification, not proof of origin. Eligibility, presence and validity still
   matter separately. Pending, absent inventory, unheld or CSV off means currency unknown as A 5.1 says.
   A format being switched off does not itself establish staleness. A 7.3's example should explicitly
   mention CSV enabled now. Keep the warning with any loaded reports. This meets the intent of my amendment.

   In src/reporting/report_job.py 182-208, 314-361 and 580-592, the initial inventory precedes removal.
   A non-workbook PermissionError propagates. A historical draw with no requested output and no previous
   pending flag can escape pending. On re-enabling CSV, if ALL THREE expected CSVs survived, an ordinary
   run can leave them. If one is missing, lines 347-352 request that kind again. inventory.py 119-144
   and 276-318 do not prove which formats were retained. So say "can survive", not "always survives".
   A successful ALL with CSV enabled is the simple reliable cure, not the only conceivable way a file
   gets remade. Close any blocking file, complete the refresh, then rebuild the affected database.
   A refresh does not update an existing database. No automatic action, no standing refresh for every
   build, no reopening R-053. Its deferral in 1403 does not decide N3.

2. **Keep check 7.** It catches real disagreements without reproducing rankings. Say "catches differences
   in the checked counts", not "catches a file made from other science" (A 2). A changed Z or a different
   history with identical counts can pass. Walk the stored rows once in draw order, reusing totals across
   files. No separate loader pass per endpoint. Validate the writer's full key set, then compare only
   retained variants against the database. Do not rebuild population counts from survivors.

   Stage 4 must use the columns each file actually has. In src/reporting/track_table.py 215-275, 292-319,
   expected targets count every draw from first target to D inclusive, including NO_FORECAST. Only scored
   forecasts contribute to made_before/after, classified by result_on_file, not by date. Count once per
   variant and draw, not twice for its tickets. Hits and division wins are per readout. A division of zero
   adds no win. Compare the methods CSV independently even when the tracks CSV is absent.

   - Tracks, ranking_reports.py 1017-1038: for zero scores the hit totals are zero, first/last absent.
   - Methods, method_reports.py 190-197: one scored count, first/last and expected count per method.
     top_main_hits and worst_main_hits are absent when unscored. Use both when scored.
   - Hit rates, hit_rates.py 184-196, 312-324: scored repeats for each event, including zero. Do not
     sum those rows. No need to recompute probabilities. A bad count excludes only the offending CSV.

3. **Yes to both selection rules.** When project membership is unreadable, omit his set with a reason.
   A readable list with unapproved project bytes is different (P3). A collision with retained project
   software withholds his entire set, not the rest of the release. The last withdrawal is now handled
   correctly. A delivered empty selection clears names only. No instruction preserves the old selection.
   Withdrawal takes effect in a destination when the selection arrives. Earlier backups retain their own
   selections. Copying records actual bytes. No owner approval or additional register.

   Test the reverse combination under B 6.4 too. If x was his, the incoming project adopts identical x
   under P6 and his selection failed, do not leave x in both sections. Give the project path one owner,
   show the transfer and exclude x from onward personal copying. Differing unowned bytes still refuse.
   A path under his archived folder is personal like any other. B 9 and 13's protection of archived files
   applies to unlisted ones. An explicitly nominated nested file travels even there.

4. **Yes to the existing-output suffix rule, with the original protection retained.** Refuse an existing
   non-CSV. Also refuse the input database or input script itself, including an alias, whatever its suffix.
   B 3.1 permits renaming. A suffix alone cannot guarantee identity. Do not promise protection of another
   CSV he deliberately targets. Stage 4 should keep a previous export intact on write or commit failure
   where possible by writing a temporary file first. Report separately if publication fails after commit.
   A version that replaces an existing CSV before commit must disclose that the previous CSV may be lost.
   Keep database atomicity distinct from file publication. No extra prompt.

The P4 correction closes the memory finding. Assume single access, close the tool's own handles, use the
fresh-name fallback whenever uncertain. The header identifies format, not whether another handle is open.
check_save_indicators.py demonstrates unchanged main-file bytes with a committed WAL edit, not a comparison
of modification times. It closes the writer before the backup probe. At stage 4 keep a live WAL change
present during the copy test and reopen the saved work. The report should say "the saver does not replace
the source" rather than promising what another connection does. check_gitignore_v0_5.py supports the named
examples. The suffix .build_report.txt directly in DB is effectively reserved for Git exclusion, whoever
created a file with it. Test the actual DEV ignore rules as planned.

## Nine examples for the owner (response section 5)

I support all nine recommendations. Use the following plain versions to keep the qualifications visible.

| Point | Example for ratification |
|---|---|
| N1 Yes | New reporting software adds a column the DB cannot store. Stop that build. One damaged old CSV lacks a heading. Skip that file alone. |
| N2 Yes | Excel blocked a workbook update. That draw is pending, so withhold even plausible CSVs. Close it, rerun reports with CSV enabled and rebuild. |
| N3 (a) | A reporting change alters Z but leaves counts unchanged. With CSV and text off, an interrupted cleanup leaves all three old CSVs for an earlier draw with no workbook requested. Turning CSV on can make them look current. If suspected, complete Run_Reports.bat ALL with CSV on, then rebuild. |
| P1 Yes | Tonight's stamped copy through 1590 wins over this morning's build through 1596. A tidy script can delete from 1590. Name the file for a repeatable change. |
| P2 Yes | A nominated script in a PROD backup goes to QA with SOFTWARE or BOTH, including its backed-up edits. DATA alone leaves QA's script alone. |
| P3 Yes | The project list is readable but the changed loader awaits approval. The personal query still ships. It may need a newer loader. |
| P4 Yes | A disk edit changes a monitored sign while he works in memory. Save to a fresh stamped file immediately and print both names. |
| P5 Yes | Git ignores the generated database and its build report. DB_my_draft_notes.txt stays eligible. |
| P6 Yes | The first install finds an unrecorded identical guide. The plan names its adoption. The project can later replace or remove it. Different bytes would stop that install. |

## Reconciliation and next step

No material silent removal or narrowing found between versions beyond the differences in A 13 and B 15.
Keep the CSV-off exclusion explicit, including the possibility of withholding a sound file. P3's two
exceptions and P6's later deletion consequence should remain visible. The temporary-file suggestion above
is implementation advice, not a new condition for ratification. No extra administrative process.

My shared-software assessment stands for B 6.5, including copying.py. Keep both approvals independent
and prove unchanged science fingerprints and C7 in stage 4. Both roadmap amendments and the scratch-only
rulebook wording remain supported. Stage 5 still includes the DEV memory round trip. The i5 measurements
move to stage 6. No reporting change is part of this decision. Owner ratification first, separate GO after.

END.
