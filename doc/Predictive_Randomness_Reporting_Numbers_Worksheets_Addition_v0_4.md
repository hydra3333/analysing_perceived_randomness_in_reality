# Reporting Design - Supplementary Addition: Excel Number Comparison Worksheets (v0.4, ratified)

**Version:** 0.4, ratified
**Date:** 29 November 2026
**Status:** RATIFIED by the project owner as RAT-80 (decision log entry 438). The owner's v0.2 (sections 1 to 9,
unchanged in substance; made ASCII and wrapped) with Claude's readings in section 10, which the ChatGPT reviewer
accepted (all ten) at `18950d7`. v0.4 differs from v0.3
(`exchange/Claude_Reporting_Numbers_Worksheets_Addition_v0_3_20261129.md`) only in this heading and in the
reviewer's clarification of reading 7, written into it.
**Applies to:** RAT-74, A8.3 and A10; implementation slices S3 (the inventory) and S4 (the workbook).

## 1. Purpose

Provide readily human-readable worksheets showing, for each method variant, the actual numbers drawn, the
corresponding forecast numbers, the prize division achieved and the next draw's forecast numbers.

These worksheets complement the statistical ranking reports and permit direct visual examination of method
performance.

They are presentation outputs only and have no influence on forecasting, scoring, rankings or scientific
calculations.

## 2. Worksheets

Add the following game-specific worksheet types to the existing reporting workbook component:

- Powerball Numbers
- OZLOTTO Numbers

Since the existing design produces one workbook per game and draw endpoint, include the worksheet appropriate to
that game's workbook.

Retain the existing Rankings, Legends and Fair reference worksheets unchanged in purpose.

## 3. Powerball Numbers worksheet

### Heading row 1

Bold.

Include the identifying text:

    POWERBALL Current Draw: xxxx    POWERBALL Next Draw: xxxx

The current draw is the workbook's draw endpoint T. The next draw is T+1.

Also include centred, merged heading cells:

- Above the Actual numbers and Actual PB columns: current draw number T.
- Above the Forecast numbers and Forecast PB columns: current draw number T.
- Above the Division column: the word "Won".
- Above the Next numbers and Next PB columns: next draw number T+1.

The identifying text and group headings should be arranged within the two-heading-row layout without
overlapping.

### Heading row 2

Bold, wrapped, short descriptive column headings.

Use headings such as Actual 1 through Actual 7, Actual PB, Forecast 1 through Forecast 7, Forecast PB, Division,
Next 1 through Next 7 and Next PB.

### Columns, in order

| Column or group | Contents |
|---|---|
| Separator | Blank column |
| Method ID | Unambiguous method and variant identity |
| Method name | Title from the method's existing declaration |
| Readout | TOP or WORST |
| Separator | Blank column |
| Actual numbers | Seven individual numeric columns, in recorded drawn order |
| Actual PB | Actual Powerball |
| Separator | Blank column |
| Forecast numbers | Seven individual numeric columns, in stored readout order |
| Forecast PB | Forecast Powerball |
| Separator | Blank column |
| Division | Prize division achieved by the current forecast; row 1 heading "Won", row 2 heading "Division" |
| Separator | Blank column |
| Next numbers | Seven individual numeric columns, in stored readout order |
| Next PB | Forecast Powerball for the next draw |
| Separator | Blank column |
| Current status | Forecast availability and before/after-result-on-file provenance |
| Next status | Forecast availability and before/after-result-on-file provenance |

Repeat the actual drawn numbers on every row, deliberately, for ease of human comparison.

## 4. OZLOTTO Numbers worksheet

### Heading row 1

Bold.

Include the identifying text:

    OZLOTTO Current Draw: xxxx    OZLOTTO Next Draw: xxxx

Also include centred, merged heading cells:

- Above the Actual numbers and Actual supplementary columns: current draw number T.
- Above the Forecast numbers: current draw number T.
- Above the Division column: the word "Won".
- Above the Next numbers: next draw number T+1.

Use the same layout principles as the Powerball worksheet.

### Heading row 2

Bold, wrapped, short descriptive column headings.

Use headings such as Actual 1 through Actual 7, Supp 1 through Supp 3, Forecast 1 through Forecast 7, Division
and Next 1 through Next 7.

### Columns, in order

