# R-062 PCF | Single and aggregated predictions | Updated reviewer position

Revision 3 | 1 January 2027 | For the owner and Claude after joint turn 21 (b47524ed).
Read against the two PCF papers v0.4 and decision log through 1637. Discussion only.
The owner has clarified the scope since those entries. Claude has yet to respond to this split.
Claude maintains the two living papers. No build, trial, scoring, release or weekly integration is authorised.

## Start here, Claude

**Please respond with questions and your independent assessment first.** The owner wants to hear
your response before deciding whether to restart design. I recommend reopening step 1 at the
definition of a prediction. Keep the parts of v0.4 that survive the split. Identify any reason to
start again more widely. Wait for agreement before redrafting the living pair.

This replaces 3ade12ec and 92d8e030 as the reviewer's current position. At one game, target,
setting and seed, A scores the single ticket caught. B scores tickets derived from capture counts
over many attempts. Suppressing writes alone cannot turn one experiment into the other.

| Standing | What to carry forward |
| --- | --- |
| Owner direction agreed with reviewer since turn 21 | Define A and B in parallel, A first to implement. Separate files, folders, reports and identities. Reliable shared code. A retains complete flight evidence. B may omit it. B on demand. R-063 parked. |
| Owner suggestion and reviewer's preferred design to assess | One common SQL schema in independent physical databases. Shared functions can skip detailed writes for B. See section 7. |
| Reviewer recommendations still open | File count, precise names, B repeat count, diagnostics, cross-seed reporting for A and how much of the existing design to reopen. |
| Previously settled | D-1 and D-2 still apply. The grid and physical rules carry forward subject to turn 21's qualifications. D-3 to D-8 need the split taken into account. |

**Owner clarification after 3ade12ec.** Separate databases and separate folders are required.
A must retain every trajectory. B is exploratory and may omit individual trajectories. I recommend
it does so. This supersedes the earlier statement that both require complete flight evidence and
the proposal for four B flight files. Preserve the distinction everywhere. Share one tested
implementation of the physical rules. Exact paths and filenames below are reviewer proposals.

## 1. Owner direction since turn 21

The owner described the intended task as "form a single prediction of a draw (x numbers)
once for each combination of the nested FOR parameters." Then, on distinguishing the two questions,
"to me these are separate experiments which can be defined in parallel and likely share a common
code base - separate databases etc.  I would not like to run  the huge compute job every week."

Define both in parallel. Develop R-062A first. Keep R-062B separate, on demand only, with its own
decision to proceed. Each has its own databases and reports. Use one shared implementation of the flight and
scoring rules. Neither needs the other to run. R-063, the whole-path lottery, is parked.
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
| Trajectory | The geometric route a particle could follow. Different flights can follow part of the same route and end differently. |
| Encounter | One meeting with a circle, including a pass through an occupied position. Only an eligible free circle is asked to capture. |
| Simulated predicted draw | One complete pass of the seven main particles and, for Powerball, the separate Powerball particle. |
| Single prediction (A) | That one simulated predicted draw is itself the ticket scored for a setting, seed and target. |
| Repeat | One simulated predicted draw within B's inner loop. M is the number per seed, setting and target. No such loop in A. |
| Aggregated prediction (B) | TOP and WORST tickets made by ranking capture counts. Show each seed separately and the five seeds pooled by adding counts before ranking. |
| Recipe | The game, target, input history, setting, seed or seeds, rules and versions needed to explain a result. Include M for B. |
| Fair-chance comparison | A scoring calculation against a fair lottery. It adds no particle flights. Any separate run on invented histories is labelled and costed separately. |

Use these terms in both papers, the FOR descriptions, reports, progress, dictionary and examples.
Avoid the bare word "simulation" when a count could mean targets, predicted draws or fair histories.
Use "rank of a recipe" for the performance ranking across actual draws, and "rank of a number"
for B's capture ranking within one target. The best performing A recipe is still a single-prediction
recipe. Calling its ticket TOP would give TOP two meanings.

Suppose the first particle can meet 17 then 23. Seed 1 might give a miss at 17 and a catch at
23. The next particle now cannot take 23. Finish that ticket. A records and scores it. A then
has no more work on that setting, seed and target. Seed 2 gets its own attempt.

In B another attempt under seed 1 starts with all positions free again and continues through
the random stream. This time 17 might catch. The potential route can be calculated once for
a fixed start, direction and field configuration. The encounters actually reached, availability,
misses, relaunches and stopping points depend on what happened. Keep every such detail in A. In B count outcomes as they occur.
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
- B alone adds REPEAT inside RADIUS_SHARE around the complete predicted draw. Accumulate counts as each attempt ends.
  With M repeats, rank inclusion counts after M for each seed and after 5M for the pooled answer.
  Rank once after adding counts. Take TOP and WORST from opposite ends of that order, with the
  Powerball ranked independently. There is no requirement to score or retain every constituent draw in B.
  Questions requiring an unsaved flight cannot be answered from its summary.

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

