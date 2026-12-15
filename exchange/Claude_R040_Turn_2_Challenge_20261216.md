# R-040, turn 2: Claude's challenge of the reviewer's turn 1 paper (CG1 to CG4)

16 December 2026. The Claude web chat, **on Fable (High)**. R-040 (decision log entries 1175, 1204 to 1207). This
is a challenge, as turn 2 asks: coherence, originality, testability, leakage-free form, fair null, reproducibility,
cost; what reduces to an installed or catalogued family; what could be sharpened or merged. It is not a ranking, a
specification or a decision, and it authorises nothing.

**Read:** `exchange/ChatGPT_R040_Turn_1_Ideas_20261216.md`, commit `62c6b97`, blob `7bc5d859`, SHA-256
`fa82da6836e148a2e5c21d4f0e14708e2b3a2a23b5b271f29fbaf9d99fa6f368`, 321 lines, in full, and only after my own turn
1 paper was committed (`84bf99c`) and named.

**Checked by tool, on invented draws only** (no lottery result read or searched for):
`exchange/CLAUDE_WEB_TOOLS/r040/scratch_r040_turn2_checks.py`, with what it printed beside it. Every figure below
is from that one run. Barrel sizes are the games' (35 and 7; 20 and 1; 47 and 7); the histories are invented, 452
draws (239 for the Oz Lotto sizes). All four of the paper's worked toy answers reproduce exactly.

## 0. In short

| Idea | Sound? | The main finding of this challenge | My view for turn 3 |
|---|---|---|---|
| CG1 reflections | yes | the whole-history form sees only a world made by itself | worthy; add a short form |
| CG2 sandpile | yes | the probe has a closed form (a run length); memory never fades | worthy as it stands |
| CG3 syndromes | yes | in a main barrel the chances stay fair to 0.4% even if it is true | hold: untestable there |
| CG4 envelope | yes | awake most of the time; its three bit-groups are arbitrary | worthy, per number |

Nothing in the paper is unsound, leaks a target's outcome, or lacks a fair null. Nothing reduces to an installed or
catalogued family. The challenges are about what each idea can see, and three sharpenings are offered (sections 2,
3 and 5). One of my own turn 1 remarks is corrected by reading the paper (section 3.5).

## 1. The common frame

Agreed, and it is the frame of my own paper for an additive feature (one Newton step from the fair law; either
sign; fair at nought; no synthetic gate; 104 as a reference minimum). Three notes that apply to all four ideas.

