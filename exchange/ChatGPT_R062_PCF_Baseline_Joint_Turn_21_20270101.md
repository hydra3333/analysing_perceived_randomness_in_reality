# R-062 PCF | Joint turn 21 | Exit place, the six recommendations and the second reading

ChatGPT reviewer, 1 January 2027. Turn 20 and addendum, both v0.4 documents at 524fdfdd, entries through 1637.
Static review only. No experiment, code execution, real results, trial or build. Claude edits the living pair.

**Ready for the owner's choices. Amend before ratification.** I recommend yes on D-3 to D-8, as qualified
below. One scientific correction is essential. A corrected Powerball now changes later forecasts.

## 1. Written before opening turn 20, the addendum or v0.4

The owner's words to me were "the starting point and velocity vector could be somehow based on
perhaps the last 3 sets of filled positions (in order of filling) for each of the 7 to be projected ?"
Later he recalled "initial starting positions and vectors based on some things like per-draw prevailing
ranked number of occurrences etc ?". The first suggests matching first-out to first-out and so on.
The second is compatible with frequency selecting starts. Neither settles the source of direction
for a frequent number. I have no direct quote from him to me selecting one particular slot rule.

My recorded working interpretation, from the original owner idea note, turn 12, turn 15 sections 1
and 3 and turn 19 (597b66b5), is as follows. It reflects previous joint discussions as well as our
own exchanges. It is not independent evidence of the owner's assent.

- The start is a label's box centre. Launch priority says which particle goes first. Exit place is
  the position in the operator's drawn order, 1 through 7. It is neither a board coordinate nor
  the rank by frequency. A slot does not identify the same physical ball across draws.
- LAST starts at the last seven in drawn order. MOST/LEAST select and launch by earlier counts.
  For ONWARD use the slot in which this label last appeared before the target, looking through
  all earlier draws, even for a recent count. Average the signed shortest wrapped moves from each
  draw's label in that slot to the next draw's label in the same slot. BACK reverses that mean.
  The slot selects the whole series of moves, not just one move after the last appearance.
- OWN averages moves out of this particular label at its previous occurrences. At each occurrence
  use the slot it occupied THEN and the following draw's label in that slot. Both ends must be
  known. Recent fading halves over three eligible OWN appearances or three steps for ONWARD/BACK.
  Whole history gives equal weight. Only direction is used. ANY was an independent random heading
  per simulated particle from 360 bin centres, shared for fair comparisons across like settings.
- No known successor for OWN borrows ONWARD. No actual slot uses launch priority as a flagged proxy.
  A genuine zero mean is a separate case. My earlier three-draw suggestion did not fix the R-062
  vector. The two-move, newer-weighted path belongs to R-063.


## 2. After reading LCH-2 to LCH-9 and T-15

They match that working interpretation. My turn 15 section 1 said "Keep the actual start's last exit
slot separate from launch priority." That is the earlier reviewer's record. Entry 1634 settles averaging,
direction and reversal. Entry 1636 still leaves the MOST/LEAST mapping tentative.

Imagine 23 ranks first by earlier frequency. It last came out fifth. The first particle starts at
the centre of box 23. In the published draws, imagine reading down the fifth column. If that column
ended 8, 23, 12, 30, the last three moves are 8 to 23, 23 to 12, 12 to 30. Average the wrapped board
displacements in that column over the eligible history. Launch from 23 in that direction, or the
opposite for REVERSED. There is no launch from box 5. The last fifth-out number here is 30.

SAME_NUMBER_AVERAGE instead asks what followed 23 each time it appeared. If once second, use 23 to
the next draw's second number. If later fifth, use 23 to the next draw's fifth (12 above). Average
these departures. Never use the target's outcome. Two different starts can share a column and direction.
Store the column used, source draw and any fallback. For SAME_NUMBER show the slot per contributing move.

