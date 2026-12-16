# Method specification v0.1: E_76 - Reflection Memory (does the order of the draws leave a direction?)

Version v0.1, 16 December 2026, 20:06. Written by the Claude web chat **on Fable (High)**, on the owner's GO (19:55,
"yes to idea 4 reflection memory GO now"; decision log entry 1243). Fourth idea of the R-040 programme (RAT-179 as
amended by RAT-183; `exchange/OWNER_REMINDERS.md`, R-044): the reviewer's idea CG1, in the form both AIs agreed.
**Status: for the reviewer's review, then the owner's ratification. It authorises no code.** Built from
`a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`. The standing rule (entry 1119) holds: nothing
existing changes; the family carries its own code; template impact none. Judged on its own by the existing
measures, rankings and workbook (entry 1121); full history (entry 1120).

What both AIs agreed about the form: the reviewer's turn 1 (`exchange/ChatGPT_R040_Turn_1_Ideas_20261216.md`,
R040-CG1), Claude's challenge (`exchange/Claude_R040_Turn_2_Challenge_20261216.md`, section 2), the reviewer's
answer (`exchange/ChatGPT_R040_Turn_2_Response_20261216.md`, Q1) and the joint list (entry 4 of
`exchange/Claude_R040_Turn_3_Joint_List_Draft_20261216.md`). This paper settles what the joint list left for the
specification: the middle length, the arithmetic and the two routes, the tolerances.

Every figure below comes from invented draws only: the scratch
`exchange/CLAUDE_WEB_TOOLS/e76/scratch_e76_reflections.py` and everything it printed,
`exchange/CLAUDE_WEB_TOOLS/e76/scratch_e76_outputs_v0_1_20261216.txt`. No real draw was read in writing this.

## 0. In short, for the owner

- **The question:** does the order in which the earlier draws came leave a direction? Take the same older draws
  in the opposite order: this method's field turns exactly upside down. Among the installed methods only time's
  arrow (E_75) shares that; it reads pairs of consecutive draws, this reads chains of draws through their
  overlaps (section 2.5 says exactly how the two are related).
- **How:** each earlier draw is treated as a mirror in the space of the numbers (a reflection: it flips the one
  direction "this draw's numbers against the rest" and leaves everything else alone). Apply the mirrors in the
  order the draws came, and you get one result; apply them in the opposite order, another. The difference
  between the two, read against the last draw, is a field over the numbers. A number's score is that field times
  one strength fitted to the earlier draws, of either sign (so "follow the field" and "go against it" are both
  tested). TOP and WORST come from the one ranking.
- **In words** (a fact found in writing this, section 2.2): the field gives every older draw a weight, positive
  or negative, set by how the chain of overlaps between the draws runs forwards against backwards; a number's
  field is the sum of the weights of the draws it was in.
- **Three variants,** as agreed: the product of the **last 2** older draws, of the **last 8**, and of the
  **whole** history.
- **What it deliberately does not hold:** any "repeat or avoid the last draw" part. The last draw's own numbers
  always sum to exactly nought in the field.
- **Honest limits** (section 8): the last-2 form gives at most four different scores among the numbers (the tie
  rule does the rest), and in the one-ball barrel it is only "the ball two draws back against the ball three
  back". The whole-history form is in effect one fixed scrambled feature of the record: on invented draws it
  sees a world made by its own law and no other. Each form is a lawful, different test; a null from one says
  little about the others.
- **Arithmetic:** whole numbers throughout, one division at the end, so the scores are the same to the last bit
  on any PC and equal histories give exactly equal scores. A second, quite different calculation checks every
  forecast.
- **Cost:** the two short forms are quick. The whole-history form took 0.31 second a Powerball main forecast in
  the cloud (0.16 Oz Lotto); your PC has run recent families at about twice the cloud's time, which would put it
  among our slower methods (near E_033), not beyond them.
