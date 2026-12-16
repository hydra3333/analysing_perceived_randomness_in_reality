# Method specification v0.1 (candidate, for review): E_75 - Time's Arrow (the circulation of appearances between draws)

Version v0.1, 16 December 2026. Written by the Claude web chat **on Fable (High)**, on the owner's GO for this
specification (11:05, "go"; decision log entry 1218). Second idea of the R-040 programme (RAT-179;
`exchange/OWNER_REMINDERS.md`, R-044). The idea is Claude's (its turn 1 paper, idea 1); the form is the one both
AIs left it in after turns 2 and 3 (`exchange/ChatGPT_R040_Turn_2_Challenge_20261216.md`, section 1;
`exchange/Claude_R040_Turn_3_Joint_List_Draft_20261216.md`, entry 2, with the reviewer's agreement). Built from
`a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`. **It authorises no code:** the build needs the
reviewer's review, the owner's ratification with the differences of section 0A, and then a separate build GO. The
standing rule (entry 1119) holds: nothing existing changes; the family carries its own code; template impact none.
Judged on its own by the existing measures, rankings and workbook (entry 1121); full history (entry 1120).

Every figure below comes from invented draws only: the scratch
`exchange/CLAUDE_WEB_TOOLS/e75/scratch_e75_times_arrow.py` and everything it printed,
`exchange/CLAUDE_WEB_TOOLS/e75/scratch_e75_outputs_20261216.txt`. No real draw was read in writing this.

## 0. In short, for the owner

- **The idea.** Fair draws look the same run backwards as forwards. Suppose instead that the draws had a direction:
  when A comes up, B tends to follow at the next draw more often than A follows B; B hands on to C in the same
  way; and C hands on to A, like rock-paper-scissors, or like a slow conveyor. For every pair of numbers we count,
  over all earlier pairs of consecutive draws, "A then B" less "B then A". That table of net currents is the
  method's memory. Before each draw we ask: **given the numbers that came up last time, which numbers do the
  currents flow toward?** That flow is a number's probe; the earlier draws decide whether a number the currents
  flow toward is favoured or avoided, and how strongly.
- **Two variants.** *The whole circulation:* every current counted. *The dominant vortex:* only the one strongest
  whirl among them, the single plane in which the currents turn most strongly (more adventurous: it bets that the
  direction, if there is one, is simple).
- **What it is deliberately not.** Hot or cold numbers leave no current: the method's evidence is exactly at
  chance, on average, under any fixed bias however large (proved, section 2.5). In the invented worlds tried it
  also gained nothing from numbers that simply repeat. It asks only whether order matters.
- **One change from the form you were shown,** found in writing this: the hand-on into the last draw is left out
  of the table when that draw is used to ask the question. With it in, the method would also have answered to
  something quite different ("numbers from two draws back come again"), which is not a direction in time (2.2).
- **Whole numbers again for the first variant:** each score is one whole number over another, and both routes
  must agree to the last digit. The vortex needs ordinary floating-point linear algebra (numpy, already in the
  system), with the usual tolerance.
- **What it could see** (invented draws; section 8), **said plainly: less than E_74.** There are few hand-ons a
  pair (about 19 in Powerball's main barrel), so only a fairly strong direction shows. In Powerball's main barrel
  a rock-paper-scissors world that moved chances by about 12% was seen (1.45 to 1.46 hits a draw against 1.40); at
  about 6% it was not; at about 19% plainly (1.55 and 1.61). Oz Lotto's shorter record needed about 20%. **In the
  one-ball barrel it is close to blind** short of very large effects. On fair draws its hits are at chance.
- **Cost.** Small: a few hundredths of a second a forecast; a first fill of under two minutes of summed
  calculation here for both variants together.
- **What I ask of you** (after the reviewer's review): ratify with the six differences of section 0A.

## 0A. Differences from what the owner decided or was shown before (entry 1036)

What he was shown is entry 2 of the joint list (and Claude's turn 1 page behind it). Each line is new or departs
from it. Claude's recommendation is to accept each as written.

1. **The identity proposed: family `E_075` (the engine's ID `E_75`), two variants, `ARROW_CIRCULATION_V1` and
   `ARROW_VORTEX_V1`;** minimum 104 earlier draws in both games. (The joint list said "identity: new". E_75 is the
   next free number.)
2. **Two variants, not three.** The joint list left open whether a several-lag variant (turn 1's variant C:
   hand-ons across two, three and four draws) is included. It is **not** proposed now: its weights have no ground
   in the hypothesis, and the plain question (does the next draw have a direction) is asked by the two. Kept for
   later (section 9).
3. **The hand-on into the last draw is left out of the table** when that draw asks the question (turn 1's formula
   had it in). Reason and evidence in 2.2: with it in, a world of "repeat two draws back", which has no direction,
   gave evidence of -1.7 standard deviations on average; as specified, +0.1.
4. **Every earlier hand-on counts equally; nothing fades.** Turn 1 wrote the table with a fading factor and noted
   that without one it is whole numbers. Without one is proposed: exact, no setting to choose, and the sum of the
   hand-ons is the better weight for a weak direction than their average (2.3). The accepted start is therefore
   part of the model, and a direction that reversed part-way would cancel.
5. **The vortex when no plane stands clear** (the joint list left this for the specification): at an origin where
   the strongest plane is not separated from the second by more than one part in a thousand, that origin gives no
   flow and no evidence; at the target, the forecast is neutral (every score 0.0). Refusal only when no earlier
   origin gave any flow at all.
6. **The verifier is the reviewer's energy identity in a changed form,** with one more term, because of
   difference 3 (2.5). Checked exactly on invented histories.

## 1. Identity

| Family | Variant (proposed) | What it reads | Arithmetic | Needs |
|---|---|---|---|---|
| E_075 | `ARROW_CIRCULATION_V1` | the whole circulation | whole numbers; exact | 104 |
| E_075 | `ARROW_VORTEX_V1` | its dominant plane only | floating point (numpy) | 104 |

Both games, each barrel separately (Powerball: MAIN and POWERBALL; Oz Lotto: MAIN), never pooled; the unordered
view; a float score for every number; no probability vector. The engine's ID is `E_75`. No ring and no order of the
labels is used: renaming the numbers renames the scores.

## 2. The question and the idea

**The question.** Do the draws have a direction in time: is "i at one draw, j at the next" systematically more
common than "j, then i", round closed loops of numbers?

**Sources.** Probability currents and broken detailed balance in stochastic thermodynamics (U. Seifert,
"Stochastic thermodynamics, fluctuation theorems, and molecular machines", DOI 10.1088/0034-4885/75/12/126001;
title, author and DOI checked by Claude at arXiv:1205.4176), as the origin of the picture only: **no
thermodynamic claim is made**, and nothing here measures entropy production. The splitting of a flow on pairs
into a part explained by levels and a circulating part is combinatorial Hodge theory (Jiang, Lim, Yao and Ye,
Mathematical Programming 127 (2011) 203-244, DOI 10.1007/s10107-010-0419-x; verified by the reviewer in R-040
turn 2). An analogy only; nothing says a draw machine does this.

### 2.1 The table of currents

Draws are `D_1 .. D_T`, oldest first; `x_t(j)` is 1 if number j is in `D_t` and 0 if not. A **hand-on** is a pair
of consecutive draws. After the hand-ons among draws 1 to t, the net current from i to j is

    F_t(i,j) = sum over s = 2 .. t of [ x_(s-1)(i) x_s(j) - x_(s-1)(j) x_s(i) ]

whole numbers, `F_t(j,i) = -F_t(i,j)`, `F_1 = 0`. A hand-on touches `k^2` pairs.

**Each number's own trend is taken out, exactly.** Part of any table of currents is explained by levels alone: a
number that was absent early and present late receives current from every other. On the complete graph of the
numbers that part has the closed form `phi_t(j) = (1/n) sum over i of F_t(i,j) = (k/n) (x_t(j) - x_1(j))`: with
every hand-on counted equally it is only an end effect (in the latest counted draw, less in the first). The
**circulation** is what is left, `R_t(i,j) = F_t(i,j) - phi_t(j) + phi_t(i)`: antisymmetric, with every row and
column summing to nought. In whole numbers, `M_t = n R_t`:

    M_t(i,j) = n F_t(i,j) - k (x_t(j) - x_1(j)) + k (x_t(i) - x_1(i))

(The reviewer's form, R-040 turn 2, C1.1: with `d_t = x_t - k/n`, `R_t` is the sum of
`d_(s-1) d_s' - d_s d_(s-1)'`; the two forms are the two routes of section 5.)

### 2.2 The flow, and why the last hand-on is left out

Before draw t+1 the latest draw `D_t` is the **probe**: the flow toward j is the circulation out of the numbers
just drawn. **The table used is `M_(t-1)`: the hand-ons that ended before the probe draw; the hand-on into the
probe draw is not in it.**

    b_t(j) = sum over i in D_t of M_(t-1)(i,j)
           = n * sum over i in D_t of F_(t-1)(i,j) - k^2 (x_(t-1)(j) - x_1(j)) + k (|D_t and D_(t-1)| - |D_t and D_1|)

whole numbers that sum to nought over the barrel; `b_1 = b_2 = 0`.

**Why.** The hand-on into `D_t` and the pair being forecast (`D_t`, then the target) share the draw `D_t`. With
that hand-on in the table, the flow always contains a fixed piece, `-k (n-k)` times "was j drawn at t-1" (less its
mean), whatever the history: a standing "avoid what came two draws before the target" term, large beside any one
other hand-on.
The method would then answer to a symmetric two-draw effect, which has no direction in time, and (weakly) to hot
numbers. Left out, the pair being forecast shares no draw with the table. Measured (Powerball main sizes, 200
invented histories a world; the evidence z of 2.3, which is 0 on average and has standard deviation 1 on fair
draws):

| World (no direction in any of them) | as specified | with the hand-on into the probe included |
|---|---|---|
| fair | +0.02 | +0.02 |
| hot numbers (a fifth of them, weight e^0.5) | -0.10 | -0.32 |
| repeat two draws back (weight e^0.3) | +0.08 | -1.72 |
| repeat the last draw (weight e^0.3) | +0.02 | +0.02 |

### 2.3 The law, and what is fitted

The flow is the feature of the project's product-weight law: a set S has weight `exp(kappa * sum over j in S of
f_t(j))` with `f_t = b_t / n`; `kappa = 0` is the fair draw. The evidence is forward: over the earlier draws,
`G` sums the flow of the numbers that were then drawn, `V` is its fair variance (`c` times the sum of the squared
flows, `c = k (n-k) / (n (n-1))`), and `kappa = G / V`, one Newton step from the fair law, of either sign.
Positive: the currents carry on as before. Negative: they turn back. Not a test statistic; nothing is selected.

In whole numbers: `E = sum over t = 1 .. T-1 of the sum of b_t(j) over j in D_(t+1)` and
`W = sum over t = 1 .. T-1 of the sum over all j of b_t(j)^2`. Then `G = E / n`, `V = c W / n^2`, and

    score(j) = kappa * f_T(j) = E n (n-1) b_T(j) / ( k (n-k) W )

**The sum, not the average.** The table is the sum of the hand-ons, not divided by their number, so later flows
weigh more: that is the right weight when a direction is weak beside its noise (the table then grows in
proportion to the hand-ons and its noise only as their square root). Measured in a rock-paper-scissors world
(strength 0.10): the sum gave 1.505 hits and z of +3.4; the average 1.483 and +2.1.

### 2.4 The dominant vortex

An antisymmetric table is a sum of plane rotations of different strengths (its singular values come in equal
pairs, one pair a plane). The vortex variant keeps only the strongest plane. Let Q be an orthonormal basis of the
top two-dimensional invariant subspace of `M_(t-1) M_(t-1)'`. Because that plane is carried into itself by the
table, the vortex's flow is simply **the whole flow projected onto the plane:**

    v_t = Q Q' b_t

It does not depend on which basis of the plane is taken, nor on the signs of the vectors. The plane at each
origin is found from hand-ons before that origin's probe only; no plane found later is ever applied to an
earlier origin. Its own `E_v` and `W_v` are summed as in 2.3 (floating point), and
`score(j) = E_v n (n-1) v_T(j) / (k (n-k) W_v)`.

**When no plane stands clear.** With `s_1` the strength of the strongest plane and `s_2` of the next (route 1: the
root of the mean of the two greatest eigenvalues of `M M'`, and of the next two; route 2: the mean of the first
two singular values, and of the next two): if `s_1 = 0`, or `s_1 - s_2 <= SEPARATION * s_1` with
`SEPARATION = 1e-3`, the origin has no vortex: its flow is nought (no evidence either way), and at the target
every score is 0.0. Exact ties of planes do occur early in a
one-ball barrel (known answer C); on invented fair histories of full length the least separation met was one part
in a hundred to thirty and the median 0.12 to 0.19 (no origin at or under the threshold among 4,536). The rule
also bounds the two routes' difference, which grows as the separation shrinks.

The strongest plane of a fair history is the strongest plane of its noise; following it is harmless under the
fair law (the evidence is forward) and earns nothing.

### 2.5 Properties (exact)

- **Any fixed bias gives evidence of exactly nought on average.** If the draws are independent with any one law
  (fair, or hot and cold numbers however strong), then `E` has expectation exactly nought at every origin: the
  expectation is `p' M p` for the vector p of the numbers' chances, which vanishes for an antisymmetric M. (This
  needs the last hand-on left out, 2.2.) It is a statement about the average of the evidence, not about any one
  history.
- **Reversal.** The same earlier draws in reverse order give minus the table (known answer D).
- **Renaming.** Any renaming of the numbers renames the flows and scores; no label arithmetic anywhere.
- **The energy identity** (the reviewer's, R-040 turn 2, C1.2, with one more term). Write `C_t = n M_t`, the
  hand-on `A_t = u_(t-1) u_t' - u_t u_(t-1)'` with `u_t = n x_t - k`, and `||.||` for the root of the sum of
  squared entries. Then, exactly,

      4 n^3 E = ||C_T||^2 - sum over t = 2 .. T of ||A_t||^2 - 2 * sum over t = 3 .. T of <A_(t-1), A_t>

  with `||A_t||^2 = 2 (|u_(t-1)|^2 |u_t|^2 - (u_(t-1).u_t)^2)` and
  `<A_(t-1), A_t> = 2 ((u_(t-2).u_(t-1)) (u_(t-1).u_t) - (u_(t-2).u_t) |u_(t-1)|^2)`. In words: the evidence is a
  quarter of the growth of the circulation's energy beyond what the hand-ons bring singly and in adjacent pairs.
  It checks the accumulated evidence of the whole circulation by a quite different calculation; it does not check
  the vortex or the scores, and it is not a significance test.

### 2.6 Relationships (disclosed; novelty not overstated)

- **E_22** (lagged event triggers) is the nearest installed family: it scores each ordered pair's lagged rate
  against the follower's own rate, `(N_ij - n_i b_j) / (n_i + 52)`, summed over active triggers and lags, with a
  normalisation of its own for each trigger. **E_22 can respond to a real circulation.** E_75 is not the
  antisymmetric half of E_22's scores: it is the doubly centred antisymmetric part of the raw one-draw counts,
  with the level part removed exactly, and (in the vortex) a restriction to one plane that E_22 has not.
- **E_43** (transfer entropy; catalogued, not built) is directional but is not a decomposition of flow.
- **R040-CG1** (reflection memory, idea 4 of the programme) also asks whether order matters, through three or
  more draws and a different mathematics; the two stand side by side.
- What is not claimed: that a nonzero current proves irreversibility (a finite fair history has nonzero currents;
  a changing world can make currents without any loop); that a symmetric table proves reversibility; anything
  physical.

## 3. The calculation (one barrel, one target)

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, `T >= 104`, k numbers each from `low .. high`,
`n = high - low + 1`, with `n >= 5` and `1 <= k < n`.

### 3A. `ARROW_CIRCULATION_V1` (whole numbers until the last division)

1. **The start.** `F(i,j) = 0` for every pair; `E = 0`, `W = 0`.
2. **For t = 1 .. T in order** (F holds the hand-ons that ended before draw t):
   - the flow `b_t(j)` for every number j, by the second line of 2.2 (for t = 1 it is nought);
   - if t < T: `E = E +` the sum of `b_t(j)` over j in `D_(t+1)`; `W = W +` the sum of `b_t(j)^2` over all j;
   - if t >= 2: count the hand-on from `D_(t-1)` to `D_t` into F (for each i in `D_(t-1)` and j in `D_t`:
     `F(i,j)` up by one, `F(j,i)` down by one). (For t = 2 the flow was nought anyway.)
3. **The evidence must exist:** if `W = 0`, MethodFailed (section 7).
4. **The scores:** `score(j) = E n (n-1) b_T(j) / ( k (n-k) W )`: numerator and denominator are whole numbers and
   the score is their quotient correctly rounded to a float (Python's division of one whole number by another).
   Higher is better. Equal flows give exactly equal scores; if `E = 0`, or the flow at the target is nought
   everywhere, every score is exactly 0.0 (a neutral forecast, not a failure). A barrel's scores sum to nought up
   to rounding.

### 3B. `ARROW_VORTEX_V1` (floating point)

1. As 3A, steps 1 and 2, carrying F and computing `b_t` exactly. At each t >= 3 also form the whole-number table
   `M_(t-1)` of 2.1 from F and find its dominant plane by the rule of 2.4; for t < 3, or where no plane stands
   clear, `v_t = 0`; otherwise `v_t = Q (Q' b_t)`.
2. `E_v` and `W_v` are summed from `v_t` as E and W are from `b_t`, in draw order, in floating point.
3. If `W_v = 0`, MethodFailed. Otherwise `score(j) = E_v n (n-1) v_T(j) / ( k (n-k) W_v )`; if `E_v = 0` or
   `v_T = 0`, every score is 0.0.

Nothing was tuned: no setting is fitted or chosen from data; `SEPARATION` is a numerical guard fixed beforehand.

## 4. Earlier draws only, and determinism

- Only draws before the target are read (the engine gives nothing else); the table is built again from the first
  draw at every target; nothing is kept between calls. At every earlier origin the flow, and the vortex's plane,
  use only hand-ons that ended before that origin's probe draw.
- No randomness, no seed, no dates, no clock of the PC. The circulation variant has no floating point before its
  last division; the vortex's scores are reproducible within the tolerance of section 5, as for every installed
  method that uses numpy's linear algebra.
- Each barrel separately; games never pooled; one ranking gives TOP and WORST.
- The template's interface unchanged (template impact: none): `compute` and `verify`; fewer than 104 earlier
  draws gives `MethodOutput(barrels={})`; scores only, `{'kind': 'NONE'}`.

## 5. The second, independent check

The two routes share `SEPARATION` and nothing else.

- **Route 1 (compute): the counts.** The raw table F of whole numbers, touched in `k^2` places a hand-on; the own
  trend taken out by its closed form; the flow by the second line of 2.2; E and W whole numbers. For the vortex:
  `M_(t-1)` from F, and the plane from the eigenvectors of the symmetric `M M'` (its two greatest eigenvalues).
- **Route 2 (verify): the centred form, written apart.** `u_t = n x_t - k`; the table `C = n^2 R` built by adding
  `u_(t-1) u_t' - u_t u_(t-1)'` a hand-on (64-bit whole numbers: an entry is at most `2 n^2 T` in size); the flow
  as the sum of C's rows over the probe draw (it is n times route 1's); its own sums. **For the circulation it
  also requires the energy identity of 2.5 to hold exactly,** else it fails. For the vortex: the plane from the
  singular value decomposition of C (its first two left singular vectors), its own projection and sums.
- **verify()** refuses unless the record has the right status, every stored score is a float, and each agrees
  with route 2's within `max(1e-9 * |wanted|, 1e-12)` (the tolerance of E_13, E_35, E_37, E_40 and E_72 to E_74).
  Route 2's MethodFailed becomes ValueError.
- **What agreed in the scratch** (invented histories of the three barrels, 6 each, lengths 104 to full).
  Circulation: flows and sums equal exactly, the identity held, and **every score equal to the last bit**, 18 of
  18. Vortex: the two routes' scores differed by at most 7e-14 of the largest score.
- **Ties.** The circulation's equal flows give exactly equal scores by either route (few ties in practice: the
  flows are large whole numbers). The engine's tie rule (TIE_SHA256_V1) orders any tie, as for every method.

## 6. Known answers

Numbers are 0 upward here; all are reproduced by the scratch.

- **A. A whole forecast by hand.** Five numbers, two a draw, the minimum waived. Draws {0,1}, {1,2}, {2,3},
  {0,3}, {1,2}. Before draw 4 the table holds the one hand-on {0,1} to {1,2}: `F(0,1) = F(0,2) = F(1,2) = 1`.
  The probe is {2,3}: `b(j) = 5 F(2,j) - 4 (x_2(j) - x_1(j)) + 2 (1 - 0)` gives (1, -3, -2, 2, 2). Draw 4 is
  {0,3}: `E = 1 + 2 = 3`, `W = 1 + 9 + 4 + 4 + 4 = 22`. Before draw 5 (probe {0,3}; two hand-ons) the flow is
  (4, 4, -4, -4, 0); draw 5 is {1,2}: E stays 3, `W = 22 + 64 = 86`. At the target (probe {1,2}; three hand-ons)
  the flow is (-7, -8, 8, 9, -2), and `score = 3 * 5 * 4 * b / (2 * 3 * 86) = 5 b / 43`:
  **-35/43, -40/43, 40/43, 45/43, -10/43.**
- **B. Rock-paper-scissors played exactly.** Six numbers, two a draw: {0,1}, {2,3}, {4,5} in turn three times,
  then {0,1}. The table is one plane (singular values 55.43, 55.43, 0, 0, 0, 0). `E = 224`, `W = 8960`, the flow
  at the target (0, 0, 32, 32, -32, -32) and the scores **(0, 0, 3, 3, -3, -3)**: the pair that always follows
  {0,1} is scored up and the pair that always precedes it down. The vortex's scores equal the circulation's
  (within 1e-15).
- **C. No plane stands clear.** One ball a draw from twenty: balls 0, 1, 2, 3, 4, 5, 0. The table of those six
  hand-ons has two planes of exactly equal strength (singular values 34.64 four times): not separated, by either
  route.
- **D. Reversal.** Sixty invented draws of 7 from 35: the draws in reverse order give minus the table, entry for
  entry.
- **E. No evidence.** 110 identical draws: every flow is nought, `W = 0`: refused by both routes of both variants.

## 7. Refusals and neutral forecasts

- Fewer than 104 earlier draws: `MethodOutput(barrels={})` (too little history), each barrel by its own count.
- **Circulation, `W = 0`** (every flow at every earlier origin was nought): MethodFailed. This needs the earlier
  draws to be, in effect, all the same set (known answer E); it is not claimed to be impossible for a legal
  history, only never to be expected of a real one.
- **Vortex, `W_v = 0`** (no earlier origin had both a plane that stood clear and a flow in it): MethodFailed.
- **Neutral, not a failure:** `E = 0` (or `E_v = 0`); a flow of nought everywhere at the target; in the vortex, no
  plane standing clear at the target. Every score is then exactly 0.0, and the tie rule orders the list.
- In route 2, the energy identity not holding: MethodFailed (a broken calculation, never a property of the draws).
- Any view but the unordered set; a draw whose numbers are not k distinct numbers of the barrel; a barrel with
  fewer than five numbers: refused as the template's generic cases require.

## 8. Tests, invented worlds, cost and limits

**Tests (the build).**

- The known answers A to E by both routes. The table antisymmetric with rows summing to nought; flows summing to
  nought; the own trend's closed form against its definition.
- **The two routes at every earlier origin** of invented histories of the three barrels and of toy barrels:
  flows, running sums and (circulation) scores equal exactly; the same on reversed histories.
- **The energy identity** at every prefix; and caught by a controlled wrong state: a test gives route 2 a wrong
  table (for example one hand-on counted twice) and asserts the specific MethodFailed and its conversion to
  ValueError in verify on an otherwise clean record (the lesson of E40-B01 and E74-C03).
- The hand-on into the probe is not in the table: a fixture in which including it changes the flow.
- Renaming the numbers renames the scores (both variants). A later draw leaves earlier sums alone.
- Neutral fixtures: `E = 0` with unequal flows; a flow of nought at the target with `E` not nought.
- **The vortex** (from the reviewer's C1.4): the plane's projector by eigenvectors against singular vectors; the
  flow unchanged when the plane's basis is turned or its vectors' signs flipped; the projection applied twice
  equals once; a table of nought and known answer C not separated by either route; a pair of fixtures just above
  and just below the separation threshold; known answer B (vortex equals circulation); the reconstruction
  `Q Q' M Q Q'` antisymmetric of rank two; every earlier origin's plane found from that origin's own table.
- The refusals and neutral forecasts of section 7; the public minimum (103 and 104) in both games; W = 0 told
  apart from too short a history.
- Planted faults, each caught by a test: the hand-on into the probe included; the own-trend term dropped; the
  sign of a hand-on reversed; a hand-on counted across a gap of two draws; the second plane taken for the first;
  the separation rule removed; the sum taken over the wrong draw; the identity's extra term dropped; either
  sign of strength lost.
- The template's generic tests.

**Fair draws** (200 invented histories a barrel and variant): hits at chance.

| Barrel | Variant | top list | worst list | chance (standard error) | z: mean, sd |
|---|---|---|---|---|---|
| Powerball main | circulation | 1.4030 | 1.4040 | 1.4000 (0.0035) | +0.03, 0.92 |
| Powerball main | vortex | 1.3968 | 1.4022 | 1.4000 (0.0035) | -0.05, 0.90 |
| the ball | circulation | 0.0504 | 0.0502 | 0.0500 (0.0008) | +0.00, 1.04 |
| the ball | vortex | 0.0501 | 0.0496 | 0.0500 (0.0009) | -0.08, 0.93 |
| Oz Lotto main | circulation | 1.0465 | 1.0381 | 1.0426 (0.0050) | -0.07, 1.04 |
| Oz Lotto main | vortex | 1.0416 | 1.0462 | 1.0426 (0.0053) | -0.08, 0.97 |

**Invented worlds** (40 histories each; every draw drawn exactly from the product-weight law named; the numbers
renamed at random in each history; "moved" is the standard deviation across numbers of the true chance of being
drawn, relative to fair; hits are top list / worst list; standard errors about 0.009, 0.002 and 0.013 in the
three barrels). *Rock-paper-scissors:* three groups of numbers, each favoured after the group before it and
avoided after the group behind it (one plane). *Conveyor:* each number hands on to one heir, round one loop of
all the numbers (many planes). The last two have no direction.

| World | Barrel | moved | circulation | vortex | chance | sign learned (circ., vortex) |
|---|---|---|---|---|---|---|
| rock-paper-scissors | Powerball main | 5.7% | 1.408 / 1.377 | 1.401 / 1.393 | 1.400 | 65%, 75% |
| rock-paper-scissors | Powerball main | 11.9% | 1.452 / 1.345 | 1.464 / 1.345 | 1.400 | 98%, 95% |
| rock-paper-scissors | Powerball main | 18.7% | 1.552 / 1.264 | 1.608 / 1.192 | 1.400 | 100%, 100% |
| conveyor | Powerball main | 8.6% | 1.408 / 1.390 | 1.397 / 1.410 | 1.400 | 75%, 68% |
| conveyor | Powerball main | 17.9% | 1.456 / 1.371 | 1.405 / 1.399 | 1.400 | 100%, 82% |
| repeat the last draw | Powerball main | 10.4% | 1.401 / 1.390 | 1.417 / 1.395 | 1.400 | 50%, 48% |
| hot numbers | Powerball main | 10.4% | 1.408 / 1.402 | 1.411 / 1.405 | 1.400 | 50%, 35% |
| rock-paper-scissors | the ball | 6.5% | 0.052 / 0.051 | 0.048 / 0.048 | 0.050 | 42%, 50% |
| rock-paper-scissors | the ball | 13.0% | 0.051 / 0.050 | 0.049 / 0.049 | 0.050 | 70%, 52% |
| rock-paper-scissors | the ball | 19.4% | 0.054 / 0.048 | 0.051 / 0.048 | 0.050 | 82%, 72% |
| conveyor | the ball | 21.0% | 0.053 / 0.051 | 0.049 / 0.050 | 0.050 | 72%, 65% |
| conveyor | the ball | 57.8% | 0.095 / 0.043 | 0.060 / 0.047 | 0.050 | 100%, 95% |
| repeat the last draw | the ball | 21.0% | 0.045 / 0.045 | 0.044 / 0.048 | 0.050 | 48%, 42% |
| hot numbers | the ball | 13.1% | 0.050 / 0.048 | 0.055 / 0.051 | 0.050 | 40%, 42% |
| rock-paper-scissors | Oz Lotto main | 6.4% | 1.012 / 1.043 | 1.042 / 1.036 | 1.043 | 52%, 60% |
| rock-paper-scissors | Oz Lotto main | 13.2% | 1.056 / 1.013 | 1.039 / 1.023 | 1.043 | 82%, 82% |
| rock-paper-scissors | Oz Lotto main | 20.7% | 1.134 / 0.946 | 1.164 / 0.925 | 1.043 | 100%, 100% |
| conveyor | Oz Lotto main | 8.2% | 1.058 / 1.045 | 1.051 / 1.021 | 1.043 | 60%, 45% |
| conveyor | Oz Lotto main | 17.4% | 1.046 / 1.018 | 1.049 / 1.039 | 1.043 | 65%, 65% |
| repeat the last draw | Oz Lotto main | 10.0% | 1.038 / 1.033 | 1.046 / 1.043 | 1.043 | 62%, 55% |
| hot numbers | Oz Lotto main | 10.9% | 1.056 / 1.046 | 1.059 / 1.076 | 1.043 | 52%, 52% |

Read plainly. A one-plane direction is seen in a main barrel once it moves chances by about a tenth to a fifth,
and there the vortex is the sharper of the two; a many-plane direction (the conveyor) is seen by the circulation
only, and less; the worlds without a direction gave nothing material; the one-ball barrel showed only the
conveyor at a strength no real machine could hide. The scratch broke ties at random and scored lists of k numbers
(one in the ball barrel); the project's evaluator orders ties by TIE_SHA256_V1 and has measures of its own. These
tables describe the settings and lengths tried, inform, and never gate; the fair null stays valid whatever they
show.

**Cost** (the cloud; one forecast of one barrel at full length): circulation, route 1 0.003 to 0.010 second,
route 2 0.004 to 0.006; vortex, route 1 0.02 to 0.05 second, route 2 0.02 to 0.06. A first fill (349 targets in
each Powerball barrel, 136 in Oz Lotto) is under two minutes of summed calculation here for both variants
together, then about a quarter of a second a draw.

**Limits, said plainly.**

- **Sensitivity is low.** About 19 hand-ons an ordered pair in Powerball's main barrel, fewer in Oz Lotto, about
  one in the ball barrel: only a fairly strong, lasting direction can show, and in the one-ball barrel hardly
  any. No threshold of detection is claimed from the few strengths tried.
- Every hand-on counts equally from the accepted start: a direction that reversed or wandered would cancel, and
  the method would rightly show nothing.
- Only consecutive draws are read. A direction across two or more draws is another hypothesis (section 9).
- The vortex follows the strongest plane even when that plane is noise; it adds nothing then, and the fair null
  is unaffected.
- The evidence is first order (one Newton step); z is not calibrated evidence, and nothing is selected by it.
- A fitted strength of either sign is not evidence that anything physical has a direction.

## 9. Kept for later (named, not built now), dependencies and output

**Kept for later:** hand-ons across several draws (turn 1's variant C), each lag with its own probe; a fading
table; more than one plane, or a smooth weighting of planes by their strength in place of the single cut; the
conveyor read as a permutation; the level (own-trend) part as a method of its own.

**Files** (the build, on its own GO): `a_p_r_i_r_DEV/src/methods/E_075/` (`__init__.py`, `core_v1.py`,
`variants.py`, the two variant folders each with `method.py` and `VARIANT.json`), made from the template;
`a_p_r_i_r_DEV/tests/test_research_method_E_075.py`. numpy and the standard library, as other installed families;
**no new dependency**; no shared helper; nothing existing changed (entry 1119); no engine, updater, reporting,
installer or root file touched, so no tree recalculates anything but the two new variants. A forecast holds a
float score for every number of each barrel that has 104 earlier draws; no probabilities; no diagnostics. The
trees would then hold 92 methods in 35 families.

END.
