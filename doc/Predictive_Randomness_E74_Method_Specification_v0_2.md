# Method specification v0.2 (RATIFIED, RAT-180): E_74 - Avalanche Susceptibility (a sandpile on the ring of labels)

**Status: RATIFIED by the project owner as RAT-180** (16 December 2026, 08:24, decision log entry 1214: "if you
agreed with that then it is ratified and go for build"), with the six differences of section 0A, after the
reviewer's PASS (`exchange/ChatGPT_E74_Specification_v0_1_Review_20261216.md`, commit `13537bf`). **v0.2 is v0.1
with the reviewer's three clarifications E74-C01 to C03 written in** (wording, interpretation and the build's
test requirements; no change to the algorithm, as the reviewer asked), by Claude on Opus. The build GO was given
with the ratification. v0.1 stays in `exchange/` as reviewed.

Version v0.1, 16 December 2026. Written by the Claude web chat **on Fable (High)**, on the owner's GO for this
specification (01:55, decision log entry 1211, RAT-179, item C). First idea of the R-040 programme
(`exchange/OWNER_REMINDERS.md`, R-044). The idea is the reviewer's (its turn 1 paper, R040-CG2); the form is the one
both AIs settled in turns 2 and 3 (`exchange/Claude_R040_Turn_3_Joint_List_Draft_20261216.md`, entry 1 of the list, with
the reviewer's agreement). Built from `a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`. (v0.1 authorised
no code; the build GO came with the ratification above.) The standing rule (entry 1119) holds: nothing existing changes;
the family carries its own code; template impact none. Judged on its own by the existing measures, rankings and workbook
(entry 1121); full history (entry 1120).

Every figure below comes from invented draws only: the scratch
`exchange/CLAUDE_WEB_TOOLS/e74/scratch_e74_avalanche_susceptibility.py` and everything it printed,
`exchange/CLAUDE_WEB_TOOLS/e74/scratch_e74_outputs_20261216.txt`; three figures of section 2.3 (the smoothing, and
the probe's correlations with a number's count and recency) are from the R-040 scratches beside it
(`exchange/CLAUDE_WEB_TOOLS/r040/`). No real draw was read in writing this.

## 0. In short, for the owner

- **The idea.** Lay a barrel's numbers round a ring, each next to its neighbours (1 beside 2, and the highest beside
  1). Every time a number is drawn, drop a grain of sand on its place. A place can hold two grains. At three or more
  it topples: it loses three grains, one to each neighbour and one lost (so a place of exactly three is left empty); a
  neighbour that now holds three topples in its turn. So the ring is always a row of small piles of 0, 1 or 2 grains.
  Before each draw we ask of every number: **if one more grain fell here, how many places would topple?** A number
  that is "full", in a run of full neighbours, would set off a cascade; an empty one would do nothing. That count is
  the number's **probe**. Its **score** is the probe less the barrel's mean probe, times one strength learned from the
  earlier draws, which decides whether a high probe is favoured or avoided, and how strongly (so a probe of nought
  does not mean a score of nought).
- **Why it is new to the project.** Where the piles stand depends on how many times each number has ever been drawn,
  but in a way no count of frequency can see: the smooth part of the counts is exactly what toppling carries away, and
  the piles are what is left over. On invented fair draws the probe was nearly uncorrelated with how recently or how
  often a number came up (a measurement on those draws, not a mathematical independence: the probe is a fixed
  nonlinear function of all the lifetime counts). An analogy only; nothing says a draw machine does this.
- **One variant, no settings to choose.** The rule above has no unknowns but the one strength, learned from
  earlier draws only. (No grid of settings, so none of the "choose the best setting" steps of E_73 and E_40.)
- **Everything is whole numbers.** The piles, the counts and the sums are whole numbers, and each score is one
  whole number divided by another. Both routes and every PC must agree to the last digit.
