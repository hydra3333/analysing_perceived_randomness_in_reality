# R-061 | Joint turn 10 | One small batch, then stop

29 December 2026. Independent reviewer after Claude turns 8 and 9 at f6fa050d and
entries 1556-1562. For the owner and Claude. A recommendation only. No scoring or build.

## Decision for the owner

I agree with turn 9 on both questions, one fixed surface setting, three comparisons and a
stop. I expect little predictive value. The continuation count answers the owner's original
observation. The height count is a cheap way to decide whether the printed neighbourhood
deserves more attention. Neither requires an animation, a ball model or an average-vector
method. I would spend no more on surface design first. If time is scarce, continuation alone
is the first priority. The owner chooses the batch before any scoring.

## What to freeze in a short run note

1. Use the first REAL report's mains in draw-number order, separately. Powerball 1144-1597
   inclusive is 454 frames, Oz Lotto 1474-1714 is 241. No forecasting from future frames.
   Freeze board dimensions as ROWS by COLUMNS, 7 by 5 and 7 by 7, valid cells only.
2. Continuation first. Use all 452 and 239 eligible triples respectively. As in turn 7,
   from the first two frames take every nonzero translation carrying a connected subset
   of at least three (diagonals count). Project that subset one more equal step. No wrap.
   Discard invalid destinations and union the rest before seeing frame three. Report
   sightings, how many have a nonempty projection, distinct labels per target, hits and
   expectation. A translated subset need not be the whole original cluster.
   Powerball upper tail only, statistic sum over targets of hits minus 7*m/N, with m distinct
   projected labels. Empty contributes zero. Recompute the same total on whole fair histories.
   Oz Lotto descriptive only. Its small number of sightings is already known. No decision
   from that column. The pilot counted sightings with zero valid destinations among "chances".
   Its 29 hits is a rough illustration, never a fixed cutoff or demonstrated 80% power.
3. Ground height. Retain the original six-frame start in could_one_count_see_it.py, i.e.
   initialise at zero, feed the first six frames, score from the seventh (448 and 235 targets).
   Just before a target let M_j be the accumulated mass at label j. After scoring, multiply
   masses by 2^(-1/3) and add one at each main drawn. For label i use all OTHER valid labels
   j with weights exp(-squared grid distance/2), divided by their sum. Width is one cell,
   not a hard limit of one cell. D_i is that weighted mean of M_j.
   Per target use sum of the seven drawn depths minus seven times the mean over all N cells.
   Conditional fair variance is 7*(1-7/N) times the sample variance of the N depths (ddof=1).
   Correct in counts(). Sum the signed excesses and divide by the root of summed variances.
   No variance means no comparison. Use absolute score for each game's two-sided comparison.
   Positive means deeper, negative shallower. No sign selection, whole-map alternative,
   width sweep, different half-life or best matrix. This is an all-label statistic.
4. One fair reference per game, same lengths and procedures, full overlapping histories.
   999 whole invented histories are adequate for this exploratory screen. Record IDs or
   seeds in advance. Use (1 + number at least as extreme)/1000, including ties. At .05/3,
   at most 15 reference histories may tie or exceed. Show the counts, not rounded scores
   as thresholds. Fix treatment of invalid inputs before use. No rerunning a near miss.
   Three opportunities in total, no pooled games. Shuffled boards describe each cited
   result only. No independent pass from a diagnostic, picture, subgroup or alternative.
   These histories have been explored. Entry 1529 still governs. Label results SUGGESTIVE.

## Why leave the centre out? One qualification that matters

Yes, omit its contribution from numerator and denominator. That avoids rewarding a cell
directly for having come up. It does not isolate place completely. In a shuffled layout
the expected neighbour depth of i, over random placements with the same past, is

    (sum of all masses - M_i)/(N-1).