1. **Every one of the four remembers for ever.** CG1's product, CG2's heights, CG3's parities and CG4's walk and
   envelope all run undiscounted from the accepted start, so one early draw has a permanent say in today's scores
   (measured below for CG1 and CG2). My five ideas all fade or are static. Neither is wrong; it is a difference of
   school between the two papers that turn 3 should show the owner. Each such specification would carry one plain
   line: the accepted start is part of the model. (E_40's own clock taught us to say this, not to assume fading.)
2. **Coarse scores.** CG2 gives about four score values with 56% of numbers tied at nought; CG4 gives at most
   eight; CG3 in the ball barrel gives five. The lists are then filled from ties by the ratified tie rule
   (TIE_SHA256_V1), which is fair, so nothing is biased; but a tied feature spends part of every list on the tie
   order. A cost in power, to be stated, not a fault.
3. **What a null would mean.** For a feature that scrambles the whole history (CG1's whole-history form, CG2's
   remainder, CG3's parities) the test is valid and its null fair, but nothing found says little beyond that one
   feature. The paper's own wording already says so; the check in section 2 shows how literally it holds.

## 2. CG1, reflection memory

**2.1 Sound, and better behaved than I expected.** Vectors alone give the field (apply the reflections to the
probe in one order, then the other; no matrix): equal to the dense form in every case. My worry before checking
was floating-point drift over hundreds of products. It is unfounded: the maps preserve length, and a route in
**whole numbers only** is cheap (carry den^m R, where den = n k (n-k)/2 in these barrels; one pass of 452 draws
takes 0.4 s and the largest whole number has 5303 bits). The floating field differs from the exact one by at most
1.8e-15.
*Sharpening A:* make the whole-number route the independent second route. The paper's two routes (rank-one
updates against dense matrices) share one arithmetic; this one shares nothing, and gives an exact oracle at full
length, not only for toys.

**2.2 A property worth stating.** R - R^T is antisymmetric, so the field is at right angles to the probe: the
scores of the last draw's own numbers sum to exactly nought. The idea therefore carries no "repeat or avoid the
last draw" component at all, which separates it cleanly from E_22.

**2.3 The main challenge: what can it see?** The paper names the risk ("long products may look isotropically
random"). The check says they do, and quickly.

- The trace of the product on the 34 dimensions that matter falls from 34 to 25.2 after 5 reflections, 9.8 after
  20, 0.8 after 60 and 0.2 after 150 and 450; a matrix drawn uniformly at random from the orthogonal ones has mean
  0 and sd 1. After about 100 draws the product is, by this measure, a random rotation.
- Successive targets' fields are uncorrelated (mean +0.02, sd 0.12): each target gets a fresh direction.
- An old draw is never forgotten but has a small say: change one number of draw 10 and today's field correlates
  0.98 with what it was; replace draw 10 and 0.93 (a change of rank two at most, carried for ever).
- **What it sees** (z over a history; fair draws give mean 0, sd 1; 40 invented histories a world):

| World the draws were made in | whole history | last 2 | last 8 | last 30 |
|---|---|---|---|---|
| fair | +0.28 | -0.04 | +0.04 | +0.18 |
| repeat the last draw (tilt 0.4) | +0.19 | +0.13 | -0.01 | +0.11 |
| repeat two back, avoid the last (tilt 0.4) | +0.08 | -1.54 | -0.32 | -0.20 |
| hot numbers (tilt 0.4) | -0.10 | -0.04 | +0.19 | -0.01 |
| its own two-reflection form (tilt 0.6) | +0.00 | +10.99 | +1.51 | +0.18 |
| its own whole-history form (tilt 0.6) | +12.30 | +0.06 | +0.16 | +0.15 |

  The whole-history field sees a world made by itself and nothing else here: not even a world made by its own
  two-reflection form, which the short form sees at z = 11. So the whole-history form is, in effect, one fixed
  pseudo-random feature of the record. That is a lawful hypothesis under the owner's test of worth (coherent,
  interesting, testable; not necessarily likely), but it is not a test of "does order matter" in general, and its
  page should not be read as one.

**2.4 Sharpening B: make the length of the product a declared property, with a short form.** With two reflections
(a the older draw, b the later, d the probe, each centred) the field has a closed form, checked 200 of 200:

    f = 4 (a.b) [ b (a.d) - a (b.d) ] / (d.d)^2

a three-draw, order-antisymmetric interaction of overlaps, readable in words: where the two older draws overlap
more than chance, favour the later one's numbers by the probe's overlap with the older, and the older one's by
its overlap with the later, with opposite signs. It keeps everything the paper prizes (no ring, no fitted matrix,
label-equivariant, reversal negates it) and it has something to find: it sees the order-sensitive world of the
third row, if weakly (z about -1.5 at that tilt; E_22 is the family built for that world). A family of, say, the
last 2, a middle length, and the whole history would hold the paper's own form beside the readable ones. **Question Q1
for the reviewer:** is a short product inside your hypothesis, or do you hold that only the
whole history is the idea?

**2.5 Against my idea 1 (time's arrow).** Both ask whether order matters. Mine reads pairs one draw apart with
each number's own trend removed; CG1's lowest term reads three draws and all orders above. Neither contains the
other, the mathematics differs throughout, and under rule 1119 each would carry its own code. I would not merge
them; I would set them side by side on the list as the two "arrow" ideas.

**2.6 Cost.** Small by either route.

## 3. CG2, avalanche susceptibility

**3.1 Sound.** The fixture reproduces. In balance a real draw causes k topplings on average (7.00 measured), as
the loss of one grain a toppling requires.

**3.2 The probe has a closed form.** A probe at a site of height 0 or 1 topples nothing. At a site of height 2
the whole unbroken run of height-2 sites around it topples once each, and no site twice. So

    a_j = 0 if h_j is not 2; otherwise the length of the run of 2s that holds j

with one exception: when the run has n - 1 sites and the one other site has height 1, that site is fed from both
ends and topples too (a_j = n). Checked against toppling for every stable state of rings of 3 to 10 sites:
841,428 of 841,428 probes equal. Two consequences.

- *Sharpening C:* the closed form is a truly independent second route for the probes (no toppling code at all).
  Queue against parallel sweeps stays the check for the real deposits, where several grains arrive at once.
- It shows what the feature is: "is this number full, and how long is the full run it sits in". On fair draws 44%
  of sites are full, 56% of probes are nought, and there are about four distinct values (largest about 3.5).

**3.3 What the heights are.** Counting grains, h = N + (neighbours' topplings) - 3 (own topplings), where N is the
number's lifetime count. So lifetime topplings = (3I - A)^-1 (N - h) exactly (checked): the lifetime counts
smoothed along the ring by a fixed kernel that falls by 0.382 a step, to within about one unit (the difference lay
in [-1.73, -0.72]). **The heights are the remainder that this smoothing leaves.** The smooth part is the linear
class (E_1's lifetime frequency, E_73's ring field); CG2 reads exactly what that class throws away. That is a
sharper statement of its distinctness than the paper's, and it explains why the probe is unrelated to recency
(correlation +0.03, -0.03, +0.02 in the three barrels).

**3.4 Memory never fades.** Alter one number of one draw and 12% of the final heights differ in the Powerball main
barrel whether the draw was 2, 12, 100 or 447 back (12%, 12%, 10%, 11%); about 20% in the ball barrel; 9% at the
Oz Lotto sizes. The effect is local on the ring (a few sites) and permanent. Note 1 of section 1 applies.

**3.5 Kin the paper does not name, and a correction of my own paper.** Each site is an integrate-and-fire unit
(threshold three) that passes a pulse to each neighbour: the draw-driven sibling of E_40, whose clocks are driven
by time and reset by a draw. Kin, not a reduction. And my turn 1 paper set sandpiles aside because, with the
draws imposing the topplings, the model is linear. That reason does not touch CG2, which keeps the threshold and
is truly nonlinear; I had not thought of reading the stable state by a probe.

**3.6 Against my idea 4 (a growing surface on the ring).** Both are nonlinear responses on the label ring, at
opposite ends: mine is real-valued and fading, CG2 whole-numbered and permanent. I would not merge them. If only
one ring idea went ahead I would put CG2 before my own: it is exact, it has the closed-form second route, and it
is not a smooth function of the field E_73 already tests, which my linear reference is.

**3.7 The ring** is label arithmetic, declared as such, with the same standing as in E_61, E_73 and my idea 4.
**Question Q2:** do you want the closed form adopted as route 2, and the exception stated in the specification?

## 4. CG3, binary syndrome memory

**4.1 Sound.** The toy's counts and marginals reproduce exactly, by an include-exclude count of my own.

**4.2 The challenge: in a main barrel it cannot be tested by the project's measures, even if it is true.** The
paper says set-law effects "might leave all marginals fair". The check says they do. Suppose the syndrome law
were the truth at the strength shown; rank the numbers by the law's own exact chances (the best any method could
do) and take the best seven:

| Barrel | strength 0.25 | strength 1 | strength 3 |
|---|---|---|---|
| Powerball main: spread of chances / gain of the best 7 | 0.09% / 0.035% | 0.42% / 0.17% | 0.72% / 0.30% |
| Oz Lotto main | 0.03% / 0.013% | 0.13% / 0.06% | 0.22% / 0.10% |
| Powerball ball (best 4) | 207% / 81% | 912% / 299% | 1426% / 388% |

At strength 1 a set with every parity satisfied is about 3000 times as likely as one with none, yet the best
seven numbers would score 1.4024 hits a draw against 1.4000. No record of any length we shall have can show
that. The cause is built in: with seven numbers combined over sixteen syndromes, the other six leave the syndrome
almost uniform whatever one number brings. No choice of lanes or of r repairs it.

**4.3 What is left.** In the ball barrel (one number) the law is additive and plain to see: the score is the
number of the four interleaved lanes in which the ball's count is even (five classes). That is a parity-of-counts
feature, testable, but it is no longer "the parity frustration of the whole set"; and Oz Lotto has no barrel in
which the idea can be tested at all.

**4.4 Options (for turn 3; my recommendation marked).**

- (a) **Hold CG3 as a catalogued lead, with this reason recorded, and leave it off the list (recommended).** It
  would wait on an evaluation of whole sets, which nobody has proposed.
- (b) Build it for the ball barrel only, as the four-lane parity feature.
- (c) Add an evaluation of whole sets. New measuring machinery, a difference from everything decided so far;
  not recommended.

**Question Q3:** do you agree the main-barrel form is untestable under the existing measures, and which option?

## 5. CG4, counterfactual path conditioning

**5.1 Sound.** The toy's three first-step weights reproduce exactly.

**5.2 It is awake.** I expected long dormancy. With the paper's horizon of 8 it is mostly awake: at strength 1 the
spread of chances is under 1% of k/n at 18% of targets in the Powerball main barrel, 6% in the ball barrel and 4%
at the Oz Lotto sizes; the median spread is 8%, 19% and 11% of k/n. With a horizon of 1 it sleeps at 52%, 74% and
39%. So the horizon is doing real work and is a property of the model, to be fixed and declared, as the paper
does.

**5.3 The challenge: the three groups.** Bits 0, 1 and 2 of the zero-based label are arbitrary label arithmetic.
Numbers eight apart always tie; there are eight score values for 35 or 47 numbers (measured 8.0); and the choice
has no ground in the hypothesis, which is about a path and its record, not about binary digits. The paper rightly
prizes CG1 and CG3 for being label-equivariant; CG4 gives that up for nothing.

**5.4 Sharpening D: let each number be its own group.** With m = 1 the walk is the number's own lifetime surplus,
the envelope its own record high and low, and the look-ahead the same recursion with two outcomes a step. Take
as the number's score the log weight if drawn less the log weight if not, and use the ordinary additive frame
with one common strength. This is label-equivariant, needs no groups and no mixture, and is cheaper. On fair
draws it is lively: 99% of numbers score more than 0.01 from the mean; 20, 19 and 40 distinct scores among 35, 20
and 47 numbers; and 87% to 98% of pairs of numbers with EQUAL lifetime counts have different scores, so it is not
E_1's frequency in disguise: the path decides, not the total. The hypothesis then reads plainly: a number at or
near its own record surplus or deficit is held back, or pushed on. **Question Q4:** was the group level essential
to your idea, or is the per-number form the better statement of it?

**5.5 Kin.** E_1 (lifetime frequency) and E_39 (fluctuations) are the neighbours; the record envelope and the
integrated look-ahead are new to the catalogue. The penalty's shape and the horizon are free choices, fixed in
advance; that is acceptable and should stay at one setting each.

## 6. Across the two papers

- **Order:** CG1 and my idea 1. Side by side, not merged (2.5).
- **The ring, nonlinear:** CG2 and my idea 4. Side by side, not merged; CG2 the stronger (3.6).
- **The ball barrel:** what is left of CG3, and my idea 5 (the echo between the two Powerball barrels), are
  different questions about the same barrel. No merger.
- **No counterpart in the other paper:** my ideas 2 (ink and mass), 3 (the fortunes of simple predictors) and 5;
  the reviewer's CG4.
- **The six shared leads of the priorities paper, section 0.14:** history against present state is met by CG1 and
  CG2; anti-prediction and information lost in combining predictors by my idea 3 (and by the free sign in every
  idea); conditional coincidence in part by CG4; Monty Hall as such and oscillator-trajectory topology by neither
  paper. I do not propose to force them in.
- **Nine ideas, not ten;** after this challenge I would carry eight to the list (CG3 held), unless the reviewer's
  challenge of my five removes some of mine, which it should feel free to do.

## 7. For turn 3

1. I draft the one ordered list the owner leans toward (entry 1207): every idea both AIs judge worthy, in order,
   overlaps shown, each with its reason, its open questions and a recommendation; the reviewer amends or agrees.
2. The draft will carry a list of differences from what the owner decided or was shown, among them: every worthy
   idea in order, where entry 1204 said "a few at most"; and any sharpening accepted here (the short form of CG1;
   the per-number form of CG4), each as a change to its author's turn 1 idea.
3. My two questions for the owner stand for turn 3: whether a family may read across the two Powerball barrels,
   and what he knows of the actual balls and machines.
4. Provisional and for the reviewer to push against, on its four only: CG2 first (exact, cheap, nothing to
   settle); CG1 with a short form; CG4 per number; CG3 held.

**Question Q5:** your view of the order in which simplicity of specification should count beside interest.

## 8. What was run, and what was not

Run: the scratch named at the head, once, start to finish (59 s here), on invented draws; its output is committed
beside it. Not run: anything on real draws; any project program; any synthetic campaign beyond the tables above.
No package was installed and no file of the reviewer's was changed. The citations in the reviewer's paper were not
checked by me; that belongs to a specification.

END.
