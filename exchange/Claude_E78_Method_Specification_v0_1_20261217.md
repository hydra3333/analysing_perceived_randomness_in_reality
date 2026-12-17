# Method specification v0.1: E_78 - Record Envelope (is a number at its own record held back, or pushed on?)

Version v0.1, 17 December 2026, 20:18. Written by the Claude web chat **on Fable (High)**, on the owner's GO (20:03,
"Go for idea 6"; decision log entry 1271). Sixth idea of the R-040 programme (RAT-179 as amended by RAT-183;
`exchange/OWNER_REMINDERS.md`, R-044): the reviewer's idea CG4, in the per-number form both AIs agreed.
**Status: for the reviewer's review, then the owner's ratification. It authorises no code.** Built from
`a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`. The standing rule (entry 1119) holds: nothing
existing changes; the family carries its own code; template impact none. Judged on its own by the existing
measures, rankings and workbook (entry 1121); full history (entry 1120).

What both AIs agreed about the form: the reviewer's turn 1 (`exchange/ChatGPT_R040_Turn_1_Ideas_20261216.md`,
R040-CG4), Claude's challenge (`exchange/Claude_R040_Turn_2_Challenge_20261216.md`, section 5: each number its
own group), the reviewer's answer (`exchange/ChatGPT_R040_Turn_2_Response_20261216.md`, Q4: yes, per number;
horizon 8 a model choice, horizon 1 a possible reference) and the joint list (entry 5 of
`exchange/Claude_R040_Turn_3_Joint_List_Draft_20261216.md`: "for specification: whether a horizon of one is
carried as a reference").

Every figure below comes from invented draws only, by a script committed with its printed output (the standing
rule of entry 1257): `exchange/CLAUDE_WEB_TOOLS/e78/scratch_e78_envelope.py` and
`scratch_e78_outputs_v0_1_20261217.txt`. No real draw was read.

## 0. In short, for the owner

- **The question** (the reviewer's): every number has a lifetime score, how far ahead of or behind its fair share
  of appearances it stands. That score has an all-time high and an all-time low: its own records. Is a number
  that stands at or near one of its own records **held back** from breaking it, or **pushed on** to break it?
- **How.** For each number the method looks at how far it stands above its record low and below its record high,
  and asks, over every way the next eight draws could fairly go, how much staying inside its own past range
  would favour "drawn next" over "not drawn next". That gives each number one figure: negative near its record
  high, positive near its record low, nought when both records are out of reach. One strength of either sign is
  fitted to the earlier draws: positive means the records hold, negative means records get broken. TOP and
  WORST come from the one ranking.
- **Two variants proposed** (your decision, section 0A item 4):
  1. the record envelope as agreed (look-ahead of eight draws);
  2. **the envelope beyond the lifetime score:** the same figure with the part a straight-line fit on the
     lifetime score itself explains taken out. I propose it now, not after the fact, because of the next point.
- **What the invented draws showed** (section 8; suggestive only): on fair draws both variants behave as chance,
  and each finds a world made by the envelope's own law very strongly. **But the plain variant is close kin to
  plain frequency:** it is correlated -0.55 to -0.60 with the lifetime score, and it responds to fixed hot
  numbers and, strongly, to a "the rich get richer" world. The second variant does not respond to those two (it
  stays at chance) and still finds the envelope's own worlds. So the second variant is the one that asks your
  reviewer's question cleanly: is it the *record* that matters, or only the count?
- **A look-ahead of one draw is not carried** as a variant: it is 0.93 to 0.97 correlated with the eight-draw
  form and gives only 4 to 8 different scores a draw. Kept for later.
- **Both respond weakly to "repeat or avoid the last draw"** (a number at its record high has just been drawn;
  one at its record low has just been missed). Disclosed, as for Mobius memory.
- **Arithmetic:** ordinary floating point in both calculations, with the usual tolerance between them.
- **Cost:** trivial: a few hundredths of a second a forecast.
- **For you to decide, after the reviewer's review:** ratification, with the seven differences of section 0A.
  The build needs its own GO. The trees would then hold 106 methods in 39 families.

## 0A. Differences from what the owner decided or was shown before (entry 1036)

Claude's recommendation is to accept each as written.

1. **A new identity, E_78** (family folder `E_078`), with variants `RECORD_ENVELOPE_H8_V1` and
   `ENVELOPE_BEYOND_SURPLUS_H8_V1`. The joint list said "identity: new" and gave no number. (Claude proposes.)
2. **The minimum is 104 earlier draws** for both variants, as for the programme's other families. (Claude.)
3. **A look-ahead of one draw is not carried as a variant.** The joint list left it "for specification"; the
   reviewer had offered it as a reference. Measured (section 2.4): its feature is 0.93 to 0.97 correlated with
   the eight-draw feature, 66% to 84% of numbers score exactly nought, and it gives 4 to 8 different scores a
   draw. It would be a near duplicate with coarser lists. Kept for later. (Claude.)
4. **NEW: a second variant, the envelope beyond the lifetime surplus** (section 2.5). Not in the joint list.
   R-040 recorded that the per-number feature "is not E_1's frequency in disguise" because numbers with equal
   lifetime counts mostly score differently; that is true (86% to 98% here) and incomplete: the feature is
   still -0.55 to -0.60 correlated with the lifetime surplus and responds to fixed hot numbers, which a test of
   "records" should not. **Options: (a) the two variants as proposed (recommended); (b) the plain variant alone,
   read beside E_1; (c) option (a) with the surplus, "drawn at the last draw" and "draws since last drawn" all
   taken out** (it also removes the response to repeat and avoid, at the cost of a three-term fit and its own
   refusal rule; kept for later unless you prefer it). (Claude proposes; your decision.)
5. **Both routes are floating point, compared within a tolerance** (the feature is a logarithm), as E_77.
   A fit is refused when `V <= 1e-12` (the trace floor of E_040's rule, for a single strength). (Claude.)
6. **The published scores are made with exactly rounded sums** (`math.fsum`) in plain Python, so that renaming
   the numbers renames the scores to the last bit (intended, and to be tested on the supported runtime), as
   E_77. (Claude.)
7. **Disclosed limits that qualify R-040's account:** kinship with plain frequency (item 4); a weak response to
   repeating or avoiding the last draw; and, as R-040 already noted, a memory that never fades: the records are
   taken over the whole history from its accepted start. None changes what was adopted. (Claude.)

## 1. Identity

| Family | Variant | What is scored | Arithmetic | Needs |
|---|---|---|---|---|
| E_078 | `RECORD_ENVELOPE_H8_V1` | the envelope feature, look-ahead H = 8 | float64 | 104 |
| E_078 | `ENVELOPE_BEYOND_SURPLUS_H8_V1` | that feature less its straight-line part on the surplus | float64 | 104 |

Games POWERBALL and OZLOTTO; every barrel (the walk of a number is defined for any k, one ball included); view
UNORDERED_SET, no dates. Scores only, higher is better; no probability. Each barrel on its own; every number's
feature depends on that number's own drawn / not-drawn history only. No arithmetic on the numbers' labels.

## 2. The question and the idea

### 2.1 The walk, its records and the feature

A barrel has n numbers, k drawn each time. Every number j carries a whole-number walk, its lifetime surplus in
units of 1/n of an appearance:

    C_j = 0 at the start;   after each draw   C_j <- C_j + (n - k) if j was drawn,   C_j - k if not.

(Over the barrel the walks always sum to nought.) Its records so far, 0 and the present value included, are the
low `L_j` and the high `U_j`. The state that matters is where the walk stands between them:

    a = C - L  (how far above its record low)        b = U - C  (how far below its record high)

**The penalty** for a position x outside the envelope: `g = n / (n + distance outside [L, U])`; inside, g = 1.
(One appearance too many beyond the record high costs a factor n / (2n - k); the penalty is soft and never
nought.)

**The look-ahead** (horizon H = 8, envelope frozen). Over fair futures of the number's own walk (up with chance
k/n, down with chance 1 - k/n), each future path is weighted by the product of the penalties at its H positions.
`w1` is the total weight of the paths whose first step is "drawn", `w0` of those whose first step is "not
drawn". **The feature** is

    F(a, b) = log(w1) - log(w0)

a function of the state alone. It is exactly nought when neither record can be reached in H draws
(`a >= H k` and `b >= H (n - k)`), and states beyond those caps equal the capped state, so F is a finite table
(57 by 225 states for Powerball main). Some values (the scratch's first section; "far" means out of reach):

| Barrel | at the record high, low far | one appearance below the high | at the record low, high far | far from both |
|---|---|---|---|---|
| Powerball main (35, 7) | -2.243 | -0.494 | +1.182 | 0 |
| The Powerball (20, 1) | -4.567 | -0.255 | +1.084 | 0 |
| Oz Lotto main (47, 7) | -2.705 | -0.463 | +1.172 | 0 |

Near the record high a further appearance would leave the envelope, so "drawn" is penalised (negative); near the
record low a miss would, so "drawn" is favoured (positive). The feature fades with distance: at Powerball main,
-0.154 two appearances below the high, -0.011 four below; +0.807 one miss above the low, +0.274 four misses.

### 2.2 The law and what is fitted

As the programme's other families: at each earlier origin t the features `f_t(j)` (F at each number's state,
less its mean over the barrel) are formed from the draws before `D_t` only;

    G = sum over origins of (the sum of f_t(j) over j in D_t)        V = c * sum over origins of (the sum of f_t(j)^2)
    c = k (n - k) / (n (n - 1))        kappa = G / V        score(j) = kappa * f_target(j)

One Newton step from the fair law, for the set law `P(S) proportional to exp(kappa * sum over j in S of f(j))`.
Under fair draws each origin's part of G has mean nought and variance equal to its part of V, given the draws
before it. **One number is fitted, of either sign: kappa > 0, the envelope holds** (a number near its record
high is held back, one near its record low is brought up); **kappa < 0, records are pushed on.** The horizon and
the penalty were fixed in R-040 before any real draw was used. No grid.

It is a product of single-number potentials, not the exact joint conditioning of all the numbers' walks at once
(their steps are tied by the fixed k), and is described so (the reviewer's point, kept).

### 2.3 Properties (each a test)

1. **A function of the state.** Two numbers with the same (a, b), capped, have the same feature, whatever their
   histories; a number out of reach of both records has feature exactly 0.0.
2. **The path decides, not only the total.** Two numbers with equal lifetime counts (equal C) mostly differ:
   86%, 97% and 98% of such pairs had different scores (the three barrels, fair histories).
3. **Renaming the numbers renames the scores, to the bit** (difference 6).
4. **The first origin says nothing** (every walk at 0 with L = U = 0: every number the same state, centred
   features nought), and from the second on the numbers drawn and those not drawn differ.
5. **Mirror.** Exchanging the roles "drawn" and "not drawn" (a barrel of n with n - k drawn, each draw replaced
   by its complement) negates every walk, exchanges a with b and negates the feature. (Checked on three toy
   barrels over the whole table: the sum is exactly nought.)

### 2.4 What it sees, and its kin (invented draws; section 8 for the tables)

Everything here describes the worlds, strengths and sample sizes tried, and nothing wider.

- **Lively.** With H = 8 the share of numbers out of reach of both records (feature exactly nought) was 15%,
  1% and 3% in the three barrels, with 22 of 35, 19 of 20 and 41 of 47 different scores a draw. With H = 1 it
  was 84%, 66% and 75% asleep, with 4, 6 and 8 different scores a draw.
- **Fair draws:** `Q = G^2 / V` lay close to chi-square on 1 in the samples (means 0.88 to 0.99 for the plain
  feature; 0.96 to 1.11 beyond the surplus); the lists hit at chance; the strength was positive about half the
  time.
- **Its own worlds** (draws made by this law; Powerball main sizes): found very strongly in either direction
  (Q of 216 to 667 against 1).
- **Kin, plainly.** On fair draws the eight-draw feature is correlated -0.55, -0.54 and -0.60 with the lifetime
  surplus; -0.27, -0.20, -0.29 with "drawn at the last draw"; +0.41, +0.49, +0.47 with the draws since last
  drawn; a straight-line fit on those three fixes 42%, 43% and 50% of its variance (shares of variance, not of
  information). And +0.93, +0.97, +0.94 with the one-draw feature.
- **Other worlds the plain variant responds to:** fixed hot numbers (Q 7.9 at a strength of 0.15, the strength
  negative: hot numbers sit at their record highs and keep breaking them); regression to the lifetime mean
  (10.1 to 10.9); **a world where a lifetime lead breeds more appearances (208 to 239);** repeat the last draw
  (9.3) and avoid it (5.5 to 5.8).
- **What a null would mean:** no detected advantage for the lists of a number's standing against its own
  records, by this penalty and horizon. With a response from the plain variant and none from the second, the
  reading would be "frequency, not records". **What a response from the second variant would mean:** something
  in where a number stands against its own records beyond a straight-line function of its lifetime surplus;
  informative, not an isolated test of cause.

### 2.5 The second variant: the envelope beyond the lifetime surplus

With `f_t(j)` as above and `z_t(j) = C_j` at the same origin (already centred: the walks sum to nought), every
sum over the earlier origins and all the numbers:

    S_zz = sum of z^2 (a whole number)        S_fz = sum of f z        b = S_fz / S_zz
    r_t(j) = f_t(j) - b z_t(j)                               (every origin, and the target)
    G_r = sum over origins of (the sum of r_t(j) over j in D_t)        V_r = c * sum of r^2
    kappa_r = G_r / V_r        score(j) = kappa_r * r_target(j)

b is the least-squares slope of the feature on the lifetime surplus over the earlier origins, so over those
origins the residual rows have no straight-line relation left with the surplus. **b is fitted afresh for every
target, from that target's earlier draws only; it is never kept.**

What it is and is not (the wording agreed for E_77's fourth variant, entries 1262 and 1263, applies):

- It takes out the part of the feature, and of its evidence, that a straight-line fit on the lifetime surplus
  explains over the earlier draws. It is **not exactly blind** to every law of frequency.
- **For the target draw b and kappa_r are fixed by the past,** so under fair draws the expected hits of TOP and of
  WORST are `k^2 / n` whatever b is.
- `E[G_r]` need not equal nought in a finite history even under fair draws (b is estimated from the same
  history), so Q_r is only approximately chi-square on 1 (sample means 0.96 to 1.11).
- **In the worlds tried** (Q, the plain variant's in brackets): fixed hot numbers 1.0 (7.9); regression to the
  lifetime mean 1.5 (10.1); the envelope's own laws 142 to 375 (218 to 667). It keeps the response to repeat
  (9.6) and avoid (6.6). **In the runaway world** (a lifetime lead breeds appearances) its Q fell to 4.1 (from
  208), but its TOP list ran *below* chance (1.25 against 1.40): a straight line fitted to the past does not
  take the surplus out of a world that is drifting apart. Disclosed.

### 2.6 Relationships (disclosed; novelty not overstated)

- **E_1** (lifetime frequency): the nearest kin (2.4). E_1 ranks by the count; this ranks by the standing
  against the count's own extremes, and the second variant by what is left of that once the count is taken out.
- **E_2, E_9, E_17** (recurrence, decayed rates, the owner's Method A, hazard by gap): kin through recency: a
  number at its record low has just been missed, often many times.
- **E_39** (fluctuations; catalogued) is the neighbour named in R-040. **E_28** conditions on summaries of a
  draw, not on a number's own path.
- **The group form** (the reviewer's original, three fixed groups of numbers) is a different model, kept as a
  later lead.
- Not claimed: that anything in a draw machine knows a number's history; that a fitted strength shows cause;
  that the two variants are two independent tests.

## 3. The calculation (one barrel, one target): the plain variant

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, `T >= 104`, k numbers each from `low .. high`,
`n = high - low + 1`, `n >= 2`, `1 <= k < n`; `H = 8`.

1. `c = k (n - k) / (n (n - 1))`; the caps `A = H k`, `B = H (n - k)`.
2. Every number: `C = L = U = 0`. `G = S = 0`.
3. For each origin `t = 1 .. T + 1` (origin t forecasts `D_t`; the target is `T + 1`):
   1. every number's state `a = min(C - L, A)`, `b = min(U - C, B)`, and its raw feature `F(a, b)` (step 5);
   2. `f_j = F - (the sum of F over the barrel) / n`;
   3. if `t = T + 1`, these are the target's features: stop;
   4. `G += ` the sum of `f_j` over j in `D_t`; `S += ` the sum of `f_j^2` over all j;
   5. take `D_t` in: `C += n - k` if drawn, else `C -= k`; `L = min(L, C)`; `U = max(U, C)`.
4. `V = c S`. If G or V is not finite, or `V <= 1e-12`: MethodFailed (section 7). `kappa = G / V`;
   `score(j) = kappa * f_j`, a nought as +0.0; a score that is not finite is MethodFailed.
5. **F(a, b).** For an offset x from the present value, `g(x) = n / (n + max(-a - x, x - b, 0))`. With
   whole-number step weights (k for "drawn", n - k for "not drawn"; their common scale cancels in F):
   `h_0(x) = 1`, `h_m(x) = k g(x + n - k) h_(m-1)(x + n - k) + (n - k) g(x - k) h_(m-1)(x - k)`;
   `w1 = g(n - k) h_(H-1)(n - k)`, `w0 = g(-k) h_(H-1)(-k)`; `F = log(w1) - log(w0)`.
   (With the whole-number weights a state out of reach of both records gives `w1 = w0 = n^(H-1)` exactly, so
   F = 0.0 exactly, by the arithmetic and not by a special case.)

In the first route every sum over the numbers and over the origins is an exactly rounded sum (`math.fsum`).

## 3A. The calculation: the second variant

**Given:** as section 3.

1. By steps 1 to 3 of section 3, form and keep at every origin `t = 1 .. T + 1` the centred features `f_t(j)` and
   the walks `C_t(j)` as that origin meets them (before its draw is taken in).
2. Over the earlier origins `t = 1 .. T` and all j: `S_zz = ` the sum of `C^2` (a whole number, kept as one) and
   `S_fz = ` the sum of `f C`. If `S_zz = 0`: MethodFailed (it cannot be, once one draw is in).
3. `b = S_fz / S_zz`; not finite: MethodFailed.
4. The residual rows, at every origin and at the target: `r_j = f_j - b C_j`. (Already centred; nothing is
   centred again.)
5. Step 3.4 and step 4 of section 3 on the residual rows in place of `f`: `G_r`, `V_r`, the rule, `kappa_r`,
   `score(j) = kappa_r * r_target(j)`.

## 4. Earlier draws only, and determinism

- Only draws before the target are read; everything is built again from the first draw at every target;
  nothing is kept between calls (the table of F is rebuilt or memoised within one call only). At every earlier
  origin the features use only draws before that origin's own draw: a draw is scored against the features
  first, and only then taken into the walks (step 3.4 before 3.5). The look-ahead is over hypothetical fair
  futures; no actual later draw is read. In the second variant b is fitted from the earlier origins only.
- No randomness, no seed, no dates, no clock of the PC. No grid. Nothing is chosen from the data but kappa (and b
  in the second variant).
- **The walks and the states are whole numbers,** exact in both routes. **The feature and the fit are floating
  point,** float64: `log` from the standard library, the recursion's products and sums, the sums by `fsum`. As
  for the other floating families, the same figures are expected on the owner's two PCs under the same Python;
  no claim is made for other runtimes.
- **The memory never fades.** A number's records are taken over the whole history from its accepted start, so
  an early run can fix a record that stands for the rest of the history; the forecast depends on where the
  history starts. A property of the hypothesis, disclosed (R-040).
- Each barrel separately; games never pooled; one ranking gives TOP and WORST.
- The template's interface unchanged: `compute` and `verify`; fewer than 104 earlier draws gives
  `MethodOutput(barrels={})`; scores only, `{'kind': 'NONE'}`.

## 5. The second, independent check

**Nothing here is decided by an exact nought that the routes could see differently** (E_76's lesson, asked
early): the walks and states are whole numbers in both routes; a dormant state's feature is exactly 0.0 in both
(step 5's whole-number weights); the one refusal is `V <= 1e-12`, and V was never near it: at 104 draws of the
degenerate histories tried (a constant history, an alternating one, a constant one with a changed ending, a
cycle of five sets; each barrel) V was 140 to 1,660 for the plain variant and 25 to 608 for the second; a
measured margin, not a proof. A history of one draw (two for the second variant) is refused by both routes;
longer ones were scored by both.

**Route 1 (`compute`),** plain Python: whole-number walks, one number at a time; F for each distinct state met,
by **forward propagation** of weighted mass (after the first step, the mass over the count of "drawn" steps is
carried forward, each arrival multiplied by its penalty; the two totals give w1 and w0), kept for the length of
the call; every sum by `fsum`; the fit by the closed form.

**Route 2 (`verify`),** numpy, by other algebra: the whole table of F at once by the **backward recursion** of
step 5; the walks by cumulative sums and their records by running minima and maxima; the features by lookup;
ordinary array sums; its own slope b, its own V rule and its own scores.

They share only the input checks and the constants (H, the penalty's form, the floor). `verify` requires: the
record's status and barrels; one finite float a number; and for every number
`|score_1 - score_2| <= max(1e-9 * max(|score_1|, |score_2|), 1e-12)`. Measured, each route run on its own and
then compared: worst difference 0.0014 of that tolerance over every prefix from 1 to 130 draws of the three
barrels and both variants (no case of one route refusing and the other scoring); 0.00002 at 3,000 draws; at most
0.00002 on the degenerate histories. Against exact fractions (the weights w1 and w0 as exact rationals, then one
logarithm), over the states met in 600 draws: both routes' features within 3.6e-15. These runs are evidence, not
a guarantee.

## 6. Known answers

The weights are exact rationals; a test computes them in fractions by the definition's recursion (the scratch's
`weights_exact`) and takes one logarithm. Toy barrel n = 5, k = 2 (step weights 2 and 3; steps +3 and -2):

- **A. One draw of look-ahead (H = 1), exact:** state (a 3, b 0): w1 = 5/8, w0 = 1; (a 0, b 2): 5/6, 5/7;
  (a 0, b 0): 5/8, 5/7; (a 2, b 3), out of reach: 1, 1.
- **B. Two draws (H = 2), exact:** (3, 0): w1 = 375/176, w0 = 25/6, ratio 45/88; (0, 2): 185/54, 55/21, ratio
  259/198; (0, 0): 375/176, 50/21, ratio 315/352; (2, 3): 17/4, 29/7, ratio 119/116.
- **C. Eight draws (H = 8):** state (3, 0): ratio `8631035605912866240 / 19528017524118287747`,
  F = -0.8164857318934545.
- **D. A whole forecast, H = 8,** eight earlier draws {0,1}, {1,2}, {2,3}, {0,4}, {1,3}, {0,2}, {3,4}, {1,4} (the
  public minimum set aside): the walks at the target (-1, 4, -1, -1, -1); the states (a, b) = (0, 4), (4, 2),
  (1, 5), (3, 2), (6, 1); the raw features 0.7797024542078832, -0.4409483050355199, 0.5937381980133221,
  -0.2852588154995655, -0.8748966640228282; G = 5.552584955465915, V = 4.605416411080787,
  kappa = 1.2056640398697083; scores 0.9949562612090956, -0.47673846445033263, 0.7707458448141958,
  -0.28902924553115983, -0.9999343960417991.
- **E. The same history, the second variant:** b = -0.16277311487308588, G_r = 1.9715764282580253,
  V_r = 1.8234322839046713, kappa_r = 1.0812446646146465; scores 0.7162834660336926, 0.2764491552401008,
  0.5152106062142924, -0.43520022485872484, -1.0727430026293612.
- **F. Properties of 2.3:** dormant states exactly 0.0; equal states equal features; the mirror; renaming.

(D and E are floating values from the exact weights; a test compares within 1e-12.)

## 7. Refusals

1. **Too little history:** fewer than 104 earlier draws: `MethodOutput(barrels={})`, each barrel by its own
   count.
2. **A fit that cannot be made:** `V <= 1e-12` (or `V_r` in the second variant). MethodFailed. It would need
   every number in the same state at every earlier origin; from the second origin the numbers drawn and those
   not drawn are in different states, and it did not happen in any history tried (section 5). No "only when"
   is claimed. For the second variant a V_r at the floor would mean the feature was, over the earlier draws, a
   straight-line function of the lifetime surplus to within rounding; `S_zz = 0` is refused too.
3. **A value that is not finite** (a sum, b, or a score): MethodFailed. The usual guard.

There is no neutral forecast defined by rule: evidence near nought gives scores near nought. Route 2 applies the
same rules to its own figures; in `verify` each is a ValueError.

## 8. Tests, what the invented draws showed, cost and limits

**Tests (the build).**

- The known answers A to E by both routes (exact fractions in the test for the weights); F's properties.
- **Each route's outcome on its own** (E77-B01's lesson): the helper runs each route in its own `try`, records
  its scores or its refusal, and asserts both refused, or both finite and within the tolerance; at every prefix
  from 1 draw of invented histories of the three barrels and toy barrels, both variants.
- **The routes' workings compared directly:** the walks and states (equal whole numbers), the table against
  the forward features over every state met, the features at every origin, G and V, and for the second variant
  b and the residual rows.
- Both routes' features against exact fractions over a sample of states of each barrel.
- **Degenerate and long histories:** constant, alternating, constant with a changed ending, a cycle of five
  sets, ordinary; each barrel; 104 and 3,000 draws; both variants: finite scores from both routes within the
  tolerance.
- The properties of 2.3: dormant exactly nought; a function of the state; equal counts, different scores;
  renaming to the bit; the first origin; the mirror.
- **No leakage:** two histories that agree up to an origin give the same walks, states, features, G and V up to
  it, whatever follows; a draw is scored before it is taken into the walks; the second variant's b for a target
  is fitted over that target's earlier origins only and afresh at every call.
- **The second variant:** the residual rows' sum of products with the surplus is nought to a scaled tolerance;
  `G_r = G - b G_z` and `V_r = V - b c S_fz` (the subtraction forms) to a scaled tolerance, as tests only.
- **Independent final arithmetic:** a wrong scale or sign planted in route 1's fit and held through `compute`
  and `verify` is refused by `verify`, for both variants.
- Minimum 103 / 104, both games, each variant; `verify` refuses an altered score; MethodFailed becomes
  ValueError; malformed draws; wrong method id; the template's interface check; the floor of the V rule.
- **Planted faults,** each compiled first, each shown to bite on a substantive assertion, each named for exactly
  what it changes and in which route: among them the draw taken into the walks before it is scored; the steps
  swapped (up k, down n - k); the envelope not including the present value, or not including 0; a and b
  exchanged; the penalty's distance taken inside the envelope; the penalty left off the first step; the horizon
  7 or 9; the step weights swapped; the caps one short; the feature not centred; c left out; G summed over the
  draw before; the sign of F; the V rule removed; route 2 sharing route 1's fit; the tolerance widened; the
  second variant's b from the target's row as well, b kept from the call before, the residual step left out,
  `r = f + b z`.

**What the invented draws showed** (the scratch; suggestive).

- **Fair draws** (200 histories a cell for the plain features, 300 for the second variant; Q against chi-square
  on 1, whose mean is 1 and 5% point 3.84):

  | Barrel | envelope, H 8 | (H 1, not carried) | beyond the surplus |
  |---|---|---|---|
  | Powerball main: Q mean, share above 3.84 | 0.97, 0.050 | 0.88, 0.040 | 1.11, 0.053 |
  | The Powerball | 0.99, 0.065 | 0.95, 0.045 | 0.96, 0.047 |
  | Oz Lotto main | 0.97, 0.060 | 0.94, 0.035 | 0.99, 0.060 |

  TOP and WORST lists hit at chance within sampling error in every cell (the furthest, Oz Lotto's plain
  variant: TOP 1.035 and WORST 1.052 against 1.043, standard error 0.005). The strength was positive in 42% to
  55% of histories. These describe the samples; no exact law of Q is claimed.
- **Planted worlds** (Powerball main sizes, 452 draws, 40 histories a world; every draw exactly from a
  product-weight set law made from the earlier draws only, by conditional inclusion; Q at the end, mean; the
  share of positive strengths; in brackets the TOP list's hits a draw, chance 1.400, standard errors about
  0.008). One set of histories a row:

  | World (strength) | envelope, H 8 | beyond the surplus |
  |---|---|---|
  | fair | 1.1, 0.50 (1.400) | 1.1, 0.53 (1.400) |
  | hot numbers, fixed (0.15) | 7.9, 0.00 (1.490) | 1.0, 0.42 (1.409) |
  | repeat the last draw (0.40) | 9.3, 0.00 (1.442) | 9.6, 0.00 (1.464) |
  | avoid the last draw (0.40) | 5.5, 1.00 (1.443) | 6.6, 0.97 (1.436) |
  | the envelope holds, H 8 (+0.5) | 217.9, 1.00 (1.770) | 142.4, 1.00 (1.497) |
  | the envelope holds, H 8 (+1.0) | 667.3, 1.00 (2.177) | 355.3, 1.00 (1.556) |
  | records are pushed on, H 8 (-0.5) | 525.9, 0.00 (2.095) | 375.1, 0.00 (1.714) |
  | the envelope holds, H 1 (+1.0) | 47.0, 1.00 (1.489) | 40.2, 1.00 (1.476) |
  | regression to the lifetime mean (-0.15) | 10.1, 1.00 (1.511) | 1.5, 0.78 (1.345) |
  | a lifetime lead breeds appearances (+0.15) | 208.1, 0.00 (2.054) | 4.1, 0.05 (1.247) |

  The last two rows show the second variant's limit: where the lifetime surplus itself drives the draws, its Q
  falls to near chance but its lists can run below chance (1.345, 1.247): the straight line is fitted to a past
  that the world is leaving. The scratch ranks with a random second key, so its ties are not the engine's
  (`TIE_SHA256_V1`). Planted worlds show what a form responded to at these strengths and sizes; they prove no
  predictive merit and say nothing about real draws.
- **Option (c) of 0A item 4, for comparison** (the surplus, "drawn at the last draw" and "draws since last
  drawn" all taken out; the scratch's section 9): repeat 0.9, avoid 1.3, hot 1.0, the envelope's own laws 114
  to 277, fair Q means 0.93 to 1.20.

**Cost** (the cloud; one forecast at full invented length; plain Python route + numpy route, seconds):
Powerball main 0.019 + 0.004; the Powerball 0.023 + 0.001; Oz Lotto main 0.101 + 0.006; the second variant
0.021, 0.027 and 0.121 in the plain Python route. Among the quickest methods. Measured natively after the build,
as usual.

**Limits.**

- One penalty and one horizon. A null says nothing of other shapes or horizons.
- The plain variant is close kin to lifetime frequency and responds to any lasting difference in how often
  numbers come; the second variant is the one that speaks to records as such, and only in the straight-line
  sense of 2.5.
- Both respond to a repeat or avoidance of the last draw; a response would need the installed short-memory
  families read beside it before it meant "records".
- The two variants overlap: their results will be correlated, and are to be read together.
- The memory never fades and depends on where the history starts.
- kappa is one Newton step from the fair law, not a maximum-likelihood fit; the law is a product of single-number
  potentials, not a joint conditioning of all the walks.

## 9. Kept for later (named, not built now), dependencies and output

**Kept for later:** the look-ahead of one draw as a reference variant (0A item 3); the residual with three
controls (0A item 4, option (c)); the reviewer's group form; other horizons and penalty shapes; a fading
envelope (records over a window).

**Files** (the build, on its own GO): `a_p_r_i_r_DEV/src/methods/E_078/` (`__init__.py`, `core_v1.py`,
`variants.py`, the two variant folders each with `method.py` and `VARIANT.json`), made from the template;
`a_p_r_i_r_DEV/tests/test_research_method_E_078.py`. Route 1 uses the standard library only; route 2 uses numpy,
as other installed families; **no new dependency**; no shared helper; nothing existing changed (entry 1119); no
engine, updater, reporting, installer or root file touched, so no tree recalculates anything but the two new
variants. A forecast holds a float score for every number of each barrel that has 104 earlier draws; no
probabilities; no diagnostics. The trees would then hold 106 methods in 39 families.

END.
