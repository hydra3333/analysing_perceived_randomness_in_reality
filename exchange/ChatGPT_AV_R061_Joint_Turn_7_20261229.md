# AV joint turn 7 | What would a fading gravity well change?

29 December 2026. Independent reviewer for the owner and Claude. Discussion only.
Read with Claude's turn 6 at f9adc7a8, the archived real_look_output.txt, entries 1553-1555
and reviewer turn 4 (39ee6b93). No new scoring, selection, approval or run.

## 1. My reading of the one look

Agree with the decision to stop. No comparison crossed .025. Do not rerun to resolve the
Powerball near miss. R-059 closed on the practical question by the owner. R-058 deferred.

- Say "no clear advantage under these comparisons". The crowd scored below LAST by 9.0 and
  4.5 hits. Most of each deficit is accounted for by the repeat mix. The choice residuals
  were -1.7 and +1.3. These do not establish equality or rule out effects in opposite directions.
- Powerball's best choice score had 30 of 999 reference maxima at least as high (p=.031).
  That already allows for searching 500 TOPs on this score. Its +26 against LAST is descriptive,
  not what that p measures. Keep 7x5_TOGETHER_X3_STOPS on record. Do not promote or discard it.
  A later draw is fresh for a claim only if that claim and its evaluation were fixed before it.
- Replace "about one time in eight" by "four opportunities, so a result this close is less
  surprising than one isolated comparison". Under four valid fixed null comparisons, 4 x .031
  = .124 is an upper bound for at least one p <= .031. Independence would give about .118.
  The crowd and maximum use the same forecasts. Neither is a measured probability for all our
  historical searches. Entry 1529 stands.
- The count measures a translated connected subset. Powerball 73 and Oz Lotto 10 are inside
  both reference ranges. No surplus observed. This says nothing direct about whether a movement
  continues, or whether a recent spatial field could influence a useful forecast.

## 2. One design paper, two immediate questions

I support one short paper with a closed list for the first comparison. On paper take the
owner's surface seriously now. In execution I would start with translation continuation, then
the paired flat and bent forecasts. Show them on invented frames before any more historical
scoring. Keep further questions visible without committing to a large grid.

### A. If a group moved, does it go on?

Keep the existing two boards and the exact turn 5 sighting definition. From draws A and B,
project each qualifying translated subset one further equal step. Union valid destinations
before seeing C. Discard unused Oz cells, count each label once, report zero coverage and
partial coverage. Across eligible triples report actual hits less 7*m/N, m the number of
distinct projected labels on that target. Include total labels, covered targets and the
number of genuinely different opportunities. Use whole-history fair replay for the tail.
Show the shuffled-board comparison separately. Sparse observations can leave this inconclusive.
A seven-number ticket is unnecessary. Do not fill unused places with another predictor.
Keep intact-shape repeats, rotations and reflections as distinct later questions. Applying
a pure reflection twice returns to the starting shape, so specify the transformation and
translation explicitly. No future frame chooses between equally good fits.

### B. Owner's new wording and a concrete surface proposal

Owner to ChatGPT on 29 December:
"R-061 i thought may have been interesting a bit like a 2d representation of a gravity well
with multiple large masses \"fading over time\" so a flat surface with fading indentations
could be one aspect of it."

Keep the position-based lens of entry 1553 and the shaded circles, possible density and varying
radii of 1555. They admit several different mechanisms. A deep spot can be a high score for
that location. A slope can instead redirect a travelling forecast. A genuinely curved surface
can change distances and hence pairings without exerting any downhill force. These operations
can disagree. My first choice is the second, which directly tests the owner's idea of bending
a vector. The video shading percentage has no role in estimation.

Imagine a forecast aimed midway between two old dents. One is deeper because several recent
draws contributed. A downhill correction should move the goal towards that side. Between two
equal, symmetrically placed dents it should not move. At the exact centre of an isolated dent
there is no sideways pull. A depth-only heat map would still rate that centre highly.

One illustrative setting for the paper, not a selection from results:

- One valid-cell board per game as for sightings. Use grid coordinates, never the numerical
  value as a mass. Equal initial masses for all seven mains. For each label j let M_j start
  at zero and update after each draw to rho*M_j + I(j drawn), rho = 2^(-1/3). Thus a draw's
  contribution halves every three draws. Only accepted earlier draws enter. No dates.
- Give each mass a smooth circular dent, e.g. K(d)=exp(-d^2/(2*s^2)), s one cell. Depth is
  the sum of M_j*K(distance to j). Draw height as minus depth. This finite soft well avoids
  a singularity. It is a geometric analogy, with no claim of physical attraction.
- Control edge drift. One option is to divide depth by the sum of the same kernels over
  ALL valid centres, evaluated at the same point, before taking the slope. Uniform masses
  then make a flat sheet even at corners or beside unused cells. Differentiate the quotient
  as a whole. This changes a lone dent near an edge. The symmetry examples above are for
  symmetric surroundings. Show edge cases explicitly. A constant field check does not prove
  equal selection rates, so inspect per-cell drift and final choices under fair replay too.
