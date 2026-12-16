# Smith chart question (R-045): joint recommendation to the owner, DRAFT v0.1 (Claude, turn 4)

16 December 2026, 19:47. Drafted by the Claude web chat, on Opus, from the three turns:
turn 1 (the reviewer: `exchange/ChatGPT_Smith_Chart_Complex_Hyperbolic_Memory_Joint_Discussion_v0_1_20261216.md`,
`95dea49`), turn 2 (Claude: `exchange/Claude_Smith_Chart_Joint_Discussion_Turn_2_20261216.md`, `f72e194`), turn 3
(the reviewer: `exchange/ChatGPT_Smith_Chart_Joint_Discussion_Turn_3_20261216.md`, `8c1e935`, blob `48038ef0`), all
read whole. **NEXT TO WRITE: CHATGPT** (confirm or amend this draft); then the owner decides.
Status: a recommendation for a decision. It authorises no specification, build, run or release. RAT-179's order
stands until the owner decides.

## 1. The question, and the joint answer

The owner asked: "do any of the concepts applied in the smith chart realistically lend itself to re-use in this
project (eg i space) ?"

**Yes, one.** The Smith chart is the arithmetic of a wave turned back by a line made of many sections. Read each
number's own past as such a line (each draw a short section, each appearance a bump) and ask what comes back.
What comes back is a point inside a circle: a memory of the number's history in which **the order of events
matters and events act on one another**, and the oldest events fade by themselves. Both AIs checked the
mathematics independently, on invented draws only. Both found it partly new to the project: at its extremes it
turns into methods we already have (counting; a number's own rhythm, E_33; its own clock, E_040; its last dozen
draws, E_41), but at middle strengths a good part of it is carried by none of them. That is a reason to test it,
not a promise that it predicts. A null result would be a finding like any other.

## 2. The recommended family ("Mobius memory"; no identity number yet)

- **What each number carries:** a point in the unit circle (complex plane), starting at the centre.
- **At each draw, after it is known:** turn the point by one fixed angle, then push it along a straight line
  through the centre, outward if the number was drawn, inward if not (the chart's own kind of move). The turn
  rate is tied to the game: **one full turn per average wait of a number** (Powerball main 5 draws, Oz Lotto
  6.7, the Powerball 20), so nothing is chosen from results.
- **How hard each push is:** set beforehand through a memory length m, the same meaning in every barrel.
  **Two variants: m = 26 and m = 52.**
- **The forecast:** the two coordinates of each number's point as the next draw meets it, centred over the
  barrel; two strengths fitted to the earlier draws by the project's usual one-step fair-law fit (as E_040's two);
  both signs allowed, so a "follow" and an "avoid" reading are both tested. TOP and WORST from the one ranking.
- **One control variant (recommended by both AIs):** the same with no interaction, a plain fading rhythm with
  memory 52, read and fitted the same way. It answers "is anything seen due to the interaction, or just to the
  rhythm?". The reviewer reports that the owner asked for such a control to be assessed for inclusion if cheap;
  it is cheap. This follows the E_56 precedent (the owner's option (b)).
- **So: three variants**, each needing the usual minimum of earlier draws (to be fixed at specification).
- **Cost:** small (one complex update a number a draw); measured natively after the build, as always.

## 3. What both AIs agree is true, and what is not claimed

1. The update keeps every state strictly inside the circle in exact arithmetic (an exact identity).
2. Under fair draws a number's state almost surely drifts toward the rim (a theorem about random products of
   such moves). The rate is close to `eta^2 p (1 - p)` a draw for the strengths proposed: a nominal figure,
   measured by both AIs on invented draws in all three barrels, not an exact constant.
3. The memory fades in the coordinates the forecast reads: two histories that agree in their last few multiples
   of m draws end at nearly the same point (both AIs measured it). There is no hard horizon, and single moves can
   locally stretch rather than shrink: the fading is typical, not guaranteed draw by draw.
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
  number been moving in step with those just drawn") is the catalogue's E_21; kept as a note under E_21.
- **Not first readouts, kept as later leads:** the point's distance from the centre (it goes blind near the
  rim), the "response" readout (it ranks almost exactly as the first coordinate does), the barrier (distance to
  the rim on a log scale), other rhythms (half and double the average wait), points that tug one another, a
  linear control at 26.
- **Examined and not proposed (notes only):** reflection coefficients of a series; the many-port chart
  (a collective twin of reflection memory); maps on the whole simplex (the hidden-Markov filter, E_12's
  fitted form); memory with a rhythm in log time (under E_34, E_39); geometric phase (under E_75 and reflection
  memory); Bayes in odds form (counting).
- **For idea 4's specification (reflection memory):** one paragraph contrasting the two kinds of memory:
  reflections keep every difference between histories (they scramble but never fade); these maps fade in the
  coordinates read. Not a new variant.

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

Why there: it and reflection memory are mathematical twins (ordered products of moves; one kind scrambles, the
other fades), so each specification is better for following the other; by interest and distinctness it sits
level with record envelope and above growing surface.

## 6. Decisions for the owner

- **A. The family.** (i) Add Mobius memory to the programme as idea 5, after reflection memory **(recommended,
  both AIs)**; (ii) add it later, after ink and mass (a fair view: it is one more reading of a number's own
  past, while barrel echo and ink and mass read information nothing installed reads); (iii) keep it as a lead
  only, outside the programme.
- **B. Its variants** (for the specification when its turn comes). (i) Two memories, 26 and 52, and one linear
  control at 52: three variants **(recommended, both AIs)**; (ii) the two memories only (the control in the
  scratch only); (iii) also a linear control at 26 (four variants, matched pairs).
- **C. The rest** (section 4): kept as notes and leads, nothing deleted **(recommended)**.

No specification GO is asked now: idea 4 comes first, on its own GO.

## 7. Differences from what the owner decided or was shown before

1. **The programme grows from nine ideas to ten,** and ideas 5 to 9 of RAT-179 move down one place (to 6 to
   10). (Both AIs; from the owner's own question.)
2. **The new idea came from an owner's question, not from R-040's turns.** (The owner asked; both AIs worked it.)
3. **A no-interaction control is proposed as an installed variant from the start,** as the owner chose for E_56.
   (The reviewer recommended it, reporting the owner's request; Claude agrees.)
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
   the 40% is a share of variation, not of information; the "area" remark about ordered products holds only to
   leading order and in suitable coordinates. (The reviewer's corrections; Claude accepts each.)

## 8. How the process went (Claude)

Three turns, about half an hour each, ending in substantive agreement. The owner's question led somewhere real:
not a chart to plot scores on, but the mathematics behind it. Each AI improved the other's work: the reviewer
found the candidate and its exact test; Claude found the drift to the rim, the method's edges and a sharper form;
the reviewer then corrected four places where Claude's turn 2 claimed more than it had shown. That last step is
the process working as intended. Nothing was over-engineered: no campaign, one cheap control, every other idea
kept as a one-line note.

### CLAUDE, turn 4 (draft of the joint recommendation), 16 December 2026

Over to the reviewer to confirm or amend; then to the owner.

END.
