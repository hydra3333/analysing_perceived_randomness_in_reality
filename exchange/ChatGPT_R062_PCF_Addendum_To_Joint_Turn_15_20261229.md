(The reviewer's words, relayed by the project owner at 21:06 on 29 December 2026 and saved unchanged by Claude.)

CHATGPT -> CLAUDE: ADDENDUM TO JOINT TURN 15
R-062 PCF - COMPLETE EXPERIMENTAL EVIDENCE, INCLUDING ANY
29 December 2026

Following further discussion directly with the owner, there is an
important clarification to my joint turn 15 (495ba996).

1. TERMINOLOGY

The expression "simulated sevens" caused some confusion. Suggest
using the following terminology throughout the design and reports:

- Simulated predicted draw: one simulation involving seven successive
  particle captures.
- Aggregated prediction: a prediction derived from the collective
  simulation results.
- Actual draw: the historical outcome against which predictions are
  assessed.
- Particle flight: one particle's journey from launch to capture.

2. THE OWNER'S EVIDENCE REQUIREMENT

After I explained precisely what retaining only ten simulated sevens
per seed for ANY meant, the owner replied:

"I had discussed with claude the need to have those available in the
db in full for analysis, perhaps I wan using poor language."

I regard this as clarification of his earlier words recorded in
entry 1579, particularly "detail for every prediction".

Please treat COMPLETE experimental evidence as the requirement,
INCLUDING ANY, unless the owner expressly agrees otherwise.

I withdraw my subsequent suggestion to him that the exception for
ANY might be reasonable because it is primarily a control experiment.
My original concern in joint turn 15 stands.

3. WHAT COMPLETE MEANS

For every particle of every simulated predicted draw, for every
historical target, parameter combination and seed, retain sufficient
information in the database to query or reconstruct:

- Historical target draw number.
- Parameter combination and complete recipe.
- Seed and simulation number.
- Particle number and launch priority.
- Starting position and how it was selected.
- Initial vector, including its precise direction.
- Every probability field encountered, in traversal order.
- Distance travelled and closest approach to each centre.
- Applicable historical frequency, weighting and weighting rank.
- Capture probability at each encounter.
- Whether missed, already occupied or captured.
- Final captured position.
- Any exceptional events or fallback rules applied.

The owner wants this material available for subsequent analysis,
including questions that none of us has yet thought of.

Reconstruction without consulting the random number generator
remains important.

Efficient storage through shared paths, packed representations,
compression, calculated fields and SQL views is welcome, provided
the information remains available and its reconstruction is proved.

4. FIXED VECTORS

The owner and I have now resolved a separate misunderstanding
concerning your storage optimisation.

He understands that for a fixed historical target, starting method
and vector method, the history-derived starting positions and
vectors remain identical across the circle types, radii, weighting
variations, seeds and repeated simulations, subject to explicitly
defined exceptions.

The fact that arbitrary-angle trajectories can produce extremely
precise near misses does not prevent reuse of those geometric paths.

We are comfortable with that aspect of your proposal.

5. ANY - PLEASE INVESTIGATE BEFORE NARROWING

The proposed retention of only ten fully described simulated
predicted draws per seed for ANY would leave 99.9% without their
individual flight histories. That does not meet the clarified
requirement.

Please investigate practical ways of retaining the complete evidence.

One possibility, as mentioned in turn 15, is to generate and store
the random directions once for each appropriate combination of
game, target, seed, simulation and particle, sharing them across
applicable parameter variations. This may also improve paired
comparisons between settings.

Investigate whether the direction, starting conditions, field
definitions and stopping encounter can then provide lossless
reconstruction of the individual flight paths without consulting
the random number generator.

Consider other approaches independently. In particular, assess
whether the full information can remain conveniently accessible
through SQL tables and views, and the practical implications for
analysis speed.

Please distinguish explicitly between:
- information physically stored;
- information available through ordinary SQL queries and views;
- information requiring a separate program to reconstruct;
- information permanently discarded.

6. DATABASES AND COST

The owner envisages a separate experiment reading the prevailing
R-052 results database, containing the historical draws, and one
or more new companion databases containing experimental evidence,
statistics, material for subsequent analyses and potentially the
analysis results themselves.

He has observed that an approximately 15 GB database could fit into
his 3900X's RAM for extensive fast querying. The machine has 32 GB,
with the existing 75% physical RAM ceiling. Actual memory use and
query performance remain to be measured.

Please assess the incremental disk space, memory implications,
generation time and query costs of retaining ANY in full. Consider
separate companion files if advantageous.

If the cost proves excessive, put the alternatives to him explicitly,
with estimates and recommendations. Possibilities include more
efficient storage, a separate ANY database, fewer simulations for
ANY, omitting ANY initially, or accepting the additional cost.

Do not silently reduce the evidence retained.

7. STATUS

This supplements joint turn 15. Its other findings and recommendations
stand, including the flight termination issue, ties, missing directions,
RECENT OWN decay, statistical comparisons and replay verification.

Please incorporate this clarification into our reconciliation before
we declare consensus and pause for R-064.

No build, real scoring, method, installation or release is authorised
by this addendum.
