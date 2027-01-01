# R-062 PCF | Single and aggregated predictions | Updated reviewer position

1 January 2027 | For the owner and Claude after joint turn 21 (b47524ed).
Read against the two PCF papers v0.4 and decision log through 1637. Discussion only.
The owner has clarified the scope since those entries. Claude has yet to respond to this split.
Claude maintains the two living papers. No build, trial, scoring, release or weekly integration is authorised.

## 1. Owner direction since turn 21

The owner described the intended task as "form a single prediction of a draw (x numbers)
once for each combination of the nested FOR parameters." Then, on distinguishing the two questions,
"to me these are separate experiments which can be defined in parallel and likely share a common
code base - separate databases etc.  I would not like to run  the huge compute job every week."

Define both in parallel. Develop R-062A first. Keep R-062B separate, on demand only, with its own
decision to proceed. Each has its own databases and reports. Share the flight and scoring rules
where practical. Neither needs the other to run. R-063, the whole-path lottery, is parked.
Remove its implied start after the first report. Preserve its record.

- **A asks what the mechanism actually picks on one attempt.** Score the numbers caught.
- **B asks which numbers the mechanism tends to pick or avoid.** Score tickets selected by
  capture frequency over repeated attempts.

Both investigate unexpected behaviour, including surprisingly lucky or poor recipes. Look for
a valid explanation. A sound null result is valuable. Neither experiment presumes an advantage.

## 2. Did the two AIs mean the same thing by 10,000?

Yes. The record in exchange/ is explicit.

- Claude, joint turn 14, 29 December (6f9a06d6), wrote "10,000 such sevens a seed" and
  "setting's answer is the ranking of all 50,000 sevens".
- Reviewer, joint turn 15 (495ba996), wrote "Rank the 50,000-sevens inclusion totals at each
  target, then score." I endorsed that interpretation and missed A as a separate experiment.
- Turn 16 withdrew "first 1,000" and "ten sevens" as limits on retained evidence. That resolved
  storage. It did not establish the necessary number of attempts.
- My turn 19 discussed halves of 5,000. Claude's turn 20 addendum and v0.4 section 2 and RNK-1
  still use 10,000 per seed and 50,000 pooled. Entry 1636 records assent to keeping individual
  and combined seed results. The historical meaning of an individual seed result in those
  papers was already a ranking over 10,000 attempts.
- I found no separate owner instruction making 10,000 compulsory for a single prediction.
  Our agreement with one another did not settle that point with him. Today's clarification
  governs. Move the v0.4 aggregation rule to B. Carry 10,000 as B's proposed value for review.

Three different counts caused confusion. The 200 are actual target draws. The five are fixed
seed streams. Repetitions within a seed belong to B alone. The 10,000 fair histories in turn 20's
check of cheap rules are a different investigation altogether. They are no part of either run.

## 3. Words and one example

| Term | Meaning in the revised scope |
| --- | --- |
| Actual draw | The lottery outcome, revealed to scoring only after the prediction is fixed. |
| Target draw | The draw number we are predicting. A next prediction can await its outcome. |
| Setting | One combination of start type, history, initial vector type, circle and radius share. |
| Seed | One of the five recorded NIST inputs used to initialise reproducible random streams. |
| Particle flight | One particle from launch through any relaunches until capture. |
| Simulated predicted draw | One complete pass of the seven main particles and, for Powerball, the separate Powerball particle. |
| Single prediction (A) | That one simulated predicted draw is itself the ticket scored for a setting, seed and target. |
| Aggregated prediction (B) | TOP and WORST tickets made by ranking capture counts. Show per seed and pooled separately. |

Suppose the first particle can meet 17 then 23. Seed 1 might give a miss at 17 and a catch at
23. The next particle now cannot take 23. Finish that ticket. A records and scores it. A then
has no more work on that setting, seed and target. Seed 2 gets its own attempt.

In B another attempt under seed 1 starts with all positions free again and continues through
the random stream. This time 17 might catch. The potential route can be calculated once for
a fixed start, direction and field configuration. The encounters actually reached, availability,
misses, relaunches and stopping points depend on what happened. Keep those for every flight.
B never requires an A database. A useful check is that B's first attempt reproduces A under
the same inputs and stream convention. This is a reviewer proposal, with no extra real run.

## 4. One walk-forward, two different inner loops

For each game separately, each of five seeds, each target in draw order, each setting below,
use only completed earlier draws. Both ends of every historical move must be earlier.
The marked 200 stay fixed at Powerball 1398-1597 and Oz Lotto 1515-1714. Show the final 100
within them and subsequent targets apart. Leave Powerball 1244-1397 unscored for the first look.
Read the prevailing checked R-052 game database read-only, retaining the exact input history.

| Setting parameter, in order | Values |
| --- | --- |
| STARTING_NUMBERS_TYPE | LAST_DRAW, MOST_DRAWN, LEAST_DRAWN |
| PRIOR_HISTORY_LENGTH_CONSIDERED | RECENT, ALL |
| INITIAL_VECTOR_TYPE | EXIT_PLACE_AVERAGE, EXIT_PLACE_AVERAGE_REVERSED, SAME_NUMBER_AVERAGE |
| CIRCLE | small_radius_unweighted, small_radius_weighted, large_radius_unweighted, large_radius_weighted |
| RADIUS_SHARE | 20%, 60%, 100% |

All 216 settings per game, 108 weighted. Lists can be reduced to one value or extended.
SEED stays above TARGET_DRAW in the conceptual loops. Keep random streams reproducible by
purpose, game, barrel, target and seed, independent of scheduling or neighbouring settings.
Preserve the common tie order across settings and seeds within each game, barrel and target.

