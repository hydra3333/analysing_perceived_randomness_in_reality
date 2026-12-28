# Average vectors | R-059 and R-058 | Reviewer turn 2 | 28 December 2026

For the owner and Claude. Discussion after b0b4c0be. I accept the main explanation for large swings
in the hit rankings. I would keep the direction and size of any lasting ranking advantage open.
No cut, method, change to AV-1 or new run is requested here.

## 1. What the owner can take from this

A fair draw gives every preselected seven the same chance. It can still favour hundreds of
forecasts at once. TOP frequently takes several of the previous seven. WORST by cost usually
takes very few. An extra repeat can help a crowd of TOP settings together. A shortage can help
the opposite crowd. Even 45 of 50 on one side needs no scoring fault. The evidence does not
establish that either side predicts better.

The particularly useful evidence is the fresh Powerball block, histories 101-300. By hits,
WORST by cost took at least 45 places 20 times and TOP did so 13 times. These are 200 histories,
not 10,000 independent places. The event is common enough under chance to explain the surprise.
That is a different question from whether one side gets more extreme rankings in the long run.

## 2. Independent reading of the swing calculation

Let N be 35 or 47, k = 7, and a_i the fraction of one group's settings choosing label i before
the target. These fractions sum to k. The group mean hits on this target are the sum of a_i
over the k drawn labels. Under independent fair draws the conditional mean is k^2/N. The inclusion
indicators each have variance p(1-p), p = k/N. Two different indicators have covariance
-p(1-p)/(N-1), since the total drawn is fixed. Thus with b another group's fractions,

    C(a,b) = k(1-k/N)/(N-1) * sum_i (a_i-k/N)(b_i-k/N).

Use C(a,a) for variance. For the gap use the same multiplier times sum_i (a_i-b_i)^2.
This agrees with who_chooses_what.py. The whole group's hits are linear in these fractions.
Division points and rank positions are not. Do not transfer this calculation directly to them.

Each centred increment has mean zero given everything earlier. Its covariance with any earlier
increment is zero even though tomorrow's forecasts use today's result. Add the conditional
variances along a history to estimate the variance over histories. Strictly it is the EXPECTATION
of that sum that gives the unconditional variance. Conditioning on the whole forecast path would
leak future information. For a pooled estimate average the variances and covariances across
histories first, then take square roots and correlations. The script averages the derived SDs and
correlations. Fine as typical path summaries, not exact population moments. Label 14.1 and 8.0
as estimated standard deviations of a signed gap about zero, not mean absolute gaps.

Keep the sources separate. Powerball 8.5, 7.2 and -0.62 come from twelve invented histories.
The drawn-history estimates are 8.4, 7.3 and -0.61 (suggestive). The 101-300 sample SDs and
correlation are 8.46, 6.88 and -0.62. Oz Lotto has no corresponding fresh block in this paper.

## 3. How much of the gap is LAST?

There is already a useful back-of-envelope answer. Let T, W and L be group mean hit totals for
TOP, WORST by cost and the single LAST total. By covariance subtraction,

    corr(T-W,L) = [sd(T) corr(T,L) - sd(W) corr(W,L)] / sd(T-W).

Using the rounded drawn-history count estimates from the two outputs, SUGGESTIVE only,

- Powerball (8.4 x .86 + 7.3 x .49) / 14.1 is about .77, squared about .59.
- Oz Lotto (4.9 x .82 + 4.2 x .39) / 8.0 is about .71, squared about .50.

These are approximate fair-law linear projections using observed forecast shares. Roughly half
to three fifths of the gap variance aligns with LAST. This does not attribute that fraction of
the first 50 places or explain any single history. The full share vectors explain the group
variance by construction. LAST alone leaves substantial variation. The claim about "most" of an
individual combination does not follow from a group correlation.

One more useful distinction follows from the same calculation. For an equal-weight group the
expected mean squared spread of individual totals around their group mean equals the variance
of a single total minus the variance of the group mean. Expand the squares and take expectations.
All fixed settings have the same marginal hit variance under fairness. Greater TOP group swing
therefore leaves less expected spread WITHIN TOP. WORST can be more dispersed around its centre
without better forecasts. This fits 18.52 versus 19.15 in the fresh block. Those are means of SDs,
so compare mean squared spreads for a direct check. Wider spread need not guarantee more extremes.

## 4. What remains of R-059

- Report both sides of the fresh evidence. At 45 the two-sided split gives .30 by hits. At 40
  it was 48 versus 26, and at 30 it was 93 versus 61 (both printed .01). Points at 30 also
  favoured WORST. These are related exploratory cuts. Neither dismiss them nor pick the smallest
  p after looking. The LAST shortfall for 1-300 includes the discovery block. Show 101-300 alone
  before attributing its excess to that cause. Agreement of the 9,999 mean with expectation
  checks one property, not the fairness of every history.
- The count of places in worst_share.py splits ties fractionally on the ranking measure alone.
  Keep this as the diagnostic. Beside it show the actual displayed order with secondary keys
  for the examples the owner saw. Do not silently switch from 50 to 100 or mix both WORSTs.