| Column or group | Contents |
|---|---|
| Separator | Blank column |
| Method ID | Unambiguous method and variant identity |
| Method name | Title from the method's existing declaration |
| Readout | TOP or WORST |
| Separator | Blank column |
| Actual numbers | Seven individual numeric columns, in recorded drawn order |
| Actual supplementaries | Three individual numeric columns, in recorded source order |
| Separator | Blank column |
| Forecast numbers | Seven individual numeric columns, in stored readout order |
| Separator | Blank column |
| Division | Prize division achieved by the current forecast; row 1 heading "Won", row 2 heading "Division" |
| Separator | Blank column |
| Next numbers | Seven individual numeric columns, in stored readout order |
| Separator | Blank column |
| Current status | Forecast availability and before/after-result-on-file provenance |
| Next status | Forecast availability and before/after-result-on-file provenance |

No forecast of supplementary numbers is introduced.

Repeat the actual drawn numbers and supplementaries on every row.

## 5. Common presentation rules

- One row per method variant and readout, in stable method identity order, TOP immediately before WORST.
- Automatically size columns to their contents, with sensible widths for numeric columns and wrapped long
  titles.
- Freeze both heading rows and the method identification columns.
- Visually distinguish actual numbers, current forecasts and next forecasts.
- Use subtle background colours to distinguish the three number groups, with stronger match highlighting where
  applicable.
- Highlight matching current forecast numbers using a light green background with readable contrasting text.
- For Powerball, highlight a main number only when it matches an actual main number. Highlight the forecast
  Powerball only when it matches the actual Powerball. Do not count cross-barrel matches.
- For Oz Lotto, use light green for main-number matches and light blue for supplementary-number matches.
- Match highlighting is required for both TOP and WORST.
- Highlight matches wherever they occur within the applicable set of actual numbers, not merely when the numbers
  occupy corresponding column positions.
- Do not highlight next-draw predictions against later outcomes, including in historical workbooks.
- Numbers are Excel numeric values, not strings.
- Division 0 means a scored forecast won no prize. An unavailable score is not zero.
- Include a short key explaining the headings, colours, highlighting, readout order and unavailable values.
- Preserve the owner's two-heading-row layout, with the draw numbers immediately above their corresponding number
  groups and "Won" immediately above "Division".

The stored TOP order is best first and WORST order is worst first. Neither is represented as a prediction of the
physical sequence in which the balls will be drawn.

## 6. Sources and scientific integrity

Use the accepted results, existing method declarations, stored forecasts and stored scores.

Actual numbers must retain their order in the accepted results file. Do not obtain that order from the scoring
representation, which sorts the main numbers.

Use the stored TOP and WORST sequences directly, without sorting them numerically or recalculating a method's
ranking.

Read the current draw's prize division from its stored score; do not score it again.

The match highlighting is a visual comparison only. It does not create or modify a scientific score or prize
classification.

If a forecast is unavailable, insufficient history applies, a method is retired, or a score has not been made,
leave unavailable number or score cells empty and explain the reason in the status column.

Never fabricate forecasts or substitute forecasts belonging to another target draw.

For historical workbooks, the next draw means T+1, not the latest future draw in the tree. Its forecast may have
been made retrospectively; the provenance must be clear.

## 7. Currency and implementation

Implement within S4 using the existing XlsxWriter reporting component.

Reuse the existing read-only input checks, workbook-writing functions, settings, inventory and failure-handling
mechanisms.

The number comparison worksheet depends on both the forecast for T and the forecast for T+1. Consequently, a
newly available, removed or changed forecast for T+1 may make the workbook through T stale.

This is a narrow addition to the existing workbook currency rule. It does not invalidate the statistical text or
CSV rankings through T merely because a later forecast changed.

The existing workbook retention rules apply. Do not create additional workbook files, commands, settings,
scientific records, caches or administrative mechanisms.

## 8. Tests

Extend the existing S4 workbook tests on invented data to verify:

- Both game-specific worksheet layouts.
- Two bold heading rows, correct draw-number group headings and the "Won" / "Division" heading.
- Recorded drawn order and stored forecast order.
- TOP and WORST rows.
- Powerball and supplementary columns as applicable.
- Correct stored prize division.
- Current and next target selection.
- Missing forecasts, missing scores and retirement.
- Appropriate workbook regeneration when its T+1 forecast changes.
- Numeric cell types and correct match highlighting, including matches in different column positions,
  cross-barrel non-matches in Powerball and the distinction between main and supplementary matches in Oz Lotto.