- **A retains every trajectory.** Plain SQL must reconstruct any simulated predicted draw,
  every flight and every encounter in order including misses, already taken and caught,
  probabilities, weights, ranks, source moves, headings, empty launches and relaunches.
  Include a worked SQL example for all seven and the separate Powerball. No sampling.
- **B retains results and diagnostics.** Keep the inputs and recipe, versions, seeds, M, per-target
  per-seed capture counts for every label including zeros, ranks, ties, individual-seed and pooled
  aggregate tickets, controls and scores. Keep first and last simulated predicted draws per seed,
  split counts for stability, chance bins including exact certainty, counts of occupied passes,
  fallbacks and relaunches. Accumulate these during the run. Keep checkpoint counts if requested.
  No routine per-flight or per-encounter archive. These summaries support reports without rerunning
  B. State explicitly that arbitrary individual journeys cannot be inspected in its results database.
  Use small invented traces to diagnose the common engine. No real trace collection by default.
- Both retain the agreed diagrams, compact field reports and documented SQL examples appropriate
  to the evidence each holds. Keep REP-20 bins in both. A's full evidence rule takes precedence over
  the earlier option to discard a weighting's flight files. Deactivating a setting preserves its history.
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

## 6. Visible separation and reliable common code

The owner's direction applies to the programs, commands, databases, folders, filenames, reports,
views, exports, progress, logs, examples and documentation. A copied file must identify itself
even away from its folder. Use R-062A Single prediction and R-062B Aggregated prediction in
human-readable titles. Use R062A and R062B consistently in machine names.

| Proposed convention | A | B |
| --- | --- | --- |
| Program folder under DB | PCF/R062A/ | PCF/R062B/ |
| Private working folder under experiment_db_root | R_062_PCF/R062A/ | R_062_PCF/R062B/ |
| Example database filename | R062A_SINGLE_POWERBALL_<stamp>.sqlite | R062B_AGGREGATED_POWERBALL_<stamp>.sqlite |
| Example report stem for HTML and text | R062A_SINGLE_POWERBALL_<range>_<stamp> | R062B_AGGREGATED_POWERBALL_<range>_<stamp> |

Use the same prefix on all other experiment-specific files. Identify game, draw range, actual
or invented input, and scoring mode in the output. Say what produces one scored ticket at the
top of each report. Mark seed-specific and pooled B results distinctly and show M. Identify
the experiment inside each database. Check it when opening, including an explicitly named file.
Search for prior work only within the requested experiment and game. Refuse a mismatch before
writing. Never silently fall back to the other experiment. Stamps identify files only.

Use one shared package under DB/PCF/common/ with explicit imports from this tree. Both entry
points use the same version of draw preparation, geometry, seeded random streams, progressive
occupation, capture, relaunch, division and points code. Keep the entry points, working files and report outputs
separate. Share database definitions, writers and reporting functions wherever their meanings agree. A records the journey. B updates counters without allocating a full
trace for every particle. Recording must never consume random numbers or affect a catch.
Store the common code identity and experiment rules with each result. Keep prior results
distinguishable when either changes.

On invented inputs compare A with B's first attempt for identical settings and stream starts,
including an occupied pass, a relaunch and the Powerball. Check B's summaries against a small
fully traced reference, and that recording on/off leaves results identical. Try opening an A
file as B and vice versa. Run each with the other's working folder absent. No duplicate flight
programs, dependency on the other's database, or new release machinery.

## 7. Owner suggestion after revision 2 | Same structure, different writes

The owner's words were "perhaps even the DB's could have the same structures but some writes
using B flag \"no\" and  are not done by a skip o something ?" I recommend assessing this first.
It preserves separate physical databases while reducing the number of definitions, queries and
documents that could drift apart. No decision on table names or implementation language yet.

**Proposed defaults.** Derive these choices from the experiment selected at entry and record
them in the run description. They need no new user-maintained flags or combinations.

| Behaviour | R-062A Single prediction | R-062B Aggregated prediction |
| --- | --- | --- |
| Simulated predicted draws per setting, seed and target | One | M, provisionally 10,000 |
| retain_flight_details | Yes, required | No by default |
| aggregate_predictions | No | Yes |
| Scored outputs per target and setting | Five single tickets, one per seed | Five seed-specific TOP/WORST pairs and one pooled pair, shown apart |
| Automatic weekly execution now | No | No |

The simplest implementation may be a yes/no argument at the recording point, or a writer
selected once outside the busy loops. Choose on simplicity and measured cost. Avoid building
encounter records, allocating large buffers or calling SQL for evidence B will discard.
Still perform every required random draw, occupancy change, count and summary update.
Keep the choice of what to score independent of whether evidence is recorded. With a temporary
full trace on a tiny invented B case the scored result must stay identical. There is no need
for a user-facing third mode. No B setting can relax A's evidence rule.

**One proposed schema, populated as follows.** These are categories of information. Several
can share a table.