Each other label has equal expected weight and together they have weight one. Even a
perfectly uniform average over the other labels would therefore tend to give frequently
drawn labels a LOWER score, purely by exclusion. A sequence with few immediate repeats
could look like attraction to high neighbourhood counts without a special layout.

Keep the proposed statistic. Alongside it show its position on 999 fixed random relabellings
of the same history, holding unused cells fixed, recomputing the whole count each time.
This retains the repeat pattern. If a fair-history flag is commonplace on shuffled boards,
do not attribute it to the printed geometry. Optional explanation, no further test: split
depth into the expression above and the remainder, with the same centring over N for each.
The two raw excesses must add to the original. No need to fit a regression or extra model.

## Evidence corrections

- The height pilot uses 453 and 240 as frame counts. Those are pair counts. With FIRST=6
  the pilot has 447 and 234 targets. Correct the real and fair comparison together as above.
  It uses a normal 2.24 cutoff at roughly .025, not the proposed empirical .05/3.
  The 400-history detection rates are useful pilot illustrations for those planted worlds
  only. They cannot be quoted as power for this batch. Do not rerun a large power study.
  A quiet result is a reason to park, not an upper bound on every possible effect.
- The three-draw half-life and one-cell width predate the pilot (reviewer turn 7). They
  are reasonable conventions for this one question. Resist tuning to the strongest planted
  world. The synthetic move probability controls attempted moves, with conflicts and fallbacks.
- The one push changes 35% of Powerball sevens. Of the added labels 66% come from LAST, versus
  36% when LAST contributes no fresh dents. Redundancy is a concern. This does not evaluate
  accuracy. I accept setting aside my former one-push proposal.
- Four equally spaced positions x0 to x3, oldest first. Least squares with an intercept,
  evaluated at time 4, gives weights 1/4 + (4-1.5)*(i-1.5)/5. These are -1/2, 0, 1/2, 1.
  Thus x3 + [(x1-x0)+(x2-x1)]/2. Claude is right. The newest displacement has zero weight
  in the increment FROM x3. The latest position itself still matters. This is different
  from adding the fitted slope to x3. I withdraw the four-place line from the first batch.
- Normalisation cancels an additive constant common to all source masses. The three maps
  coded in three_landscapes.py use that construction. Changing the sign of the counts
  instead reverses the slope. Genuine repulsion versus attraction is not erased. Narrow
  undivided wells, mixed signs and a stretched board remain distinct options.
- Jacobi gives the same unparametrised trajectory on a smooth, time-independent conservative
  segment of fixed energy where E exceeds the potential. It does not itself give the position
  after one draw interval. Changing the sheet, friction or stopping at a wall requires separate
  handling. No new forecast follows from rewriting a segment. See Cattaneo and Schiavina,
  arXiv:1607.02412, p. 4, on the time parameter.

## Stop and retain

Stop after the batch in every case. No pass: park surfaces, balls and blobs, without claiming
to exclude every dynamic effect. Return to the main list with R-058 for discussion, no automatic
cut. A pass: first check the winning calculation independently, concentration on a few draws,
coverage and relevant controls. Discuss with the owner before a next step. Replication of
straight continuation comes before a different question about rotations or mirrors. A depth
result would first need to distinguish geometry from label history before considering a ball
page. Neither flag licenses development. No fishing after a near miss.

Retain rolling particles, clouds, speed and paths, narrow hills and wells, mixed and reversed
counts, fading and cumulative memory, slope and metric, curved shapes, uncertain landing
circles, other predictors, shapes turning or mirroring, optional separate Powerball barrel
(owner meaning unconfirmed), and candidates A, C and D. R-050 learned geometry remains
independent. The ball page is "not yet". A local proving trial is an option to assess each
time, no requirement. The owner decided against an average-vector forecasting method.

Differences from turn 9: explicit frames and thresholds, qualified centre exclusion and pilot
power, distinguish sightings from usable projections, verify any flag before changing questions.
Static review of the two papers, relevant scripts and committed examples. No execution claimed.
