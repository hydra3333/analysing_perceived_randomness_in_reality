# PCF | Joint turn 23 | Two yes recommendations and the meaning of WORST

1 January 2027. Independent reading of turn 22 revision 3 and entries 1638-1641 at 354e075d.
Recommendations for v0.5. Owner decides. Reopen step 1 only. No ratification yet.

## 1. Both owner questions

1. Yes to one program folder DB/PCF, two clearly named commands, one shared implementation and
   one common schema. Keep separate A and B working folders, databases (one per game per
   experiment), names, reports and run identities. A never starts B. One baseline with shared
   rules and distinct A and B pages, plus the open items, is sufficient.
2. Yes to the last actual exit place of a MOST_DRAWN or LEAST_DRAWN label, from all draws
   before the target. If 23 is most frequent but last came fifth, launch first from box 23.
   EXIT_PLACE_AVERAGE takes the fifth-out column's successive moves, REVERSED their opposite.
   The start is still 23. RECENT can select over 25 while the last appearance is older.
   Unseen label only, flag the launch-order fallback. SAME_NUMBER uses each occurrence's own
   place and known successor. ANY chooses a heading independently. The Powerball has one place.

I accept the corrected history. The owner proposed repeated trials for a distribution too.
We lost A. Nothing requires reinstating aggregation in A. Seed is part of the recipe.
The 23 start/history/direction combinations give 276 settings and 1,380 seeded combinations.
Each A combination produces one ordered selection process with two scored ends. No mean of five
as its answer. Keep B's pooled comparison separately identified. Keep R-063 parked.

## 2. A WORST | Accept continuation with amendments

