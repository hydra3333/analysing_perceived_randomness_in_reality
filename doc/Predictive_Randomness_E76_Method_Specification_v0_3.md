# Method specification v0.3 (RATIFIED, RAT-184): E_76 - Reflection Memory (does draw order leave a direction?)

**Status: RATIFIED by the project owner as RAT-184** (16 December 2026, 23:05, decision log entry 1250: "yes to
your joint recommendation and go to build now"), **with option 8(a), both routes exact**, and the eight
differences of section 0A, after the reviewer's FINAL SPECIFICATION PASS
(`exchange/ChatGPT_E76_Specification_v0_2_Focused_Recheck_20261216.md`, commit `7318907c`). **v0.3 is v0.2 with
these status lines and the reviewer's non-blocking points** (its section 4: the E_75 wording in 2.5; the scope
of the two exact facts in 2.4; two planted faults that are equivalent mutants dropped, and the tests' per-origin
and exact G and V checks named, in 8; the time a tree marked approximate), by Claude on Opus, with
`exchange/CLAUDE_WEB_TOOLS/e76/make_e76_v0_3.py`. No algorithm changed. The build GO was given with the
ratification. v0.2 stays in `exchange/` as passed.

Version v0.2, 16 December 2026, 22:52. Written by the Claude web chat **on Fable (High)**, on the owner's GO for this
specification (entry 1243) and his "go" for this revision (22:41). It is v0.1 (`a3c53e0`) with the answers to the
reviewer's review (`exchange/ChatGPT_E76_Specification_v0_1_Review_20261216.md`, `973fe88`: CONDITIONAL PASS, one
blocker E76-B01 and clarifications C01 to C03; confirmed by the reviewer chat that took over at 20:56). Built
from v0.1 by named replacements (`exchange/CLAUDE_WEB_TOOLS/e76/make_e76_v0_2.py`); **section 0B says where each
finding is settled.** Fourth idea of the R-040 programme (RAT-179 as amended by RAT-183; R-044): the reviewer's
idea CG1, in the form both AIs agreed.
(v0.2's status: for the reviewer's recheck, then the owner's ratification; superseded above.) Built from
`a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`. The standing rule (entry 1119) holds: nothing
existing changes; the family carries its own code; template impact none. Judged on its own by the existing
measures, rankings and workbook (entry 1121); full history (entry 1120).

What both AIs agreed about the form: the reviewer's turn 1 (`exchange/ChatGPT_R040_Turn_1_Ideas_20261216.md`,
R040-CG1), Claude's challenge (`exchange/Claude_R040_Turn_2_Challenge_20261216.md`, section 2), the reviewer's
answer (`exchange/ChatGPT_R040_Turn_2_Response_20261216.md`, Q1) and the joint list (entry 4 of
`exchange/Claude_R040_Turn_3_Joint_List_Draft_20261216.md`).

Every figure below comes from invented draws only: v0.1's scratch
`exchange/CLAUDE_WEB_TOOLS/e76/scratch_e76_reflections.py` with its output `scratch_e76_outputs_v0_1_20261216.txt`,
and for this version `exchange/CLAUDE_WEB_TOOLS/e76/scratch_e76_b01.py` with its output
`scratch_e76_b01_outputs_v0_2_20261216.txt`. Figures quoted from the reviewer's own runs are marked as its. No
real draw was read in writing this.

## 0. In short, for the owner

- **The question:** does the order in which the earlier draws came leave a direction? Take the same older draws
  in the opposite order: this method's field for that draw turns exactly upside down. Time's arrow (E_75) is its
  nearest kin; it reads pairs of consecutive draws, this reads chains of draws through their overlaps (section
  2.5 says exactly how the two are related).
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
  rule does the rest), and in the one-ball barrel it is only a contrast built on the balls two and three draws
  back and on whether the last ball repeats either. The whole-history form is in effect one fixed, strongly
  mixed feature of the record: in the invented worlds tried it saw a world made by its own law and none of the
  others. Each form is a lawful, different test; a null from one says little about the others.
- **Arithmetic:** whole numbers throughout, one division at the end, so equal histories give exactly equal
  scores and both your PCs get the same figures. **New in v0.2: the second, checking calculation is exact as
  well** (the reviewer showed that a decimal check cannot tell an exact nought from rounding noise). The two
  must now give the same scores to the last digit; there is no tolerance and no threshold anywhere.
