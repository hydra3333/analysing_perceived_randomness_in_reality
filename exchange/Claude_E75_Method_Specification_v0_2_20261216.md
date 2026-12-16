# Method specification v0.2 (candidate, for focused recheck): E_75 - Time's Arrow (the circulation of appearances)

Version v0.2, 16 December 2026. Written by the Claude web chat **on Fable (High)**, on the owner's GO (12:27, "go
for E_75 v0.2 as recommended"; decision log entry 1221). It answers the reviewer's CONDITIONAL PASS of v0.1
(`exchange/ChatGPT_E75_Specification_v0_1_Review_20261216.md`, commit `60e3d3a`): **E75-B01, E75-B02 and C01 to
C03, all accepted.** Second idea of the R-040 programme (RAT-179; `exchange/OWNER_REMINDERS.md`, R-044). Built from
`a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`. **It authorises no code:** the build needs the
reviewer's recheck, the owner's ratification with the differences of section 0A, and then a separate build GO. The
standing rule (entry 1119) holds: nothing existing changes; the family carries its own code; template impact none.
Judged on its own by the existing measures, rankings and workbook (entry 1121); full history (entry 1120).

**What changed from v0.1** (v0.1 stays in `exchange/` as reviewed):

- **B01, the reason for leaving out the last hand-on, corrected** (sections 0, 0A item 3, 2.2, 2.5, 8). The
  calculation is unchanged. The omission is a choice with two stated grounds; it does **not** make the method a
  pure test of direction, and v0.1's sentences that said or implied so are withdrawn. The reviewer's exact
  difference between the two forms and its counterexample are given; the included form is kept as a named lead.
- **B02, the vortex's numerical policy** (2.4, 3B, 5, 6, 8): three small guards against rounding (a weight that
  rises from the cutoff instead of an all-or-nothing switch; equal rows; a snap to nought). The reviewer's two
  counterexamples are reproduced and now come out the same by both routes. **Every figure of v0.1's routes, fair
  and invented-world tables is reproduced unchanged** with the guards in place: they touch only edge cases.
- **C01 to C03:** section 7 (what `W = 0` means), known answers A and C, the E_22 wording, "own trend", and the
  claims drawn from the invented worlds.

Every figure below comes from invented draws only: the scratch
`exchange/CLAUDE_WEB_TOOLS/e75/scratch_e75_times_arrow_v0_2.py` and everything it printed,
`exchange/CLAUDE_WEB_TOOLS/e75/scratch_e75_outputs_v0_2_20261216.txt`. No real draw was read in writing this.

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
- **Your question about leaving out the last hand-on was well put, and my first answer claimed too much.** Both
  ways of doing it are legitimate; neither looks ahead. I still propose leaving it out, for two reasons that do
  hold: with it out, hot or cold numbers alone give evidence of exactly nought on average, however strong the
  bias (proved, 2.5); and in the one "repeat two draws back" world tried it stopped the method answering to that.
  **What it does not do is make the method a pure test of direction.** The reviewer showed a history with no
  direction at all (two balls simply taking turns) on which the method, either way, finds strong evidence. So:
  this is a predictor built from directional counts, fairly tested against fair draws; evidence from it would
  not by itself prove that the draws have a direction. The other form is kept as a named lead (section 9).
- **Whole numbers for the first variant:** each score is one whole number over another, and both routes must
  agree to the last digit. The vortex needs ordinary floating-point linear algebra (numpy, already in the
  system), with the usual tolerance and three small guards against rounding (2.4).