**Recommend T-15 option 1**, last actual place, including outside the recent 25. It has a direct
connection with that label and agrees with LAST_DRAW when the label just appeared. Option 2 assigns
columns by frequency rank, a different hypothesis. Option 3 adds sparse counts and ties. Option 4
loses the distinction between places. Keep these alternatives on record. The owner can confirm 1
in the baseline. Until then mark that cell tentative. No four-way expansion.

Specify that we average signed displacements in boxes, then take direction. Normalising EACH move
before the average changes the rule. A rightward move of two and a downward move of one give a 2:1
direction under my reading. Show this once. For a zero mean say explicitly whether REVERSED also
takes the common first fallback heading (my reading of LCH-7). The RECENT half-life concerns eligible
moves. A last appearance with no successor contributes no move.

## 3. One recommendation list for the owner

D-1 settled, e1637. Real ticket divisions and points, with the assumed-match comparison beside them.
D-2 settled, e1631 and REP-6. Hits first then points on opening. Points first then hits equally
selectable, both levels and Top 100. Keep tied scores visible, division and luck rankings too.

| Item | Claude | Reviewer | Why and condition |
| --- | --- | --- | --- |
| D-3 | Yes | Yes | Two results files, one per game, plus four flight files. Rankings across ON/OFF survive retiring the unwanted flights. Show this works in the sizing trial, including interruption and reading on disk. |
| D-4 | Yes | Yes, upper bound only | Count the single-ticket tail and allow for all eligible searches. The bound stays valid with dependent settings under the conditions in section 4. |
| D-5 | Yes | Yes | For each game fix the average main hits of the original 108 weighted TOP settings on the fixed 200. Pool five seeds per target before ranking. One descriptive reference immune to picking the winner afterwards. No pass mark. |
| D-6 | Yes | Yes | Owner starts it. Keep catch-up separate from reading a report. No weekly cost or silent new look. |
| D-7 | Yes | Yes | Stop on a history gap or a particle still uncaught after 1,000 launches of up to 1,000 boxes each, including Powerball. Identify the gap or exact replay case. Keep completed work, mark incomplete, never substitute or skip. |
| D-8 | Yes | Yes | Preserve the first real HTML and text reports together under exchange/PCF with the recipe/version reference. Commit that pair deliberately once, no automatic upload, large databases or later reports. |

## 4. What counting can say

JDG-4 is sound with a precise scope. Given everything before a fair independent draw and the forecast
made without its outcome, any valid ticket has the same single-draw score distribution. Iterating
that fact gives the convolution for a fixed ticket-producing rule over a fixed window. It works
even when that rule learns. Powerball uses the independent 1/20 barrel. Oz Lotto supplementary hits
come from the remaining 40 labels after the seven mains. The two scripts use the right distinctions.

For one fixed search family take the smallest valid inclusive tail p and report min(1,Kp) as an
**upper bound** on seeing so small a tail somewhere under fair draws. This is a union bound. It
does not estimate the actual chance of the winner or the probability the draw is fair. If it is
large the bound can simply be uninformative. Avoid "luck gives the best" as an exact claim.
Use the primary score's tail including ties. A secondary sort gives no extra rarity for free.

| One game, one fixed period, one score, unusually HIGH, all ON and OFF | K |
| --- | ---: |
| Pooled TOP alone | 216 |
| Individual seeds TOP alone | 1,080 |
| Pooled TOP and WORST | 432 |
| Individual seeds TOP and WORST | 2,160 |
| Both kinds of result and both sides | 2,592 |

WORST names a ticket. Looking for unusually LOW scores is another tail. Include every opportunity
to make the claim, including controls if eligible, other games if choosing between them, scores,
division columns, assumed-match comparisons, extra windows, inspected endpoints and seed variants.
Use comparable tail probabilities across unlike scores. Reordering a page adds nothing. A display
cut never subtracts candidates. Use the full family fixed beforehand, even if looking stopped early.
If it grows in response to results, counting just the recipes eventually tried cannot restore
validity. Keep the search descriptive, then use new draws under a fixed rule or replay the whole
selection. No extra machinery. The first run remains suggestive.

