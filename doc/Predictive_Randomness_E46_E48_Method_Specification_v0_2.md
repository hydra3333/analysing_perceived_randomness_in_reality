# Method specification: families E_46 (the S-map) and E_48 (cross-mapping), with a finding on E_47 (v0.2)

3 December 2026. Written by the Claude web chat (v0.1 on Fable; v0.2 on Opus). **Status: RATIFIED by the project owner,
family by family: E_46 RAT-130 and E_48 RAT-131 (decision log entry 620), with the GO to build both. E_47 is not built
(his YES to Q1, entry 617).** Its candidate is `exchange/Claude_E46_E48_Method_Specification_v0_2_20261203.md`
(`2f622bb`), which had the reviewer's FINAL PASS for both families (the shared stage 6 document, turn 72, `35de8cf`);
only this paragraph's status words differ. The owner chose the chaos-theory bunch E_46, E_47 and E_48 (07:25, decision
log entry 616); the reviewer agreed and gave its design view (the shared stage 6 document, turn 68, `bc67032`). The
owner said YES to Q1 to Q3 (09:00, entry 617). **v0.2** takes in the reviewer's CONDITIONAL PASS of both families and
its agreement not to build E_47 (turn 70, `e03ba0a`: C46-01, C46-02, C48-01, C47-01 and its common qualifications);
section 9 lists the changes; nothing in it reopens Q1 to Q3. Each family has its own verdict and its own ratification: a
finding on one does not hold up the others. It follows `a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`
(RAT-102), with the parts common to both families written once. Scratch calculation (invented draws only; not the
methods' code): `exchange/CLAUDE_WEB_TOOLS/chaos/scratch_e46_e47_e48_chaos_v0_2.py` (`worlds 12` makes section 5's
tables; v0.1's scratch is kept beside it unchanged).

## 0. In short, for the owner

- **Two of the three become methods; the third does not.** E_46 and E_48 are specified below, two variants each.
  **E_47 (instability) gave no working predictor:** six ways of turning "how unstable is it here" into a ranking of
  numbers were tried; none showed a convincing improvement over plain votes in these limited invented worlds, and
  most ranked almost as plain votes or as the frequency ranking (section 4). Recorded, and not built (your YES,
  Q1); other ways of using instability are kept as later leads.
- **E_46, the S-map.** E_45 asks "what followed the past situations most like now?" and counts votes. The S-map
  fits a straight line instead: how does the chance that a number comes next change as a past situation gets
  more like the present one, and what does that line say for a situation exactly like now? One variant weighs
  all of the past equally (GLOBAL), the other favours the nearer past (LOCAL). Comparing the two asks whether
  favouring the nearer past helps this fit; it is a restricted, S-map-inspired form, not the full S-map's test of
  non-linear dynamics (section 2.4).
- **E_48, cross-mapping.** For every number j, take j's own recent history (was it in each of the last two, or
  three, draws?) and find the earlier times when j's history looked the same. What did each *other* number do
  next at those times? Each number's score is its total excess over its usual rate, added over all the other
  numbers' histories.
- **Honest about novelty.** In draws of yes/no sets these chaos methods come out as relatives of two we have: E_45
  (analogues) and E_22 (trigger pairs). They are not copies: the new families respond to planted patterns
  differently (section 5). But they are neighbours, not new continents.
- **Cost and impact.** Both are exact and cheap: under a minute each for a first run of the whole history. No
  engine, template or report change, no new helper, no dependency. Four variants: 57 methods in 21 families.
- **Your decisions** (section 8): YES to Q1 (E_47 not built), Q2 (E_48 inside one barrel) and Q3 (the names),
  09:00. Still yours, after the reviewer's readback: ratification of each family, and the GO to build.

## 1. Common ground (both families)

### 1.1 What is read, and the words used

Everything is for **one barrel of one game at one target**. The barrel has the numbers low to high, n of them, and
k are drawn (seven for a main barrel, one for the Powerball barrel). The earlier draws are D_1, ..., D_T, oldest
first, each a set; they are the engine's permitted view: the game's accepted draws at consecutive draw numbers up
to the one before the target, the unordered view, no dates. Games are never pooled and barrels are never mixed.
Indices count draws, never dates.

- **A position** s is one of the earlier draws, with the draws behind it. **Its successor** is D_(s+1).
- **The library** of a variant that looks E draws back is every position s with E <= s <= T - 1: the positions
  that have E draws up to and including D_s and a successor already known. There are N = T - E of them.
- "i in D" is 1 if the draw holds the number and 0 if not.

### 1.2 Earlier draws only, determinism and the contract

The engine gives the method the draws before the target and nothing else; the method reads `view.simple_rows()`,
reads no file, clock, network or random source, and keeps nothing between calls. The last draw used as a successor
is D_T. The template's `_config(task, view)` checks are kept as they are. Every valid forecast gives every number
of the barrel's full range a score and no probability vector. **Arithmetic is exact** (Python whole numbers and
fractions; no floating point until the end, no iteration): each score is an exact fraction handed to the engine as
one correctly rounded float, as E_22, E_41 and E_57 do. **Higher is better.** Scores can be negative; they are
not probabilities. Equal scores are returned as they are; the engine's ratified tie rule orders them, and TOP and
WORST come from that one ranking. Both calculations know numbers only as labels: renaming the numbers of a barrel
in every earlier draw renames the scores and changes nothing else.

### 1.3 Refusals

Fewer than 52 earlier draws: `MethodOutput(barrels={})`, recorded by the engine as NO_FORECAST,
INSUFFICIENT_HISTORY (52 as E_45 and E_22, so that the families compare from the same first target). With 52 the
mathematics always gives an answer (section 2.3's system always has one solution; section 3.3 divides only by
whole numbers above nought); neither family raises MethodFailed. Any view but the unordered one without dates, a
task of another family, an unknown variant, or a view not built for the task: refused as the template's `_config`
refuses them.

### 1.4 No shared helper