- **What it could see** (invented draws; section 8). In the settings tried, only a fairly strong direction
  showed: there are few hand-ons a pair (about 19 in Powerball's main barrel). In Powerball's main barrel a
  rock-paper-scissors world that moved chances by about 12% was seen (1.45 to 1.46 hits a draw against 1.40); at
  about 6% it was not; at about 19% plainly (1.55 and 1.61). At Oz Lotto's shorter length it took about 20%. In
  the one-ball barrel almost nothing showed. On fair draws its hits were at chance.
- **Cost.** Small: at most about a tenth of a second a forecast; a first fill of about two and a half minutes of
  summed calculation here for both variants together.
- **What I ask of you** (after the reviewer's recheck): ratify with the six differences of section 0A.

## 0A. Differences from what the owner decided or was shown before (entry 1036)

What he was shown is entry 2 of the joint list (and Claude's turn 1 page behind it). Each line is new or departs
from it. Claude's recommendation is to accept each as written. Items 3 and 5 are changed from v0.1.

1. **The identity proposed: family `E_075` (the engine's ID `E_75`), two variants, `ARROW_CIRCULATION_V1` and
   `ARROW_VORTEX_V1`;** minimum 104 earlier draws in both games. (The joint list said "identity: new". E_75 is the
   next free number.)
2. **Two variants, not three.** The joint list left open whether a several-lag variant (turn 1's variant C:
   hand-ons across two, three and four draws) is included. It is **not** proposed now: its weights have no ground
   in the hypothesis. Kept for later (section 9).
3. **The hand-on into the last draw is left out of the table** when that draw asks the question (turn 1's formula
   had it in). **A choice, not a necessity** (2.2): either form uses earlier draws only. Chosen because, left out,
   the evidence is exactly nought on average under any fixed bias (with it in, it is not), and because the pair
   being forecast then shares no draw with the table. Not claimed: that this isolates a direction in time (it
   does not; the reviewer's counterexample is known answer H). **Options:** (a) left out, the included form kept
   as a named lead **(recommended; the reviewer agrees it is defensible)**; (b) included instead; (c) both, as a
   third variant now (would need both AIs' agreement first).
4. **Every earlier hand-on counts equally; nothing fades.** Turn 1 wrote the table with a fading factor and noted
   that without one it is whole numbers. Without one is proposed: exact, and no setting to choose. A plausible
   weight for a weak direction, supported by the one setting tried (2.3), not shown best in general. The accepted
   start is therefore part of the model, and a direction that reversed part-way would cancel.
5. **The vortex's numerical policy** (the joint list left "no clear plane" for the specification; 2.4): the
   vortex's flow carries a weight that is nought where the strongest plane is not clear of the second by one part
   in a thousand and rises to one at two parts in a thousand; numbers with identical rows of the table get one
   common value; a component at rounding size (one part in 10^12 of the whole flow) is set to exactly nought.
   Neutral (every score 0.0) when nothing is left at the target; refusal only when no earlier origin gave any
   vortex flow. (The equal-rows guard could be dropped at the cost of a stated limitation: the order of two
   never-drawn numbers would then be rounding's. **Recommended: keep it;** it is a few lines.)
6. **The verifier is the reviewer's energy identity in a changed form,** with one more term, because of
   difference 3 (2.5). Confirmed by the reviewer.

## 1. Identity

| Family | Variant (proposed) | What it reads | Arithmetic | Needs |
|---|---|---|---|---|
| E_075 | `ARROW_CIRCULATION_V1` | the whole circulation | whole numbers; exact | 104 |
| E_075 | `ARROW_VORTEX_V1` | its dominant plane only | floating point (numpy) | 104 |

Both games, each barrel separately (Powerball: MAIN and POWERBALL; Oz Lotto: MAIN), never pooled; the unordered
view; a float score for every number; no probability vector. The engine's ID is `E_75`. No ring and no order of the
labels is used: renaming the numbers renames the scores (exactly for the circulation; within rounding for the
vortex). **Scope: barrels of at least five numbers** (the real ones have 20, 35 and 47).

## 2. The question and the idea

**The hypothesis.** The draws have a direction in time: "i at one draw, j at the next" is systematically more
common than "j, then i", round closed loops of numbers. **What the method is:** a predictor built from those
directional counts. Its evidence against fair draws is fairly measured; such evidence would not by itself show
that the hypothesis, and not some other dependence between draws, is its cause (2.2).

**Sources.** Probability currents and broken detailed balance in stochastic thermodynamics (U. Seifert,
"Stochastic thermodynamics, fluctuation theorems, and molecular machines", DOI 10.1088/0034-4885/75/12/126001;
title, author and DOI checked by Claude at arXiv:1205.4176), as the origin of the picture only: **no
thermodynamic claim is made**, and nothing here measures entropy production or irreversibility. The splitting of a
flow on pairs into a part explained by levels and a circulating part is combinatorial Hodge theory (Jiang, Lim,
Yao and Ye, Mathematical Programming 127 (2011) 203-244, DOI 10.1007/s10107-010-0419-x; verified by the reviewer
in R-040 turn 2). An analogy only; nothing says a draw machine does this.

### 2.1 The table of currents

Draws are `D_1 .. D_T`, oldest first; `x_t(j)` is 1 if number j is in `D_t` and 0 if not. A **hand-on** is a pair
of consecutive draws. After the hand-ons among draws 1 to t, the net current from i to j is

    F_t(i,j) = sum over s = 2 .. t of [ x_(s-1)(i) x_s(j) - x_(s-1)(j) x_s(i) ]

whole numbers, `F_t(j,i) = -F_t(i,j)`, `F_1 = 0`. A hand-on touches `k^2` pairs.

**The level part is taken out, exactly.** Part of any table of currents is explained by levels alone. On the
complete graph of the numbers that (gradient) part has the closed form
`phi_t(j) = (1/n) sum over i of F_t(i,j) = (k/n) (x_t(j) - x_1(j))`: with every hand-on counted equally it is only
an end effect (in the latest counted draw, less in the first). It is called the number's "own trend" below; that
names this exact gradient part and no more: other kinds of change over time are not removed. The **circulation**
is what is left, `R_t(i,j) = F_t(i,j) - phi_t(j) + phi_t(i)`: antisymmetric, with every row and column summing to
nought. In whole numbers, `M_t = n R_t`:

    M_t(i,j) = n F_t(i,j) - k (x_t(j) - x_1(j)) + k (x_t(i) - x_1(i))

(The reviewer's form, R-040 turn 2, C1.1: with `d_t = x_t - k/n`, `R_t` is the sum over s of
`A_s = d_(s-1) d_s' - d_s d_(s-1)'`; the two forms are the two routes of section 5.)

### 2.2 The flow, and the choice to leave the last hand-on out

Before draw t+1 the latest draw `D_t` is the **probe**: the flow toward j is the circulation out of the numbers
just drawn. **The table used is `M_(t-1)`: the hand-ons that ended before the probe draw; the hand-on into the
probe draw is not in it.**

    b_t(j) = sum over i in D_t of M_(t-1)(i,j)
           = n * sum over i in D_t of F_(t-1)(i,j) - k^2 (x_(t-1)(j) - x_1(j)) + k (|D_t and D_(t-1)| - |D_t and D_1|)

whole numbers that sum to nought over the barrel; `b_1 = b_2 = 0`.

**Both forms are legitimate.** With the hand-on into the probe included (table `M_t`) the flow still uses only
draws before the target: it is not leakage, and it is a predictor in its own right. The two differ, exactly, by

    b_in - b_out = (n |D_(t-1) and D_t| - k^2) d_t' - k (n-k) d_(t-1)'

(the reviewer's identity, E75-B01; checked here at every origin of an invented full-length history of each
barrel). Two terms: one that grows with the overlap of the last two draws and favours the last draw's numbers,
and a fixed one against the numbers of the draw before it. They can reinforce or cancel.

**Why it is left out here: two grounds, both checked.**

1. *Any fixed bias then gives evidence of exactly nought on average* (2.5), because the pair being forecast
   shares no draw with the table. With the hand-on in, a fixed bias gives evidence below nought on average.
2. *It answers less to one tested dependence that has no direction.* Powerball main sizes, 200 invented histories
   a world; z is the evidence of 2.3 over its scale (descriptive; near 0 with a spread near 1 on fair histories):

| World | as specified | with the hand-on into the probe included |
|---|---|---|
| fair | +0.02 | +0.02 |
| hot numbers (a fifth of them, weight e^0.5) | -0.10 | -0.32 |
| repeat two draws back (weight e^0.3) | +0.08 | -1.72 |
| repeat the last draw (weight e^0.3) | +0.02 | +0.02 |

**What leaving it out does not do.** It does not make the evidence a test of direction. The reviewer's
counterexample (known answer H): one ball a draw, two balls simply taking turns, 110 draws. That process is the
same run backwards. Yet left out, `E = +972`; included, `E = -972`; `W = 18468` both ways. (Left out: before each
probe at an odd place the table holds one more "A then B" than "B then A", the flow from A points at B, and B
comes: 54 times 18. Included: the counts balance and the fixed term of the difference is what is left.) A
process without direction but with dependence between draws can therefore give this method evidence of either
sign; the table above is one such world where it did not, not a general result. **So a strength learned by this
method would say that directional counts of the past helped to forecast; it would not say why.**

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
weigh more. That is a plausible weight when a direction is weak beside its noise (the table then grows in
proportion to the hand-ons and its noise as their square root); it is not shown to be best in general. One
setting tried (a rock-paper-scissors world, strength 0.10): the sum gave 1.505 hits and z of +3.4; the average
1.483 and +2.1.

### 2.4 The dominant vortex

An antisymmetric table is a sum of plane rotations of different strengths (its singular values come in equal
pairs, one pair a plane). The vortex variant keeps only the strongest plane. Let Q be an orthonormal basis of the
top two-dimensional invariant subspace of `M_(t-1) M_(t-1)'`. Because that plane is carried into itself by the
table, the vortex's flow is **the whole flow projected onto the plane,** times a weight w:

    v_t = w * Q Q' b_t

In exact arithmetic it does not depend on which basis of the plane is taken, nor on the signs of the vectors. The
plane at each origin is found from hand-ons before that origin's probe only; no plane found later is ever applied
to an earlier origin. Its own `E_v` and `W_v` are summed as in 2.3 (floating point), and
`score(j) = E_v n (n-1) v_T(j) / (k (n-k) W_v)`.

**Three numerical guards** (fixed beforehand; they concern rounding, not the hypothesis; each route writes them
in its own code). Write `s_1` for the strength of the strongest plane, `s_2` for the next, and
`rho = (s_1 - s_2) / s_1`.

1. **The weight.** `w = 0` if `s_1 = 0` or `rho <= SEPARATION`; `w = (rho - SEPARATION) / SEPARATION` between
   `SEPARATION` and twice it; `w = 1` from twice it up. `SEPARATION = 1e-3`. A plane that does not stand clear of
   the next gives no vortex; and **there is no point at which a rounding can switch the vortex wholly on or off:**
   near the cutoff the flow is near nought either way. (v0.1's all-or-nothing cutoff was decided oppositely by
   the two routes on the reviewer's history, known answer G.) On invented fair histories of full length the least
   `rho` met was 0.01 to 0.03 and the median 0.12 to 0.19 (4,536 origins): w was 1 at every one.
2. **Equal rows.** Numbers whose rows of the whole-number table are identical have, exactly, the same vortex flow
   (swapping them changes neither the table nor the whole flow). Rounding would part them by about one in 10^15
   and so decide their order. They are given one common value, the mean of their components. In practice these
   are numbers not yet drawn (in toy histories also numbers always drawn together, as in known answer B).
3. **The snap.** Any component of `v_t` whose size is at most `SNAP = 1e-12` times the size of the whole flow
   (the root of the sum of the squares of `b_t`) is set to exactly nought. A projection that is nought in exact
   arithmetic (the probe's flow at right angles to the plane: known answer F, where rounding left 3e-15) is then
   exactly nought and ranks nothing.

Order: project and weight; equal rows; snap. An origin whose `v_t` is nought everywhere adds nothing to `E_v` or
`W_v`; at the target that is a neutral forecast (section 7).

**What the guards do not promise.** A history can still lie within rounding of where a guard begins (`rho` within
about 1e-14 of the cutoff; a component within rounding of the snap). There the two routes differ by about one
part in 10^12 of the whole flow, never wholesale; if that exceeds the tolerance of section 5, verify refuses the
record in the ordinary way. Nothing is decided silently. And the tolerance on scores does not prove that two PCs
rank every number identically: as for every installed method that uses floating-point linear algebra, two
scores closer than rounding could be ordered differently. The equal-rows guard removes the cases the hypothesis
itself makes exactly equal.

The strongest plane of a fair history is the strongest plane of its noise; following it is harmless under the
fair law (the evidence is forward) and, in expectation, earns nothing; a finite run may show a little either way.

### 2.5 Properties

- **Any fixed law of independent draws gives evidence of exactly nought on average.** Let the draws be
  independent with one and the same law of sets (fair or not; the numbers within a set need not be independent),
  and let p be the vector of the numbers' chances. Given the history through draw t-1, the table `M_(t-1)` is
  fixed and `D_t` and `D_(t+1)` are independent with the same p, so the expected addition to E is
  `p' M_(t-1) p = 0`, M being antisymmetric. Hence E has expectation nought at every prefix. For the vortex in
  exact arithmetic the same holds (its plane and weight depend on the same older table, and the projected table
  is antisymmetric). **This is about the mean of E.** It is not a statement about the fitted strength, the ratio
  z, or the hits under a biased law; and it says nothing about laws in which the draws depend on one another
  (2.2). With the hand-on into the probe included, the mean addition is instead `n mu' (K - q I) mu <= 0` (the
  reviewer's result; mu the mean of d, K its second-moment matrix, `q = k (n-k) / n`), nought for fair draws.
  Checked exactly: one ball from five with chances 1/15 to 5/15, four draws, every history weighed: mean E is 0
  left out and -4/15 included.
- **Under fair draws** the addition to E has mean nought given the whole past, for either form.
- **Reversal.** The same earlier draws in reverse order give minus the table (known answer D).
- **Renaming.** Any renaming of the numbers renames the flows; no label arithmetic anywhere.
- **The energy identity** (the reviewer's, R-040 turn 2, C1.2, with one more term; confirmed by the reviewer for
  this form). Write `u_t = n x_t - k`, the scaled hand-on `B_t = u_(t-1) u_t' - u_t u_(t-1)'` (it is `n^2 A_t`),
  `C_t = n M_t` (the sum of the `B_s`), and `||.||` for the root of the sum of squared entries. Then, exactly,

      4 n^3 E = ||C_T||^2 - sum over t = 2 .. T of ||B_t||^2 - 2 * sum over t = 3 .. T of <B_(t-1), B_t>

  with `||B_t||^2 = 2 (|u_(t-1)|^2 |u_t|^2 - (u_(t-1).u_t)^2)` and
  `<B_(t-1), B_t> = 2 ((u_(t-2).u_(t-1)) (u_(t-1).u_t) - (u_(t-2).u_t) |u_(t-1)|^2)`. (`C_T` holds the last
  hand-on too, though the flow at the target does not use it: that is right.) In words: the evidence is a quarter
  of the growth of the circulation's energy beyond what the hand-ons bring singly and in adjacent pairs. **It
  checks the accumulated E only:** not W, not the flow at the target, not the vortex; the second route is still
  needed. It is not a significance test.

### 2.6 Relationships (disclosed; novelty not overstated)

- **E_22** (lagged event triggers) is the nearest installed family: it scores each ordered pair's lagged rate
  against the follower's own rate, in the form `(N_ij - n_i b_j) / (n_i + c)` with a prior constant c of its
  own, summed over active triggers and lags, with a normalisation of its own for each trigger. **E_22 can respond
  to a real circulation.** E_75 is not the antisymmetric half of E_22's scores: it is the doubly centred
  antisymmetric part of the raw one-draw counts, with the level part removed exactly, and (in the vortex) a
  restriction to one plane that E_22 has not. Not the same decomposition; not a claim that E_22 cannot see it.
- **E_43** (transfer entropy; catalogued, not built) is directional but is not a decomposition of flow.
- **R040-CG1** (reflection memory, idea 4 of the programme) also concerns order, through three or more draws and
  a different mathematics; the two stand side by side.
- What is not claimed: that a current which is not nought proves a direction (a finite fair history has such
  currents; dependence without direction can make evidence, 2.2; a changing world can make currents without any
  loop); that a symmetric table proves there is none; anything physical.

## 3. The calculation (one barrel, one target)

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, `T >= 104`, k numbers each from `low .. high`,
`n = high - low + 1`, with `n >= 5` and `1 <= k < n`.

### 3A. `ARROW_CIRCULATION_V1` (whole numbers until the last division; unchanged from v0.1)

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

1. As 3A, steps 1 and 2, carrying F and computing `b_t` exactly. At each t >= 3 whose `b_t` is not nought
   everywhere, form the whole-number table `M_(t-1)` of 2.1 from F, cast it to floating point, find its dominant
   plane and the weight w (guard 1); if `w > 0`, `v_t = w * Q (Q' b_t)`, then guard 2 (equal rows of `M_(t-1)`),
   then guard 3 (the snap against the size of `b_t`). In every other case `v_t = 0`.
2. `E_v` and `W_v` are summed from `v_t` as E and W are from `b_t`, in draw order, in floating point.
3. If `W_v = 0`, MethodFailed. Otherwise `score(j) = E_v n (n-1) v_T(j) / ( k (n-k) W_v )`; if `E_v = 0` or
   `v_T = 0`, every score is exactly 0.0.

Nothing was tuned: no setting is fitted or chosen from data; `SEPARATION` and `SNAP` are numerical guards fixed
beforehand, without sight of any real draw.

## 4. Earlier draws only, and determinism

- Only draws before the target are read (the engine gives nothing else); the table is built again from the first
  draw at every target; nothing is kept between calls. At every earlier origin the flow, and the vortex's plane,
  use only hand-ons that ended before that origin's probe draw.
- No randomness, no seed, no dates, no clock of the PC. The circulation variant has no floating point before its
  last division; the vortex's scores are reproducible within the tolerance of section 5 (and see 2.4's last
  paragraphs for what that does and does not promise).
- Each barrel separately; games never pooled; one ranking gives TOP and WORST.
- The template's interface unchanged (template impact: none): `compute` and `verify`; fewer than 104 earlier
  draws gives `MethodOutput(barrels={})`; scores only, `{'kind': 'NONE'}`.

## 5. The second, independent check

The two routes share the two constants `SEPARATION` and `SNAP` and the wording of the three guards of 2.4, each
written in its own code. They share no part of the calculation.

- **Route 1 (compute): the counts.** The raw table F of whole numbers, touched in `k^2` places a hand-on; the own
  trend taken out by its closed form; the flow by the second line of 2.2; E and W whole numbers. For the vortex:
  `M_(t-1)` from F, cast to floating point before any product; the strengths and the plane from the eigenvalues
  and eigenvectors of the symmetric `M M'` (`s_1` the root of the mean of its two greatest eigenvalues, `s_2` of
  the next two); the guards with rows of M and the size of b.
- **Route 2 (verify): the centred form, written apart.** `u_t = n x_t - k`; the table `C = n^2 R` built by adding
  `u_(t-1) u_t' - u_t u_(t-1)'` a hand-on (64-bit whole numbers: an entry is at most `2 n^2 T` in size); the flow
  as the sum of C's rows over the probe draw (it is n times route 1's); its own sums. **For the circulation it
  also requires the energy identity of 2.5 to hold exactly,** else it fails; the squares, the energy and the
  inner products are summed as Python whole numbers, not 64-bit ones. For the vortex: the strengths and the plane
  from the singular value decomposition of C (`s_1` the mean of the first two singular values, `s_2` of the next
  two; the first two left singular vectors); the guards with rows of C and the size of its own flow.
- **verify()** refuses unless the record has the right status, every stored score is a float, and each agrees
  with route 2's within `max(1e-9 * |wanted|, 1e-12)` (the tolerance of E_13, E_35, E_37, E_40 and E_72 to E_74).
  Route 2's MethodFailed becomes ValueError.
- **What agreed in the scratch** (invented histories of the three barrels, 6 each, lengths 104 to full).
  Circulation: flows and sums equal exactly, the identity held, and **every score equal to the last bit**, 18 of
  18. Vortex: the two routes' scores differed by at most 7e-14 of the largest score. On the edge cases (known
  answers B, C, F and G) the two routes gave the same noughts and the same ties.
- **Ties.** The circulation's equal flows give exactly equal scores by either route. The vortex's ties are exact
  where guard 2 or guard 3 makes them so, and otherwise are not expected. The engine's tie rule (TIE_SHA256_V1)
  orders any tie, as for every method.

## 6. Known answers

Numbers are 0 upward here; all are reproduced by the scratch.

- **A. A whole forecast by hand.** Five numbers, two a draw, the minimum waived. Draws {0,1}, {1,2}, {2,3},
  {0,3}, {1,2}. Before draw 4 the table holds the one hand-on {0,1} to {1,2}: `F(0,1) = F(0,2) = F(1,2) = 1`.
  The probe is {2,3}: `b(j) = 5 (F(2,j) + F(3,j)) - 4 (x_2(j) - x_1(j)) + 2 (1 - 0)`, where `F(3,j) = 0` for
  every j here, gives (1, -3, -2, 2, 2). Draw 4 is {0,3}: `E = 1 + 2 = 3`, `W = 1 + 9 + 4 + 4 + 4 = 22`. Before
  draw 5 (probe {0,3}; two hand-ons) the flow is (4, 4, -4, -4, 0); draw 5 is {1,2}: E stays 3,
  `W = 22 + 64 = 86`. At the target (probe {1,2}; three hand-ons) the flow is (-7, -8, 8, 9, -2), and
  `score = 3 * 5 * 4 * b / (2 * 3 * 86) = 5 b / 43`: **-35/43, -40/43, 40/43, 45/43, -10/43.**
- **B. Rock-paper-scissors played exactly.** Six numbers, two a draw: {0,1}, {2,3}, {4,5} in turn three times,
  then {0,1}. The table is one plane (singular values 55.43, 55.43, 0, 0, 0, 0). `E = 224`, `W = 8960`, the flow
  at the target (0, 0, 32, 32, -32, -32) and the circulation's scores exactly **(0, 0, 3, 3, -3, -3)**. The
  vortex equals the circulation here; by both routes its scores have exact noughts for numbers 0 and 1 and exact
  ties within the pairs (rows 0 and 1, 2 and 3, 4 and 5 of the table are identical), with values within 1e-15
  of 3 and -3. (Without the guards the reviewer found one route giving 3.6e-15 and -1.8e-15 for the two noughts.)
- **C. No plane stands clear, at a target.** One ball a draw from twenty: balls 0, 1, 2, 3, 4, 5, 0 and then the
  probe 1. The table before the probe holds the six hand-ons of the loop and has two planes of exactly equal
  strength (singular values 34.64 four times): the weight is nought, and the vortex's scores are all exactly 0.0
  by both routes, with `W_v` not nought (earlier origins had a vortex). The circulation's scores are not all
  nought.
- **D. Reversal.** Sixty invented draws of 7 from 35: the draws in reverse order give minus the table, entry for
  entry.
- **E. No evidence.** 110 identical draws: every flow is nought, `W = 0`: refused by both routes of both variants.
- **F. A projection that is exactly nought (the reviewer's, E75-B02).** One ball from twenty: 0; then 1, 2, 0
  three times; 3; 4, 5, 3; 0; and the probe 3. The table before the probe is a strong whirl on 0, 1, 2 and a
  weak one on 3, 4, 5 (`rho = 2/3`); the probe's flow has two entries (toward 4, away from 5) and lies at right
  angles to the strong plane. The vortex's scores are all exactly 0.0 by both routes, with `W_v` not nought, as
  written and with the numbers renamed by the reviewer's permutation (where rounding alone left 2.9e-15). The
  circulation's scores are not all nought.
- **G. Exactly at the cutoff (the reviewer's, E75-B02).** One ball from twenty: 0; then 1, 2, 0 a thousand times; 3;
  4, 5, 3 nine hundred and ninety-nine times; 0; then a probe. `rho` is exactly 0.001. Computed: 0.0010000000000000044
  and 0.0010000000000002143 by the two routes as written; 0.0009999999999997947 and 0.0010000000000000041 with the
  numbers renamed by the reviewer's permutation, where v0.1's rule would have had one route say "clear" and the other
  "not clear". As specified now the weights are at most 2.3e-13 and the vortex's flow at the target is exactly nought
  by both routes, both ways.
- **H. Dependence without direction (the reviewer's, E75-B01; a diagnostic, not a defect).** One ball from
  twenty, 110 draws alternating between two balls, either ball first: `E = +972`, `W = 18468`. (The form with the
  hand-on included, which is not built, gives `E = -972`, `W = 18468`.)
- **I. No evidence, though the draws differ (the reviewer's, C01).** One ball from twenty: ball 0 a hundred and
  eight times, then 1, then 2. Every flow at every earlier origin is nought, `E = W = 0`: refused, though the
  flow at the target is not nought.

## 7. Refusals and neutral forecasts

Five different things, kept apart:

1. **Too little history:** fewer than 104 earlier draws: `MethodOutput(barrels={})`, each barrel by its own count.
2. **No evidence, a refusal:** `W = 0` (circulation), every flow at every earlier scoring origin was nought; or
   `W_v = 0` (vortex, after the guards), no earlier origin gave any vortex flow. MethodFailed. It does not need
   the earlier draws to be identical (known answers E and I); it is not claimed impossible for a legal history,
   only not to be expected of a real one.
3. **Evidence of nought, neutral:** `E = 0` with `W > 0` (or `E_v = 0` with `W_v > 0`): every score exactly 0.0.
4. **No flow at the target, neutral:** `b_T` nought everywhere; or, for the vortex, `v_T` nought everywhere (no
   clear plane, a projection of nought, or everything snapped): every score exactly 0.0. Known answers C and F.
5. **A broken calculation:** in route 2, the energy identity not holding: MethodFailed.

In the neutral cases the tie rule orders the list; a neutral forecast is a forecast, not a failure. Also refused,
as the template's generic cases require: any view but the unordered set; a draw whose numbers are not k distinct
numbers of the barrel; a barrel with fewer than five numbers.

## 8. Tests, invented worlds, cost and limits

**Tests (the build).**

- The known answers A to I by both routes (H and I for the circulation; B, C, F and G for the vortex as well).
  The table antisymmetric with rows summing to nought; flows summing to nought; the own trend's closed form
  against its definition.
- **The two routes at every earlier origin** of invented histories of the three barrels and of toy barrels:
  flows, running sums and (circulation) scores equal exactly; the same on reversed histories.
- **The energy identity** at every prefix, the first that is not trivial included; and caught by a controlled
  wrong state: a test gives route 2 a wrong table (for example one hand-on counted twice) and asserts the specific
  MethodFailed and its conversion to ValueError in verify on an otherwise clean record, not a mere mismatch of
  scores (the lesson of E40-B01 and E74-C03).
- The hand-on into the probe is not in the table: a fixture in which including it changes the flow; and the
  exact difference of 2.2 at every origin of an invented history.
- Renaming the numbers renames the scores (circulation exactly; vortex within the tolerance, and exactly for the
  noughts and ties of B and F). A later draw leaves earlier sums alone.
- Neutral fixtures: `E = 0` with unequal flows; a flow of nought at the target with `E` not nought.
- **The vortex** (the reviewer's C1.4 and E75-B02): the plane's projector by eigenvectors against singular
  vectors; the flow unchanged when the plane's basis is turned or its vectors' signs flipped; the projection
  applied twice equals once; the reconstruction `Q Q' M Q Q'` antisymmetric of rank two; every earlier origin's
  plane found from that origin's own table. **The guards:** a table of nought, and known answers C and G, give a
  weight of nought by both routes; two whirls 2000 and 1997 strong (`rho = 0.0015`) give a weight of one half and
  two 2000 and 1995 strong (`rho = 0.0025`) a weight of one, the routes agreeing within the tolerance in each
  (2e-13 in the scratch);
  known answer F and its renaming give exact noughts; known answer B gives exact noughts and exact ties;
  **whole-route neutral targets with `W_v > 0` (C and F) give every score exactly 0.0 and no ranking from
  rounding;** a flow that is not nought, of either sign of strength, is unaffected by the guards; the
  circulation is unaffected by all of this.
- The five cases of section 7, each by its own fixture; the public minimum (103 and 104) in both games.
- Planted faults, each caught by a test: the hand-on into the probe included; the own-trend term dropped; the
  sign of a hand-on reversed; a hand-on counted across a gap of two draws; the second plane taken for the first;
  the weight replaced by an all-or-nothing cutoff; the equal-rows guard removed; the snap removed; the sum taken
  over the wrong draw; the identity's extra term dropped; either sign of strength lost.
- The template's generic tests.

**Fair draws** (200 invented histories a barrel and variant): hits at chance. z is the evidence over its scale,
`E / sqrt(c W)` in b's units: a description, not a calibrated statistic.

| Barrel | Variant | top list | worst list | chance (standard error) | z: mean, sd |
|---|---|---|---|---|---|
| Powerball main | circulation | 1.4030 | 1.4040 | 1.4000 (0.0035) | +0.03, 0.92 |
| Powerball main | vortex | 1.3968 | 1.4022 | 1.4000 (0.0035) | -0.05, 0.90 |
| the ball | circulation | 0.0504 | 0.0502 | 0.0500 (0.0008) | +0.00, 1.04 |
| the ball | vortex | 0.0501 | 0.0496 | 0.0500 (0.0009) | -0.08, 0.93 |
| Oz Lotto main | circulation | 1.0465 | 1.0381 | 1.0426 (0.0050) | -0.07, 1.04 |
| Oz Lotto main | vortex | 1.0416 | 1.0462 | 1.0426 (0.0053) | -0.08, 0.97 |

**Invented worlds** (40 histories each; every draw drawn from the product-weight law named, by exact sequential
probabilities computed in floating point; the numbers renamed at random in each history; "moved" is the standard
deviation across numbers of the true chance of being drawn, relative to fair; hits are top list / worst list;
standard errors about 0.009, 0.002 and 0.013 in the three barrels). *Rock-paper-scissors:* three groups of
numbers, each favoured after the group before it and avoided after the group behind it (one plane). *Conveyor:*
each number hands on to one heir, round one loop of all the numbers (many planes). The last two have no direction.

| World | Barrel | moved | circulation | vortex | chance | strength positive (circ., vortex) |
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

Read plainly, **for the settings tried only.** A one-plane direction showed in a main barrel once it moved
chances by about a tenth to a fifth, and there the vortex was the sharper of the two; a many-plane direction
(the conveyor) showed in the circulation only, and less; the two worlds without a direction gave nothing
material; the one-ball barrel showed only the strongest conveyor. No threshold is claimed, no comparison with
any other family's invented worlds is meant, and other dependent worlds without direction can give evidence
(2.2). The scratch broke ties at random and scored lists of k numbers (one in the ball barrel); the project's
evaluator orders ties by TIE_SHA256_V1 and has measures of its own. These tables inform and never gate; the fair
null stays valid whatever they show.

**Cost** (the cloud; one forecast of one barrel at full length): circulation, route 1 0.003 to 0.010 second,
route 2 0.005 to 0.007; vortex, route 1 0.03 to 0.07 second, route 2 0.08 to 0.12. A first fill (349 targets in
each Powerball barrel, 136 in Oz Lotto) is about two and a half minutes of summed calculation here for both
variants together, then about half a second a draw. Whether that is acceptable is the owner's to say.

**Limits, said plainly.**

- **It is not a pure test of direction** (2.2): evidence from it would show that directional counts of the past
  helped to forecast, not why.
- **Sensitivity was low in the settings tried.** About 19 hand-ons an ordered pair in Powerball's main barrel,
  about 5 in Oz Lotto, about one in the ball barrel: only a fairly strong, lasting direction showed, and in the
  one-ball barrel almost nothing.
- Every hand-on counts equally from the accepted start: a direction that reversed or wandered would cancel.
- Only consecutive draws are read. A direction across two or more draws is another hypothesis (section 9).
- The vortex follows the strongest plane even when that plane is noise; in expectation it then adds nothing, and
  the fair null is unaffected.
- The vortex is floating point: 2.4 says what its guards do and do not promise.
- The evidence is first order (one Newton step); z is descriptive, and nothing is selected by it.
- A fitted strength of either sign is not evidence that anything physical has a direction.

## 9. Kept for later (named, not built now), dependencies and output

**Kept for later:** **the form with the hand-on into the probe included** (legitimate, not leakage, a predictor
in its own right with the exact difference of 2.2; not built now); hand-ons across several draws (turn 1's
variant C), each lag with its own probe; a fading table; more than one plane, or a smooth weighting of planes by
their strength in place of the single one; the conveyor read as a permutation; the level (gradient) part as a
method of its own.

**Files** (the build, on its own GO): `a_p_r_i_r_DEV/src/methods/E_075/` (`__init__.py`, `core_v1.py`,
`variants.py`, the two variant folders each with `method.py` and `VARIANT.json`), made from the template;
`a_p_r_i_r_DEV/tests/test_research_method_E_075.py`. numpy and the standard library, as other installed families;
**no new dependency**; no shared helper; nothing existing changed (entry 1119); no engine, updater, reporting,
installer or root file touched, so no tree recalculates anything but the two new variants. A forecast holds a
float score for every number of each barrel that has 104 earlier draws; no probabilities; no diagnostics. The
trees would then hold 92 methods in 35 families.

END.
