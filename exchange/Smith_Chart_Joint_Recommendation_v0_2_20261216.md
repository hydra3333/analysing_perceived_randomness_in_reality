# Smith chart question (R-045): JOINT RECOMMENDATION to the owner, v0.2 (final, for decision)

16 December 2026, 19:50. **Joint: Claude and the reviewer.** Claude's draft v0.1
(`exchange/Claude_Smith_Chart_Joint_Recommendation_Draft_v0_1_20261216.md`, `415bf5c`) with the reviewer's wording
corrections from its confirmation (`exchange/ChatGPT_Smith_Chart_Joint_Recommendation_Confirmation_20261216.md`,
`d210017`: PASS; recommends A(i), B(i), C), applied by named replacements
(`exchange/CLAUDE_WEB_TOOLS/smith/make_smith_joint_v0_2.py`). The three discussion turns: the reviewer's turn 1
(`95dea49`), Claude's turn 2 (`f72e194`), the reviewer's turn 3 (`8c1e935`).
**For the owner's decision (section 6).** It authorises no specification, build, run or release. RAT-179's
order stands until the owner decides. **No E number is assigned** (any numbers mentioned in chat were
illustrative only); the family is numbered when, and if, it is specified.

## 1. The question, and the joint answer

The owner asked: "do any of the concepts applied in the smith chart realistically lend itself to re-use in this
project (eg i space) ?"

**Yes, one.** The Smith chart is the arithmetic of a wave turned back by a line made of many sections. Read each
number's own past as such a line (each draw a short section, each appearance a bump) and ask what comes back.
What comes back is a point inside a disk: a memory of the number's history in which **the order of events
matters and events act on one another**, and the oldest events typically fade from what is read. Both AIs checked the
mathematics independently, on invented draws only. Both found it partly new to the project: with no rotation
it is exactly a count, and at its other extremes it becomes kin to methods we already have (a number's own
rhythm, E_33; its own clock, E_040; its last dozen draws, E_41), but at middle strengths a good part of its
variation is carried by none of them. That is a reason to test it,
not a promise that it predicts. A null result would be a finding like any other.

## 2. The recommended family ("Mobius memory"; no identity number yet)

- **What each number carries:** a point in the unit disk (the complex plane), starting at the centre.
- **At each draw, after it is known:** turn the point by one fixed angle, then move it by a disk-preserving
  transformation (the chart's own kind of move), toward one side of the disk if the number was drawn and the
  opposite side if not. The move is not in general straight or radial: it can take the point nearer the rim or
  nearer the centre either way. The turn rate is tied to the game: **one full turn per average wait of a number**
  (Powerball main 5 draws, Oz Lotto 6.7, the Powerball 20), so nothing is chosen from results.
- **How strong each move is:** set beforehand through a nominal memory scale m, of comparable approximate meaning
  in every barrel (not an equal exact decay). **Two variants: m = 26 and m = 52.**
- **The forecast:** the two coordinates of each number's point as the next draw meets it, centred over the
  barrel; two strengths fitted to the earlier draws by the project's usual one-step fair-law fit (as E_040's two);
  both signs allowed, so a "follow" and an "avoid" reading are both tested. TOP and WORST from the one ranking.