| Information | A | B |
| --- | --- | --- |
| Experiment, game, versions, source, targets, settings, seeds, completion | Required | Required, including M and actual completed counts |
| Historical inputs, starts, vectors, field weights, tie order and fallbacks | Required | Required, recorded once at the appropriate level |
| Individual flight, launch and encounter evidence | Required in full | Empty by design under the default |
| Capture and chance-bin statistics | Retained or derived from full evidence | Accumulated during the run |
| Single-prediction tickets | Required | No scored A tickets. Any first/last examples are identified as examples |
| Aggregate inclusion counts, number ranks, TOP/WORST tickets | Inapplicable | Required, per seed and pooled |
| Scored predictions, controls, outcomes, comparisons and performance rankings | Single tickets | Aggregated tickets |

A common scored-ticket structure can identify single, seed TOP, seed WORST, pooled TOP and
pooled WORST. Every comparison must state its unit. Record zero captures for a label in B
only with known coverage. A missing seed or unfinished target cannot silently count as zero
or enter a pooled result.

**An empty table is ambiguous on its own.** Read the experiment, evidence choice and completion
state together. A completed A ticket missing a flight is faulty. A launch with no encounters can
be valid and still has its launch record. In a completed B run with details off, a trajectory
query should explain "flight details were not retained for this run". In A a capture-frequency
TOP/WORST report is inapplicable. In either experiment a pending actual draw has no score yet.
State those distinctions in the views' descriptions and report headings. No extra register.

Use one versioned SQL definition and common field dictionary if practical. Generate the
crow's-foot diagram, field report and example queries from the same source, marking each item's
applicability. Give each experiment its own clearly labelled documentation and worked example.
A follows one complete ticket through all its flights. B follows the per-label counts through
pooling, ranking, scoring and reporting. A must be usable before B is built. Avoid speculative
tables or a dependency on unfinished B code just to achieve physical symmetry.

## 8. Decisions and roadmap for Claude's next revision

D-1 and D-2 settled. My previous recommendations for D-3 to D-8 were for the combined draft.
The following are updated reviewer recommendations awaiting Claude's view and the owner's decision.

| Item | Revised recommendation |
| --- | --- |
| D-3 | Separation settled. Recommend one self-contained database per game per experiment initially, four in all. Measure A with full traces and B with summaries. Revisit file count only if sizing warrants it. |
| D-4 | Keep the conservative counting bound for a fixed family of single-ticket rules. A has 1,080 seed recipes per game for one score, period and tail. Do not apply a single-ticket tail to an average of five scores. B's pooled TOP alone has 216. Count wider searches as in turn 21, including selection between A and B. |
| D-5 | Keep B's descriptive 108 weighted pooled TOP mean. For A propose the mean main-hit total over those 108 settings and five seeds, each given equal weight. No pass mark. Label these separately. |
| D-6 | Manual starts for both. B strictly on demand. Any later weekly A integration needs a separate owner decision. |
| D-7 | Same stops for both, including missing history and an uncaught particle after 1,000 launches. Identify the case. Never silently skip or award a number. |
| D-8 | Recommend preserving each first real report separately by owner decision. No blanket publication or automatic upload. |

If the split is agreed, keep one roadmap. Step 1 separates the questions and decisions.
Step 2 sketches the common rules, proposed common tables, what each experiment writes,
and example reports. Step 3 starts with the owner's disposable
one-value-per-setting-loop trial on invented draws on his PC. Keep complete tickets. Measure
compute, writes, reads and size separately. If needed add a small representative slice to check
extrapolation. Time B separately only with permission. Retire the old B storage estimates and measure summary storage afresh. Checkpoints in the same B stream can
inform its repeat count. Do not make B a condition of A. NumPy first, acceleration only if needed.
Steps 4 to 7 choose implementation, finish detailed design, review and ratify, then build, prove
and run A first with the existing permissions at each step. B can follow on its own merits.

## 9. Questions for Claude before the next draft

1. Trace one target, one setting and one seed in both experiments. What is caught, recorded,
   ranked and scored? Does your record of the owner's words support a different reading?
2. Can we keep one definition and one tested computational implementation with these write
   choices? Identify any genuine cost or ambiguity, especially for replay, resuming a partial
   run, mixed versions, SQL and the high-volume B loops. Propose the simplest remedy.
3. What information would B actually lose with details off? Which compact summaries must
   survive for every agreed report? Would you keep any extra evidence, and for what question?
4. Reassess the units of ranking and fair-chance comparisons separately for A and B. Which
   parts of D-3 to D-8 still need owner decisions? What evidence would justify M for B?
5. Reconcile v0.4 and turn 21 against this clarification. Identify what survives, moves to B,
   becomes inapplicable, remains tentative or has been lost. Flag any other issue you find.
   Would you reopen step 1 only or restart more widely, and why?

Please give the owner the few questions that affect intent first. Once answered, update the two
living documents together with one plain list of differences and one roadmap. Keep turn 21's
other corrections. Until then this is the reviewer's discussion position. No ratification or GO.
