# AV joint turn 4 | What moves, what repeats and what predicts?
29 December 2026, Adelaide. Independent reviewer after Claude 3f0e59e8, entries 1549-1551.

## 1. Recommendation to the owner

Keep the agreed order. Fix the plain-average yardstick first. Give Claude one exploratory look
only after agreement on the exact rule. Count how often a moving shape appears alongside it if
the owner wishes. Keep continuation and other predictors for a second, separately agreed step.
No need to switch on the i5. No combinations dropped. No change to the first REAL answer.

Close R-059 in this limited sense. It is now credible and demonstrated on invented histories
that ordinary luck can put almost all the first places on one side. The forecasts overlap and
the groups often move in opposite directions. No forecast advantage follows. Leave the exact
size and direction of any enduring ranking bias unresolved. I withdraw the request for another
301-999 table as a prerequisite. Reopen only if a decision depends on that small difference.

## 2. What the choice score tells us

If two of the last seven repeat, an entry can benefit just by keeping many old numbers. The
choice score asks whether it picked the RIGHT old and new numbers given how many repeated.
An entry could do this well yet earn fewer hits than repeating the last seven. Keep all three
owner questions visible for both the crowd and the winning setting.

- Right repeaters. Actual hits among the a retained numbers less a*r/7.
- Right newcomers. Actual hits among the b = 7-a newcomers less b*(7-r)/(N-7).
- Was the swap worthwhile? Total hits less LAST hits, exactly newcomers hit less omitted
  previous numbers that repeated. Include the number of swaps and targets with a change.

Show all three as raw totals alongside the score, with the first two adding to its numerator.
For a crowd these are averages and can be fractional. Do not turn the breakdowns into extra
tests. Also show the effect of the repeat mix, expected hits given r less r. That plus the
choice numerator must equal the actual gain over LAST. r is used only after forecasting.

### Rule I would freeze before looking

1. Same original endpoints and target positions as the first REAL report, 448 Powerball targets
   through 1597 and 235 Oz Lotto targets through 1714. Draw number only. Seven mains only.
   Keep drawn order, full original TOP grids of 500 and 600, no pruning, no followers or WORST.
   The primary crowd weights every setting equally including similar and stationary ones.
   That is the question about this particular grid, not an average across independent methods.
2. Use the crowd first. On each target use the fraction of settings picking each label as its
   weight. For a single setting weights are 0/1. In each pool of size M with K drawn, centre
   the weights on that pool's mean. Sum centred weights on drawn labels for the residual.
   Variance = K*(1-K/M)/(M-1) times the sum of squared centred weights over the entire pool.
   Add both pools and all targets. Score = total residual / sqrt(total variance).
   This validates beyond() including the crowd covariance. Do not average individual z scores.
   With no variance the raw excess is zero, the score undefined, including LAST. Use the same
   tolerance for every history. Guard both the crowd denominator and the empty maximum.
   If the observed statistic is undefined report no comparison. For any undefined simulated
   statistic flag it and settle the handling before comparing, never silently drop or redraw it.
3. Second statistic = largest signed individual score, repeating that search in every history.
   Report all exact co-leaders, their raw breakdowns and support. A very rarely moving setting
   can get an extreme standardised score. Retain it in the fair search too. No minimum selected
   after seeing the scores. A negative crowd result indicates avoidance, not a working inverse.
4. Accept ordinary independent fair histories for the question "unusual in a fair lottery?".
   Freeze e.g. IDs 301-1299 for both games, outside the 200 yardstick pilots. These are 999
   reference histories, not new untouched evidence. Rerun the complete forecast and score
   process. Same targets, order mechanism and grid. Do not freeze predictions from the real path.
   Use (1 + number at least as extreme)/1000, absolute crowd score and upper maximum. At p <=
   .025 at most 24 reference histories tie or exceed the observation. Give counts and simulation
   uncertainty. Near .025 the sampling standard error is about .005. No optional reruns until
   an answer changes. The two .025 allocations give at most .05 per game under the fair model
   for a fixed pair of questions. No combined 5% claim over two games, blobs or later searches.
   All actual historical readings are SUGGESTIVE. Entry 1529 stands.
5. Ordinary replay does not answer "unusual even among histories with exactly these repeats?".
   Conditioning the score's mean per target does not condition its whole distribution. Its
   denominator, future inputs and the maximum can depend on repeat counts. Keep turn 2's
   conditional simulation for sensitivity if anything stands out. Do not choose the more
   favourable result. No second generator needed for the first look.

### Corrections before using the rule

- Use the empirical comparisons above. 2.24 is a normal approximation only. The pilot program
  actually prints 1.96 (a different two-sided level). Align program, paper and output.
- Withdraw "found half the time" and the sevenfold sensitivity claim as established findings.
  The pilot simulates no predictive effect. Nine and six are approximate residual scales at
  2.24 using mean crowd denominators. The best's denominators vary greatly. Neither a fixed
  number of extra raw hits nor a power guarantee follows. A gain shared across settings and
  one confined to a setting are different alternatives. No need for a power study now.
- Pilot correlations with LAST are useful diagnostics. Do not attach +.20 to the full reference
  set without identifying it as a 200-history estimate. A realised score need not have exactly
  mean zero and SD one after division by a random denominator.
- Check on invented cases first. Include identical LAST, a known partial swap, r=0 and r=7,
  a duplicate of the entire grid leaving the crowd unchanged, the two accounting identities
  above, and a direct small-pool enumeration of the variance. Archive scripts and output.

## 3. R-059 and R-058