The reviewer suggested one new helper for the delay geometry, shared by the three families. With E_47 not built,
the two that remain share no calculation: E_46 compares whole draws, E_48 follows single numbers. Each family is
therefore self-contained, as E_45 is; E_45 and every installed helper are untouched.

## 2. Family E_46: Local S-Map Nonlinear State Forecast

### 2.1 Identity

Folder `src/methods/E_046/`; `METHOD_ID = 'E_46'`. Both games; every barrel on its own. Scores only.

| Variant | Draws in a situation (E) | Weight of a past situation | Needs earlier draws |
|---|---|---|---|
| `SMAP_E2_GLOBAL_V1` | 2 | 1 for every one (theta = 0: an all-library equal-weight fit, rebuilt about each present situation) | 52 |
| `SMAP_E2_LOCAL_V1` | 2 | (3/2) to the power of its likeness to the present (nearer counts more) | 52 |

**Not in this family now:** E = 3; other weight bases (2 is E_45's and was tried, section 2.4); a fit on every
coordinate of the state (section 2.4). Each a possible later variant with its own name.

### 2.2 The question and the idea

**The question.** E_45 asked whether whole situations recur. This asks the next question of a chaotic system: is
the rule that carries one situation to the next **the same everywhere, or does it depend on where you are**? Here
it is asked in a restricted form: does a fit that favours the nearer past forecast better than an equal-weight
fit to the whole past, both made in the coordinates of likeness to the present? (C46-01: since the coordinates are
rebuilt about each present situation, even the equal-weight fit is not one fixed linear map, and the contrast is
not the canonical proof of non-linearity or chaos.)

**Established mathematics.** Sugihara's S-map (sequential locally weighted global linear maps, 1994): for the
present state, fit a linear map from state to successor by weighted least squares over the whole library, each
past state weighted by exp(-theta x distance / mean distance); theta = 0 is one global linear map, larger theta
bends the map to the neighbourhood; skill that rises with theta is the standard evidence of non-linear, state-
dependent dynamics, in fixed embedding coordinates. A local linear fit is also a motivation against a known bias of
local averages at the edge of the data (the present situation is always at the edge: nothing is more like it than
itself); with a ridge and a query outside the library's spread this is a motivation, not a guarantee.

**The speculative hypothesis.** That lottery draws have such a rule at all. Under fair draws the next draw is
independent of the past and the method has no edge.

**How it differs from E_45, in one sentence.** E_45 averages the successors of the nearest past situations; E_46
fits how successors *change* with likeness across the whole library, and reads the fit at "exactly like now".
The result is again a vote of every past situation's successor, but with **weights corrected by the fit**
(section 2.3, step 5): situations more like the present than the average count for more, those less like it count
for less, and can count against.

### 2.3 The calculation

**Step 1, enough history.** T >= 52, else "too little history". The library is s = E .. T - 1 (section 1.1).

**Step 2, the likeness coordinates.** For each library position s and each lag l = 0 .. E - 1:

    u_l(s) = k - | D_(T-l) intersect D_(s-l) |

how many of the numbers of the present situation's draw at that lag the past draw lacks: 0 if the two draws are
the same, k if they share nothing. The present situation itself is u = (0, ..., 0). E_45's likeness is
O(s) = E k - (u_0(s) + ... + u_(E-1)(s)).

**Step 3, the weights.** GLOBAL: w(s) = 1. LOCAL: w(s) = (3/2) ^ O(s), held as the whole number
3 ^ O(s) x 2 ^ (E k - O(s)) (a common factor changes nothing below).

**Step 4, the fit.** With W the sum of the weights:

    ubar_l = (sum over s of w(s) u_l(s)) / W                              the weighted mean of each coordinate
    C_lm   = (sum over s of w(s) (u_l(s) - ubar_l)(u_m(s) - ubar_m)) / W  their weighted covariance, E by E
    v      = k^2 (n - k)^2 / (n^2 (n - 1))                                the fair variance of one coordinate
    a      = the solution of (C + v I) a = ubar                           E numbers; I is the E by E identity

**Step 5, the corrected weights.**

    beta(s) = (w(s) / W) x ( 1 - sum over l of a_l (u_l(s) - ubar_l) )

**Step 6, the scores.** score(i) = the sum over the library of beta(s) x [ i in D_(s+1) ].

**What steps 4 to 6 are.** For each number i, take y_i(s) = [ i in D_(s+1) ] and fit, over the library,

    minimise  sum over s of w(s) ( y_i(s) - b_i - sum over l of c_il u_l(s) )^2  +  v W sum over l of c_il^2

a weighted least-squares line in the likeness coordinates with a ridge on its slopes (not on its level). Its
value at u = 0, a past situation exactly like the present, is b_i, and b_i = sum of beta(s) y_i(s): the same
beta for every number, so one small system serves the whole barrel. **score(i) = b_i.**

**Exact properties the tests use.** The beta add up to exactly 1, so in every barrel **the exact scores add up to
exactly k** (before their conversion to floats; some beta are below nought, which is allowed, and no score is clipped).
The sum holds even if the correction's sign were turned, so it is no test of the sign on its own: the known answers are
(2.7). C + v I is positive definite whatever the draws (v > 0), so step 4 always has one solution, even when every past
situation is equally unlike the present or the coordinates move together. A change of every weight by a common factor
changes nothing. The pure calculation refuses (ValueError) a barrel with k = 0 or k = n, where v would be nought; every
real barrel has 0 < k < n.

### 2.4 Why these choices (each a question for the reviewer, section 8)

- **The state is described by its E likeness coordinates, not by all E x n yes/no coordinates (C46-01).** A
  full S-map would fit n x (E n + 1) coefficients (2,485 for Powerball's main barrel) from at most a few hundred
  situations, with strongly collinear coordinates (each draw's indicators add up to k); in exact arithmetic it
  needs a system of 70 to 141 unknowns solved at every target (hours for a first run). These, not any claim of
  equivalence, are why the restricted form is chosen. For a given present situation, u_l is an affine projection of
  the past state onto the present draw at lag l (up to a constant, their inner product); the projection changes
  with the present, so even GLOBAL is a function of the full state that need not be linear in it. Other label-free
  descriptions exist (the full incidence vectors with an isotropic ridge; lag-wise overlap matrices; counts of
  transition patterns); this one is chosen for being small, exact and directly about likeness. **Descriptive
  only:** on invented fair histories the scores of GLOBAL and of a full-state ridge S-map (floating point, equal
  weights, ridge p(1 - p) on every coordinate: a different ridge scale) have rank correlation 0.95 (7 of 35) and
  0.93 (7 of 47), and they scored alike in section 5's worlds; that is no proof of equal forecasts. **Its name:** a
  restricted likeness-coordinate S-map-inspired regression. It has no coefficient for "number 7 at lag 1 on number
  19 next"; E_22 and E_48 look at such pairs.
- **The ridge is the fair variance.** v is the variance of the overlap of a fixed draw with a fair draw (the
  hypergeometric variance). Along a direction of the library's covariance whose spread is exactly v the slope is
  shrunk by half; more spread, less shrinkage (when the coordinates are correlated this holds direction by
  direction, not coordinate by coordinate). It needs no tuning, scales with the barrel (Powerball's ball: 19/400),
  and makes the fit always solvable.
- **LOCAL's base 3/2, not E_45's 2.** With base 2 the scores have rank correlation 0.89 with E_45's on fair
  histories: nearly the same instrument. E_45 already stands at the sharp end of the localisation scale; E_46 adds
  the flat end (GLOBAL) and the middle (3/2: correlation 0.79 with E_45 and 0.79 with GLOBAL). In Sugihara's
  terms base 2 is theta of about 7.8 and base 3/2 about 4.5 for seven of 35 (theta = base's natural logarithm
  x mean distance / 2).
- **E = 2 for both variants.** The contrast of this family is the weighting, not the depth; varying one thing.
- **GLOBAL, said honestly.** With equal weights the fit is an all-library linear regression on likeness to the present
  (rebuilt at each target), and likeness is a sum over the present numbers of "that number was drawn at that lag". So
  GLOBAL is close kin to E_22's trigger sums over lags 1 and 2, with two differences: it includes a number's own history
  (E_22 leaves a number's own trigger out), and it adds the plain frequency. Rank correlation with E_22 lag 1 on fair
  histories: 0.64.

### 2.5 The second, independent check

`verify()` works the scores out again and refuses the record if any differs.

- compute: Python sets; the coordinates by set intersection; fractions throughout; the system of step 4 by
  Gauss-Jordan elimination on fractions; the corrected weight of each position, then votes position by position.
- verify: each draw one whole number (a bit mask); the coordinates by counting the bits of the AND; the library
  grouped into classes of equal coordinates; whole numbers only: with S_l = sum of w u_l and S_lm = sum of
  w u_l u_m, the matrix M = v_den (W S_lm - S_l S_m) + v_num W^2 [l = m], its determinant and adjugate by cofactor
  expansion (Cramer's rule), p = adj(M) S, and for a class with coordinates u the corrected weight
  w ( det M - v_den sum over l of p_l (W u_l - S_l) ) / (W det M); scores number by number from the classes'
  successor counts, one division at the end.

### 2.6 Known answers (worked by hand from 2.3; cross-checked by the scratch, which is not the method)

**A. E_45's toy A.** Barrel 1 to 8, two numbers a draw, E = 2. Earlier draws, oldest first:
{1,2} {3,4} {1,2} {3,5} {1,6} {3,4} {1,2}. The present situation is ({1,2}, {3,4}); v = 4 x 36 / (64 x 7) = 9/28.

| s | (D_s, D_(s-1)) | (u_0, u_1) | successor | GLOBAL beta | LOCAL weight | LOCAL beta |
|---|---|---|---|---|---|---|
| 2 | ({3,4}, {1,2}) | (2, 2) | {1,2} | -11/1121 | 16 | -944/152889 |
| 3 | ({1,2}, {3,4}) | (0, 0) | {3,5} | 773/1121 | 81 | 42759/50963 |
| 4 | ({3,5}, {1,2}) | (2, 2) | {1,6} | -11/1121 | 16 | -944/152889 |
| 5 | ({1,6}, {3,5}) | (1, 1) | {3,4} | 381/1121 | 36 | 9148/50963 |
| 6 | ({3,4}, {1,6}) | (2, 2) | {1,2} | -11/1121 | 16 | -944/152889 |

GLOBAL: W = 5; ubar = (7/5, 7/5); every entry of C is 16/25; by symmetry a_0 = a_1 = (7/5) / (32/25 + 9/28) =
980/1121; beta = (1/5)(1 - (1960/1121)(u_0 - 7/5)). **Scores: 1: -33/1121; 2: -22/1121; 3: 1154/1121; 4: 381/1121;
5: 773/1121; 6: -11/1121; 7: 0; 8: 0** (they add up to 2). LOCAL: W = 165; ubar = (4/5, 4/5); every entry of C is
204/275; a_0 = a_1 = 6160/13899. **Scores: 1: -944/50963; 2: -1888/152889; 3: 51907/50963; 4: 9148/50963;
5: 42759/50963; 6: -944/152889; 7: 0; 8: 0.** In both, 3 is first and 5 second, as in E_45. **The rankings differ
from E_45's (C46-02):** E_45 gives 1 the score 3 and 7 the score 0; here 1 scores below nought and so ranks below 7
(0), and 2 and 6, which E_45 scores 2 and 1, rank below 7 and 8 likewise. The negative corrected weights of the
unlike situations make the difference; the scores are not probabilities.

**B. A change to an earlier draw.** Change the fourth draw from {3,5} to {3,7}. No coordinate changes; position
3's successor is now {3,7}. **GLOBAL: 5 falls from 773/1121 to 0 and 7 rises from 0 to 773/1121. LOCAL: 5 falls
from 42759/50963 to 0 and 7 rises from 0 to 42759/50963.** The rest as A.

**C. A barrel of one number** (E_45's toy C): 1 to 8, draws 3, 5, 3, 7, 3, 5; the present situation (5, 3);
v = 49/448 = 7/64. Positions 2 to 5: u = (0,0), (1,1), (1,0), (1,1); successors 3, 7, 3, 5. GLOBAL: a =
(848/373, 224/373); beta = 1121/1492, 49/1492, 273/1492, 49/1492. **Scores: 3: 697/746; 5: 49/1492; 7: 49/1492; the
rest 0.** LOCAL: a = (7839872/4900439, 1895936/4900439). **Scores: 3: 4693071/4900439; 5 and 7: 103684/4900439 each;
the rest 0.**

**Z. Unequal, correlated coordinates** (C46-02: a fixture whose covariance has full rank and unequal entries).
Barrel 1 to 8, two numbers a draw, thirteen earlier draws: {1,2} {3,4} {5,6} {1,3} {2,7} {4,5} {1,8} {3,6} {2,4} {5,7}
{1,6} {3,8} {1,4}. GLOBAL: C = (30/121, -13/121; -13/121, 28/121); a = (1022560/316411, 1135288/316411). **Scores:
1: -41716/316411; 2: 77226/316411; 3: 110715/316411; 4: 28003/316411; 5: 9301/13757; 6: 7507/316411; 7:
170186/316411; 8: 66978/316411.** LOCAL: C = (6/25, -36/325; -36/325, 1026/4225); a = (1776740/560397,
5767580/1681191). **Scores: 1: -777820/7285161; 2: 1308956/7285161; 3: 1875962/7285161; 4: 440512/7285161; 5:
5620013/7285161; 6: 30208/2428387; 7: 1626021/2428387; 8: 378004/2428387.** Both equal the direct ridge regression
of each number's indicator on (1, u_0, u_1) (the tests' third route, 2.7).

**D. Through the engine, the template's generic fixtures at 52 earlier draws** (Powerball: main numbers in five
blocks of seven drawn in turn, the Powerball 1, 2, 3, 4 in turn; Oz Lotto: six blocks, 43 to 47 never drawn).
- Powerball main, GLOBAL: ten library positions are exactly like the present (each followed by block C, 15 to 21),
  forty share nothing with it. **Scores: 15 to 21 score 43/45 each; the other 28 numbers 1/90 each.** LOCAL:
  **15 to 21 score 11299003770429/11362554095165 each; the others 15887581184/11362554095165 each.**
- Powerball's ball, GLOBAL: **1 scores 198/217; 2: 6/217; 3 and 4: 13/434 each; 5 to 20: 0.** LOCAL: **1: 8991/9485;
  2: 156/9485; 3 and 4: 169/9485; 5 to 20: 0.**
- Oz Lotto main, GLOBAL: **29 to 35 score 1076947/1129447 each; 15 to 28: 11250/1129447 each; 1 to 14 and 36 to 42:
  10000/1129447 each; 43 to 47: 0.** LOCAL: **29 to 35: 9123757298919/9174338290919 each; 15 to 28:
  10838784000/9174338290919 each; 1 to 14 and 36 to 42: 28903424000/27523014872757 each; 43 to 47: 0.**
- With 51 earlier draws both variants answer "too little history", in both games.

### 2.7 Tests (beyond the template's generic cases), each rule with its planted fault

| Rule | The fault planted |
|---|---|
| a coordinate compares draw against draw at the same lag | the lags crossed; only the newest draw compared |
| the library is E .. T - 1 and the successor is D_(s+1) | position T or E - 1 included; the position's own draw votes |
| the coordinates are measured from the present (u = 0 there) | the fit read at the mean instead of at u = 0 |
| the weights: 1, or (3/2) ^ likeness | base 2; the weight of the distance instead of the likeness |
| the means and covariance are weighted | unweighted in the LOCAL variant |
| the ridge is v on the slopes only | no ridge (a singular fixture must still answer); ridge on the level; v of another barrel |
| the correction's sign and size (answers A, Z, both variants) | the correction's sign turned (the sum to k does not catch it; the known answers do) |
| every number gets a score; barrels are separate; labels only | as E_45's three faults |
| a change before the target changes a score; one at or after it changes nothing | (answer B; the generic case) |
| the two routes agree | each route altered in turn, so that verify() refuses |

Also: a fixture where every coordinate is the same for every position (the correction vanishes and the scores are
the weighted frequencies); one where the two coordinates are always equal (C singular, answer A; the ridge
answers); answer Z (full-rank, unequal, correlated coordinates, LOCAL weights); a third route in the test file
alone, the direct ridge regression of each number's indicator on (1, u_0, u_1) by its own normal equations,
compared with both routes on A, Z and random invented histories; the regression changing a ranking that E_45's
votes give (answer A: 1 below 7); renamed numbers; the refusal of k = 0 or k = n by the pure calculation; complete
score vectors of float type for every barrel, the short-history answer, and no probability. Planted faults are
ones that change a quantity the calculation uses; each must make a known answer or verify() fail.

## 3. Family E_48: Cross-Mapping of Potentially Connected Processes (the internal form)

### 3.1 Identity

Folder `src/methods/E_048/`; `METHOD_ID = 'E_48'`. Both games; every barrel on its own. Scores only.

| Variant | Draws in a number's history pattern (E) | Prior strength c | Needs earlier draws |
|---|---|---|---|
| `XMAP_E2_C52_V1` | 2 | 52 | 52 |
| `XMAP_E3_C52_V1` | 3 | 52 | 52 |

**Scope, for the owner's yes (Q2).** R2 describes E_48 with an outside series ("U+X"). No outside series, other
game or other barrel is an authorised input, so this specification builds **the internal form only**: the
"connected processes" are the numbers of one barrel, each number's yes/no series being one process. The outside-
series form, the cross-barrel form (the provisional E_67) and the classical convergence diagnostic stay leads
(section 6); these two variants do not exhaust E_48.

### 3.2 The question and the idea

**The question.** Does what one number has just been doing say anything about what a *different* number does
next?

**Established mathematics (the inspiration).** Convergent cross mapping (Sugihara and others 2012): if process X drives
process Y, the delay history of Y holds a trace of X; the neighbours of Y's present state on Y's own reconstructed
history then estimate X. Used for prediction, the same construction reads off another process's next value from the
times when this process's history looked as it does now.

**What it becomes here.** A single number's history over E draws is E yes/no answers. Its nearest neighbours are
the earlier times with exactly the same answers, and all are at distance nought; so the cross-map estimate is a
conditional rate, and no further ranking of neighbours is needed. So this is a **cross-mapping-inspired** exact
pattern-conditional forecast, not convergent cross mapping and not causal discovery. **Nothing here claims
causality, coupling or chaos:** a good cross-prediction can come from dependence among the sources, from a number's
own history reaching it through the fixed size of a draw (leaving out its own term does not make its score
independent of its own history), from a common cause, or from chance; with series this short no convergence test
is offered.

**The speculative hypothesis.** That numbers are coupled across draws at all. Under fair draws there is no edge.

**Relation to E_22, said plainly.** E_22 asks "after j is drawn, does i follow more often", one lag at a time,
appearances only, for the numbers of the last draws. E_48 asks it of every other number j, of j's **joint**
pattern over the last two or three draws, **absences included**. With E = 1 it is a near duplicate of E_22 lag 1
in this comparison (rank correlation 0.99 on fair histories of the main barrels), though not the same formula: an
absent j adds a term too (its numerator is the negative of the present one, over N - M + c), and E_22 counts
present triggers only; that closeness is why E = 1 is not a variant. With E = 2 the
correlation with E_22 lag 1 is 0.57, with E = 3 0.39. What E_48 can see and E_22 cannot is a pattern that needs
two lags together (answer J; section 5's "joint lags" world).

### 3.3 The calculation

**Step 1, enough history.** T >= 52. The library is s = E .. T - 1; N = T - E.

**Step 2, base counts.** B(i) = the number of library positions whose successor holds i.

**Step 3, each number's pattern.** For a number j, its pattern at position s is the E answers
P_j(s) = ( j in D_s, j in D_(s-1), ..., j in D_(s-E+1) ). Its present pattern is P_j(T).

**Step 4, what followed.** For each number j: M_j = the number of library positions s with P_j(s) = P_j(T); and for
each number i, A_j(i) = how many of those positions have i in D_(s+1).

**Step 5, the terms and the scores.**

    term(j -> i) = ( A_j(i) N - M_j B(i) ) / ( N (M_j + c) ),   c = 52
    score(i)     = the sum of term(j -> i) over every number j of the barrel other than i

**What a term is.** A_j(i) / M_j - B(i) / N is how much more often i followed j's present pattern than i follows
anything; the factor M_j / (M_j + c) shrinks it toward nought when the pattern has been seen few times (c pretend
occasions at the base rate, E_22's device and value, so that the two families compare). A pattern never seen
before (M_j = 0) adds nought. A number never drawn adds nought as a source and scores nought as a target.

**An exact property the tests use.** For each j the numerators add up to nought over all i, so
**the scores of a barrel plus the left-out own terms term(j -> j) add up to exactly nought.**

### 3.4 Why these choices

- **Other numbers only.** A number's own history is the ground of the recurrence families (E_2, E_17 to E_19); the
  cross question is kept clean of it, as in E_22.
- **Nothing of the same draw.** Only j's past pattern and i's next draw are used. That a draw has exactly k
  numbers ties numbers of the same draw together (if j is in, the others are a little less likely); that is
  arithmetic, not coupling, and no term reads j and i in one draw.
- **Every other number counts equally.** No weighting of sources by their past skill: that needs an inner
  walk-forward at every target and a selection rule, for no shown gain; a possible later variant.
- **The whole library, same pattern.** No nearest-set, no radius: the pattern classes are the neighbourhoods.
- **E = 2 and 3.** Three draws give eight patterns a number; the rarest (three appearances running, chance 1 in
  125 for seven of 35) is seen a handful of times and is shrunk hard, which is the shrinkage's job.

### 3.5 The second, independent check

- compute: Python sets; for each number its list of matching positions, then the successors of each; a fraction
  for each term.
- verify: each draw a bit mask; for each library position one whole number marking every number whose pattern
  there equals its present pattern (lag by lag: the bits where the two draws agree, ANDed over the lags); follow
  counts gathered position by position into a table by bit; base counts by a separate sweep; every score put over
  one common denominator (the least common multiple of the terms' denominators, Python whole numbers, which cannot
  overflow) and divided once at the end, as E_22's second route; no fraction made vote by vote.

### 3.6 Known answers (worked by hand from 3.3; cross-checked by the scratch)

**A. E_45's toy A with prior 2 and E = 2** (the calculation takes the prior as an argument; the variants use 52).
Library s = 2 .. 6, N = 5; successors {1,2} {3,5} {1,6} {3,4} {1,2}; base counts 1: 3; 2: 2; 3: 2; 4: 1; 5: 1; 6: 1.
Number 1's present pattern is (in D_7, not in D_6); positions 3 and 5 have it (M = 2), followed by {3,5} and
{3,4}. Its terms: to 3: (2 x 5 - 2 x 2) / (5 x 4) = 6/20; to 4 and to 5: 3/20 each; to 2: -4/20; to 6: -2/20; its
own, left out: -6/20. **Scores: 1: -31/50; 2: -31/75; 3: 31/50; 4: -1/150; 5: 137/150; 6: -34/75; 7: 0; 8: 0.** The
left-out own terms are -3/10, -2/15, 3/10, -1/15, 2/25, 2/25 for numbers 1 to 6; with the scores they add up to 0.

**J. The joint pattern** (the reviewer's requirement). Barrel 1 to 6, two numbers a draw, thirteen earlier draws:
{2,3} {4,5} {2,3} {1,4} {5,6} {1,6} {2,6} {1,6} {1,6} {1,3} {1,4} {2,5} {1,6}. Number 6 is drawn exactly when number
1 was in one of the two draws before, not both and not neither. Seen one lag at a time, 1 says nothing about 6:
of the six times 1 was drawn, 6 followed three times, which is 6's base rate (6 of 12), so with E = 1 the term
1 -> 6 is exactly 0. With E = 2, 1's present pattern (in D_13, not in D_12) was seen three times (positions 4, 6,
8) and 6 followed every time: term = (3 x 11 - 3 x 6) / (11 x 5) = **3/11**. With prior 2, **E = 2 scores: 1:
251/1848; 2: -223/3080; 3: -181/1155; 4: -169/660; 5: -67/462; 6: 1779/3080**, 6 first; scored with E = 1 the same
draws put 1 first and 6 second: **E = 1 scores: 1: 233/1155; 2: -51/1232; 3: -1/2310; 4: -2941/6160; 5: -311/1232;
6: 3/22.**

**D. Through the engine, the generic fixtures at 52 earlier draws, prior 52.**
- Powerball main, E = 2: **15 to 21 score 3536/1271 each; 1 to 7: -1401/1271; 8 to 14: -316/1271; 22 to 28:
  -419/1271; 29 to 35: -1504/1271.** E = 3: **15 to 21: 750870/212219; 1 to 7 and 29 to 35: -290060/212219; 8 to 14:
  -80830/212219; 22 to 28: -105520/212219.**
- Powerball's ball, E = 2: **1: 279/760; 2: -1293/7700; 3: -251953/1170400; 4: -54353/1170400; 5 to 20: 0.** E = 3:
  **1: 333/784; 2 and 3: -27/196; 4: -117/784; 5 to 20: 0.**
- Oz Lotto main, E = 2: **29 to 35: 13002/5375; 22 to 28: -153/2150; 36 to 42: -1594/16125; 1 to 7: -2426/3225; 8 to
  14: -1462556/1918875; 15 to 21: -29691/36550; 43 to 47: 0.** E = 3: **29 to 35: 1211632/358435; 22 to 28: -138/1463;
  36 to 42: -52666/358435; 1 to 7: -44908/51205; 8 to 14: -6752/4389; 15 to 21: -3560/4389; 43 to 47: 0.**
- With 51 earlier draws both variants answer "too little history", in both games.

### 3.7 Tests, each rule with its planted fault

| Rule | The fault planted |
|---|---|
| a pattern is the number's own E answers, newest first, joint | one lag dropped; the present pattern read newest first and the past ones oldest first (turning both alike changes nothing, so is no fault); "any appearance" |
| absences are part of the pattern | only numbers present in the last draw used as sources |
| the library is E .. T - 1; the successor is D_(s+1) | position T included; the position's own draw counted as what followed |
| a number's own term is left out | included |
| the base count runs over the library's successors | over all draws; over the matching positions |
| the shrinkage is M / (M + c) with c = 52 | no shrinkage; c added to N |
| a pattern never seen adds nought; a number never drawn scores nought | a division by nought; a default rate |
| the scores plus the own terms add up to nought | (the identity itself) |
| every number gets a score; barrels are separate; labels only | as E_45's three faults |
| the two routes agree | each route altered in turn, so that verify() refuses |

Also: answer J at E = 1 and E = 2 through the calculation (the reviewer's fixture); an E = 3 fixture where the
three-draw pattern changes a term while every two-draw and one-draw rate is unchanged; a pattern never seen (M =
0); a number never drawn, as source and as target; the Powerball barrel, where one number a draw makes "in both of
the last two draws" rare and "in neither" usual; complete score vectors of float type, the short-history answer and
no probability.

## 4. E_47 (Lyapunov-style instability): a finding, not a method

**The idea.** In a chaotic system some regions are stable (nearby states stay near: forecasts hold) and some are
unstable (nearby states part quickly). A finite-time Lyapunov-style measure says which. R2 lists E_47 as "diagnostic
or gated predictive head", and the reviewer set the right test: instability must change the *relative* scores of
numbers; a common factor on every score changes no ranking and is not a predictor.

**The measure I used.** For each library position s, its **local stability**: among all other positions (only s
itself left out; nearby, overlapping times included), weighted by their likeness to s (doubling for each shared
number, as E_45), the mean number of numbers their successors share with s's successor. High: situations like s
went on to similar draws. It is a **neighbourhood-consistency proxy**, not a finite-time separation-growth ratio and
not a Lyapunov exponent. (For independent fair successor sets the baseline is k^2 / n; it is not the exact
expectation of every data-dependent comparison.) For the present moment, the same over pairs of the present's own
analogues.

**Six ways of using it, all tried on invented worlds** (the scratch; 7 of 35, 300 draws, twelve worlds each, the
TOP seven's mean hits; fair is 1.400; descriptive only: no paired uncertainty of the differences was computed, and
the same worlds serve every row). "Votes" is the plain whole-library analogue
vote with E_45's doubling weights and no instability at all. "Stable times" has stretches of 40 draws with memory
and 40 without; "stable states" is predictable only after a draw that holds a marker number.

| | Fair | Memory | Stable times | Stable states | Rank correlation on fair histories |
|---|---|---|---|---|---|
| Votes (no instability) | 1.430 | 2.425 | 2.544 | 2.815 | - |
| 1. each vote times its situation's stability | 1.420 | 2.285 | 2.378 | 2.794 | 0.99 with votes |
| 2. times stability above its chance level only | 1.458 | 1.943 | 2.132 | 2.769 | 0.72 with votes |
| 3. times 2 to the power of stability | 1.418 | 2.095 | 2.230 | 2.746 | 0.99 with votes |
| 4. the stabler half of the library only | 1.437 | 2.009 | 2.151 | 2.838 | 0.78 with votes |
| 5. each number gated by its own stability | 1.440 | 1.774 | 1.919 | 2.678 | 0.70 with votes |
| 6. gate to the frequency ranking when unstable | 1.438 | 1.705 | 1.892 | 2.701 | 1.00 with frequency |

**What it shows (C47-01).**
- **The six heads tried showed no convincing improvement over plain votes in these limited invented worlds.** In
  "stable times" and "memory" all six scored below votes; in "stable states" head 4's 2.838 against votes' 2.815 is
  a description, not evidence of a gain.
- Heads 1 and 3 ranked **almost as votes** (rank correlation 0.99 on fair histories; not shown to be the same
  ranking): stability varied too little between situations to move much.
- Head 6, the principled one (fall back to the long-run frequency when the moment looks unpredictable, as weather
  forecasters fall back to climatology), ranked almost as **E_1's frequency ranking** on fair histories (1.00 to
  two places; its gate is sometimes above nought even there). It would nearly duplicate an installed track.
- **What this does not show.** It is the failure of these six heads on these worlds, not a proof that instability
  cannot rank numbers. State-dependent instability can change which numbers follow: for example, analogues chosen
  or weighted to *match* the present's estimated instability (not simply the stablest), or separate transition
  rules for each instability class fitted from the earlier draws (the reviewer's examples, turns 68 and 70). These
  are different hypotheses, untested; they need an estimate of the present's instability from earlier draws only,
  enough support, temporal exclusions, a true finite-horizon divergence and a shown gain beyond ordinary state
  features. Nothing now shows that they would earn a family.

**Decision (the owner's YES to Q1, entry 617; the reviewer agrees, turn 70).** E_47 is not built as a ranking
method now. The finding is recorded. Kept as later leads, not proposed now: the instability-matched analogues and
class-wise transition rules above; and the "when" question as a study (measurable the E_68 way, a bet whose size
follows the stability, scored in bits, with its own preregistration; no change to E_68).

## 5. What the two families can and cannot find (author's exploratory evidence; invented draws)

Twelve invented worlds of each kind; the TOP ticket's mean hits over every target from the 105th draw (these
simulations start at 104 earlier draws, not at the methods' minimum of 52). The two
installed relatives are shown beside the four new variants. "Memory": with chance 0.3 the next draw repeats the
successor of the most similar earlier situation. "Repeat": the last draw's numbers are favoured (2.2 times) and
those of the draw before disfavoured. "One lag": each number in the last draw favours a partner number (2.5
times). "Joint lags": a number in exactly one of the last two draws favours its partner (2.5 times).

**Seven of 35, 300 draws (fair 1.400).** "Standard error" below is the naive one of a single column's hits pooled
over draws; it is no paired uncertainty of the difference between two columns (the same worlds serve every column,
and successive hits in a planted world are dependent), so no difference here is claimed as significant. About 0.02:

| World | E_46 GLOBAL | E_46 LOCAL | E_48 E2 | E_48 E3 | E_45 E2 (installed) | E_22 lag 1 (installed) |
|---|---|---|---|---|---|---|
| Fair | 1.401 | 1.394 | 1.379 | 1.404 | 1.443 | 1.394 |
| Memory | 1.899 | 2.448 | 1.867 | 1.812 | 2.577 | 1.704 |
| Repeat | **1.678** | 1.601 | 1.470 | 1.457 | 1.511 | 1.468 |
| One lag | 1.659 | 1.587 | 1.655 | 1.557 | 1.515 | **1.813** |
| Joint lags | 1.535 | 1.496 | **1.680** | 1.619 | 1.485 | 1.516 |

**Seven of 47, 238 draws (fair 1.043; standard error about 0.02):** fair 1.017, 1.032, 1.006, 1.080, 1.052, 1.067;
memory 1.600, 2.175, 1.588, 1.567, 2.261, 1.409; joint lags 1.121, 1.127, 1.194, 1.177, 1.098, 1.100 (same columns).

**One of 20, 300 draws (fair 0.050; standard error about 0.005):** fair 0.051, 0.053, 0.051, 0.053, 0.052, 0.048;
memory 0.213, 0.221, 0.192, 0.165, 0.219, 0.138; joint lags 0.068, 0.064, 0.066, 0.067, 0.064, 0.056.

**Rank correlation of the scores on fair histories, seven of 35** (1 = the same ranking; seven of 47 within 0.06 of
these): E_46 GLOBAL with LOCAL 0.79; LOCAL with E_45 0.79; GLOBAL with E_45 0.43; GLOBAL with E_22 lag 1 0.64;
GLOBAL with frequency 0.24; E_48 E2 with E3 0.67; E_48 E2 with E_22 lag 1 0.57; E3 with E_22 lag 1 0.39; **E_48 E2
with E_46 GLOBAL 0.79.** In the one-number barrel most scores tie and the correlations are higher (E_46 with E_45
0.92).

**Read plainly.**
- No built-in edge: on fair histories every variant is at the fair mean within about two standard errors (the
  same worlds serve every column, so the columns move together). Whatever the history, a ticket chosen from
  earlier draws has exactly the fair law under fair draws; the figures are a sanity check, not the null.
- The new families respond differently from the installed ones: GLOBAL led where a number's own recent history
  matters (E_22 and E_48 leave it out by design); E_48 E2 led where two lags act jointly; LOCAL came close behind
  E_45 where whole situations recur. E_48 E3 led in no world shown: it is a defensible depth contrast, not shown to
  be better.
- **They are neighbours.** GLOBAL, E_48 E2 and E_22 correlate 0.57 to 0.79 with one another on fair histories, and
  LOCAL 0.79 with E_45 (correlation shows neither redundancy nor a cause). Eight more tracks a game (four variants,
  TOP and WORST each) that will often move together with tracks we have; the yardstick lines of the reports are an
  illustrative scale that counts tests, not a calibrated error bound, and will read a little generously. Said so
  that it is not a surprise.
- Twelve worlds a kind prove no sensitivity; they show the instruments behave as designed.

## 6. Limits, and what is kept for later

- **Chosen with the history in view,** as every method here: the ideas are the catalogue's (R2, 7.41); the exact
  forms, the ridge, the base 3/2, the prior 52 and the minimum 52 are choices of this specification, made on
  invented draws only, without looking at how any setting scores on real draws. The walk-forward history is
  exploratory; draws after installation give the confirmatory evidence.
- **Two draws share few numbers** (1.4 of 7 in Powerball), so likeness coordinates move little between past
  situations; E_46 inherits E_45's weakness that a null result is weak evidence against whole-draw memory.
- **E_48's patterns are short** (two or three draws); slow cross-effects are outside it.
- **Kept for later, named and not built:** E_46 with E = 3, with other bases, or on every coordinate of the state
  (if exact cost is ever acceptable); the S-map's skill-against-theta curve as a diagnostic; E_48 with an outside
  series (R2's own form), across barrels (E_67), with sources weighted by earlier skill, and the classical
  convergence diagnostic with surrogates; E_47's instability-matched analogues, class-wise transition rules and a
  staking study (section 4).

## 7. Files, cost and impact

- `src/methods/E_046/`: `__init__.py`, `core_v1.py` (compute and verify), `variants.py` (E, the weight base, the
  minimum), `SMAP_E2_GLOBAL_V1/` and `SMAP_E2_LOCAL_V1/` (each a `method.py` and a `VARIANT.json`).
  `src/methods/E_048/`: likewise, `variants.py` (E, the prior, the minimum), `XMAP_E2_C52_V1/`, `XMAP_E3_C52_V1/`.
  `tests/test_research_method_E_046.py`, `tests/test_research_method_E_048.py`. No helper beyond the template's
  `_common` modules; nothing shared with or changed in any installed family.
- A forecast holds, for each barrel, a score for every number, the ranking, TOP and WORST, and no probability.
- **Cost (cloud measure of the scratch, provisional, not checked by the reviewer):** about 0.03 seconds a target
  for both variants of a family by one route; a first run of the whole history, both games and both routes, under
  a minute a family. To be measured at the build for both routes, both barrels of Powerball, both variants and both
  games, with the reports' remaking. Standard library only.
- **Impact:** no engine, updater, reporting or launcher file changes, so no rebuild of the 53 installed variants
  (53 in 19 families stay installed until the owner builds and installs these). The operations manual and README
  gain the two families (57 methods in 21 families when installed), so the launchers'
  fingerprint moves and the install needs INFRA, as on 2 December. Eight more tracks a game; the reports'
  yardstick lines move with the number of tracks. Method template impact: none.

## 8. Decisions

**The owner (09:00, entry 617): YES to all three.**

- **Q1. E_47 is not built as a ranking method; the finding of section 4 is recorded.** YES.
- **Q2. E_48 in its internal form:** the numbers of one barrel as the connected processes; no outside series, no
  other barrel, no other game. (R2's wording was an outside series, which nothing authorises.) YES.
- **Q3. The names:** `SMAP_E2_GLOBAL_V1`, `SMAP_E2_LOCAL_V1`, `XMAP_E2_C52_V1`, `XMAP_E3_C52_V1`. YES.
- Still his: ratification of each family after the reviewer's readback, and the GO to build.

**Choices I made, for the reviewer to test (each could have gone another way):**

- R1. E_46 on the E likeness coordinates instead of all E x n state coordinates (2.4): is the restricted form
  rightly named an S-map, with the evidence given?
- R2. E_46's variants: GLOBAL and LOCAL at E = 2 (the weighting contrast), not E = 2 and E = 3.
- R3. LOCAL's base 3/2 against E_45's 2 (0.79 against 0.89 rank correlation with E_45).
- R4. The ridge v, the fair variance of a coordinate, on the slopes only; the fit read at u = 0.
- R5. E_48's internal form by same-pattern positions; equal sources; own term left out; prior 52 as E_22.
- R6. E_48's variants E = 2 and E = 3; E_48 E2's closeness to E_46 GLOBAL (0.79) and to E_22: still worth two
  variants, or E = 3 alone?
- R7. E_47: do you see a head I missed that changes rankings and earns its place? If not, do you agree with Q1?
- R8. No shared helper (1.4); the minimum of 52 for both families.

The reviewer accepted R1 to R8 in substance (turn 70), with the qualifications taken in here (section 9).

## 9. Changes from v0.1

- **C46-01:** E_46 named a restricted likeness-coordinate S-map-inspired regression; GLOBAL an all-library
  equal-weight fit rebuilt about each present, not one fixed line; the GLOBAL/LOCAL contrast not the canonical test
  of non-linearity (sections 0, 2.1, 2.2, 2.4); the reasons for the restricted form are size, collinearity and
  cost, not equivalence ("the only label-free description" and "almost all ridge" withdrawn; the correlation with
  a full-state fit descriptive); the ridge's halving stated direction by direction; the local-linear bias argument a
  motivation; the exact score sum before conversion; k = 0 or k = n refused by the pure calculation.
- **C46-02:** known answers added (B and C LOCAL; Oz Lotto LOCAL; Z, a full-rank asymmetric fixture, both
  variants); answer A's ranking difference from E_45 stated correctly (1 below 7; 2 and 6 below 7 and 8); a third
  test route, the direct ridge regression; the sign fault caught by known answers, not by the sum; planted faults
  must change a quantity used; the contract's tests listed.
- **C48-01:** the new scratch (`..._v0_2.py`) holds answer J's thirteen draws and asserts both score vectors (v0.1's
  scratch held a different seventeen-draw toy); it also holds answers B, Z and the direct ridge oracle; J's E = 1 scores
  and Oz Lotto's E = 3 answers added; E = 1 a near duplicate of E_22 in this comparison, not the same formula;
  cross-mapping-inspired, not CCM; leaving out the own term does not remove the own history; the lags fault replaced by
  faults that change a quantity; an E = 3-only fixture, M = 0 and never-drawn tests; the common denominator by least
  common multiple.
- **C47-01:** section 4: the stability a neighbourhood-consistency proxy, not a Lyapunov exponent; "no convincing
  improvement in these limited worlds", not "no head beat" or a structural impossibility; correlations
  descriptive; the reviewer's untested alternatives kept as leads.
- **Common:** section 5's simulations start at 104 earlier draws; naive standard errors, no paired uncertainty, no
  significance claimed; "each new variant leads" replaced (E_48 E3 led nowhere); eight more tracks a game, not
  four; the yardstick an illustrative scale; 53 installed until the owner installs; cost to be measured at build.
- **The owner's YES to Q1 to Q3** (entry 617) recorded in sections 0 and 8.

END.