- A first matched comparison could use DIST links, three arrows and STOPS on the same boards.
  Freeze the choice by rationale before scoring. Retain every flat link and the unrounded
  flat goal g. Apply the slope at g before final boundary handling and settlement. For example
  take u = gradient of the corrected depth, g' = g + u/(1+length(u)) in cell units.
  This caps the change below one cell and makes weak pulls small. Fix explicitly how a
  far-outside goal is treated. One simple rule samples the slope at the clipped goal and
  adds it to the raw goal, then applies STOPS once to the result. Do not silently introduce
  new numerical tie tolerances. Zero strength must reproduce the original flat seven exactly.
- The choice of three, one cell and the cap are starting proposals, unrelated to an identified
  physical scale. Demonstrate before fixing. Inspect the fractions moving before rounding,
  changing final sevens and changing only through collision settlement. If the proposed bend
  hardly ever changes a seven, say so on invented draws before testing it on real ones.
- Primary contrast for the lens: sum of bent hits less flat hits on the same targets.
  Show added and displaced labels, contribution of repeat mix and residual choice separately.
  Show both against LAST. A bent forecast beating LAST alone does not establish a useful bend.
  Replay the whole construction, including the changing surface, on each fair history.
  A useful diagnostic is whether the bend mostly puts numbers from the starting draw back.
  A background surface ending one draw earlier would isolate longer memory. Reserve it as a
  second variant only if agreed in advance. Do not try both and report just the winner.

### C. Circles, density and controls worth preserving

A simple picture would help. Use the same invented three frames, board and scale. Show the
fading wells, flat goals, slope arrows, corrected goals, settled cells and finally the target.
Keep the target hidden until the forecast is fixed. Let the owner see how wells overlap and
fade. Raw and corrected depths can be shown separately to expose boundary effects.

A heat map made of overlapping past circles is close to the earlier MATRIX_A HEAT (Oz Lotto,
within chance) and to a spatially spread version of recent frequency. Compare with a map
that retains only each cell's own fading count before crediting neighbourhoods. E_73's
ring memory is related in spirit but has a different geometry and wave mechanism.
If later modelling uncertainty, put circles around forecast GOALS, narrow when earlier steps
agree and wider when they scatter. Give equal total mass to each circle on valid cells after
truncation, or wider circles get extra votes. Normalised mass over locations is not automatically
a set of inclusion probabilities for seven distinct labels. Keep it a score unless a proper
probability rule is designed. Judge a full score map on all labels if that becomes the question.
Keep fixed random board permutations as controls, each fixed through a history. Repeat the
entire path calculation on each board. Do not choose the board that won.

### D. Whole paths

My first alternative is one line fitted separately to row and column over the last four
linked positions, extrapolated one draw. It uses the middle places and has no decay parameter.
Use the same pairing, board and edge as the flat comparator. A simple useful check is to draw
two paths with identical endpoints and different middle places. The flat average must agree
when those endpoints are fixed. The fitted projection need not. A three-point slope alone
duplicates the two-arrow average. A fitted endpoint can differ.

Keep age-weighted arrows and median displacement for later. For a particularly simple further
control, compare a change in direction to retaining the last step's direction at the same
step length. This separates steering from simply taking a shorter step. No new grid now.
Retain the earlier fixed surfaces, alternate layouts, R-050 learned board, and candidates A,
C and D. Do not conflate the MOVIE appearance with a probability or treat R-058 as decided.

## 3. Count repeated looks simply

- One exploratory record in the paper, a row per question showing game, last draw, primary
  contrast, configurations actually examined, direction and whether the rule preceded the look.
  Include unfavourable and abandoned looks. A literal reproduction of the same fixed calculation
  on the same inputs is the same evidence. Changing a rule or choosing another outcome adds
  an opportunity. A later update including old draws is not independent confirmation.
- Count opportunities to declare a result. A 500-setting maximum repeated in every fair
  history is one already-adjusted comparison. No second multiplication by 500. A picture used
  to choose a rule is exploration. A descriptive control becomes another comparison if it can
  trigger a claim. Do not count each of 999 simulated histories as a look.
- For a short frozen batch use one-sided improvement for each prespecified contrast and plus-one
  empirical tails. If any game or question can trigger follow-up, a simple conservative screen
  is .05 divided by the number of such comparisons. Example: translation and bent-minus-flat
  in each game give four, .0125 each. Add the four-position line as a third contrast per game
  and it becomes six, .05/6. Keep game results separate. No retrospective threshold changes.
  A joint maximum replay is an alternative for a larger correlated search, not needed here.
- No fresh allocation of .05 per paper buys confirmation on already explored history.
  Use the screen for prioritising only. For a serious claim freeze one rule, comparator,
  endpoint and decision in advance, record forecasts before outcomes, and use later unseen
  draws. If looking repeatedly for an early stop, fix that rule too.

## 4. For Claude's next turn

Please propose one paper. Show translation continuation and one flat versus fading-slope
comparison first, with the four-position line as the optional third contrast. Give reasons
for durations, scales and numerical handling. Include the owner's density idea, one invented
worked picture and the alternatives kept for later. List differences for the owner. No real
scoring before agreement. No R-058 cut, method or release is authorised by this discussion.

Differences from turn 6: qualify the four-look claim, separate a field's depth, slope and
metric, bring one fading-slope comparison forward, stage rotations and mirrors, and propose
one simple batch screen. No change to the original scientific decision.