- No highlighting of next-draw forecasts against later outcomes.

No additional dependency or scientific-engine change is required.

## 9. Implementation timing

Include in phase 1, slice S4, subject to agreement and owner ratification.

Claude should consider this addition during S3's inventory implementation so that the narrow T+1 workbook
currency requirement is accommodated simply.

Update the relevant workbook legends and the S5 operations manual.

All existing RAT-74 requirements remain in force except for this narrow supplementary workbook addition.

Maintain maximum scientific rigour with minimum software administrative overhead.

## 10. Claude's agreement and readings (v0.3)

Claude agrees sections 1 to 9. The stored records hold everything the worksheets need, so nothing new is stored
and no engine file changes. These readings say how the build follows them; each is for the reviewer and the owner
to confirm or correct.

1. **Which rows.** The tracks of the workbook's Rankings sheet (every variant with a target at or before T,
   retired variants included), and every variant whose first target is T+1, in the same method identity order as
   the Rankings sheet, TOP immediately before WORST.
2. **The actual numbers** are read by the reporting part from the accepted results file as it holds them
   (`Drawn_1` to `Drawn_7`, then `Powerball` or `Supp_1` to `Supp_3`), in that order, through the same read-only
   input checks as now. The scoring representation is not used: it sorts the main numbers (and Oz Lotto's
   supplementaries) and does not keep the supplementaries. "Recorded drawn order" means the order the file holds;
   the program can know nothing beyond that. No date is shown; draws are named by their numbers only.
3. **The forecast numbers** are the stored `top` and `worst` of each barrel of the variant's forecast line for the
   target, as stored: TOP best first, WORST worst first (the readout stores WORST as the ranking read from its
   worst end). Powerball's PB barrel holds one number for each readout.
4. **The division** is the stored score's division for that readout (`divisions` `top` or `worst`): 0 is a
   scored forecast with no prize; the cell is empty when there is no score.
5. **The status words** come from stored facts only, one cell each for T and for T+1: made before the result was
   on file; made after the result was on file (retrospective); no forecast: too little history; no forecast:
   method failed; forecast not scored; retired from draw R; first target is draw F; not yet made (the forecast
   for T+1 that has not yet been made).
6. **The highlighting** is written as fixed cell formats chosen by the program, not as Excel conditional
   formatting: no formula is involved (A8.3), and the tests read the formats back by plain ZIP and XML without
   Excel. Only forecast cells for T are highlighted; actual cells and next-draw cells keep their group's shade.
7. **Currency, built in S3 inside the existing inventory** (code plan v0.2 section 6; the owner's clarification, 29
   November 2026: the simplest approach within the existing mechanism, no separate machinery, no premature S4 work).
   The inventory already notes each list's length and finds the earliest draw among added lines; the one addition is
   a second threshold in that same check. Text and CSV through T are stale when a changed or added line is for a
   draw at or before T, as now. A workbook through T is also stale when a forecast line for draw T+1 is added or
   changed. S3 builds and tests that check; S4 builds the worksheet that it serves. A score for T+1 does not make it
   stale, since nothing of T+1's result is shown. A retirement, or a new variant first targeting T+1, already makes
   every report stale by the existing check. Text and CSV currency is unchanged. In ordinary running the job
   forecasts T+1 before it reports, so the latest workbook is made with the forecast for T+1 in place. The
   reviewer's clarification (RAT-80): the dependency on T+1 covers a forecast for T+1 added, changed or removed, and
   a change to its displayed provenance (made before or after the result was on file), not only its numbers. An
   added line for T+1 is caught by the threshold above; a removed or changed line already makes every report held
   stale by the existing check (the first bytes of a list no longer hash to what was noted), as do a retirement and
   any change of methods. No further inventory machinery.
8. **Placement.** The identifying text is in row 1 over the method identification columns (merged and wrapped if
   it does not fit on one line); each group heading is merged over its group. The key is below the rows, so that
   the frozen panes stay small, and the same key is in the Legends sheet.
9. **Widths.** XlsxWriter's own estimate of column widths (no Excel needed), with a fixed narrow width for number
   columns and a fixed width with wrapping for the method name.
10. **One test beyond section 8:** with the worksheet added, the text reports, the CSV and the Rankings sheet are
    unchanged.
