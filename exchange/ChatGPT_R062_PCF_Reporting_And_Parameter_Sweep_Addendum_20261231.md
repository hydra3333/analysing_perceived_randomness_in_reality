# R-062-REPORT | PCF reporting and configurable experiments

31 December 2026. Owner discussion with reviewer, chat 29. Specification input for when PCF resumes.
No implementation, change to the initial experiment, or run authorised. Both PRODs come first.

Read with [reviewer turn 15, section 7](ChatGPT_R062_PCF_R063_One_Lottery_Joint_Turn_15_20261229.md),
[turn 17](ChatGPT_R062_R063_Closing_Joint_Turn_17_20261229.md) and the
[parameter sweep note](ChatGPT_PCF_Future_Parameter_Sweep_20261229.md). Turns 16-17 and later owner decisions
govern where they supersede earlier proposals. See OWNER_REMINDERS.md R-062 and decision log 1583 and 1626.
Turn 15 already included divisions and points where defined. This adds how the owner wants to explore them.

## 1. Owner's direction | Two complementary rankings

For each game show TOP and WORST together, with either selectable. Keep controls clearly identified.
Rank both complete configurations and the values of the parameters (the owner's FORs).

| Display level | Default shown within each parent |
|---|---|
| First parameter | All values, ranked |
| Second parameter | Top 5 |
| Third and each deeper parameter | Top 2 |
| Separate overall table | Top 100 complete combinations from the full selection |

Calculate parent figures from ALL qualifying underlying configurations before display limits.
A radius in sixth place may contain the best combination in the experiment. It must still appear
in the overall table if it qualifies. A configuration hidden in one branch never disappears from SQL.

Let the owner reorder the hierarchy independently of execution order. For example, start with vector
technique, then radius, then weighting, or start with weighting, then radius, then vector technique.
Allow a flat ranking of any variable by putting it first. Make the limits adjustable. Collapse branches
initially. Show the order, filters, eligible counts and numbers hidden. Preserve valid start/vector
pairings. An impossible pairing is different from a missing result.

Offer both tables by each of the following criteria.

- Weighted division points, then main hits.
- Main hits, then weighted division points.
- Wins in a chosen prize division, with the full breakdown visible.
- Performance relative to chance, with the comparison and its units shown.

For a fair comparison show counts of settings, targets and seeds contributing. Prefer means over comparable
settings for group rankings. Raw totals favour larger groups. Show the denominator of any rate.
Compare like with like where parameter combinations differ in coverage. Flag incomplete comparisons.
Declare the tie rule and treatment at display boundaries. Keep true ties visible.

## 2. What each result means

- Distinguish ranking numbers by capture frequency within a prediction from ranking recipes by performance.
- Keep the setting result pooled across the five recorded seeds. Combine capture counts per target first,
  form the predicted seven and score it once. Averaging five seed scores answers a different question.
- Show individual seed results separately, including the luckiest setting/seed pairs and full recipes.
  Seed can be a reporting level in that view. Do not mix pooled and individual rows in one denominator.
- Show the 200 targets and the last 100 within them. Respect the Powerball second-look reserve.
  Keep per-draw results, cumulative hits and points, repeats and newcomers, stability and relevant controls.
- Show division counts in AV's compact form, e.g. 3x1 5x2 6x12, with a points legend.
  Distinguish capture frequency weighting from prize scoring. A division is a simulated result, never cash.
  Proposed for decision in design: reuse AV weights and explicitly label Powerball assumed matched wherever
  used. Explain unreachable divisions and treatment of Oz Lotto supplementaries. Never use outcomes as inputs.
- Show chance expectations for the same game, targets and scoring assumptions. A raw difference from
  expectation is descriptive. Related settings and seeds are not independent trials. Label the luckiest
  of how many searched. Assess a selected winner against chance only with the selection itself accounted for.
- Preserve the agreed paired weighting ON/OFF comparison. Keep the unscored next prediction separate if made.

## 3. Flexible exploration without losing history

Allow one or more valid values per experimental parameter. The owner may temporarily run just one radius,
then restore others without code changes. Retain earlier evidence and full settings. Show fixed values in
the recipe even if omitted from the tree. This feature does not reduce the agreed initial grid or seed set.

Regenerate reports from the companion databases without resimulating. Vary the order, limits, criteria,
parameter filters, available draw ranges, seed view, TOP/WORST and controls. Indicate missing coverage if
a setting has never run or was temporarily omitted. Changing a filter cannot create new simulations.
Distinguish later exploratory choices from the original experiment and later genuine forward evidence.

Proposed presentation for design: self-contained HTML with expandable groups, text summaries and complete
SQL views. Prefer interactive reordering where practical. Regeneration with a different order must work
even if browser limits rule out doing it live. Keep the page small by using summaries for rankings.
Consider two-variable colour tables, median, spread, extremes, consistency and overlap of predictions.
Keep R-063 reuse possible. No general framework required. Exact settings syntax remains open.

## 4. Fit into the seven steps

1. Carry this paper into the consolidated specification alongside the five prototype corrections.
2. Draft tables, views, crow's-foot ERD and reporting examples together. Agree scoring, grouping,
   treatment of ties and chance measures before assessing results.
3. In the disposable PC trial, time corrected NumPy first, full evidence storage, indexes, retrieval
   and representative rankings. Try a one-target catch-up with earlier evidence unchanged. Assess
   compilation only if needed. Separate owner GO.
4. Use measurements to advise the owner on technology.
5. Complete the design and compact field report for every table, view and field. Include a worked SQL
   example tracing all seven flights of a simulated predicted draw, including misses, occupied circles,
   catches and relaunches. Retain ALL evidence, including ANY, regardless of display limits.
6. Review and owner ratification.
7. Build, test and trial. Generate and check documentation against definitions at every change.
   Verify on invented data that changing display depth leaves parent scores and the global Top 100
   unchanged, and reordering alone preserves the same eligible set. Check both against direct SQL.