- A has no REPEAT loop. Launch seven in order with progressive occupation, then the Powerball
  on its own board where applicable. Retain and score the single prediction per seed.
- B alone adds REPEAT inside RADIUS_SHARE around the complete predicted draw. Retain each one.
  With M repeats, rank inclusion counts after M for each seed and after 5M for the pooled answer.
  Rank once after adding counts. Take TOP and WORST from opposite ends of that order, with the
  Powerball ranked independently. Scoring every constituent draw as a separate B research series
  remains optional and would need a reason. Its evidence stays available regardless.

| First 200, per game | A | B if M = 10,000 |
| --- | ---: | ---: |
| Simulated predicted draws per setting and target across five seeds | 5 | 50,000 |
| Simulated predicted draws for the full game grid | 216,000 | 2,160,000,000 |
| Main particle flights | 1,512,000 | 15,120,000,000 |
| Extra flights in Powerball only | 216,000 | 2,160,000,000 |

A across both games has 3,240,000 flights. B at that proposed size has 32.4 billion.
The ratio measures flights only. Do not infer elapsed time, storage or savings from it.

## 5. What survives and what changes

Retain the v0.4 physical rules and turn 21 corrections. Start at the selected box centre.
Exit place is drawn order. For MOST/LEAST our recommendation remains the label's last actual
exit place for the exit-place averages, subject to confirmation. SAME_NUMBER uses each
appearance's own place. Keep wrapped movement, progressive capture at closest approach,
the start-centre exception, occupied passes, dead centres, flagged fallbacks and the owner's
one-radian relaunch after 1,000 boxes. Weight the radius by prior observed/expected frequency
when ON. ANY and curved weighting remain in reserve. The Powerball has separate history,
stream and board. Correcting it can change later predictions. Oz supplementaries affect scoring only.

- Evidence is complete for both. Plain SQL must reconstruct any simulated predicted draw,
  every flight and every encounter in order including misses, already taken and caught,
  probabilities, weights, ranks and relaunches. Keep chance bins with 100% separate.
  Use the agreed diagrams, compact field reports and worked SQL examples for each experiment.
- **Rank two different things deliberately.** A ranks recipes by how their single predictions
  scored across targets. One ticket supplies no capture-frequency WORST. Show every seed and
  the mean of the five seed score totals for each setting, with variation visible (recommended).
  This mean creates no new ticket. Keep lucky seeds and all recipes individually inspectable.
  B also ranks numbers within each target to make TOP and WORST. Show pooled and seed results
  separately. Neither averaging scores nor pooling counts gives more independent actual draws.
- Keep both reporting orders from D-2, hits then points on opening and equally accessible points
  then hits. Preserve the re-orderable all/5/2 hierarchy, independent Top 100, divisions, chance,
  controls, paired comparisons, ties, unrun values, actual and next draws, HTML, text and SQL.
  D-1 applies throughout. Use real divisions with the forecast Powerball and show "as if matched"
  beside them. Keep main hits separate from Powerballs right. B alone has repeat stability
  checkpoints and TOP/WORST rank margins. In A use seed comparisons instead.
- Keep both experiments independent under experiment_db_root. Read reports without starting
  forecasts. Catch up on request, score previously saved predictions as saved and keep the next
  prediction separate. Starting A must never trigger B. No automatic weekly work at present.
  Record separately what was made retrospectively and what was genuinely fixed in advance.

## 6. Decisions and roadmap for Claude's next revision

D-1 and D-2 settled. My previous recommendations for D-3 to D-8 were for the combined draft.
The following are updated reviewer recommendations awaiting Claude's view and the owner's decision.

| Item | Revised recommendation |
| --- | --- |
| D-3 | Separate A and B. Try one self-contained file per game for A if practical. Retain the proposed two results plus four flight files for B subject to sizing. No cross-file dependency between experiments. |
| D-4 | Keep the conservative counting bound for a fixed family of single-ticket rules. A has 1,080 seed recipes per game for one score, period and tail. Do not apply a single-ticket tail to an average of five scores. B's pooled TOP alone has 216. Count wider searches as in turn 21, including selection between A and B. |
| D-5 | Keep B's descriptive 108 weighted pooled TOP mean. For A propose the mean main-hit total over those 108 settings and five seeds, each given equal weight. No pass mark. Label these separately. |
| D-6 | Manual starts for both. B strictly on demand. Any later weekly A integration needs a separate owner decision. |
| D-7 | Same stops for both, including missing history and an uncaught particle after 1,000 launches. Identify the case. Never silently skip or award a number. |
| D-8 | Recommend preserving each first real report separately by owner decision. No blanket publication or automatic upload. |

Continue the one roadmap. Step 1 separates the questions and decisions. Step 2 sketches the
common rules, independent tables and example reports. Step 3 starts with the owner's disposable
one-value-per-setting-loop trial on invented draws on his PC. Keep complete tickets. Measure
compute, writes, reads and size separately. If needed add a small representative slice to check
extrapolation. Time B separately only with permission. Checkpoints in the same B stream can
inform its repeat count. Do not make B a condition of A. NumPy first, acceleration only if needed.
Steps 4 to 7 choose implementation, finish detailed design, review and ratify, then build, prove
and run A first with the existing permissions at each step. B can follow on its own merits.

Please revise both living papers together, identify differences and any remaining disagreements
before ratification. Keep turn 21's other corrections. No third experiment or extra weekly job.