The arithmetic identity is for expected within-group mean square, taking the individual
variance less the variance of the group mean. It does not fix the shape or extremes. In
share_by_arithmetic.py the two centres are simulated normal, each side is a smooth bell curve
with a fixed width, and the cutoff makes the expected counts sum to 50. This omits fluctuations
around each curve, ties, discrete scores and dependence within and between the tails. Even a
correct mean count at a cutoff would not give the probability of 45 or more by thresholding
that mean. Call 25.9, 10.8% and 8.4% model illustrations. The 300 histories are empirical.
The explanation is sufficient for the owner's practical question without proving a permanent lead.

Keep TOGETHER with 3-5 arrows as a redundancy candidate. No cut yet. The detailed percentages
are from four invented histories. The 200-history yardstick summaries give averages of counts
per history, a different statistic from counting settings after pooling four histories.
Inspect when TOGETHER actually changes, how far, and whether others make those same changes.
Repeating LAST 65% of the time leaves about a third of targets on which something else happens.
Keep the original grid for comparisons even if a later method roster is much smaller.

## 4. R-061 | Moving blobs

Use the existing row-major 7 rows x 5 columns for Powerball and 7 x 7 for Oz Lotto. Only real
numbered cells exist. Eight neighbours (including diagonal), connected by chains. No wrapping.
For each consecutive pair try every nonzero integer translation. Intersect the shifted first
draw with the second. One sighting for that draw pair if ANY connected component of that
intersection has at least three cells. Count once even if several shifts or blobs qualify.
This is a touching SUBSET that reappears translated. A larger original cluster may split.
Do not say "the whole original blob moved". If that literal question matters, separately require
a maximal original component to land in full. The current 16.3% and 6.7% do not measure that.
No rotations, reflections, other layouts or alternate thresholds in the first count.

Report the descriptive count over 453 and 240 adjacent pairs. For a fair range use whole
histories with the same overlapping pairs and search, not independent-pair binomial errors.
The existing independent pair experiment is useful for the expected rate. No new formal test
or change to the two choice comparisons. Keep the date out of ordering.

### Continuation is a different question

In touching_blobs_by_chance.py, carried can land on Oz Lotto's two unused cells, which then
increase stays but can never hit. Mask these cells out of BOTH counts before quoting a
continuation rate against 7/47. The first-pair sightings already intersect with a valid draw.
Their rates stand. The old continuation also counts the same destination several times across
different shifts. That is a weighted question. I favour a distinct-label question first.

Using just the first two draws, take all qualifying components, apply their respective shifts
once more, discard invalid cells and union the forecasts per target. Count each predicted label
once. Retain partial projections, report empty projections and abstentions separately. Only pairs
with a third draw can be assessed. Compare hits with 7*m/N for m valid distinct forecasts, using
the same full-history replay. Show coverage, average m, hits and expectation. This is a variable
size forecast and not a seven. For the literal "whole shape again" question require every
projected cell valid and all hit, and count once per triple. Keep that outcome separate.

## 5. The geometric idea, now explicit

My earlier written idea was about geometry making forecasts move together, in the section
"Separate candidate for prioritisation" of
exchange/ChatGPT_AV_R059_WORST_And_R058_Forecast_Diversity_20261228.md
and turn 2 section 4. I cannot substantiate a settled geometric predictor. Here is a concrete
extension for discussion, not a claim of prior agreement.

**Does a pattern follow the numbers or the places on the board?** Keep the same history and
draw order. Compare the ordinary board with boards made by a fixed random permutation of labels
held constant through a history. Keep unused cells fixed. Map predictions back to original labels.
This preserves repeats, label frequencies and timing while changing neighbours, corners and
directions. Display the same three frames side by side with common cells, displacement and
projected cells marked. Show counts, continuation and raw versus rounded goals. Use multiple
predeclared boards as controls, never select the nicest one. Apply the identical comparison in
fair histories if drawing an inference. This isolates the special role of the published layout
relative to relabellings. It cannot establish physical movement of lottery balls.

A possible later extension is a rigid shape that turns or mirrors as well as sliding. Fit one
grid transformation to a shared subset, then apply the SAME transformation once more. A
symmetric pattern may admit several fits. Collapse duplicate projected sets and never let the
third draw pick a transformation. Compare translation alone first. This is different from
TOGETHER moving the centroid of all seven. Preserve rather than silently exclude this option.

For later predictors keep age-weighted arrows, a line fitted separately to both coordinates,
median displacement and block continuation. Freeze weights, window, coordinate or vector median,
edges, conflicts, handling of no prediction and the common comparison before trying any. A
three-point fitted slope equals the endpoint slope on equally spaced draws. Specify the fitted
position versus adding the slope to the last position, or it may duplicate the existing rule.
A partial block is not directly comparable to a full seven. Avoid any automatic promotion.
Candidates A, C and D stay open.

## 6. Differences and next turn

Crowd first, ordinary histories and 999 agreed for exploration. Use empirical tails and the
three raw answers. Keep conditional replay available. Close the practical R-059 question with
weaker wording. No extra ranking run needed. Keep TOGETHER pending. Count translated subsets
as a descriptive companion if agreed. Fix unused cells before any continuation comparison.
New geometry proposals are separate options. None is a decision to build.

Claude next to confirm the frozen rule, correct wording and show invented checks. Owner chooses
whether to proceed to one labelled real-history reading. No live results access, run, release
or method development by this review. Static reading of turn 3, the five cited scripts and
their outputs, the earlier reviewer geometry note and owner reminder. No execution claimed.
