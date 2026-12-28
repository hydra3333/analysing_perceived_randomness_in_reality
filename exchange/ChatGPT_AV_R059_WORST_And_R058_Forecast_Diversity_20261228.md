# AV | R-059 and R-058 | Parked questions for joint turns | 28 December 2026

Addendum to exchange/OWNER_REMINDERS.md, requested by the owner before the first REAL results
were received by this reviewer. Ideas for discussion only. No investigation started, no approved
criteria, no change to the first test. Revisit with the owner and Claude after the first REAL
results. Understand R-059 before any follow-on AV method development.

## R-059. Why might WORST fill so many of the first 50 places?

The owner's lead: does assigning seven numbers to averaged goals constrain TOP so much that
different matrices, pairings and other settings repeatedly produce much the same forecast?
Could WORST be freer to vary? Would the difference really suffice to explain the scale seen?
Keep the opposite possibility open too. A tight group of similar WORST selections might rise
together in a history that happens to favour them. Both groups might move as blocs. Equal
marginal chances alone imply neither symmetrical rankings nor independent entries.

In invented Powerball history 1 the discussion concerned 46 of 50 by hits and 48 by points
for each WORST rule against TOP separately. Treat as the observation prompting the question,
not a new test. Each selection still contains seven numbers. Greater freedom across settings
cannot by itself increase expected hits against a fresh independent uniform draw.

## Six measurements to consider without looking at success first

Within each game and target draw, compare TOP, WORST cost and WORST density separately.

| Measurement | What to look for |
|---|---|
| Distinct unordered sevens | Count unique selections, how many settings share each and the largest repeated groups. |
| Average pairwise overlap | How many numbers two settings share on the same draw. Compare within each rule and across rules. |
| Full overlap distribution | Frequencies from 0 to 7 shared numbers. Separate identical and nearly identical sevens from a modest overall average. |
| Individual number selection frequencies | Which labels recur across settings on a draw and persist across draws? Relate them to matrix positions. |
| Effective diversity | How many distinct behaviours do the settings represent over time? Consider persistent clusters and their sizes, without treating any estimate as a literal count of independent trials. |
| Variation by parameter | Compare settings differing in one factor at a time. Check interactions between matrix shape, pairing, arrow count and edge handling. |

Separate a setting's own disjoint TOP/WORST pair from comparisons between different settings.
Track which settings stay alike across draws. Two groups with identical average overlap may
have very different clusters. Compare the same target draws, never pool the games.

## Other promising leads and alternative explanations

- Independently trace a sample from selected numbers to matches, divisions, points, database
  rows, SQL totals and displayed ranks. Check labels, joins, duplicate rows, ties and cuts.
  Check assumed Powerball match and Oz supplementary scoring. Do not assume a fault or rule it out.
- Trace geometry from raw arrows and goals through rounding, boundaries, collisions and final
  assignment. Compare centre, edges, corners, empty cells, matrix orientation and numbering.
  Check tie resolution and repeated goals. Distinguish a preference for a position from one
  for a number. Check which intermediate facts are stored before assuming a query can recover them.
- Compare correlations of draw-level hits and points within and between groups. Check whether
  shared inputs and persistent overlap translate into shared fortunes. Are a few large point
  awards, particular draws or a near-tie around rank 50 moving whole groups at once?
- Compare score gaps as well as places. Inspect both tails and whether TOP sometimes dominates
  just as strongly. Distinguish an extreme leader, many leading places, and a setting repeatedly
  beating its own TOP. These answer different questions.
- For the chance frequency question compare TOP with each WORST rule separately. The combined
  list has two WORST entries per TOP and the two rules may give the same seven. Preserve entries
  in the official ranking. For diagnosis only, ask how much repeated selections and ties matter.
- If later agreed, compare many distinct fair histories at matched lengths, including the
  occupancy of the first 50 and overlap of leaders across rules. Keep each history as a unit,
  not 50 independent trials. Repeating the same history number gives no new evidence. Existing
  marginal chance files cannot recover whole rankings. Consider retaining only needed summaries.
  No new simulation requested. Distinguish exploratory comparisons from the fixed primary test.

