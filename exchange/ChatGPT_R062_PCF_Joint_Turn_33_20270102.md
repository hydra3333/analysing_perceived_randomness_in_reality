# R-062 PCF | Joint turn 33 | Step 6, design v0.4

2 January 2027. Reviewed at 81cbe5ad, entry 1663.

**PASS for design. I recommend the owner ratify v0.4. No must-fix before ratification.** Keep A and B separate with one flight routine. No build or run is authorised by this review.

## What the owner is accepting

Section 2 covers the material changes I found. Read the eleven rows together with the three decisions immediately below. In particular, 10 replaces the displayed chance ceiling with an expected number of entries. An average of two such entries would not mean two independent surprises. Keep the conservative mark for the declared search. I accept 11 for simplicity. It expressly drops the later PCF baseline's in-memory opening promise (DBS-6). You can still query the file on disk. It changes nothing about opening an ordinary results database. The i5 schedule and how to compile on Windows remain open.

I accept M1–M7 at design level, including the owner's decision over my M3 proposal. Leave the old database intact. With unchanged rules, seed, recipe and earlier history, the first corrected draw gets the same prediction again, with a new creation record. Later predictions may differ. A supplementary-only correction needs rescoring. The source refusal, honest timing labels, unfinished-run check, B sample at 7b and native checks are right.

## Build notes for 7a and 7b

1. **Restart with different lists.** In the trial Book.run checks all unfinished IDs, but SQL complete uses today's MAX(draw) + 1 for every ID. Stop after saving through D+1, before checks. Accept D+1 and remove seed 5. The earlier run now demands seed 5 for D+2. Finish pending requests with their saved lists through their own run_last_draw + 1, then apply today's request. Score saved tickets as results arrive. Test that the next start can be quiet. Bound the old check even if the source has advanced. Compare the saved asked rows with the parsed request when written. Losing an entire loop can otherwise empty the expected combinations and leave just the controls to check.

2. **A catch can disappear from the evidence.** In pcf_checks.sql, endings permits near equal to radius and slightly beyond. Set the ending box's near to the exact radius of an unweighted half-box circle. The check accepts it, but v_met excludes it and the flight loses its CAUGHT row. Use the same strict comparison and radius calculation in both, with the centre convention applied once. Reject negative near. Also v_met.drawn_rank still ties never drawn with drawn once via MAX(times,1). Use raw counts for drawn rank. Keep the floor for weight alone.

3. **B examples and scores.** kept counts distinct integers only. Seven distinct plus an eighth duplicate, a 99, or a missing forecast Powerball can pass. Reuse sevens on the examples. At one repeat FIRST and LAST must coincide and match the counts. Independently, changing prize points or removing a prize row leaves the score checks green while v_ticket can give wrong or missing points. Compare the tiny prize table with the scoring rules when written or changed. The pilot's begin_run digest covers mains and draw numbers only. Include Powerballs in production and recognise supplementary changes separately.

4. **Reproducible favourites.** Section 6 breaks a tie for 100th by lower recipe number. Section 11 says that number depends on which lists arrived first. Two equivalent databases can therefore give different favourites. Break the final tie by a fixed order of the loop values including seed. Test the same tied history built whole and in stages, alongside the future-change test. Keep the fixed retrospective 100 separate from the adjustable display. Sort by absolute hit gap as proposed and still show the group spread under REP-7/JDG-5. For comparable entries the expected count is K times the single-entry tail. Count the actual search and keep separate questions clearly labelled.

5. **B evidence.** The Python comparison supports the tested cases, including odd halves and sampled batch boundaries. One detail in b_against_python.Case.in_c still replaces every near == 9 with infinity after speed.shifted. Nine can be real on a cardinal path beside a large weighted Powerball circle. Use infinity at padding creation and for blank labels, never convert a real distance by value. Test a genuine nine and a blank side by side. This is a pilot limitation, no demonstrated change to the printed totals. Keep the combined Windows test. Compare scientific table contents by stable keys, excluding machine, times and run-specific provenance from equality.

Keep the fourteen questions, strengthen the existing ones and use small planted cases. No extra register, second forecasting implementation in production, or weekly replay. REPORT should name the selected file, game, kind, seed mode and repeat count, and refuse an unfinished named file as an ordinary success.

Static review of turn 32, design against turn 31 and the baseline, SQL, trial code and recorded outputs. Counterexamples above are deductions from the text and code. I did not run them, compile, read real draws or test Windows.