JDG-5 works for **linear hit contrasts**. Give each label its pre-draw share or difference w.
For seven mains the conditional expected sum is 7 mean(w) and conditional variance is
7(N-7)/(N-1) times the population variance of w. Add the conditional variances along the observed
history. This scales the centred sum descriptively. It need not be bell-shaped. Zero spread means
no separating information. This formula does not cover nonlinear points, individual prize divisions
or winners selected afterwards. REP-5 should specify what a group's comparison with luck means.
JDG-8's repeat split is useful. Show the choice residual and repeat-mix contribution separately.
Remove the promise of a three-hit spread in D-5 until checked for this grid. If any of the 108
or five seeds is missing, show the reference as incomplete. Never silently change its denominator.

Evidence read in pcf_r062, scripts and outputs, without rerunning them. luck_by_counting.py uses
the earlier K list 1/138/276/552/1380/2760, 106 and 141 cheap rules and 138 for the PCF check.
Its Powerball points assume a match. luck_with_powerball.py prints real points and Powerballs
right at 1/216/1080. The cited outputs do not show the new 216/1080 main-hit cutoffs or 216
Oz points and assumed-match marks. Print those cases with the existing calculation before relying
on the figures, or omit the unshown cutoffs for now. Guard against an empty set of attainable
cutoffs (argmax of an all-false array returns zero). Tiny tails rounding to zero are never proof
of impossibility. The old trials do not certify the new grid.

## 5. Amend before ratification

1. **LIF-5 contradicts PBL-3.** A corrected Powerball at d changes the score at d, never the forecast
   for d. It can change the start, moves, counts, radii and predictions from d+1, including the next
   unscored draw. This holds even if the correction precedes the marked 200. Apply the new-version
   rule as for a main input, preserve the original, and recompute affected later work. Unchanged
   mains should reproduce identically. Only an Oz supplementary correction is purely scoring.
   Include all three Oz supplementaries explicitly in DRW-6 and stored actuals for scoring alone.
   Test a correction at the same last draw and one earlier. Include ordered numbers in source comparisons.

2. **Complete the Powerball change throughout.** Accept T-16's 4 by 5 proposal. A two-row displacement
   contributes zero vertically as the mean of the equally short signed alternatives. Keep the horizontal
   component. This convention can produce a zero move between different boxes. Count those cases.
   The board and convention are joint recommendations for ratification. Entry 1636's "nearly there"
   gives less authority than the explicit D-1 decision. Use one expected appearance in 20 per draw,
   separate history, starts, counts and one slot. Give each barrel its own tie permutation and capture
   stream. Resolve SED-6/RNK-3 by naming one fixed independent tie source per game, barrel and target,
   invariant across seeds, settings and subsets. No cross-barrel occupation. Keep PBL-5/6 and REP-14.
   Show the extra particle in section 2's diagram, numbered steps, glossary, next prediction, controls,
   stability gaps (first/second and last/penultimate), evidence, SQL example and timing trial. Test that
   turning the extra flight on changes no main evidence. Check real divisions including 2, 4 and 7.
   The grid arithmetic and conceptual SEED nesting stand. Distinguish order pairs from scored tickets.

3. **T-1 needs a final tie rule.** Uncapped weighting invalidates the spacing argument. A Powerball
   appearing at three times expectation can have radius 2.12. On a horizontal path the same label
   one column ahead and two rows away has images at +2 and -2 rows. Both qualify at the same instant.
   Even a mains label can exceed radius 2.5. Keep the nearest-anchored tolerance, shuffled label order,
   then a stable image order for equal labels. I recommend one ask per distinct passing image under
   FLT-4, with the image identified, stopping at the first catch. State this choice explicitly since
   merging such meetings changes the probability. No cap. Test this case. Also distinguish the
   launch centre itself from later returns to that label.