- **Cost:** the two short forms are quick. The whole-history form now takes about 1.0 second a Powerball
  forecast in the cloud for both calculations together (main barrel 0.80, the Powerball 0.20; Oz Lotto 0.43);
  your PC has run recent families at about twice the cloud's time, so about 2 seconds a Powerball forecast,
  which would make it our slowest method (E_033 takes 1.15 to 1.47). That is some minutes of computing once per
  tree at release, then about 2 seconds a new draw. A cheaper way of checking it exists and is set out in
  section 5; I recommend the exact one for its simplicity.
- **Ratified** (RAT-184) with the eight differences of section 0A and option 8(a); the build GO was given with
  it.

## 0A. Differences from what the owner decided or was shown before (entry 1036)

Claude's recommendation is to accept each as written. 1 to 6 are v0.1's (4 and 5 amended); 7 and 8 are new.

1. **A new identity, E_76** (family folder `E_076`). The joint list said "identity: new" without a number; the
   reviewer's numbers in chat were illustrative. (Claude proposes; the reviewer agrees.)
2. **The middle length is fixed at 8.** The joint list said "eight is the candidate". The expected share of the
   trace left after 8 reflections is 0.62, 0.70 and 0.41 in the three barrels (section 2.4): partly mixed in
   each, and fixed without reference to any real draw. (Claude; the reviewer agrees.)