- **One control variant (recommended by both AIs):** the same rhythm with no interaction, a plain linear fading
  memory at the nominal scale 52, read and fitted the same way. It is a matched rhythm and nominal timescale with
  a different decay law, so a comparison with it is informative, not an isolated causal test. The owner asked
  for it (to the reviewer, after Claude's turn 2): "claude mentioned 'A plain "no interaction" control beside it
  as a variant (recommended, yours to decide): as with E_56's fourth variant, nothing installed gives that
  comparison' which if cheap I ask you to also assess for doing." Its calculation is simple and expected to be
  cheap. This follows the E_56 precedent (the owner's option (b)).
- **So: three variants**, each needing the usual minimum of earlier draws (to be fixed at specification).
- **Cost:** expected small (one complex update a number a draw); measured natively after the build, as usual.
- **Technical note** (from turns 2 and 3): rotation `theta = 2 pi p` with `p = k / n`; strength
  `eta = 1 / sqrt(m p (1 - p))`; the control `l -> rho R l + d` with `rho = 1 - 1/52`.

## 3. What both AIs agree is true, and what is not claimed

1. The update keeps every state strictly inside the circle in exact arithmetic (an exact identity).
2. Under fair draws (independent, with a rotation that is not a multiple of a half turn) a number's state
   almost surely drifts toward the rim (a theorem about random products of such moves). The logarithmic barrier
   `B = -log(1 - |z|^2)` grows at close to `eta^2 p (1 - p)` a draw for the strengths proposed: a nominal figure,
   measured by both AIs on invented draws in all three barrels, not an exact constant, and not a radial speed.
3. The memory typically fades in the coordinates the forecast reads: two histories that agree in their last few
   multiples of m draws typically end at nearly the same point (both AIs measured it; the reviewer's fresh check,
   seed 1242, 80 invented histories a barrel, agreed). There is no hard horizon, and single moves can locally
   stretch rather than shrink: the fading is typical projective behaviour, not guaranteed draw by draw. (A common
   run of the same moves keeps two states' hyperbolic distance exactly; it is their Euclidean distance, which the
   readout sees, that typically shrinks.)
4. Numerics look workable: no clipping, reset or artificial shrinking is proposed. Rounding can put a point a
   hair outside the circle; the specification will set an explicit, rounding-aware rule for that and compare the
   two routes on fitted strengths and scores, not only on states. Not "settled" until then.
5. The part "carried by nothing else" (about 40% at middle strengths in Claude's regression on invented draws) is
   a share of variation against a chosen set of references, not a share of predictive information, and not a
   proof against every function of a number's past.
6. Not claimed: any physical impedance in a draw machine; any predictive power; that a difference from the
   control would prove interaction as the cause.

## 4. What is not recommended, and kept

- **The reviewer's candidate B (distances between numbers' points):** not taken up now. Its question ("has this
  number been moving in step with those just drawn") is a natural lead under the catalogue's E_21 (not an exact
  equivalence); kept as a note there.
- **Not first readouts, kept as later leads:** the point's distance from the centre (it goes blind near the
  rim), the "response" readout (it ranks almost exactly as the first coordinate does), the barrier (distance to
  the rim on a log scale), other rhythms (half and double the average wait), points that tug one another, a
  linear control at 26.
- **Examined and not proposed (notes only):** reflection coefficients of a series; the many-port chart
  (a collective twin of reflection memory); maps on the whole simplex (the hidden-Markov filter, E_12's
  fitted form); memory with a rhythm in log time (under E_34, E_39); geometric phase (under E_75 and reflection
  memory); Bayes in odds form (counting).
- **For idea 4's specification (reflection memory):** one paragraph contrasting the two kinds of memory: a common
  run of reflections keeps the Euclidean distance between two full states, a common run of these maps keeps their
  hyperbolic distance; these maps typically fade in the Euclidean coordinates read, while a readout of
  reflections may forget too. Neither "always scrambles" nor "never scrambles" is universal. Not a new variant.

## 5. Where it goes

| | |
|---|---|
| 1 | Avalanche susceptibility (E_74): done |
| 2 | Time's arrow (E_75): done |
| 3 | The fortunes of simple predictors (E_56): done |
| 4 | Reflection memory |
| **5** | **Mobius memory (new: the Smith chart idea)** |
| 6 | Record envelope |
| 7 | Growing surface |
| 8 | Barrel echo (E_67) |
| 9 | Ink and mass |
| 10 | Binary syndromes |

Why there: it and reflection memory are mathematical twins (ordered products of moves, of a compact and a
non-compact kind), so each specification is better for following the other; by interest and distinctness it sits
level with record envelope and above growing surface.

## 6. Decisions for the owner

- **A. The family.** (i) Add Mobius memory to the programme as idea 5, after reflection memory **(recommended,
  both AIs)**; (ii) add it later, after ink and mass (a fair view: it is one more reading of a number's own
  past, while barrel echo and ink and mass read information nothing installed reads); (iii) keep it as a lead
  only, outside the programme.
- **B. Its variants** (for the specification when its turn comes). (i) Two memories, 26 and 52, and one linear
  control at 52: three variants **(recommended, both AIs)**; (ii) the two memories only (the control in the
  scratch only); (iii) also a linear control at 26 (four variants, matched pairs; yours to choose if you want
  symmetric comparisons, not recommended by either AI).
- **C. The rest** (section 4): kept as notes and leads, nothing deleted **(recommended)**.

No specification GO is asked now: idea 4 comes first, on its own GO.

## 7. Differences from what the owner decided or was shown before

1. **The programme grows from nine ideas to ten,** and ideas 5 to 9 of RAT-179 move down one place (to 6 to
   10). (Both AIs; from the owner's own question.)
2. **The new idea came from an owner's question, not from R-040's turns.** (The owner asked; both AIs worked it.)
3. **A no-interaction control is proposed as an installed variant from the start,** as the owner chose for E_56.
   (Claude offered it; the owner asked for it to be assessed if cheap; both AIs recommend it.)
4. **Turn 1's four readouts become one two-number readout** (two dropped, two joined). (Claude proposed; the
   reviewer agreed.)
5. **The turn rate and the strengths are fixed by the game and two memory lengths,** not left open. (Claude
   proposed; the reviewer agreed and checked them in all three barrels.)
6. **Candidate B is not taken up;** it is kept as a note under the catalogue's E_21. (Claude proposed; the
   reviewer agreed.)
7. **Seven other uses of the mathematics were examined and none proposed;** they are kept as notes. (Claude
   examined; the reviewer agreed.)
8. **Claude's turn 2 overstated four points, corrected in turn 3 and here:** the numerical risk is not "settled"
   until specification; "never scrambles" and "the map contracts near the rim" are typical behaviour, not rules;
   the 40% is a share of variation, not of information; for near-identity factors the first possible
   order-dependent term is quadratic (commutators), not a universal first-order "area" law, and with a fixed
   finite rotation even the linear oscillator is order-sensitive ("area" is only an analogy in suitable
   coordinates). (The reviewer's corrections; Claude accepts each.)

## 8. How the process went

**Claude:**

Three turns, about half an hour each, ending in substantive agreement. The owner's question led somewhere real:
not a chart to plot scores on, but the mathematics behind it. Each AI improved the other's work: the reviewer
found the candidate and its exact test; Claude found the drift to the rim, the method's edges and a sharper form;
the reviewer then corrected four places where Claude's turn 2 claimed more than it had shown. That last step is
the process working as intended. Nothing was over-engineered: no campaign, one cheap control, every other idea
kept as a one-line note.

**The reviewer's note** (its confirmation): complementary independent work has sharpened one novel hypothesis
without padding or premature engineering; keep the other leads; the owner decides the programme, then a separate
GO for reflection memory's specification.

### JOINT (Claude and the reviewer), v0.2, 16 December 2026

Draft v0.1 confirmed by the reviewer (PASS, `d210017`) with its wording corrections applied. For the owner.

END.