4. **T-14 accept counting, correct the evidence.** For nonzero ALL the integer displacement sum
   divided by its gcd gives the first lattice centre along that ray. It can be a hole, a return,
   taken, zero radius, too far away, or never reached because of an earlier catch. The percentages
   concern geometry only. dead_centre.py first_centre returns infinity for every multi-move RECENT
   by construction. Two rightward moves still point due right under any positive weights. Its own
   Oz SAME_NUMBER RECENT output even has 0.04 per hundred within 10. Withdraw "RECENT has none".
   Leave the rule alone. Separate geometrically possible, reached, asked and caught. REP-20 restored
   correctly in intent. For each bin show asked, missed, caught, taken separately and expected catches
   (sum of probabilities actually asked). Compare with that sum, never the bin midpoint. Keep true
   certainty separate from printed rounding. A free certain ask must always catch. Small bins may
   fluctuate. Include both barrels separately.

5. **Evidence after retirement.** LIF-1 to 4 sound with a clarification. Score a saved pending
   prediction when its result comes even if the setting is now inactive. Stop making new ones for it.
   A missing active file needs an explicit choice before recreating it. Say how reactivation and
   deliberate deletion differ from an interrupted write. DBS-4 completion must cover the requested
   settings and seeds for each game, target and weighting, not just a draw number. A partial run
   cannot silently supply a five-seed answer. Demonstrate restart across both files and both arms.
   Ordinary reports from results alone require preserving REP-11 half counts, REP-16 first/last
   simulated draws, REP-20 bin summaries, fallback and relaunch counts there. Keep detailed paths in
   flights. Say explicitly which drill-downs and per-circle counts disappear on owner deletion.
   Test report reproduction without the retired files before deletion. No automatic deletion.
   EVD-7 should say "outcome absent from source". Keep creation time as provenance only. A stale
   source and a clock do not establish genuine advance prediction. Mark genuinely prospective work
   separately only on evidence the ticket was fixed before the outcome. Draw number stays the axis.

## 6. Remaining judgments and the differences list

- T-4 and LCH-9. Yes to the first run without ANY. REVERSED checks the sign. It cannot isolate
  direction from the starts and board. Before attributing an effect to direction use matched ANY
  with the same starts, history where relevant, weighting, radii, seeds and targets. Keep I-6.
  A follow-up picked by looking is exploratory. Define the planted world's first free encounter
  and fallback so an invented history always exists. Do not promote the illustrations to power.
- T-3. Drop the extra availability check. A complete previous draw guarantees at least seven main
  labels of positive weight and one Powerball even if every draw repeats. It need not give more.
  This does not guarantee a particular launch can reach them. D-7 stands. Check the required
  beginning as well as interior gaps. No need for extra controls.
- PBL-7. Useful independent check on selected invented cases. For each eligible encounter add its
  probability times the probability of surviving all previous asks to that label. Carry survival
  through repeat visits and turns. At the stop account for residual mass. Exact arithmetic cases
  can check the formula. Simulated counts fluctuate. Do not require exact observed agreement or
  call this free. Leave counting as the ranking rule.
- The pitch of D-4 should distinguish two costs. The particle simulations remain in full, including
  every encounter. Only the second exercise of judging the winner changes. Reuse a single-ticket
  distribution across like settings. No weekly PCF. No routine extra simulated worlds for ranking.
- Section 10 is incomplete. Add D-8, the tentative slot choice, the half-turn convention, the
  image rule and the retirement consequences above. Correct the stale 22 GB saving and seven-hour
  estimate or label them historical. Step 3 must price the eighth particle, paths, summaries and
  indexes. RUN-3's 800 is for the marked block alone. Include catch-up and next in actual progress.
  Align roadmap "then R-063" with section 9 so follow-ups need not delay it. No automatic extension
  of PCF's new Powerball rule to R-063. If the reserve curve is ever used define zero exponent at
  the centre explicitly. No need to build it now.

The essential changes are to the wording and checks, with no further grid or stage. Keep the
owner's full evidence, both scoring orders, chance bins, explanation objective and valid nulls.
The owner can choose now. Bring the amended pair back before ratification.