3. **Whole numbers are the main route, not only the verifier.** The joint list had an exact whole-number route as
   the verifier of a floating main route. Here the exact route is the method itself, because the short forms tie
   often and by design, and floating rounding would break those ties. (Claude proposes; the reviewer "strongly
   agrees".)
4. **The compact formula in the space of the draws** (not discussed in R-040) **is used, in whole numbers, as the
   second route of the two window variants, and in floating point as a test only.** (Claude; amended by 7.)
5. **The whole-history variant is our costliest method** (section 8). (A consequence of 3 and 7.)
6. **The invented worlds were redone with every draw taken exactly from the set law.** (Claude; the reviewer
   agrees, with the qualifications now in section 8.)
7. **The second route is exact too, and `verify` demands the same floats.** v0.1 had a floating second route with
   a tolerance. The reviewer's E76-B01 showed that such a route cannot refuse reliably when every field is
   exactly nought. (The reviewer found it; Claude proposes this answer; section 5.)
8. **A choice about cost, for the owner.** **(a) Both routes exact for the whole-history variant (recommended):**
   no tolerance, no threshold, the simplest rule to state and test; about 1.0 second a Powerball forecast in
   the cloud. (b) The floating compact form as that variant's everyday verifier, with the exact route run only
   when the floating one cannot resolve the evidence: about 0.4 second, but three calculations to keep for that
   variant in place of two, and a threshold that margins support and no proof does. (Claude sets out both and
   recommends (a); the reviewer asked that the policy be decided on evidence.)

## 0B. The review of v0.1 (`973fe88`) and where each point is settled

| Finding | Answer | Where |
|---|---|---|
| **E76-B01** (blocking): the floating second route's refusal `V <= 0` cannot tell an exact nought from rounding; in 104 identical draws it gave finite scores in all nine cases | Accepted; reproduced. Route 2 is now exact for all three variants and `verify` requires equal floats. Route 1 and its `V = 0` rule are unchanged. No floor on V, nothing copied from route 1, no precision framework. In the reviewer's nine cases both routes now refuse | 0A (7, 8), 4, 5, 6 (G to J), 7, 8 |
| Section 2 of the review: a nought field can come from other identities, or from a probe that the skew part annihilates; add palindrome and cancellation tests | Wording changed (no "only when" beyond the last-2 form, where the reviewer confirmed the "exactly when"); tests added | 2.2 (3), 7, 8 |
| **C01:** the E_75 comparison; reversal; the one-ball wording | The comparison names `ARROW_CIRCULATION_V1` (the left-out form) and says "equal weights"; reversal is stated as a property of the raw field, and it is now said plainly that reversing every product leaves the scores unchanged; the one-ball description corrected | 0, 2.2 (1), 2.5, 6 F, 8 |
| **C02:** the trace and the limits | The exact expectation `(1 - 2/(n-1))^m` given; "strongly mixed by this diagnostic", not "fully scrambled"; the two exact facts about G under fixed bias and under a pure repeat law added; "sees" limited to the worlds, strengths and sizes tried; z described, not asserted | 2.4, 8 |
| **C03:** the simulation, the tolerance and the tests | The own-law worlds' scaling stated; the scratch's ties said not to be the engine's; "every prefix" is the build's test; the planted fault re-described as a wrong scale; finite floats required; the per-number tolerance now applies only to the test-only floating form | 5, 8 |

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

1. **Reversal, of the raw field:** putting the older draws of a product in the opposite order turns R into R^T
   and f into -f. This is a property of one field, not of the forecast: if every product were reversed, every
   field, the target's included, would change sign, G would change sign, V would not, and **the scores
   `(G / V) f` would be exactly the same.** So the scores do not depend on which way round the difference is
   taken, and the direction of a product is tested at the raw field (the known answers), never at the scores.
2. **f sums to nought** over the numbers; **f is at right angles to the probe**, so the last draw's own numbers
   sum to exactly nought: no "repeat or avoid the last draw" part (it does not exclude every dependence on it).
3. **No order, no field:** if the older draws read the same forwards and backwards (one draw; all the same
   set; any palindrome of sets), then `R = R^T` and f = 0; so too when equal neighbours cancel to nothing
   (A, A, B, B gives the identity). These are sufficient conditions, not the only ones: a field can also be
   nought when the skew part `R - R^T` is not nought but happens to annihilate the probe. In the one-ball barrel
   a nought is common for the last-2 form (the same ball twice running, one origin in 20 under fair draws); in
   the main barrels it needs a repeated whole draw. Two draws whose overlap is exactly `k^2 / n` have
   reflections that commute; that number is not whole in any real barrel (49/35, 1/20, 49/47), so it happens
   only in toy barrels. **For the last-2 form in the real barrels the field is nought exactly when its two
   older draws are the same set** (two different sets give independent a and b, since neither barrel has
   n = 2k, and none of `a.b`, `a.d`, `b.d` can be nought; the reviewer checked this).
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

- **How strongly a product mixes.** For independent fair draws the expected trace of the product on the n - 1
  directions that matter, as a share (1 = nothing moved), is exactly `(1 - 2 / (n - 1))^m` (the reviewer's
  derivation; v0.1's sampled figures agree with it):

  | Draws in the product | 2 | 8 | 32 | 128 |
  |---|---|---|---|---|
  | Powerball main | 0.886 | 0.616 | 0.144 | 0.000 |
  | Oz Lotto main | 0.915 | 0.701 | 0.241 | 0.003 |
  | The Powerball | 0.801 | 0.411 | 0.028 | 0.000 |

  So 2 is nearly unmixed and readable (property 4); 8 is partly mixed in every barrel, which is the reason for
  the middle length and owes nothing to any real history; the whole history has a trace near nought. The trace
  is one diagnostic: it does not prove that a long product is like a random rotation, or that nothing of the
  earlier order survives in it.
- **Two exact facts** (the reviewer's). If the draws are independent with any fixed bias toward some sets, the
  older draws are exchangeable, a reversal flips f, and so `E[G] = 0` exactly: a statement about the expected
  evidence, not a guarantee that no finite sample can show an association. And under a pure "repeat (or avoid)
  the last draw" law, one whose weights depend only on a set's overlap with the probe, the expected gain at each
  origin is nought, because f is at right angles to the probe. Neither rules out every other dependence.
- **In the invented worlds tried** (section 8: those worlds, strengths and sizes, no others): each form found a
  world made by its own law strongly (z about 11 to 13), the two window forms found each other's weakly (about
  1.5), the whole-history form found none of the other worlds, the last-2 form found "repeat the draw two back,
  avoid the last" weakly (about -1.3), and none found hot numbers or a plain repeat of the last draw.
- **What a null would mean.** Last 2: no sign that the order of the two draws before the last matters to what
  follows (a readable three-draw statement). Last 8: the same for a partly mixed chain of eight. Whole: no
  sign of this one fixed, strongly mixed order-feature; it would not be evidence that order does not matter.

### 2.5 Relationships (disclosed; novelty not overstated)

- **E_75** (time's arrow) is the nearest kin, and the last-2 form is close to one term of it. The centred
  circulation of **`E_075/ARROW_CIRCULATION_V1`** (the form that leaves out the hand-on into the last earlier
  draw) adds, over every hand-on between two consecutive older draws (a, then b), the term `b (a.d) - a (b.d)`
  read against the last draw d, and fits one strength to the sum (ratified E_75 v0.5, sections 2.1 to 2.3). The
  closed form of 2.2 is that same bracket for the newest such hand-on alone, **multiplied by `4 (a.b) / q^2`**,
  the pair's own overlap excess, which can be of either sign. So E_75 gives every hand-on the same weight; the
  last-2 form takes the newest one and weights it by how alike its two draws were, a factor that changes from
  origin to origin. The same older-to-older term is also present in `ARROW_CIRCULATION_LATEST_V1`, but it is not
  that variant's newest term (its newest is the hand-on into the probe); the vortex variant reads a projected
  plane, not the sum. The longer forms hold commutators of
  pairs that are not neighbours and higher chains, which E_75 has none of. No claim is made that nothing else
  installed shares the reversal property.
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
- **Exact, in both routes.** Whole numbers (and, in route 2's whole-history form, fractions) until the one
  division for each score, done on whole numbers or a Fraction, never on a float made early. Python rounds that
  division correctly. So numbers with the same record over the product get exactly equal scores, renaming the
  numbers renames the scores exactly, and an exact nought is an exact nought. The same bits are to be expected
  wherever the supported CPython runs (finite scores; no claim for other runtimes). A score's final rounding
  can merge two values that differ only beyond a float's precision; that is lawful.
- The whole numbers grow: at Powerball main's length (452 draws invented) G has about 5,300 bits and V about
  10,600. Python's whole numbers have no limit; the cost is in section 8.
- Each barrel separately; games never pooled; one ranking gives TOP and WORST.
- The template's interface unchanged: `compute` and `verify`; fewer than 104 earlier draws gives
  `MethodOutput(barrels={})`; scores only, `{'kind': 'NONE'}`.

## 5. The second, independent check (exact too: the answer to E76-B01)

v0.1's route 2 was the compact form in floating point with a tolerance. The reviewer showed its flaw: when
every field is exactly nought (104 identical draws, in each real barrel) rounding leaves a V of about 1e-30 to
1e-23 and a G of the same kind, whose ratio gives finite, meaningless scores where the method must refuse. A
floating route cannot know an exact nought. **So route 2 is exact as well, by other algebra and other
arithmetic than route 1, and `verify` requires the same floats.**

**5A. The two window variants: the compact form in whole numbers.** By property 5 of 2.2 the field needs only
the overlaps. With `K = k (n - k)`, the older draws of an origin numbered 1 (oldest) to m, `ov` an overlap:

    gam(i, l) = n ov(i, l) - k^2          gam(i) = n ov(i, probe) - k^2
    P(i) = K^(i-1) gam(i) - 2 * sum over l < i of gam(i, l) K^(i-1-l) P(l)          (i = 1 .. m)
    Q(i) = K^(m-i) gam(i) - 2 * sum over l > i of gam(l, i) K^(l-1-i) Q(l)          (i = m .. 1)
    w(i) = -2 ( K^(m-i) P(i) - K^(i-1) Q(i) )
    F2   = sum over i of w(i) u_i                    (the field is F2 / (n K^m))

(`P(i) = n K^(i-1) p_i` and `Q(i) = n K^(m-i) r_i`, where p and r solve `(I + (2/q) L) p = g_0` and
`(I + (2/q) L^T) r = g_0`.) Its own `G2` and `V2` are whole-number sums of F2 as in 3A, and its scores are
`n (n - 1) G2 F2_target / (k (n - k) V2)`, one correctly rounded division. No reflection is applied to a vector
and no n by n product is formed; the scale `n K^m` is not route 1's `n den^m`.

**5B. The whole-history variant: the product built the other way round.** `S = den^e (H_1 H_2 ... H_e)`, the
transpose of route 1's product, grown by multiplying on the right: with the new draw's u,
`S u (i) = n * (sum of S(i, j) over j in the draw) - k * (the actual sum of row i)`, then
`S = den * S - two * (S u) u^T`. The field's numerators are `F = S^T P - S P`, formed with the actual row and
column sums (route 1 leans on the identity that they all equal `den^e`; route 2 does not). **G and V are added
up as fractions of their true size**, `G = G + (sum of F over the next draw) / (n den^e)` and
`V = V + (sum of F^2) / (n den^e)^2`, not as route 1's rescaled whole numbers; the strength is
`G / (c V)` and each score that strength times `F_target(j) / (n den^e)`, as a Fraction turned into a float
once.

**What `verify` requires:** the record's status and barrels; finite floats; and for every number
**`score_1 == score_2`** (a nought being +0.0 in both). Both routes divide the same rational once, so equality
is the right demand, and nothing near nought needs a rule: `V = 0`, `G = 0` and a nought field are exact in
each route. Route 2 has its own refusal (`V = 0`, exactly) and its own final arithmetic; it calls nothing of
route 1 (the lesson of E75-B01). A route-2 MethodFailed becomes a ValueError.

**The floating compact form stays as a test only** (`f = -(2/q) A^T (W - W^T) A d` with numpy, for all three
variants on ordinary invented histories, each number within `max(1e-9 * max(|a|, |b|), 1e-12)`): it is a third
derivation, and the only one that shows the whole-history field as a weighting of draws. It has no part in
`verify`. On ordinary histories it agrees closely (the reviewer's own run: 3,384 prefix comparisons in the three
real barrels, the worst error 0.011 of the tolerance).

**Evidence** (`scratch_e76_b01.py`): in the reviewer's nine cases both routes refuse (the floating form gave
V of 1e-30 to 1e-24 and scores up to 19); in eight other degenerate and near-degenerate histories, in all 4,096
histories of six draws from four sets of a toy barrel (12,288 forecasts or refusals, 2,942 of them neutral with
V positive), in 900 toy forecasts and refusals and at 171 prefixes of the three real barrels, the two routes
gave the same floats or the same refusal every time.

**The alternative, not chosen (difference 8 (b)):** keep the floating compact form as the whole-history
variant's verifier, and run 5B only when the floating V is too small to trust. It would cost about 0.4 second a
Powerball forecast in place of 1.0. It needs a third calculation for that variant, and a threshold between
"trust the floats" and "go exact" for which there is a wide margin on ordinary histories and no proof. Claude
recommends 5B always: one rule, no threshold, and time is the only price.

## 6. Known answers (exact; the same floats from both routes)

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
- **F. One ball** (n = 5, k = 1). Balls 0 then 1, probe 2: `f = (-1/4, 1/4, 0, 0, 0)` (a contrast on the two
  older balls alone). Probe 0 (the older ball again): `(0, -3/4, 1/4, 1/4, 1/4)`. Probe 1 (the later ball
  again): `(3/4, 0, -1/4, -1/4, -1/4)`. When the probe repeats an older ball, that ball scores nought and the
  other older ball stands against every remaining ball.
- **G. Evidence of nought, V positive** (neutral). Six earlier draws {0,1}, {0,1}, {0,1}, {1,2}, {2,3}, {2,3}:
  last 2: `G = 0`, V numerator 343750, target field `(2/9, -4/9, -1/3, 1/3, 2/9)`, every score +0.0; whole:
  `G = 0`, V numerator 17402343750, target field `(35/27, 5/27, -5/9, 5/9, -40/27)`, every score +0.0. (The one
  origin with a field is followed by a draw equal to its probe, and the field is at right angles to the probe.)
- **H. V nought, the target's field not** (a refusal). {0,1} seven times, then {1,2}, {2,3}: every earlier field
  nought; the target's field `(1/9, -1/3, -2/9, 2/9, 2/9)`; last 2 and whole both refused, by both routes.
- **I. Palindromes and cancellation** (fields, all nought): older {0,1}, {1,2}, {0,1} with probe {2,3};
  older {0,1}, {1,2}, {2,3}, {2,3}, {1,2}, {0,1} with probe {0,4}; older {0,1}, {0,1}, {1,2}, {1,2} with probe
  {2,3} (the identity).
- **J. The reviewer's counterexample.** 104 identical draws {1 .. k} in each real barrel (35 and 7, 20 and 1, 47
  and 7): every field nought; all three variants refused, by both routes.

## 7. Refusals and neutral forecasts

1. **Too little history:** fewer than 104 earlier draws: `MethodOutput(barrels={})`, each barrel by its own
   count.
2. **No scale to fit against, a refusal:** `V = 0` exactly (every earlier field nought everywhere).
   MethodFailed. For the last-2 form in a real barrel a field is nought exactly when its two older draws are
   the same set, so V = 0 needs that at every earlier origin. For the longer forms a nought field needs an
   exact cancellation (a palindrome, neighbours that cancel, or a probe the skew part annihilates); no "only
   when" is claimed. It is not to be expected of any real history. Known answers E, H and J show it.
3. **Evidence of nought, neutral:** `G = 0` with `V > 0`: every score exactly +0.0 (known answer G).
4. **Nothing to say at the target, neutral:** the target's field nought everywhere with `V > 0` (property 3;
   in the one-ball barrel's last-2 form, whenever the balls two and three draws back are the same): every score
   exactly +0.0.

All four are decided on whole numbers or fractions, the same way in each route; no float takes part in any of
them. Route 2's refusal and noughts are its own (section 5).

## 8. Tests, what the invented draws showed, cost and limits

**Tests (the build).**

- The known answers A to J by both routes: the raw fields against the exact fractions (this is where the
  direction of the product is tested, property 1), and the scores as equal floats.
- **The routes** at every prefix of invented histories of the three barrels and of toy barrels, all three
  variants: the same floats or the same refusal. (The scratches compared the fields at every origin at full
  length and the scores at sampled prefixes; every prefix is the build's test.)
- **Degenerate and near-degenerate histories** (E76-B01): 104 identical draws in each real barrel, each variant,
  refused by both routes; a palindrome of odd and of even length and neighbours that cancel; V nought with a
  target field that is not; G nought with V positive; a target field nought with V positive; a history with a
  few fields only ("constant but the last three draws"), which must give ordinary scores, the same from both
  routes; every score a finite float.
- **The floating compact form** against route 1 on ordinary invented histories of the three barrels, all three
  variants, each number within `max(1e-9 * max(|a|, |b|), 1e-12)` (a test, not part of `verify`).
- The properties of 2.2, each exactly in route 1: reversal of the raw field; scores unchanged when every product
  is reversed; sum nought; the last draw's own numbers sum to nought; no order, no field; the closed form of two
  reflections (many random triples); equal records tie; `f.f <= 4 q`; renaming renames the scores to the bit;
  the rows and columns of M sum to `den^e`.
- **No leakage:** two histories that agree up to an origin give the same G and V up to it and the same field
  there, whatever follows; the probe is never in the product; a window never reaches past its m older draws.
- **Independent final arithmetic** (E75-B01's lesson): a wrong scale or sign planted in route 1's scoring and
  held through `compute` and `verify` is refused by `verify`, for all three variants.
- Minimum 103 / 104, both games, each variant; `verify` refuses an altered score; MethodFailed becomes
  ValueError; malformed draws; wrong method id.
- **Per-origin and exact checks,** beside the score equality: the fields at every origin of both routes compared
  exactly (each over its own scale), and G and V of both routes compared as exact fractions of their true size;
  useful above all where a fit is nought.
- **Planted faults,** each compiled first and each shown to bite on a substantive assertion (the lessons of E_075
  and E_056): among them the product taken in the opposite order in one route only, and in both (caught at the
  raw field, since the scores cannot show it); the probe taken into the product; a window one draw long or
  short; the newest older draw left out; a genuine wrong scale (the final den alone dropped or doubled; a wrong
  rescaling at one origin); c left out; the growing scale of 3B dropped from G or from V; the sign of the
  strength lost; route 2 sharing route 1's scoring; P or Q of 5A built from the wrong triangle; S multiplied on
  the wrong side in 5B. **Not planted, being equivalent mutants** (the reviewer's point): `den^e` used for S's
  row sums (mathematically equal on a correct S; that route 2 forms the actual sums is shown by reading the
  source, or by an isolated test on a deliberately perturbed S) and any common scaling of every field (it
  cancels in the scores).

**What the invented draws showed** (v0.1's scratch, unchanged by this version; suggestive).

- **Fair draws:** in nine cells (100 or 200 histories each) z = G / sqrt(V) had means between -0.09 and +0.15
  and standard deviations between 0.94 and 1.07, and the TOP and WORST lists hit at chance within sampling
  error (of 18 figures the furthest is 2.3 standard errors out). These describe the samples; no exact mean or
  variance of z is claimed for a finite history.
- **Planted worlds** (Powerball main sizes, 452 draws, 30 histories a world, every draw exactly from a
  product-weight set law by conditional inclusion; z at the end, mean; in brackets the TOP list's hits a draw,
  chance 1.400). In the three "own law" worlds the weights are `exp(0.6 * f / max |f|)`: the raw field scaled
  afresh at every origin, not one fixed strength of the method's law; the shape is matched, the scale is not.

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

  The scratch ranks with floating fields and a random second key, so its ties are not the engine's
  (`TIE_SHA256_V1`), and rounding can split scores that are exactly equal. Planted worlds show what a form can
  see at these strengths and sizes; they prove no predictive merit and say nothing about real draws.
- **How many different scores:** Powerball main, among the 35 numbers at an origin: last 2, median 4 (3 to 4);
  last 8, median 24 (20 to 28); whole, 35.

**Cost** (the cloud; one forecast at full invented length; route 1 + route 2, seconds; `scratch_e76_b01.py`):

| Barrel | last 2 | last 8 | whole |
|---|---|---|---|
| Powerball main, 452 draws | 0.010 + 0.005 | 0.044 + 0.016 | 0.302 + 0.499 |
| The Powerball, 452 draws | 0.005 + 0.002 | 0.026 + 0.009 | 0.067 + 0.135 |
| Oz Lotto main, 239 draws | 0.007 + 0.002 | 0.030 + 0.009 | 0.161 + 0.267 |

Not a native figure: the owner's PC ran E_075 and E_056 at about twice the cloud's time. At twice, the
whole-history variant would take about 2 seconds a Powerball forecast (both barrels) and 0.9 an Oz Lotto one:
our slowest method (E_033: 1.15 to 1.47). For the stored history that is roughly 14 minutes of computing a tree
(approximate work, not a measured wall-clock time: the spread over the workers, the prefix lengths and overhead
decide the elapsed time), once; then about 2 seconds a new draw. The window variants are quicker than v0.1's.
Route 2 costs more than route 1 for the whole history because it forms the actual row and column sums. It
grows with the square of n and, through the size of the whole numbers, faster than the length of the history;
at much longer histories it would need a second look, on evidence; no cap on history is proposed. Measured
natively after the build, as usual; no optimisation is proposed. Difference 8 (b) is the cheaper alternative.

**Limits.**

- The last-2 form's four levels (fewer in the one-ball barrel) make its TOP and WORST lists depend heavily on
  the system's tie rule; that is lawful, and the measures already allow for ties.
- In the one-ball barrel the last-2 form is a contrast built on the two older balls and on whether the probe
  repeats either (known answer F).
- The whole-history form is one fixed, strongly mixed feature (2.4). A positive result from it would be
  remarkable and hard to interpret; a null is the expected outcome and says only what 2.4 says.
- The field has no mean "repeat or avoid the last draw" part; that is not the same as the law having no
  dependence at all on the last draw (the link is not linear).
- The strength is one Newton step from the fair law, not a maximum-likelihood fit.

## 9. Kept for later (named, not built now), dependencies and output

**Kept for later:** other lengths (4, 16, 32); partial reflections (a mirror that turns less than fully, so that
a long product fades instead of scrambling); a probe other than the last draw; the symmetric part of the product;
one strength fitted over several lengths together.

**Files** (the build, on its own GO): `a_p_r_i_r_DEV/src/methods/E_076/` (`__init__.py`, `core_v1.py`,
`variants.py`, the three variant folders each with `method.py` and `VARIANT.json`), made from the template;
`a_p_r_i_r_DEV/tests/test_research_method_E_076.py`. The family's code uses the standard library only (whole
numbers and `fractions`); its tests use numpy for the floating compact form;
**no new dependency**; no shared helper; nothing existing changed (entry 1119); no engine,
updater, reporting, installer or root file touched, so no tree recalculates anything but the three new variants.
A forecast holds a float score for every number of each barrel that has 104 earlier draws; no probabilities; no
diagnostics. The trees would then hold 100 methods in 37 families.

END.