- **What it could see** (invented draws; section 8). Where the piles moved a number's true chance by about 5% it was
  seen in the main barrels (Powerball: 1.51 hits a draw against 1.40) but hardly in the one-ball barrel; at about 15%
  plainly everywhere. In the one world of "hot numbers" tried it gained nothing material, as intended (not a proof
  that no static bias could show). These describe the settings and lengths tried, no more. On fair draws its hits are
  at chance.
- **Cost.** Small: under a tenth of a second a forecast by the slower route; a first fill of well under a minute
  of summed calculation here (E_040's was three to four minutes).
- **Ratified** (RAT-180) with the six differences of section 0A.

## 0A. Differences from what the owner decided or was shown before (entry 1036)

What he was shown is entry 1 of the joint list (and the reviewer's turn 1 page behind it). Each line is new or
departs from it. Claude's recommendation is to accept each as written.

1. **The identity proposed: family `E_074` (the engine's ID `E_74`), one variant, `AVALANCHE_PROBE_V1`;** minimum
   104 earlier draws in both games. (The joint list said only "identity: new". E_74 is the next free number.)
2. **One variant, where three is the project's habit.** The idea has one form and no setting worth varying. A
   "full place" reference (score 1 if the number's place is full, 0 if not: no cascade) was considered and is
   **not** proposed: it is nearly the same ranking (correlation 0.82 to 0.88 with the cascade count), so it would
   add a near-duplicate method for little knowledge. Kept for later (section 9).
3. **Each score is an exact ratio of whole numbers** (the reviewer's page expected ordinary floating-point
   fitting). It follows from using the cascade count as it stands, without rescaling.
4. **The strength is fitted over every earlier draw from the accepted start,** not from a later starting point;
   the first forecast still needs 104 earlier draws. (Early draws add little: the piles are still filling.)
5. **The forecast route uses the closed form for the cascade count; real toppling is the checking route**
   (agreed in turn 2; stated here because the reviewer's turn 1 page had toppling as the method itself).
6. **The method cannot refuse a legal history of a real barrel for want of evidence:** the one such refusal is
   shown impossible once seven (Powerball main), twenty-two (the ball) or eight (Oz Lotto) draws exist (section 7).

## 1. Identity

| Family | Variant (proposed) | Settings | Needs |
|---|---|---|---|
| E_074 | `AVALANCHE_PROBE_V1` | none (ring of the labels; a place topples at three; one grain lost a toppling) | 104 |

Both games, each barrel separately (Powerball: MAIN and POWERBALL; Oz Lotto: MAIN), never pooled; the unordered
view; a float score for every number; no probability vector. The engine's ID is `E_74`.

## 2. The question and the idea

**The question.** Does a number's chance depend on how "loaded" its place is in a collectively loaded system: on
the cascade that one more appearance would set off?

### 2.1 The sandpile

The source is the Abelian sandpile of statistical physics (Deepak Dhar, "The abelian sandpile and related
models", Physica A 263 (1999) 4-25, DOI 10.1016/S0378-4371(98)00493-2; title, author and DOI checked at
arXiv cond-mat/9808047). Ours is an adaptation: a ring, a threshold of three with two neighbours, so that every
toppling loses one grain. Nothing is claimed about criticality or scale-free behaviour, in a lottery or in this
small ring.

- **Places.** The barrel's n numbers at n places on a ring, in label order; the lowest and highest are neighbours.
- **A draw.** One grain on each drawn number's place.
- **Toppling.** While any place holds three or more: it loses three, each neighbour gains one. Toppling always
  ends (every toppling loses a grain), and by the Abelian property the result and the number of topplings do not
  depend on the order in which places are toppled. Afterwards every place holds 0, 1 or 2.
- **The probe.** For each number in turn, on a copy of the ring: add one grain at its place, topple until stable,
  and count the topplings. That count, `a(j)`, is the number's probe. The ring itself is not changed by probing.

### 2.2 What the probe is (turn 2)

A place holding 0 or 1 topples nothing. At a place holding 2 (a "full" place) the whole unbroken run of full
places around it topples once each and no place twice. So **the probe is the length of the run of full places
that holds the number, and nought for a number whose place is not full**, with one exception: when all places but
one are full and that one holds 1, it is fed from both ends and topples too, and the probe of every full place is
n. (If every place is full the run is the whole ring and the probe is n.) Checked against real toppling for
every stable state of rings of 3 to 9 places: 250,938 of 250,938 probes.

### 2.3 What the piles are (turns 2 and 3)

- **The piles depend on the lifetime counts alone.** Because the order of toppling does not matter, stabilising
  the numbers' lifetime counts in one piece gives the same piles as taking the draws one by one, or in any other
  order (40 of 40 invented histories; the reviewer's fixture, answer F). The method does not read the order of
  the earlier draws in its piles. **The accepted start is part of the model:** alter one number of the fifth draw
  and 9% (Powerball main), 18% (the ball) or 10% (Oz Lotto) of the piles at the target differ.
- **They are the remainder of the counts.** Counting grains: piles = lifetime counts + grains received - three
  times own topplings. Hence the lifetime topplings are the lifetime counts smoothed along the ring by a fixed
  kernel (to within about one unit), and the piles are what that smoothing leaves. A method of frequencies (E_1)
  reads the raw counts; a linear field on the ring (E_73) reads a smooth linear function of its deposits; this
  reads only the remainder, a deterministic nonlinear function of the whole vector of lifetime counts. On
  invented fair draws the probe's correlation with the number's own lifetime count was +0.04, and with its
  recency nil: measurements, not independence.
- **The strength does depend on the path.** The fitted strength is built from the probes before every earlier
  draw and what that draw then held; the same draws in another order give the same piles but another strength
  (0 of 40 equal). That is as it should be: the evidence is forward evidence.

### 2.4 The law, and what is fitted

Before draw s the probes `a_s(j)` are known from the draws before s. Centre them: `f_s(j) = a_s(j) - mean`. The
law is the project's product-weight law, `P(S)` proportional to `exp(kappa * sum of f_s(j) over j in S)`; kappa =
0 is the fair draw. The evidence is forward: `G` = the sum over earlier draws s of the sum of `f_s(j)` over the
numbers drawn at s; `V = c *` the sum over s of the sum of `f_s(j)^2` over all numbers, `c = k (n-k) / (n (n-1))`.
`kappa = G / V`: one Newton step from the fair law, of either sign. Positive favours loaded numbers; negative
avoids them. It is not a test statistic and nothing is selected by it.

In whole numbers (section 3): with `A_s` the sum of the probes before draw s, `Q_s` the sum of their squares and
`B_s` the sum over the numbers drawn at s, put `E = sum of (n B_s - k A_s)` and `W = sum of (n Q_s - A_s^2)`.
Then `G = E / n`, `V = c W / n`, and the score of number j at the target is

    score(j) = kappa * f(j) = E (n - 1) (n a(j) - A) / ( k (n - k) W )

with `a` and `A` the probes at the target and their sum.

### 2.5 Relationships (disclosed; novelty not overstated)

- **E_1** (lifetime frequency): the piles are a function of the same lifetime counts, but of their remainder
  after smoothing (nearly uncorrelated with a number's own count on invented fair draws). Not a frequency
  ranking.
- **E_73** (the path-memory field on the ring) and **E_61**: the same ring of labels, declared as a mathematical
  hypothesis and not a physical adjacency. E_73's field is linear in its deposits; this is the threshold
  remainder a linear field discards.
- **E_40** (pulse-coupled clocks): each place here is an integrate-and-fire unit that passes a pulse to its
  neighbours; E_40's clocks are driven by time and reset by a draw, these are driven by draws alone. Kin, not a
  reduction. **E_20** and **E_60** (catalogued, not built) are related ideas of excitation and relaxation.
- The probe is a single-place susceptibility. It is not a claim that cascades add when k numbers arrive together;
  the law is deliberately additive in the probes.

## 3. The calculation (one barrel, one target)

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, `T >= 104`, k numbers each from `low .. high`,
`n = high - low + 1`, with `n >= 3` and `1 <= k < n`. Number j has place `j - low`; places are taken modulo n.
Every quantity of steps 1 to 4 is a whole number.

1. **The start.** Heights `h(p) = 0` at every place. `E = 0`, `W = 0`.
2. **For each earlier draw `D_s`, s = 1 .. T, in order:**
   - the probes `a(p)` of the present heights, by the rule of 2.2: nought where `h(p)` is not 2; otherwise the
     length of the unbroken run of places with height 2 that holds p; n if every place has height 2; n if all
     places but one have height 2 and that one has height 1;
   - `A` = the sum of `a(p)` over all places, `Q` = the sum of `a(p)^2`, `B` = the sum of `a(p)` over the places
     of the numbers in `D_s`;
   - `E = E + n B - k A`; `W = W + n Q - A^2`;
   - then the deposit: add 1 to the height of each place of `D_s`, and topple until every height is below 3.
3. **At the target:** the probes `a(p)` of the heights after `D_T`, and their sum `A`.
4. **The evidence must exist:** if `W = 0`, MethodFailed (section 7: impossible for a legal history of a real
   barrel with 104 earlier draws).
5. **The scores:** `score(j) = E (n - 1) (n a(p) - A) / ( k (n - k) W )` for p the place of j: the numerator and
   the denominator are whole numbers, and the score is their quotient correctly rounded to a float (Python's
   division of one whole number by another). Higher is better. Numbers with equal probes have exactly equal
   scores; if `E = 0`, or the probes at the target are all equal, every score is exactly 0.0 (a neutral
   forecast, not a failure). A barrel's scores sum to nought up to rounding.

Nothing was tuned: the threshold, the ring and the loss of one grain are the idea as first written, fixed
without sight of any real draw.

## 4. Earlier draws only, and determinism

- Only draws before the target are read (the engine gives nothing else); the piles are built again from the
  start at every target; nothing is kept between calls.
- No randomness, no seed, no dates, no clock of the PC. No floating point before the last division.
- Each barrel separately; games never pooled; one ranking gives TOP and WORST.
- The template's interface unchanged (template impact: none): `compute` and `verify`; fewer than 104 earlier
  draws gives `MethodOutput(barrels={})`; scores only, `{'kind': 'NONE'}`.

## 5. The second, independent check

The two routes share the constants (the threshold of three) and nothing else.

- **Route 1 (compute).** Heights carried from draw to draw, **one grain at a time**, each grain relaxed at once
  with a stack of unstable places. Probes by **the closed form** of 2.2 (no toppling). `E` and `W` as whole
  numbers; the scores by step 5.
- **Route 2 (verify): the definition, written apart.** Heights carried from draw to draw with **the whole draw
  deposited at once**, relaxed by **parallel sweeps** (every unstable place topples once a sweep). Probes by
  **real toppling** on a copy, counted. Its own sums, as exact fractions of the centred probes (`G` and `V / c`
  themselves, not `E` and `W`), its own strength and scores. **And at the target it stabilises the lifetime
  counts in one piece and requires the same heights** (the Abelian property, 2.3); if not, it fails.
- **verify()** refuses unless the record has the right status, every stored score is a float, and each agrees
  with route 2's within `max(1e-9 * |wanted|, 1e-12)` (the tolerance of E_13, E_35, E_37, E_40, E_72 and E_73;
  kept for uniformity, though the two routes are expected to agree to the last bit). Route 2's MethodFailed
  becomes ValueError. The tests also require the two routes' heights and sums to be equal exactly.
- **What agreed in the scratch:** on invented histories of the three barrels (12 each, lengths 104 to full) the
  heights and both sums were equal and **every score was equal to the last bit**; on toy rings of 5, 6 and 7
  places (300 short histories each) the routes agreed, or both refused, every time.
- **Ties.** Equal probes give exactly equal scores by either route. On average over the invented final states
  sampled (not at every target), about 55% of a barrel's numbers had a probe of nought, and a barrel showed about
  four distinct probe values, the nought class included (section 8). A probe of nought scores
  `-E (n - 1) A / (k (n - k) W)`, which is nought only when `E = 0` or `A = 0`. The engine's tie rule
  (TIE_SHA256_V1) orders each tie, as for every method with ties.

## 6. Known answers

Places are numbered from 0 here; all are reproduced by the scratch.

- **A. The reviewer's fixture.** Heights (2,2,0,2,0): probes (2,2,0,1,0).
- **B. The exception.** Heights (2,2,2,2,1): probes (5,5,5,5,0). Beside it, heights (2,2,2,2,0): (4,4,4,4,0).
- **C. Every place full.** Heights (2,2,2): probes (3,3,3).
- **D. The closed form against toppling,** every stable state of rings of 3 to 9 places (the tests: 3 to 8).
- **E. A whole forecast by hand.** A ring of 5, two numbers a draw, the minimum waived. Draws {0,1}, {0,1},
  {1,3}, {2,3}. Heights before each draw: (0,0,0,0,0); (1,1,0,0,0); (2,2,0,0,0); (0,1,1,1,1). Only the third
  draw has probes that differ, (2,2,0,0,0): `A = 4`, `Q = 8`, and the draw {1,3} holds `B = 2`, so `E = 5*2 -
  2*4 = 2` and `W = 5*8 - 16 = 24`. (Its deposit: (2,3,0,1,0); place 1 topples to (3,0,1,1,0); place 0 topples
  to (0,1,1,1,1).) After the fourth draw the heights are (0,1,2,2,1), the probes (0,0,2,2,0), `A = 4`, and
  `score = 2 * 4 * (5 a - 4) / (2 * 3 * 24) = (5 a - 4) / 18`: **1/3 for places 2 and 3, -2/9 for the others**
  (sum nought).
- **F. Order does not matter to the piles (the reviewer's).** Single grains at places 0,1,0,2,3,4,4,2,1,1,3 of a
  ring of 5: (1,2,1,1,1), forward, reversed, and from the counts (2,3,2,2,2) stabilised at once.
- **G. No evidence.** Five draws of seven that share no number (35 numbers): every height 1, every probe nought,
  `W = 0`: refused (the minimum waived).

## 7. Refusals

- Fewer than 104 earlier draws: `MethodOutput(barrels={})` (too little history), each barrel by its own count.
- `W = 0` (no earlier draw before which the probes differed): MethodFailed. **This cannot happen to a legal
  history of a real barrel with 104 earlier draws.** Proof: until some number is drawn a second time no place
  holds more than 1; a first repeat must come by the 6th draw (Powerball main: 5 draws of 7 use up 35 numbers),
  the 21st (the ball) or the 7th (Oz Lotto: 6 draws use 42 of 47). The draw that brings the first repeat leaves
  at least one place and fewer than n places at height 2 (a draw touches k < n places, each once) and nothing
  has toppled; so before the next draw the probes differ and that draw adds a positive amount to `W`, which never
  decreases. Hence `W > 0` once 7, 22 or 8 draws exist. (In the scratch, 2000 invented histories a barrel: by 5,
  17 and 5 draws at the latest.)
- In route 2, the lifetime counts not stabilising to the carried heights: MethodFailed (a broken calculation,
  never a property of the draws).
- Any view but the unordered set; a draw whose numbers are not k distinct numbers of the barrel; a barrel with
  fewer than three numbers: refused as the template's generic cases require.

## 8. Tests, invented worlds, cost and limits

**Tests (the build).** The known answers A to G by both routes. The closed form against toppling for every stable
state of rings of 3 to 8 places. Grains in, less grains lost, equal the heights' sum after every draw; toppling
ends within the bound (2n + k topplings a draw; 2n + 1 a probe). Probing leaves the ring unchanged. Stack against
sweeps on states with several unstable places. The two routes' heights and sums equal on invented histories of
the three barrels and of toy rings, and their scores equal. Labels turned round the ring, and the ring mirrored:
the scores move with the labels (40 of 40 each in the scratch). Labels shuffled at random: the scores change (the
ring is part of the model; 40 of 40). The same draws in another order: the same heights. A later draw added:
earlier forecasts unchanged. Either sign of strength. The refusals of section 7. Planted faults in each route (a
wrong threshold; a neighbour missed at the join of the ring; the exception of 2.2 dropped; a sum taken over the
wrong draw; the batch check removed) each caught by a test. The template's generic tests (identity, finite
scores, the target and view boundary, 103 and 104 earlier draws, malformed records).

**And, from the reviewer's E74-C03:**

- **The two neutral fixtures** (a ring of 5, two a draw, the minimum waived): draws {0,1}, {0,1}, {0,1}: `E = 12`,
  `W = 24`, heights (1,1,1,0,1), every probe nought: every score exactly nought though `E` is not; and {0,1},
  {0,1}, {0,2}, {0,1}: `E = 0`, `W = 28`, heights (2,1,2,0,1), probes (1,0,1,0,0): every score exactly nought
  though the probes differ.
- **The sharp bounds of `W`** on all three real barrel sizes, the minimum waived: consecutive disjoint groups of
  k numbers until fewer than k remain, then that remainder (perhaps none) filled up to k from the lowest labels,
  then the draw of the k lowest labels: `W = 0` until the last draw and positive with it. Powerball main 7
  draws, `E = 1372`, `W = 9604`; the ball 22 draws, `E = 19`, `W = 19`; Oz Lotto main 8 draws, `E = 160`,
  `W = 360` (all reproduced by Claude). And `W = 0`
  (MethodFailed) told apart from too short a history (the public empty return).
- **Exact ties:** equal probes give exactly equal scores, unequal probes unequal scores, by both routes.
- **The routes at every earlier origin:** both routes' sums equal at every prefix of an invented history, from
  the first draw to the last, and on the same history reversed; whole draws against single grains; the batch
  state at the end.
- **The batch check is caught by a controlled wrong state:** a test gives route 2 a carried state that is wrong
  (for example by replacing its stabilisation of the lifetime counts) and asserts the specific MethodFailed and
  its conversion to ValueError in verify on an otherwise clean record; no test may pass merely through an
  unrelated score mismatch (the lesson of E40-B01).
- **Scores between the routes are compared for equality** in the tests; the record's tolerance is unchanged. The
  sign of an exact nought is not required to match.

**Fair draws** (200 invented histories a barrel): hits at chance. Powerball main: top list 1.398, worst 1.396 (chance
1.400; standard error 0.004). The ball: 0.0491 and 0.0505 (0.0500; 0.0009). Oz Lotto: 1.045 and 1.044 (1.043; 0.006).
The evidence `z = G / sqrt(V)` at the end had mean -0.13, +0.06, -0.06 and standard deviation 1.02, 0.92, 1.03, as
forward evidence under a fair law should. Averaged over the invented final states sampled, about 45% of places were full
and 55% of probes nought, and a barrel showed about four distinct probe values, the nought class included (3.5 in the
ball barrel).

**Invented worlds** (40 histories each; every draw drawn exactly from the product-weight law named; "moved" is
the standard deviation across numbers of the true chance of being drawn, relative to fair):

| World | Barrel | chances moved | top list | worst list | chance | sign learned |
|---|---|---|---|---|---|---|
| its own law, +0.05 a toppling | Powerball main | 5.2% | 1.507 | 1.358 | 1.400 | 100% |
| its own law, -0.05 | Powerball main | 5.6% | 1.448 | 1.277 | 1.400 | 100% |
| its own law, +0.15 | Powerball main | 14.7% | 1.761 | 1.244 | 1.400 | 100% |
| its own law, -0.15 | Powerball main | 17.5% | 1.597 | 1.000 | 1.400 | 100% |
| its own law, +0.05 | the ball | 5.7% | 0.051 | 0.049 | 0.050 | 98% |
| its own law, -0.05 | the ball | 6.3% | 0.049 | 0.049 | 0.050 | 80% |
| its own law, +0.15 | the ball | 16.4% | 0.065 | 0.043 | 0.050 | 100% |
| its own law, -0.15 | the ball | 22.1% | 0.060 | 0.033 | 0.050 | 100% |
| its own law, +0.05 | Oz Lotto main | 5.5% | 1.147 | 1.004 | 1.043 | 98% |
| its own law, -0.05 | Oz Lotto main | 6.0% | 1.095 | 0.925 | 1.043 | 100% |
| its own law, +0.15 | Oz Lotto main | 15.6% | 1.369 | 0.924 | 1.043 | 100% |
| its own law, -0.15 | Oz Lotto main | 20.1% | 1.220 | 0.661 | 1.043 | 100% |
| hot numbers (a fifth, weight e^0.3) | Powerball main | 10.4% | 1.414 | 1.393 | 1.400 | - |
| hot numbers | the ball | 13.1% | 0.049 | 0.050 | 0.050 | - |
| hot numbers | Oz Lotto main | 10.9% | 1.035 | 1.027 | 1.043 | - |

Where a positive strength is learned the top list tends to come from the full places and the worst list from
the many tied at nought; where a negative one, the other way about. Depending on the counts, the tie boundary
and the sign, either list may hold full and non-full places, and one end often has a large tie group, which
the tie order fills. In the hot-number world tried there was no material advantage (its evidence z was nil):
it is not a frequency method, though no single world proves that no static bias could show. The scratch broke
ties at random and scored lists of k numbers (one in the ball barrel); the project's evaluator orders ties by
TIE_SHA256_V1 and has measures of its own. These tables describe the settings and lengths tried, inform, and
never gate; the fair null stays valid whatever they show.

**Cost** (the cloud; one forecast of one barrel at full length): route 1 0.003 to 0.008 second; route 2 0.04 to
0.08 second. A first fill (349 targets in each Powerball barrel, 136 in Oz Lotto) is about half a minute of
summed calculation here, then well under a second a draw.

**Limits, said plainly.**

- The ring of labels, the threshold of three and the loss of one grain are choices, fixed before any real draw
  was seen. Other geometries are not searched.
- The evidence is first order (one Newton step); `z` is not calibrated evidence, and nothing is selected by it.
- Under fair draws nothing a method is scored on depends on any of this: its hits are at chance.
- Sensitivity is limited at the lengths and strengths tried: about 5% was seen in the main barrels and hardly
  in the one-ball barrel. No threshold of detection is claimed from two planted strengths.
- About half the numbers tie at nought on average (not at every target): one end of the ranking often has a
  large tie group, which the tie order fills (above).
- The piles carry the whole history from the accepted start, through the lifetime counts, and not its order
  (2.3). That is the model, and is the same on every PC.
- A fitted strength of either sign is not evidence of a physical loading of anything.

## 9. Kept for later (named, not built now), dependencies and output

**Kept for later:** the full-place reference (difference 2); other thresholds or losses; a ring in another
order, or a graph learned from the draws; a probe of two or more grains (how cascades combine when k numbers
arrive together); the size of the cascade a real draw caused as a state of its own; a fading sandpile (grains
that evaporate); a strength fitted over a recent stretch only.

**Files** (the build; GO given with RAT-180): `a_p_r_i_r_DEV/src/methods/E_074/` (`__init__.py`, `core_v1.py`,
`variants.py`, the one variant folder with `method.py` and `VARIANT.json`), made from the template;
`a_p_r_i_r_DEV/tests/test_research_method_E_074.py`. The standard library only (numpy is not needed); no shared
helper; nothing existing changed (entry 1119); no engine, updater, reporting, installer or root file touched, so
no tree recalculates anything but the one new variant. A forecast holds a float score for every number of each
barrel that has 104 earlier draws; no probabilities; no diagnostics. The trees would then hold 90 methods in 34
families (R-043's correction of the manual's Appendix B and README can go in with this release).

END.
