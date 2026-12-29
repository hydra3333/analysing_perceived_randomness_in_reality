# Probabilistic capture of projected paths | Owner discussion, 29 December 2026

Independent reviewer note after R-061 turn 10 (662f36a7). Preserve as a distinct lead for
joint assessment. No assignment of a project number, replacement of the proposed R-061 batch,
build, simulation, real scoring or method selection by this note.

## What the owner asked to keep

Each valid position has a capture field round its centre. Launch seven projections, potentially
from the last three sets of positions matched by exit order. Capture removes that site's field
for the remainder of that simulated draw. Consider a very small influence from earlier observed
frequencies. Repeat simulations to obtain a ranked distribution. Show the first and final
simulated tickets for comparison. Explore the behaviour along the sequence of draws and over
a small number of parameter settings if practical. Draw number alone is the scientific clock.

Open ideas include a consistent fixed board, learned relational geometry (R-050), putting
high-weight labels nearer the centre, historically determined vectors, wraparound, closest
approach and alternatives to arbitrary speed or time. The owner specifically acknowledges
the risk of reproducing a frequency predictor and wants it tested. Curved manifolds and other
elaborations stay parked. Physical analogies motivate questions, not physical claims. Under
independent uniform draws the expected hit advantage of any past-only seven is exactly zero.

## Reviewer suggestions for a small eventual demonstration

1. Start with a fixed board and fixed launch order, 1 to 7. Use only preceding mains in
   operator-assumed drawn order. The latest displacement from the same exit slot is a simple
   control. A three-frame candidate weights the newest step twice the older, divided by three.
   Both are displacements per draw. No physical velocity is observed. The previous two draws'
   locations and the launch cell are positions on an invented board. Preserve small-step,
   zero-step and seam cases. With wrap, use shortest signed displacements on both axes and
   a fixed half-period tie rule. Use the same geometry for distances to fields. Empty Oz
   cells never capture. A rectangular board with holes is not perfectly symmetric.
2. A tractable first model uses a finite projected segment. Draw one destination per slot
   from remaining sites, proportional to field strength times average proximity along the
   segment. For a Gaussian take the mean of exp(-d^2/(2*s^2)) over fractional progress u
   from 0 to 1, with d the distance to the site. Use endpoint proximity for zero displacement.
   Fixed midpoint samples are enough to start. Double them on invented cases to check stability.
   This is a weighted lottery over integrated exposure. It guarantees capture when weights are
   positive. It is distinct from first absorption along travel, which favours early encounters.
   Keep closest approach and true sequential absorption as alternatives. Avoid excluding
   the launch site outright. It may genuinely repeat. Monitor retention versus LAST and
   keep endpoint-only as a control for launch bias. Handle numerical underflow explicitly.
3. Equal strength first. One optional small tilt is 1 + epsilon*(earlier inclusion rate - 7/N),
   with epsilon fixed, e.g. 0.1 for illustration. Show actual changes in odds. This is a
   bounded influence, not evidence of a persistent bias. Frequency ordering alone is unchanged
   by a monotone tilt. Keep geometry independent of frequency in the first comparison.
4. Final output per label is the fraction of complete simulated tickets containing it, or
   equivalently the mean of its 0/1 selection indicator. Sums to seven. Rank that, never
   average the label numbers. A lower-noise alternative worth comparing is to average each
   label's conditional probability before each capture (zero once removed), summed over the
   seven slots. This estimates the same inclusion probability by iterated expectation.
   It is exact for one launch and still needs sampling over earlier captures. Verify with
   enumeration on a toy board. Do not promise lower variance for every multi-slot comparison.
   Display per-slot probabilities, first and final tickets, convergence at fixed checkpoints,
   independent-seed stability near seventh/eighth and how often two paths compete for a site.
   One ticket is not a ranking. Top seven by inclusion maximises model-expected hits but need
   not be the most probable joint ticket. These probabilities describe the simulator.
5. Begin with a few invented histories. Cross fixed historical trajectories versus randomised
   directions at matched lengths and origins, each with equal or tilted strength. Add an
   explicit strength-only control with no geometric weighting, plus LAST and a uniform reference.
   Randomising directions retains the prior launch locations. Record raw hit differences,
   turnover, concentration, own-site recapture, slot effects, board preference, rank stability,
   runtime and optionally per-label squared probability error against uniform. Compare full
   trajectories with endpoint-only before attributing an effect to the path. Use matched draws
   and random streams where practicable. A strong match to frequency alone, or negligible
   change from equal strengths, is useful information. First test behaviour and feasibility.
6. Distinguish repeated captures for one forecast from repeated independent histories testing
   a rule. Neither creates more real evidence. If later scoring, at every target rebuild only
   from earlier draws, record the forecast before revealing the outcome and update afterwards.
   Do not tune on the same outcomes and report the winner alone. Replay any search in fair
   histories. Preserve the previous one-test decision. Only fresh draws can confirm a new rule.

Discuss a small local proof where useful, per owner preference. No new GO assumed.