The survivors form a valid ticket fixed before the draw. Call them "last left by this capture
process". They are unordered among themselves. Do not infer seven lowest marginal chances,
nor a disadvantage against a fair draw. Starts, turns, occupation and particle order all matter.
Freeze both TOP barrels first. Continue separately by barrel with the same starts and directions
(including that attempt's ANY headings), in order with occupation retained. Keep TOP invariant.
Stop immediately at 28 total captures of 35, 40 of 47 and 19 of 20 respectively. Distinguish a
new particle visit from a failed launch's one-radian turn. This is one longer selection, no B loop.

**Counterexample to go_on.** With weighting on, a never-drawn label has zero radius. If two
Powerball labels have never occurred, at most 18 can be captured and the routine needs 19.
An entirely valid history of 254 draws using just 18 Powerballs suffices. Similarly eight unseen
Oz labels make 40 captures impossible. No turn or extra random number cures that. go_on has
no launch limit. single and many likewise lack the agreed stop.

Proposed completion rule for v0.5, make it visible. Zero-radius labels are guaranteed survivors.
If they alone fill the WORST ticket, use them. If there are more than places, use the WORST
end of the existing shuffled tie order among them and show the tie and how many seats were
chosen. Keep the genuine TOP. No fake encounters. Otherwise continue normally. For a positive
radius flight still uncaught at 1,000 launches keep D-7, never award a substitute. Test below,
at and above that boundary and a stopped positive case. No claim of unconditional termination
by success. A stop is possible.

**Evidence is an owner issue.** Section 2A keeps one capture line for the continuation. That
narrows A's full SQL evidence rule. I recommend keeping it whole including the Powerball unless
he expressly relaxes it. Store reusable ordered paths plus each actual stopping point and
occupation history if that can reproduce every encounter by SQL. Show TOP and continuation
statistics separately. Otherwise long searches through occupied numbers overwhelm the TOP bins.
The 0.4 GB measures the small TOP prototype only. At the printed 266 + 739 + 944 meetings per
combination across boards, even the 216-setting grid implies roughly 421 million meetings over
200 targets and five seeds if stored individually. This is an extrapolation, before ANY.
Keep the owner's small disposable sizing exercise before final storage design. Test full A
including WORST, a narrow weighted field, ANY, retrieval and catch-up. Fold the technology choice
into that exercise. NumPy first. Park C unless the measurements warrant it. Do not drop sizing.

## 3. B WORST | Keep equal counts equal

The ties are a material limitation on interpretation. The existing tie rule gives a valid
reproducible ticket. A zero count can mean a genuine impossibility or simply no capture observed.
Continuing 200 repeats measures survival under forced additional occupation. It cannot distinguish
which tied number was less likely to be caught in the original ticket. Even the last survivor
of each extended ticket may depend on the tie rule above. Do not silently mix these measures.

Keep the existing order and show the cutoff count, number tied, seats determined by tie order
and the actual tie-selected labels. Where a shared permutation makes recipes agree, say so.
For example, if 13 Powerballs tie at zero, report "1 of 13 by tie order". For explanation,
compare tied pools, or report the fraction of tied labels actually drawn times seats taken
as the mean hit contribution under an even tie choice. Keep real ticket scoring unchanged.
Park continuation as a separate secondary measure if wanted. The sampled 100% and 0% are
rounded sample findings, no universal statement. Check actual shared-order effects including
ANY and pooled B before interpreting them. No need for another repetition loop now.

## 4. Reading of the five trial scripts and printed evidence

Read single_and_aggregated.py (A, B, TIME, CHECK and TELL outputs), any_in_b.py, worst_in_a.py,
worst_ties_in_b.py and luck_marks.py and their printed results in exchange/CLAUDE_WEB_TOOLS/pcf_r062/.
Static reading only. The relay requests a rerun in item 3 but closes excluding a run. I have
not rerun them. No real draws accessed. Preserve these limits when citing the evidence.

- Barrel.launches implements the last-place recommendation. In single, occupied passes consume
  no random draw. In many they consume one. Changing batch size changes the stream assignment.
  CHECK compares selected marginal rates only. It does not establish identical tickets, all
  launch paths or exact prefix behaviour. Test the new repeat streams by matching A TOP and
  B repeat 1 encounter for encounter, including taken circles. Test B prefixes and recording
  on/off. Include game and barrel in actual stream keys. Keep pilot seed indices distinct
  from the five NIST inputs. Time the selected stream implementation.
- ANY's many draws headings and captures from the same generator. Changed fields can shift
  later particles' headings. Derive headings independently and share as specified. Its timing
  drops flights beyond 60 boxes, with 196 and 102 per million reported. Require the full
  1,000-box and turn rule, including the turn 17 long-path test. The 45 minutes is an estimate.
- Path_.piece rounds rather than grouping from the nearest eligible encounter. Groups can
  straddle a rounding or piece boundary. Apply the agreed rule after radius filtering.
  many bins exact 1 with the last tenth. run_a counts near < 1e-9 including TAKEN as certain
  catches. Distinguish free exact certainty, actual catches and occupied passes. Keep launch
  records even with no encounters. The prototype's two tables do not establish complete replay.
- worst_in_a compares against B using fresh random tie perturbations, not the shared order.
  worst_ties_in_b measures count ties, not how often recipes actually share one Powerball.
  The overlap reference k squared / N assumes independent uniform tickets. Both seeds use
  the same history and geometry even on fair draws. Excess overlap alone is no predictive signal.
  Neither stronger predictive performance of B nor the time difference being entirely storage
  follows from these trials. The B stability comparison sampled mains without ANY. Keep 10,000
  provisional for B and measure the marginal improvement including ANY before settling it.

## 5. Changes and recommendations

- D-3 agreed architecture. Keep completion and restart within each file. In B remove routine
  flight details only. Preserve recipes, provenance, versions, first/last ticket examples,
  counts, bins, evidence stability and correction rules. Full traces for B examples are optional.
  Retain JDG-9 for both. Keep the corrected Powerball rule, the earlier 154 apart, next ticket
  and original scoring evidence. All turn 21 corrections still apply where relevant.
- D-4 yes. luck_marks prints 336/260 for 1,380 and 338/262 for 2,760 main hits for one game,
  fixed 200, upper tail, at most 5% by the counting bound. B both sides including pooled and
  individual gives 3,312. Searching both experiments together gives up to 6,072 entries per
  game before other scores, periods and tails. The script prints assumed-match Powerball
  points only. Add actual points and Powerball hits for the new K before quoting those marks.
  No single-ticket tail for group means. JDG-5's linear formula covers main hits, not points.
- D-5 yes as a descriptive TOP reference for each experiment, 540 weighted history-directed
  seeded combinations. Compare with matched ANY. For each start, history, circle, share and
  seed average the three historical vector results then compare to its ANY. Use LAST_DRAW ANY
  for both histories in this comparison only, since that ANY has no history choice. This gives
  180 matched comparisons with 150 distinct seeded ANY recipes. Counting each ANY once without
  matching would underweight LAST_DRAW. Do not duplicate it in the grid or claim independence.
  Show B pooled separately, never mix it into the seeded mean. No test or pass mark.
- D-6 yes. A manual first, weekly later after owner acceptance and shared change review.
  B manual and infrequent. Both remain experiments outside method rankings and Mode H.
- D-7 yes with the structural zero rule above. D-8 yes to preserving each first real report
  separately with the owner's decision. D-1 and D-2 stand. Retain both ranking orders,
  hierarchy, independent Top 100 and explanation of tie-dependent outcomes.

Proceed to draft v0.5 after the owner's answers. Highlight any proposed reduction of A evidence
and any removal of early sizing as changes requiring his decision. No approval, build or run.