- **For you to decide, after the reviewer's review:** ratification, with the six differences of section 0A. The
  build needs its own GO.

## 0A. Differences from what the owner decided or was shown before (entry 1036)

Claude's recommendation is to accept each as written.

1. **A new identity, E_76** (family folder `E_076`). The joint list said "identity: new" without a number; the
   reviewer's numbers in chat were illustrative. (Claude proposes.)
2. **The middle length is fixed at 8.** The joint list said "eight is the candidate". At 8 the product is partly
   scrambled in every barrel (section 2.4), which is what a middle form is for. (Claude; the reviewer's
   candidate.)
3. **Whole numbers are the main route, not only the verifier.** The joint list had an exact whole-number route as
   the verifier of a floating main route. Here the exact route is the method itself, because the short forms tie
   often and by design (numbers with the same record over the product), and floating rounding would break
   those ties differently on different PCs. (Claude proposes; section 4.)
4. **The second route is one not discussed before:** a compact formula in the space of the draws (section 5),
   in floating point. It shares neither the algebra nor the arithmetic of the first. (Claude proposes.)
5. **The whole-history variant is one of our costlier methods** (section 8). (A consequence of 3.)
6. **The invented worlds were redone with every draw taken exactly from the set law** (R-040's used a quicker
   sampling, as the joint list noted). The picture is unchanged. (Claude.)

## 1. Identity

| Family | Variant | The product | Arithmetic | Needs |
|---|---|---|---|---|
| E_076 | `REFLECT_LAST2_V1` | the 2 draws before the last earlier draw | whole numbers, one division | 104 |
| E_076 | `REFLECT_LAST8_V1` | the 8 draws before the last earlier draw | whole numbers, one division | 104 |
| E_076 | `REFLECT_WHOLE_V1` | every draw before the last earlier draw | whole numbers, one division | 104 |

Games POWERBALL and OZLOTTO; every barrel; view UNORDERED_SET, no dates. Scores only, higher is better; no
probability. Each barrel on its own; nothing is read across barrels or games. No arithmetic on the numbers'
labels is used: renaming the numbers renames the scores, to the bit.

## 2. The question and the idea

### 2.1 The reflections and the field

A barrel has n numbers, k drawn each time; `p = k / n`. For a draw D write its centred indicator `d`: `d(j) = 1 - p`
for j in D and `-p` otherwise. Every such vector has the same squared length, `q = k (1 - p) = k (n - k) / n`.
The draw's reflection is

    H = I - (2 / q) d d^T

It is its own inverse, leaves the all-ones vector alone, and flips d. For a list of older draws `a_1 .. a_m`
(oldest first) the product is `R = H_m ... H_2 H_1`. With the last earlier draw as the probe `d`, the field is

    f = (R - R^T) d = H_m ... H_1 d  -  H_1 ... H_m d

(the mirrors applied oldest first, less the same mirrors applied newest first). The probe is not in the product.

### 2.2 Properties (each exact; each a test)

1. **Reversal:** putting the older draws in the opposite order turns R into R^T and f into -f.
2. **f sums to nought** over the numbers; **f is at right angles to the probe**, so the last draw's own numbers
   sum to exactly nought: no "repeat or avoid the last draw" part (it does not exclude every dependence on it).
3. **No order, no field:** if the older draws read the same forwards and backwards (one draw; all the same
   set; any palindrome of sets), then `R = R^T` and f = 0. In the one-ball barrel that is common for the last-2
   form (the same ball twice running, one origin in 20 under fair draws); in the main barrels it needs a
   repeated whole draw. Two draws whose overlap is exactly `k^2 / n` have reflections that commute; that number
   is not whole in any real barrel (49/35, 1/20, 49/47), so it happens only in toy barrels.