## Separate candidate for prioritisation: does geometry make forecasts rise and fall together?

Owner request, 28 December. Preserve this as its own question within R-059. The first useful
product could be a few counts and pictures. No technique, order of work or new run is agreed.

### From a single draw to the whole history

- With SQL, count for each target and label how many settings select it. Include zeros.
  Show TOP, WORST cost and WORST density side by side. Show counts and shares of settings.
  Hypothetical Powerball example: if 400 of 500 TOP sevens contain 18, drawing 18 awards
  400 hits at once. A label appearing in 20 awards only 20. This says nothing about which
  label is more likely to be drawn. Repeat across targets to see whether preferences persist
  or rotate. Keep the original per-draw variation visible alongside the averages.
- A simple accounting check: the sum of those counts over the seven actual main numbers is
  exactly the group's total main hits on that draw. Compare this with stored scores. Subtract
  TOP counts from WORST counts by label to see which labels drove each swing. Track cumulative
  gaps by draw number. Ask whether a leader is unusually strong, its rival unusually weak, or
  both. Points require ticket-level scoring, including the game's own division rules.
- Compare the concentration and overlap of selections BEFORE introducing outcomes. Then ask
  whether concentrated selections predict larger shared swings, and whether these swings
  explain a crowded upper tail or only a shift of the whole group. Examine both directions.

### Pictures to request if useful

For each actual matrix layout, show aligned heatmaps of (1) goal locations before assignment,
(2) final TOP selections, (3) WORST cost, (4) WORST density, (5) actual main draws and
(6) signed TOP minus WORST selection shares for each rule. Mark empty cells separately.
Use comparable scales and denominators. Count actual draws once per target within a layout.
Distinguish continuous or out-of-bounds goals from occupied boxes. Check what can be recovered
from the DB before proposing new logging. Look for centre, edge and corner preferences, and
whether labels moving between those regions in other shapes also change their selection rates.
Compare like settings across shapes, pairing, arrow count and boundary rules. A pattern that
follows the label rather than the position would point elsewhere. Compare different invented
histories as well as the real one. A picture alone cannot establish cause.

### Optional deeper tools, only if a question remains

| Tool | Question |
|---|---|
| Correlation matrices | Which settings share hits or points and which tend to move oppositely? |
| Clustering | Do groups with similar seven-number selections also share fortunes? |
| Principal components | Do a few common directions account for most variation across settings? |
| Effective dimensionality | How much independent variation is there despite hundreds of settings? |
| Permutation comparisons | Does the pattern persist under a justified rearrangement? State what is preserved and regenerate dependent forecasts if needed. |
| Monte Carlo comparisons | How often do joint swings and extreme rankings occur over whole fair histories? |

Before proposing any method, explain in plain English the question, why the calculation answers
it, assumptions, interpretation and limits. Prefer SQL counts first and Python where helpful.
Consider the same evidence for R-058. Identical scores alone do not imply equivalent forecasts.

### Evidence to reconcile before requesting further work

See entries 1532-1533 and exchange/CLAUDE_WEB_TOOLS/av_step_1/ including worst_share.py and
worst_share_first_twelve_output.txt at 4ac068bd. Claude's early invented comparisons inform
the question, without establishing the geometric cause. History 5 reversed Powerball's
dominance while Oz Lotto remained strongly WORST. These examples overlap the first twelve.
The script compares cost with TOP and apportions tied places fractionally. Its rounded shares
can differ from the HTML's first 50 ordered rows and from including everyone tied. State which
quantity is being compared. Do not count these as independent replications of the same history.

## R-058. What can safely be simplified?

Use the same diversity evidence to ask whether settings are redundant. Separate mathematical
equivalence, identical historical forecasts, approximate overlap and merely similar totals.
A rare disagreement may matter. Keep original results intact. The first 50 is a reporting
choice, not a shortlist. No elimination rule, target number or method selection agreed.