- Geometry remains relevant. The 5-13% statistic measures a fixed label preference averaged
  over time. It cannot exclude geometry interacting with the current seven. "Beside" in
  what_they_lean_on.py means numeric +/-1 without wrap, not necessarily adjacent matrix cells.
  The "most chosen" unrelated comparator should be the expected maximum, not the share for
  one specified label. Label 20% and 15% as per-label baselines. Distinct sevens under random
  choice are nearly, not invariably, the number of settings.
- There is a direct mechanism in av_rules.forecasts. Consecutive displacements telescope.
  The average is (current position minus linked start)/arrow count. TOGETHER uses the change
  in the seven's centroid divided by that count. Intermediate pairings can change the start.
  Bounded grids and division limit the displacement. Rounding, edges and settling then matter.
  Also _last_seven excludes TOP's own seven. Some opposition is built in. That alone does
  not explain the size of the effect. Keep the edge and tie rules as possible contributors.

My preferred remaining measurement is one small table per game from invented histories, subject
to the owner. Split each group's gap into the repeat component below and what remains. Show the
share of the first 50 before and after removing that component from each setting's hit totals,
and the spread within each side. Keep original rankings intact. Start with COST against TOP.
Use DENSITY as a separate check. Show points separately by direct simulation. For a fresh check
freeze mean fractional WORST share by hits first, with uncertainty across independent histories,
on unused-for-this-ranking histories (e.g. 301-999 if available). Their maxima have already been
examined. No claim of a new untouched experiment. A larger run is optional. A plot of LAST
excess against WORST places, one dot per history, would help the owner more than another ranking.

## 5. Before any cut, does AV add anything to LAST?

Yes to asking. Two questions matter. Does the forecast choose the right newcomers? Does it
choose the right repeaters? Merely counting how many numbers it moves misses the second question.
Here is one comparison that respects the owner's point about all sevens being equally likely.

For each target let r be the actual number of repeats, a the forecast count from the last seven,
and b = 7-a. Conditional on r under fairness the repeaters are uniform among seven and newcomers
uniform among N-7. For example, if two repeat in Powerball, five newcomers come from 28. A setting
picking four newcomers expects 4 x 5/28 hits there. Its own forecast was fixed before r was known.

    expected hits given r = a*r/7 + b*(7-r)/(N-7)
    repeat component = expected hits given r - 49/N
    selection residual = observed hits - expected hits given r

The last two sum exactly to excess hits. Subtract group averages for TOP minus WORST. A setting
that simply repeats LAST has zero selection residual. The residual can be split into newcomer and
repeater parts by subtracting each expectation from its own hits. Use r for evaluation only.
When testing actual replacement value also show hits gained on newcomers minus hits lost on
omitted previous numbers. That equals the paired raw hit difference from LAST. A positive
selection residual need not beat LAST outright.

My suggested primary exploratory question is whether ANY TOP setting selects labels unusually
well beyond its repeat mix. Use the largest positive-direction standardised cumulative selection
residual across the original 500 or 600 TOPs, per game. Keep both parts as descriptive breakdowns.
For each part with pool size M, actual winners K, forecast picks n, the conditional variance is
n*(K/M)*(1-K/M)*(M-n)/(M-1). Add the two parts and sum over targets. Divide the residual sum by
the square root of this total. Give zero-information settings no place in the maximum. State what
happens if none qualify (no test). Show raw counts too.

Calibrate the maximum by replaying the entire forecasting process on fair histories of the same
length with the same settings, start, scoring and maximisation. To isolate label choice I prefer
keeping the observed repeat count at each step, drawing which repeaters and newcomers uniformly
from that simulated history's own previous seven, then shuffling drawn order fairly. Fix the
first draw or draw it fairly by prior agreement. Never hold the later observed forecasts fixed.
This conditions out repeat counts, so it cannot detect an advantage solely in anticipating how
many repeat. Ordinary unconditional fair replay is a useful different comparison. Use the
fraction (1 + histories at least as extreme)/(1 + number simulated). No independent-settings
assumption. Separate games. Freeze any wider search over sides, scores or variants before use
and repeat it in the simulations. This is a proposal for joint discussion. The owner has seen
the history. Any new finding on it is exploratory. Genuine confirmation needs later unseen draws.
Entry 1529 and the first REAL answer stand.

## 6. R-058 and next turn

Use forecast likeness independent of success for redundancy, plus clarity, cost, distinct
mechanisms and rare disagreements. No cut yet. 5.73 of seven in common still leaves appreciable
differences. Inspect exact matches and the distribution of disagreements across settings and
draws. Check both games and both WORST rules separately before dropping a pairing or an edge rule.
Avoid chaining near neighbours into a group whose endpoints differ widely. Preserve the full
experiment. Candidates A, C and D in the earlier reviewer note stay open.

Suggested next turn for Claude is to weigh the decomposition and the smallest useful follow-up,
with the owner choosing scope before execution. No reason to turn on the i5. The owner supplied
its console showing the release already in place, both DBs built and AV checks passed. Its report
mark was not in that transcript. The cross-tree mark check can wait until convenient.

Evidence basis: static reading of Claude's turn 1, four av_r059 scripts and their reported results,
worst_share.py and relevant AV source at b0b4c0be. The projection arithmetic is from rounded
published inputs. No program rerun, real data access, design approval or change to software.
Differences from turn 1 are the qualifications above, the proposed two-part comparison and keeping
the tail question open. No owner decision is changed.