4. **Two reflections, closed form** (a the older, b the later, d the probe):
   `f = 4 (a.b) [ b (a.d) - a (b.d) ] / q^2`, where `x.y` = (the two draws' overlap) - `k^2 / n`.
5. **A weighted count of appearances.** f always lies in the span of the older draws: `f = sum of c_i a_i`. With
   `g_il = a_i . a_l`, `g_i0 = a_i . d`, L the strictly lower triangle of the matrix `(g_il)` and
   `W = (I + (2/q) L)^-1`:

       R = I - (2/q) A^T W A,        c = -(2/q) (W - W^T) g_0          (A: the rows a_1 .. a_m)

   So the field depends on the draws only through their overlaps with one another and with the probe, and a
   number's field is the sum of the weights `c_i` of the draws it was in (less a constant). Numbers with the
   same record over the m older draws therefore tie exactly: at most four values for m = 2, at most 256 for
   m = 8. (The compact form is the classical one for products of Householder reflections.)
6. **Bounded:** `f.f <= 4 q`, whatever the length of the product.
7. **Renaming the numbers renames the field.**

### 2.3 The law and what is fitted

As E_74, E_75 and E_56: at each earlier origin t the field `f_t` is formed from the draws before `D_t` only;

    G = sum over origins of (the sum of f_t(j) over j in D_t)
    V = c * sum over origins of (the sum of f_t(j)^2 over all j),      c = k (n - k) / (n (n - 1))

and the strength is `kappa = G / V` (one Newton step from the fair law, for the set law
`P(S) proportional to exp(beta * sum of f(j) over j in S)`). The score is `kappa * f_target(j)`. Under fair draws
each origin's part of G has mean nought and variance equal to its part of V, given the draws before it. One
number is fitted; its sign is free. Nothing else is
fitted or chosen: the three lengths are fixed here, before any real draw is used.

### 2.4 What each form can see (invented draws; section 8 for the figures)

- **How fast the product scrambles.** The trace of the product on the n - 1 directions that matter, as a share
  (1 = nothing moved, 0 = like a random rotation), mean of 40 fair histories:

  | Draws in the product | 2 | 8 | 32 | 128 |
  |---|---|---|---|---|
  | Powerball main | 0.89 | 0.62 | 0.14 | -0.01 |
  | Oz Lotto main | 0.91 | 0.70 | 0.24 | 0.00 |
  | The Powerball | 0.80 | 0.38 | 0.06 | -0.02 |

  So 2 is nearly unscrambled and readable (property 4); 8 is partly scrambled in every barrel; the whole
  history (hundreds of draws) is fully scrambled.
- **Each form sees a world made by its own law, strongly** (z about 11 to 13 at the planted strength), **its
  neighbour weakly** (last 2 and last 8 see each other at z about 1.5), **and the whole-history form sees nothing
  but its own.** The last-2 form also sees "repeat the draw two back, avoid the last" weakly (z about -1.3).
  None sees hot numbers or a plain repeat of the last draw: by design.
- **What a null would mean.** Last 2: no sign that the order of the two draws before the last matters to what
  follows (a readable three-draw statement). Last 8: the same for a partly scrambled chain of eight. Whole: no
  sign of this one fixed, fully scrambled order-feature; it would not be evidence that order does not matter.

### 2.5 Relationships (disclosed; novelty not overstated)

- **E_75** (time's arrow) is the nearest kin, and the last-2 form is close to one term of it. E_75's flow adds,
  over every pair of consecutive earlier draws (a, then b), the term `b (a.d) - a (b.d)` read against the last
  draw d (with levels removed its own way), and fits one strength to the sum. The closed form of 2.2 is that
  same bracket for the newest pair alone, **multiplied by the pair's own overlap excess `a.b`**: where the two
  draws overlap more than chance the arrow is followed, where less it is turned round. So last 2 is "the newest
  arrow, signed by how alike its two draws were"; E_75 is "every arrow, unsigned". Both are negated by
  reversing the older draws. The longer forms add all the higher terms (chains of overlaps), which E_75 has
  none of.
- **E_22** (lagged triggers) learns which numbers follow which, pair by pair; here nothing is learned but one
  strength.
- **E_27, E_45** (nearest earlier draws) also work through overlaps, but give the votes to what followed the
  neighbours; here the weights go to the older draws' own numbers and are signed by order.
- **E_52** (reservoir computing; catalogued) is wider; this is one fixed, reversible construction with no random
  or trained weights. Kin, not a realisation of it.
- **Mobius memory** (idea 5, RAT-183) is the companion of the other kind. A common run of reflections keeps the
  Euclidean distance between two states; a common run of Mobius maps keeps their hyperbolic distance, and the
  coordinates read there typically fade. Neither "always scrambles" nor "never scrambles" is a universal rule
  (the reviewer's wording, entry 1242). The three lengths here are this family's own answer to scrambling.
- Not claimed: that any machine reflects anything; that a strength proves order matters physically.

## 3. The calculation (one barrel, one target)

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, `T >= 104`, k numbers each from `low .. high`,
`n = high - low + 1`, `n >= 2`, `1 <= k < n`; the variant's length m (2, 8, or "whole").

**Whole numbers.** Write `u = n d` (entries `n - k` for a drawn number, `-k` otherwise) and `two / den` for
`2 / (n k (n - k))` in lowest terms. Then `H = I - (two / den) u u^T`, and `den * H v = den * v - two * u (u . v)`
keeps whole numbers whole.

**3A. The two window variants (m = 2 or 8).** For each origin `t = m + 2 .. T + 1` (the draw being forecast is
`D_t`; for the target, `t = T + 1`):

1. probe `P = u` of `D_(t-1)`; older draws `D_(t-1-m) .. D_(t-2)`;
2. `forward = P`; for each older draw, oldest first: `forward = den * forward - two * u (u . forward)`;
3. `backward = P`; for each older draw, newest first: the same step;
4. `F_t = forward - backward` (the field is `F_t / (den^m n)`);
5. if `t = T + 1` this is the target's: stop; otherwise `G = G + ` the sum of `F_t(j)` over j in `D_t`, and
   `V = V + ` the sum of `F_t(j)^2` over all j.

Scores: `score(j) = n (n - 1) G F_target(j) / (k (n - k) V)`, the exact fraction turned into a float by one
correctly rounded division (the common scale `den^m n` cancels). A nought is +0.0.

**3B. The whole-history variant.** `M` is an n by n table of whole numbers, starting as the identity; `e = 0`;
`G = V = 0`. For each origin `t = 2 .. T + 1` (the older draws are `D_1 .. D_(t-2)`):

1. if `t >= 3`: take `D_(t-2)` into the product: with its u, `row = u^T M`, then
   `M = den * M - two * u row` (so `M = den^e R` with one more reflection on the left), `e = e + 1`;
2. with the probe `P = u` of `D_(t-1)`: `F_t = (M - M^T) P` (the field is `F_t / (den^e n)`);
3. if `t = T + 1`, stop; otherwise `G = den * G + ` the sum of `F_t(j)` over j in `D_t`, and
   `V = den^2 * V + ` the sum of `F_t(j)^2` over all j (the scale grows by den at each origin).

Scores: `score(j) = n (n - 1) G F_target(j) / (k (n - k) V den)`, one correctly rounded division. (After the
last earlier origin G stands over `den^(T-2) n` and V over `den^(2(T-2)) n^2`; the target's field over
`den^(T-1) n`; hence the one den left.)

(Every row and every column of M sums to `den^e`, because each reflection leaves the all-ones vector alone. So
`u^T M` and `(M - M^T) P` need only the k rows and columns of the drawn numbers:
`row(j) = n * (sum of M(i, j) over i in the draw) - k den^e` and
`F_t(i) = n * (sum of M(i, j) - M(j, i) over j in the probe's draw)`. The build uses this; the figures of
section 8 do.)

**In both:** if `V = 0`, MethodFailed (section 7); if `G = 0` or the target's field is nought everywhere, every
score is exactly +0.0.

## 4. Earlier draws only, and determinism

- Only draws before the target are read; everything is built again from the first draw at every target;
  nothing is kept between calls. At every earlier origin the field uses only draws before that origin's own
  draw.
- No randomness, no seed, no dates, no clock of the PC.
- **Exact.** Whole numbers until the one division for each score, which Python rounds correctly. So the scores
  are the same bits on any PC; numbers with the same record over the product get exactly equal scores; renaming
  the numbers renames the scores exactly. This is why the exact route is the method (difference 3): the last-2
  form has four values a draw at most, and its ties must not depend on rounding.
- The whole numbers grow: at Powerball main's length (452 draws invented) G has about 5,300 bits and V about
  10,600. Python's whole numbers have no limit; the cost is in section 8.
- Each barrel separately; games never pooled; one ranking gives TOP and WORST.
- The template's interface unchanged: `compute` and `verify`; fewer than 104 earlier draws gives
  `MethodOutput(barrels={})`; scores only, `{'kind': 'NONE'}`.

## 5. The second, independent check

Route 2 (`verify`), float64 with numpy, works in the space of the draws, by property 5 of 2.2:

- the table of centred draws and its Gram matrix of overlaps (`overlap - k^2 / n`);
- for a window: `W = (I + (2/q) L)^-1` for the m older draws of the origin, by a direct inverse of the m by m
  triangle; for the whole history: W grown by one row at each origin (`new row = -(2/q) (g_new^T W)`, then 1 on
  the diagonal);
- weights `c = -(2/q) (W g_0 - W^T g_0)`; the field `f = A^T c`;
- its own G, V, strength and scores (its own final arithmetic and its own refusal; it calls nothing of route
  1: the lesson of E75-B01).

It shares with route 1 neither the algebra (no reflection is ever applied to a vector, no n by n product is
formed) nor the arithmetic. `verify` requires: the record's status and barrels; finite floats; and for every
number `|score_1 - score_2| <= max(1e-9 * max(|score_1|, |score_2|), 1e-12)`. A route-2 MethodFailed becomes a
ValueError. On invented histories of all three barrels the two routes' scores differed by at most 1.8e-13 of the
largest score at full length and 9.3e-13 over short prefixes; the fields at every origin by at most 4.4e-14.
Floating comparisons use the tolerance, never equality of bits.

## 6. Known answers (exact; route 1, and route 2 within 1.1e-15)

Toy barrel n = 5, k = 2 (numbers 0 to 4; `two / den = 1 / 15`), except E and F.

- **A. The reviewer's toy.** Older draws {0,1}, {1,2}, {2,3}; probe {0,4}:
  `f = (-20, -5, 10, -5, 20) / 27`. The older draws reversed: `(20, 5, -10, 5, -20) / 27`.
- **B. Two reflections.** Older {0,1}, later {1,2}, probe {0,4}: `a.b = 1/5`, `a.d = 1/5`, `b.d = -4/5`;
  `f = (2/9, 1/3, -1/9, -2/9, -2/9)`, equal to the closed form.
- **C. A whole forecast.** Eight earlier draws {0,1}, {1,2}, {2,3}, {0,4}, {1,3}, {0,2}, {3,4}, {1,4}
  (the public minimum set aside):
  - last 2: G numerator -625, V numerator 11343750; strength -25/121; target field
    `(-4/9, -8/9, -4/9, 8/9, 8/9)`; scores `(100, 200, 100, -200, -200) / 1089`;
  - a window of 3 (for the tests only): G numerator -34375, V numerator 2226562500; strength -33/38; target
    field `(0, -35/27, 0, 0, 35/27)`; scores `(0, 385/342, 0, 0, -385/342)`;
  - whole: G numerator -92187500, V numerator 24337292480468750; strength -1433700/1993711; target field
    `(-1085, -2030, 1890, -805, 2030) / 2187`; scores
    `(6401500, 11977000, -11151000, 4749500, -11977000) / 17943399`.
- **D. No order, no field.** Older {0,1}, {0,1}, probe {2,3}: all nought. One older draw: all nought.
- **E. A toy barrel where reflections commute** (n = 4, k = 2; consecutive draws overlapping in exactly one):
  {0,1}, {1,2}, {2,3}, {0,3}, {1,3}, last 2: every field nought, V = 0, refused.
- **F. One ball** (n = 5, k = 1). Balls 0 then 1, probe 2: `f = (-1/4, 1/4, 0, 0, 0)`. Probe 0 (the older ball
  again): `(0, -3/4, 1/4, 1/4, 1/4)`. Probe 1 (the later ball again): `(3/4, 0, -1/4, -1/4, -1/4)`.

## 7. Refusals and neutral forecasts

1. **Too little history:** fewer than 104 earlier draws: `MethodOutput(barrels={})`, each barrel by its own
   count.
2. **No scale to fit against, a refusal:** `V = 0` (every earlier field nought everywhere). MethodFailed. For the
   last-2 form in a real barrel a field is nought exactly when its two older draws are the same set (the closed
   form: `a.b`, `a.d` and `b.d` are never nought there), so V = 0 would need that at every origin; for the
   longer forms a nought field needs an exact cancellation such as a palindrome (property 3). It is not to be
   expected of any real history. Known answer E shows it in a toy barrel.
3. **Evidence of nought, neutral:** `G = 0` with `V > 0`: every score exactly +0.0. In whole numbers an exact
   nought is a real possibility and is exact when it happens.
4. **Nothing to say at the target, neutral:** the target's field nought everywhere (property 3; in the one-ball
   barrel's last-2 form, whenever the balls two and three draws back are the same): every score exactly +0.0.

Route 2 has its own refusal (`V <= 0`) and its own +0.0 for a nought.

## 8. Tests, what the invented draws showed, cost and limits

**Tests (the build).**

- The known answers A to F by both routes, against the exact fractions.
- **The routes** at every prefix of invented histories of the three barrels and of toy barrels, all three
  variants: scores within the tolerance; G and V compared as well (G against an absolute floor where it is near
  nought); the fields at every origin.
- The properties of 2.2, each exactly in route 1: reversal; sum nought; the last draw's own numbers sum to
  nought; no order, no field; the closed form of two reflections (many random triples); equal records tie;
  `f.f <= 4 q`; renaming renames the scores to the bit.
- **No leakage:** two histories that agree up to an origin give the same G and V up to it and the same field
  there, whatever follows; the probe is never in the product; a window never reaches past its m older draws.
- **Independent final arithmetic** (E75-B01's lesson): a wrong scale or sign planted in route 1's scoring and
  held through `compute` and `verify` is refused by `verify`, for all three variants.
- Minimum 103 / 104, both games, each variant; a neutral forecast; V = 0 refused by each route; `verify`
  refuses an altered score; MethodFailed becomes ValueError; malformed draws; wrong method id.
- **Planted faults,** each compiled first and each shown to bite (the lessons of E_075 and E_056): among them
  the product taken in the opposite order; the probe taken into the product; a window one draw long or short;
  the newest older draw left out; `two` and `den` not in lowest terms handled wrongly; c left out; the growing
  scale of 3B dropped from G or from V; the final division by den dropped; the sign of the strength lost;
  route 2 sharing route 1's scoring; W's row built from the wrong side.

**What the invented draws showed** (the scratch; suggestive).

- **Fair draws:** z = G / sqrt(V) has mean nought and standard deviation one (nine cells, 100 or 200 histories
  each: means -0.09 to +0.15, sd 0.94 to 1.07); TOP and WORST lists hit at chance within sampling error (of 18
  figures the furthest is 2.3 standard errors out).
- **Planted worlds** (Powerball main sizes, 452 draws, 30 histories a world, every draw exactly from the set
  law; z at the end, mean; in brackets the TOP list's hits a draw, chance 1.400):

  | World | last 2 | last 8 | whole |
  |---|---|---|---|
  | fair | -0.10 (1.395) | -0.25 (1.425) | -0.01 (1.389) |
  | hot numbers, fixed | +0.25 (1.410) | -0.19 (1.397) | +0.13 (1.413) |
  | repeat the last draw | +0.05 (1.400) | +0.21 (1.387) | -0.02 (1.409) |
  | repeat two back, avoid the last | -1.32 (1.531) | -0.19 (1.434) | +0.08 (1.407) |
  | repeat three back, avoid two back | -0.35 (1.430) | +0.26 (1.402) | -0.04 (1.413) |
  | its own last-2 law | +11.43 (1.857) | +1.60 (1.443) | +0.11 (1.411) |
  | its own last-8 law | +1.49 (1.431) | +12.00 (1.823) | +0.11 (1.389) |
  | its own whole-history law | +0.10 (1.410) | +0.49 (1.400) | +12.69 (1.813) |

  The same picture as R-040's (which used a quicker sampling): each form finds its own law and little else.
  Planted worlds show what a form can see; they say nothing about real draws.
- **How many different scores:** Powerball main, among the 35 numbers at an origin: last 2, median 4 (3 to 4);
  last 8, median 24 (20 to 28); whole, 35.

**Cost** (the cloud; one forecast at full invented length; route 1 + route 2, seconds):

| Barrel | last 2 | last 8 | whole |
|---|---|---|---|
| Powerball main, 452 draws | 0.013 + 0.007 | 0.041 + 0.007 | 0.314 + 0.014 |
| The Powerball, 452 draws | 0.005 + 0.006 | 0.028 + 0.007 | 0.067 + 0.013 |
| Oz Lotto main, 239 draws | 0.007 + 0.003 | 0.028 + 0.003 | 0.161 + 0.004 |

Not a native figure: the owner's PC ran E_075 and E_056 at about twice the cloud's time. At twice, the
whole-history variant would take about 0.8 second a Powerball forecast (both barrels), which is between E_075's
vortex (0.34) and E_033 (1.15 to 1.47). It grows with the square of n and, through the size of the whole
numbers, faster than the length of the history. Measured natively after the build, as usual; no optimisation is
proposed beyond the row-and-column identity of 3B.

**Limits.**

- The last-2 form's four levels make its TOP and WORST lists depend heavily on the system's tie rule; that is
  lawful, and the measures already allow for ties.
- In the one-ball barrel the last-2 form is only a contrast of the balls two and three draws back (known answer
  F), its sign and size set by whether the last ball repeats either.
- The whole-history form is one fixed scrambled feature (2.4). A positive result from it would be remarkable
  and hard to interpret; a null is the expected outcome and says only what 2.4 says.
- The strength is one Newton step from the fair law, not a maximum-likelihood fit.

## 9. Kept for later (named, not built now), dependencies and output

**Kept for later:** other lengths (4, 16, 32); partial reflections (a mirror that turns less than fully, so that
a long product fades instead of scrambling); a probe other than the last draw; the symmetric part of the product;
one strength fitted over several lengths together.

**Files** (the build, on its own GO): `a_p_r_i_r_DEV/src/methods/E_076/` (`__init__.py`, `core_v1.py`,
`variants.py`, the three variant folders each with `method.py` and `VARIANT.json`), made from the template;
`a_p_r_i_r_DEV/tests/test_research_method_E_076.py`. numpy (route 2 only) and the standard library, as other
installed families; **no new dependency**; no shared helper; nothing existing changed (entry 1119); no engine,
updater, reporting, installer or root file touched, so no tree recalculates anything but the three new variants.
A forecast holds a float score for every number of each barrel that has 104 earlier draws; no probabilities; no
diagnostics. The trees would then hold 100 methods in 37 families.

END.
