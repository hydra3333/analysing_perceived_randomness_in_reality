# Method specification v0.1: E_77 - Mobius Memory (does a number keep a rhythm in which events act on one another?)

Version v0.1, 17 December 2026, 14:35. Written by the Claude web chat **on Fable (High)**, on the owner's GO (14:22,
"go now for idea 5, Mobius memory please"; decision log entry 1260). Fifth idea of the R-040 programme (RAT-179 as
amended by RAT-183; `exchange/OWNER_REMINDERS.md`, R-044): the idea that came from the owner's Smith chart question
(R-045), in the form both AIs recommended and the owner adopted.
**Status: for the reviewer's review, then the owner's ratification. It authorises no code.** Built from
`a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`. The standing rule (entry 1119) holds: nothing
existing changes; the family carries its own code; template impact none. Judged on its own by the existing
measures, rankings and workbook (entry 1121); full history (entry 1120).

What was decided: the joint recommendation v0.2 (`exchange/Smith_Chart_Joint_Recommendation_v0_2_20261216.md`,
`6f2ca5a`; RAT-183, entry 1243: A(i), B(i), C). Behind it: the reviewer's turn 1 (`95dea49`), Claude's turn 2
(`f72e194`), the reviewer's turn 3 (`8c1e935`) and its confirmation (`d210017`). This paper settles what the
recommendation left for the specification: the identity, the minimum history, the exact indexing, the arithmetic
and the two routes, the rule for a fit that cannot be made, the behaviour at the rim of the disk.

Every figure below comes from invented draws only, by scripts committed with their printed output (the standing
rule of entry 1257): `exchange/CLAUDE_WEB_TOOLS/e77/scratch_e77_mobius.py` and
`scratch_e77_outputs_v0_1_20261217.txt`; the fading figures of section 2.4 from
`exchange/CLAUDE_WEB_TOOLS/smith/check_mobius_memories_26_52.py` and its output. No real draw was read.

## 0. In short, for the owner

- **The question** (yours, from the Smith chart): does a number keep a rhythm at its own return period in which
  events act on one another? An appearance that falls in step with the rhythm builds it; one out of step turns it.
- **How.** Every number carries a point inside a disk, starting at the centre. After each draw the point is
  turned by a fixed angle (one full turn for every average wait of a number: 5 draws in Powerball's main barrel,
  6.7 in Oz Lotto's, 20 for the Powerball), then moved by the chart's own kind of move, one way if the number
  was drawn and the other way if not. Where a point stands depends on the order of the number's appearances, not
  only on how many there were. The forecast reads each point's two coordinates and fits two strengths to the
  earlier draws: in effect it learns at what point of the rhythm a number tends to come out, and how strongly.
  TOP and WORST come from the one ranking.
- **Three variants,** as you adopted: memory scales of 26 and 52 draws, and the plain "no interaction" control
  at 52 (a fading wave of the same rhythm, read and fitted the same way).
- **What the invented draws showed** (section 8; suggestive only): on fair draws all three behave as chance. Each
  finds a world made by its own law. **The three overlap a good deal:** the control already holds about half of
  what the two Mobius forms read, and each sees the others' worlds at half to three-quarters of the strength. So
  this is one question asked three related ways, and the interesting result would be a difference between the
  Mobius forms and the control, not three separate findings.
- **Unlike reflection memory, this family does respond to "repeat or avoid the last draw"** (weakly: a number
  just drawn has just been moved). That is part of what a rhythm is, and it is disclosed, not removed.
- **Arithmetic:** ordinary floating point in both calculations, with the usual tolerance between them. E_76's
  exactness is not available here (the settings are irrational numbers) and its defect cannot arise in the same
  way: nothing in this method is decided by an exact nought. Section 5 says why, with the evidence.
- **Cost:** trivial: about 0.01 second a forecast in the cloud for either calculation.
- **For you to decide, after the reviewer's review:** ratification, with the seven differences of section 0A. The
  build needs its own GO. The trees would then hold 103 methods in 38 families.

## 0A. Differences from what the owner decided or was shown before (entry 1036)

Claude's recommendation is to accept each as written.

1. **A new identity, E_77** (family folder `E_077`), with variants `MOBIUS_MEMORY26_V1`, `MOBIUS_MEMORY52_V1` and
   `LINEAR_MEMORY52_V1`. RAT-183 assigned no number; numbers used in chat were illustrative. (Claude proposes.)
2. **The minimum is 104 earlier draws** for every variant, as for the programme's other families. The
   recommendation left it "to be fixed at specification". (Claude.)
3. **Both routes are floating point, compared within a tolerance; they are not exact as E_76's are.** The
   rotation and the moves are irrational numbers. (Claude; section 5 gives the reasoning the reviewer asked for.)
4. **A fit that cannot be made is refused by E_040's ratified rule** (the 2 by 2 V must have
   `trace > 1e-12` and `det > 1e-9 (trace / 2)^2`); the recommendation said "refused or neutral by a stated rule".
   In every history tried, the degenerate ones included, V was at least seven orders of magnitude clear of it.
   (Claude.)
5. **No rule is needed at the rim of the disk.** The recommendation promised "an explicit, rounding-aware rule".
   The rule proposed is: the point is carried as computed, never clipped, reset or shrunk; the forecast does not
   read its distance from the centre; rounding put a point at most 5e-13 outside the disk in 3,000 invented draws,
   and that does not grow (section 4). A test holds it. (Claude.)
6. **The sums over the numbers are exactly rounded sums** (`math.fsum`) in the first route, so that renaming the
   numbers renames the scores to the last bit. A small point of determinism, not discussed before. (Claude.)
7. **Disclosed findings that qualify the recommendation's account:** the family responds weakly to a plain
   repeat or avoidance of the last draw; the scores do not depend on which way the point is turned; and the
   control holds about half of each Mobius readout (section 2.4). None changes what was adopted. (Claude.)

## 1. Identity

| Family | Variant | The memory | Arithmetic | Needs |
|---|---|---|---|---|
| E_077 | `MOBIUS_MEMORY26_V1` | Mobius moves, nominal scale m = 26 draws | float64 | 104 |
| E_077 | `MOBIUS_MEMORY52_V1` | Mobius moves, nominal scale m = 52 draws | float64 | 104 |
| E_077 | `LINEAR_MEMORY52_V1` | the control: a fading linear wave, m = 52 (rho = 51/52) | float64 | 104 |

Games POWERBALL and OZLOTTO; every barrel; view UNORDERED_SET, no dates. Scores only, higher is better; no
probability. Each barrel on its own; nothing is read across barrels or games; every number's point depends on
that number's own drawn / not-drawn history only. No arithmetic on the numbers' labels is used.

## 2. The question and the idea

### 2.1 The state, the moves and the readout

A barrel has n numbers, k drawn each time; `p = k / n`. One rotation serves all three variants:

    theta = 2 pi p                R = cos(theta) + i sin(theta)          (one turn every 1/p draws)

**Mobius variants** (m = 26 or 52). `eta = 1 / sqrt(m p (1 - p))`; the two boosts are
`a_drawn = tanh(eta (1 - p))` and `a_missed = tanh(-eta p)`. Every number j carries a complex state `z_j`,
starting at 0. After a draw is known, with `a_j` the boost that fits what happened to j:

    w_j = R z_j                   z_j  <-  (w_j + a_j) / (1 + a_j w_j)

**The control** (m = 52). `rho = 1 - 1/52`; `d_j = 1 - p` if j was drawn and `-p` if not; state `l_j`, from 0:

    w_j = R l_j                   l_j  <-  rho w_j + d_j

**The readout,** for both: the state as the next draw meets it, `w_j = R z_j` (or `R l_j`), its two coordinates
each centred over the barrel:

    x_j = Re w_j - mean of Re w             y_j = Im w_j - mean of Im w

The settings (the scratch's first section):

| Barrel | Period | Mobius 26: eta, a_drawn, a_missed | Mobius 52: eta, a_drawn, a_missed |
|---|---|---|---|
| Powerball main (35, 7) | 5 draws | 0.4903, +0.3733, -0.0977 | 0.3467, +0.2705, -0.0692 |
| The Powerball (20, 1) | 20 draws | 0.8998, +0.6936, -0.0450 | 0.6363, +0.5402, -0.0318 |
| Oz Lotto main (47, 7) | 6.71 draws | 0.5508, +0.4372, -0.0819 | 0.3895, +0.3199, -0.0579 |

### 2.2 Properties (each a test)

1. **Inside the disk.** In exact arithmetic `1 - |z'|^2 = (1 - a^2)(1 - |w|^2) / |1 + a w|^2 > 0`: a state never
   leaves the open disk. (Checked to 5.8e-16.) The denominator is safe: `|1 + a w| >= 1 - |a|`, at least 0.30 here.
2. **Order matters, through interaction.** Two histories with the same counts end at different states (the
   reviewer's toy, known answers A and B), where the unfaded linear wave ends at the same state, `-1/2 - i/2`,
   after both (the Smith chart scratch's first section).
3. **No rotation, a count.** With R = 1 the state is `tanh(eta * sum of d)` exactly: counting, in odds. (Checked
   to 1.1e-14.) The rotation is what makes it more than a count.
4. **Weak moves, the unfaded wave.** As eta goes to nought, `w / eta` tends to the control's readout with
   rho = 1 (the difference falls as eta squared: 8.4, 0.28, 0.0028 at m = 26, 5,200, 520,000). At the strengths
   used here the two are far apart: the interaction is not a small correction.
5. **The sense of rotation cannot be seen in the scores.** Turning the other way (R replaced by its conjugate)
   conjugates every state, so x is unchanged and y changes sign; the fitted strength for y changes sign with it;
   **every score is exactly the same** (checked: differences of exactly nought). So the sense of rotation is
   tested at the raw state (known answers A to C), never at the scores.
6. **Renaming the numbers renames the scores, to the bit** (difference 6).
7. **Fading is typical, not guaranteed.** A common run of the same moves keeps two states' hyperbolic distance
   exactly; it is their Euclidean distance, which the readout sees, that typically shrinks. A single move can
   stretch it. There is no hard horizon. (The reviewer's qualification, kept.)
8. **What kind of move each is** (the scratch's settings). In both main barrels a number drawn every time, or
   never, circles an interior point for ever (the maps are elliptic); in the Powerball barrel a ball drawn every
   time runs to the rim (hyperbolic). The drift to the rim under ordinary histories comes from the mixing of
   the two kinds of event, not from either alone.

### 2.3 The law and what is fitted

As E_040's clocks: at each earlier origin t the features `f_t(j) = (x_j, y_j)` are formed from the draws before
`D_t` only;

    G = sum over origins of (the sum of f_t(j) over j in D_t)                         (two numbers)
    V = c * sum over origins of (the sum over all j of f_t(j) f_t(j)^T)               (2 by 2)
    c = k (n - k) / (n (n - 1))          beta = V^-1 G          score(j) = beta . f_target(j)

One Newton step from the fair law, for the set law `P(S) proportional to exp(sum over j in S of beta . f(j))`.
Under fair draws each origin's part of G has mean nought and covariance equal to its part of V, given the draws
before it. Two numbers are fitted, of either sign: together they are a strength and a phase (the point of the
rhythm at which a number tends to be drawn). Nothing else is fitted or chosen: the rotation comes from the game,
and the two memory scales and the control were fixed by RAT-183 before any real draw was used. No grid.

### 2.4 What the forms can see, and how much they share (invented draws; section 8 for the tables)

- **Fair draws:** `Q = G^T V^-1 G` behaved as chi-square on 2 (means 1.81 to 2.11 over nine cells); the lists hit
  at chance.
- **Planted worlds** (Powerball main sizes): each variant found a world made by its own law most strongly; the two
  Mobius forms found each other's with a Q of 69% and 75% of the own-law variant's, and the control found theirs
  at 53% and 65%; the Mobius forms found the control's world at 58% and 70%. All three found "repeat the last
  draw" weakly (Q about 7 to 10 against 2) and "avoid" more weakly; none found fixed hot numbers.
- **How much the control already holds:** a straight-line fit on the control's two readouts fixes 46% to 51% of
  the variance of a Mobius 26 readout and 55% to 60% of a Mobius 52 readout, in all three barrels; Mobius 52's two
  readouts fix 56% to 66% of Mobius 26's. So about half of each Mobius form is the plain rhythm, and half is not.
- **Fading** (the committed check of entry 1244): at the end of invented histories the barrier
  `-log(1 - |z|^2)` stood near its nominal `T / m` (17.2 and 8.8 for Powerball main at m = 26 and 52); two
  histories agreeing in their last m, 2m and 4m draws ended a median 0.5 to 0.6, 0.2 and 0.02 to 0.05 apart.
- **What a null would mean:** no sign, at these two scales, that a number's rhythm at its return period carries
  interacting events; with a null from the control as well, no sign of that rhythm at all. It would not speak
  for other rhythms. **What a difference would mean:** a Mobius form doing better than the control is evidence
  about this particular interacting form against this particular fading form; it is informative, not an isolated
  test of cause (the two differ in their decay law as well as in the interaction).

### 2.5 Relationships (disclosed; novelty not overstated)

- **E_33** (each number's own rhythm): fits an unfaded wave at the best step of a grid, per number. Here one
  rhythm, fixed by the game, the same for every number; the control is a fading wave of that rhythm.
- **E_040** (pulse-coupled clocks): a phase on a circle, reset toward the top when drawn; its middle period is
  this rhythm; the same two-strength fit. On the rim a Mobius state is such a clock, with
  `tan(phi'/2) = tan(phi/2) (1 - a) / (1 + a)`; inside the disk it also has a strength.
- **E_9** (exponentially decayed rates) is the control with no rotation. **E_41** (context tree): at strong
  moves a Mobius state is nearly fixed by a number's last dozen draws. **E_58, E_59** (latent waves) fit a shared
  rhythm; this fixes it.
- **E_52** (reservoir computing; catalogued) is wider; this is one fixed construction with no random or trained
  weights.
- **Reflection memory (E_76)** is the companion of the other kind: a common run of reflections keeps Euclidean
  distance, a common run of these maps keeps hyperbolic distance.
- Not claimed: any impedance, wave or reflection in a draw machine; that a fitted strength shows physical cause;
  that the three variants are three independent tests.

## 3. The calculation (one barrel, one target)

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, `T >= 104`, k numbers each from `low .. high`,
`n = high - low + 1`, `n >= 2`, `1 <= k < n`; the variant (its kind and its m).

1. `p = k / n`; `theta = 2 pi p`; `R = complex(cos(theta), sin(theta))`; `c = k (n - k) / (n (n - 1))`.
   Mobius: `eta = 1 / sqrt(m p (1 - p))`, `a_drawn = tanh(eta (1 - p))`, `a_missed = tanh(-eta p)`.
   Control: `rho = 1 - 1/m`, `d_drawn = 1 - p`, `d_missed = -p`.
2. Every state 0; `G_x = G_y = S_xx = S_xy = S_yy = 0`.
3. For each origin `t = 1 .. T + 1` (origin t forecasts `D_t`; the target is `T + 1`):
   1. the readout `w_j = R * state_j`, every j;
   2. `x_j = Re w_j - (the sum of Re w) / n` and `y_j = Im w_j - (the sum of Im w) / n`;
   3. if `t = T + 1`, these are the target's features: stop;
   4. `G_x += ` the sum of `x_j` over j in `D_t`; `G_y` likewise; `S_xx += ` the sum of `x_j^2` over all j;
      `S_xy += ` the sum of `x_j y_j`; `S_yy += ` the sum of `y_j^2`;
   5. take `D_t` in: Mobius `state_j = (w_j + a_j) / (1 + a_j w_j)`; control `state_j = rho w_j + d_j`.
4. `V_xx = c S_xx`, `V_xy = c S_xy`, `V_yy = c S_yy`; `trace = V_xx + V_yy`; `det = V_xx V_yy - V_xy^2`.
5. If any of the five sums is not finite, MethodFailed. If not (`trace > 1e-12` and
   `det > 1e-9 (trace / 2)^2`), MethodFailed (section 7).
6. `beta_x = (V_yy G_x - V_xy G_y) / det`, `beta_y = (V_xx G_y - V_xy G_x) / det`;
   `score(j) = beta_x x_j + beta_y y_j`, a nought as +0.0; a score that is not finite is MethodFailed.

In the first route every sum over the numbers (the two means, the five sums of step 3.4) is an exactly rounded
sum (`math.fsum`); the sums over origins are ordinary additions, oldest first. (Origin 1 has every state at the
centre, so its features are nought and it adds nothing.)

## 4. Earlier draws only, determinism, and the rim

- Only draws before the target are read; everything is built again from the first draw at every target;
  nothing is kept between calls. At every earlier origin the features use only draws before that origin's own
  draw: a draw is scored against the readout first, and only then taken into the states (step 3.4 before 3.5).
- No randomness, no seed, no dates, no clock of the PC. No grid and nothing chosen from the data but beta.
- **Floating point,** float64 throughout: `cos`, `sin`, `tanh` and `sqrt` from the standard library, complex
  multiplication and division, the fit by the closed form of step 6. As for the other floating families (E_040
  among them), the same figures are expected on the owner's two PCs under the same Python; no claim is made for
  other runtimes. Numbers with the same history get exactly the same score (the same operations on the same
  values); renaming the numbers renames the scores exactly (difference 6).
- **The rim.** Nothing is clipped, reset or shrunk. In exact arithmetic a state is strictly inside the disk;
  rounding can leave its modulus a hair above 1. That is harmless: the move is defined and well conditioned
  there (`|1 + a w| >= 1 - |a| |w|`), the readout does not use the modulus, and an excursion does not grow,
  because the same factor that drives a state to the rim from inside draws it back from outside. In 3,000
  invented draws (far past the real lengths: a state's distance from the rim is then far below a double's
  resolution) the largest modulus was 1 + 5.0e-13 in the first route and 1 + 4.1e-13 in the second, and the
  routes still agreed to within 0.0007 of the tolerance. The barrier `-log(1 - |z|^2)` is not computed and not read.
- Each barrel separately; games never pooled; one ranking gives TOP and WORST.
- The template's interface unchanged: `compute` and `verify`; fewer than 104 earlier draws gives
  `MethodOutput(barrels={})`; scores only, `{'kind': 'NONE'}`.

## 5. The second, independent check (and why floating point is sound here)

**Why not exact, as E_76.** E_76's two routes are exact because its arithmetic is rational and because its
refusal and its neutral forecasts are decided by exact noughts, which its first, floating second route could
not see (E76-B01). Here the rotation and the boosts are irrational, so no exact route exists. What matters is
whether anything in this method is decided by an exact nought:

- **A neutral forecast is not a defined outcome.** With G near nought the scores are near nought in both routes,
  and the tolerance has an absolute floor for exactly that.
- **The one refusal is a wide-margin rule,** not an exact test: V is refused when its shape
  `det / (trace / 2)^2` is at or below 1e-9. Rounding moves that shape by about 1e-15, so the two routes can
  disagree about it only if it lies within about one part in a million of the floor itself. In every history
  tried it was far above: 0.996 to 1.000 on fair histories of the three barrels; 0.02 to 1.0 in 27 degenerate
  cases (a constant history, an alternating one, a constant one with a changed ending, each barrel and
  variant); at least 0.28 in all 12,288 forecasts of a toy barrel's 4,096 six-draw histories. **No history of
  three or more draws was refused by either route**; histories of one and of two draws (V of rank nought and
  one) were refused by both routes in every barrel and variant, and three draws were scored by both. The
  reviewer's counterexample for E_76 (104 identical draws) is an ordinary forecast here: the two groups of
  numbers follow different orbits, the features turn from origin to origin, and V is well conditioned.
- If the routes ever did disagree at the floor, `verify` would refuse the record (a route-2 MethodFailed becomes
  a ValueError): the safe direction.

**Route 2 (`verify`),** float64 with numpy, by other algebra and its own fit:

- **Mobius: the ordered matrix product.** A state is `z = P_01 / P_11`, where `P` is the product, newest on the
  left, of the matrices `[[R, a], [a R, 1]]` of the draws taken in (`P` starts as the identity). After each
  multiplication the four entries are divided by `|P_11|`, which changes no ratio and stops them growing. No
  state is ever fed back through the scalar move.
- **The control: the closed form.** `l_j` after t draws is the sum over the earlier draws s of
  `(rho R)^(t-1-s) d_j(s)`: one convolution of the number's d with the kernel `(rho R)^lag`.
- **Its own fit:** the whole table of features; G and V by array sums (ordinary summation, not `fsum`); its own
  finiteness check; its own `trace` and `det`; beta by `numpy.linalg.solve`; scores by a matrix product.

It shares with route 1 only the input checks and the setting of the variant (theta, eta, the boosts, rho: the
definition). `verify` requires: the record's status and barrels; one finite float a number; and for every number
`|score_1 - score_2| <= max(1e-9 * max(|score_1|, |score_2|), 1e-12)`. On invented histories the worst
difference was 0.0011 of that tolerance over every prefix from 2 to 130 draws of the three barrels, and 0.0007
at 3,000 draws. The rescaling avoids overflow; it does not cure every conditioning problem, and none is claimed
cured: the evidence is the measured agreement, and bit equality is not demanded.

## 6. Known answers

Exact Gaussian rationals (the scratch's `exact`), with a quarter turn (R = i) so that everything is rational; the
core takes the rotation and the two values as arguments so that these can be tested. Both floating routes gave
the exact scores to within 4.7e-16.

- **A and B. The reviewer's toy** (one number; boosts 2/5 drawn, -1/10 not). History A (drawn, then four misses,
  drawn, two misses): `z = (-384156051349940 - 284699115304560 i) / 728869537515041`. History B (miss, drawn,
  two misses, drawn, three misses): `z = (-280127228509940 - 438114999904560 i) / 767518038315041`. The same
  counts, different states.
- **C. A whole forecast,** toy barrel n = 5, k 2 (numbers 0 to 4; `c = 3/10`), three earlier draws
  {0,1}, {1,2}, {2,3} (the public minimum set aside):
  - **Mobius, boosts 1/2 and -1/4:** the readout at the target
    `3/13 - 17/26 i`, `-75/164 - 101/164 i`, `-51/164 + 115/164 i`, `51/325 + 439/650 i`, `255/916 - 17/458 i`;
    `G = (686184/1419925, 1696587/5679700)`;
    `V = (287529400404/2016187005625, -50586512202/2016187005625, 14654539841841/32258992090000)` (xx, xy, yy);
    `beta = (8189783720/2314348929, 45405028420/53230025367)`; scores
    `691575188020072/2165699068739973`, `-4511565971108303/2165699068739973`,
    `-318988918669981/721899689579991`, `860389744065784/721899689579991`,
    `2195788306900822/2165699068739973` (0.31933115639304305, -2.0831915367323774, -0.44187429815293616,
    1.1918411331723497, 1.0138935453199207).
  - **The control, d = 3/5 and -2/5, rho = 3/4:** the readout `3/10 - 59/80 i`, `-9/20 - 59/80 i`,
    `-9/20 + 33/40 i`, `3/10 + 33/40 i`, `3/10 - 7/40 i`; `G = (3/5, 2/5)`; `V = (81/400, -9/200, 18/25)`;
    `beta = (2000/639, 160/213)`; scores `82/213, -418/213, -56/71, 332/213, 172/213`.
- **D. Eight earlier draws** {0,1}, {1,2}, {2,3}, {0,4}, {1,3}, {0,2}, {3,4}, {1,4}, the same settings (the
  exact values, rounded; the Mobius fractions are too long to print): Mobius scores 0.14036563311258465,
  -0.03766286399769759, 1.1076962386532891, -0.11699247205126512, -1.0934065357169112 with beta
  (1.0807309957627014, -0.9351313851165575); the control's scores `85715292843924433/92215296415983144`,
  `27038483544653953/92215296415983144`, `45869245947969029/46107648207991572`,
  `-3944986625938417/15369216069330524`, `-30137058088147657/15369216069330524` with
  `G = (9369/5120, -74569/20480)`.
- **E. The limits and identities of 2.2:** no rotation gives `tanh(eta * sum of d)`; the disk identity; the
  conjugate rotation gives the same scores exactly; the weak limit; renaming.

## 7. Refusals

1. **Too little history:** fewer than 104 earlier draws: `MethodOutput(barrels={})`, each barrel by its own
   count.
2. **A fit that cannot be made:** the rule of step 5 on V. MethodFailed. It would need the features of every
   earlier origin to lie along one line of the plane (or to vanish); with a rotation that is not a half turn
   and 103 or more origins that is not to be expected, and it did not happen in any history tried (section 5).
   No "only when" is claimed.
3. **A value that is not finite** (a sum or a score): MethodFailed. It cannot arise from valid draws short of a
   fault; it is the usual guard.

There is no neutral forecast defined by rule: evidence near nought gives scores near nought. Route 2 applies the
same rules to its own figures.

## 8. Tests, what the invented draws showed, cost and limits

**Tests (the build).**

- The known answers A to D by both routes (the exact values as fractions in the test, compared as floats within
  1e-12), and E's limits and identities.
- **The routes** at every prefix of invented histories of the three barrels and of toy barrels, all three
  variants, within the tolerance; the raw readouts of the two routes at every origin, and their G and V, compared
  as well as the scores; long histories (3,000 draws) for the rim, with the largest modulus held below
  `1 + 1e-9`.
- **Degenerate and extreme histories:** a constant history, an alternating one, a constant one with a changed
  ending, in each real barrel, each variant: ordinary finite scores from both routes within the tolerance; the
  shape of V reported. The refusal itself shown on histories of one and of two draws (refused by both routes)
  against three (scored by both), and on a contrived V at the floor (a unit test of the rule).
- The properties of 2.2: the disk identity; the count limit; the weak limit; the sense of rotation (states
  conjugated, scores exactly equal); renaming to the bit; equal histories give equal scores.
- **No leakage:** two histories that agree up to an origin give the same readouts, G and V up to it, whatever
  follows; a draw is scored before it is taken into the states.
- **Independent final arithmetic** (E75-B01's lesson): a wrong scale or sign planted in route 1's fit and held
  through `compute` and `verify` is refused by `verify`, for all three variants.
- Minimum 103 / 104, both games, each variant; `verify` refuses an altered score; MethodFailed becomes
  ValueError; malformed draws; wrong method id; the template's interface check.
- **Planted faults,** each compiled first, each shown to bite on a substantive assertion, each named for what it
  changes (E76-C04's lesson): among them the draw taken into the states before it is scored; the boosts
  swapped; `eta` without `p (1 - p)`; the rotation applied after the move; half the rotation; the control
  without its rotation or with rho = 1; the readout not centred; c left out; G scored on the last draw; the
  fit's off-diagonal sign; the V rule removed; the tolerance widened; route 2 sharing route 1's fit; the matrix
  multiplied on the wrong side; the kernel one lag late. **Not planted, being equivalent mutants:** the rotation
  reversed in one route or in both (the scores cannot show it, 2.2 item 5: the raw-state known answers pin it)
  and the rescaling of P changed or removed (no ratio changes at these lengths).

**What the invented draws showed** (the scratch; suggestive).

- **Fair draws** (200 histories a cell; Q against chi-square on 2, whose mean is 2 and 5% point 5.99):

  | Barrel | Mobius 26 | Mobius 52 | linear 52 |
  |---|---|---|---|
  | Powerball main: Q mean, share above 5.99 | 2.11, 0.055 | 2.02, 0.060 | 2.06, 0.060 |
  | The Powerball | 2.02, 0.050 | 1.81, 0.030 | 1.84, 0.040 |
  | Oz Lotto main | 1.84, 0.020 | 2.00, 0.050 | 2.00, 0.030 |

  TOP and WORST lists hit at chance within sampling error in all nine cells (the furthest, Oz Lotto's Mobius 52
  WORST list, 2 standard errors out). These describe the samples; no exact law of Q is claimed.
- **Planted worlds** (Powerball main sizes, 452 draws, 30 histories a world; every draw exactly from a
  product-weight set law of one fixed strength, by conditional inclusion; Q at the end, mean; in brackets the TOP
  list's hits a draw, chance 1.400). The three "own" worlds use the in-phase readout of that variant as the
  field, with strength 0.18 (Mobius) and 0.04 (control):

  | World | Mobius 26 | Mobius 52 | linear 52 |
  |---|---|---|---|
  | fair | 2.3 (1.405) | 1.6 (1.390) | 1.5 (1.382) |
  | hot numbers, fixed | 2.0 (1.409) | 2.0 (1.416) | 2.0 (1.422) |
  | repeat the last draw | 9.3 (1.487) | 6.7 (1.454) | 9.7 (1.484) |
  | avoid the last draw | 5.4 (1.417) | 4.2 (1.425) | 6.6 (1.455) |
  | its own Mobius 26 law | 35.9 (1.571) | 24.8 (1.529) | 19.2 (1.506) |
  | its own Mobius 52 law | 27.0 (1.545) | 36.2 (1.573) | 23.4 (1.553) |
  | its own linear 52 law | 7.2 (1.450) | 8.7 (1.461) | 12.4 (1.495) |

  The scratch ranks with a random second key, so its ties are not the engine's (`TIE_SHA256_V1`). Planted worlds
  show what a form can see at these strengths and sizes; they prove no predictive merit and say nothing about
  real draws.
- **The control's share of the Mobius readouts** (30 fair histories a barrel; straight-line fits; shares of
  variance, not of information): Mobius 26, 0.46 to 0.51; Mobius 52, 0.55 to 0.60; Mobius 26 from Mobius 52, 0.56
  to 0.66.

**Cost** (the cloud; one forecast at full invented length; route 1 + route 2, seconds): Powerball main 0.010 +
0.006; the Powerball 0.007 + 0.006; Oz Lotto main 0.008 + 0.004; the control a little less. Among the quickest
methods. Measured natively after the build, as usual.

**Limits.**

- One rhythm only, the game's return period; two scales only. A null says nothing of other rhythms or scales.
- The three variants overlap (2.4): their results will be correlated, and are to be read together.
- The family responds to a repeat or avoidance of the last draw, and to anything else a fading rhythm at this
  period can carry; a positive result would need the control and the installed short-memory families read
  beside it before it meant "interaction".
- Fading is typical behaviour, not a guarantee; the oldest draws are not excluded from the state.
- beta is one Newton step from the fair law, not a maximum-likelihood fit.

## 9. Kept for later (named, not built now), dependencies and output

**Kept for later** (the joint recommendation's section 4, unchanged): the reviewer's candidate B, under E_21; the
modulus, the response readout and the barrier as readouts; other rhythms (half and double the return period);
states that tug one another; a control at 26; the n-port chart; memory with a rhythm in log time.

**Files** (the build, on its own GO): `a_p_r_i_r_DEV/src/methods/E_077/` (`__init__.py`, `core_v1.py`,
`variants.py`, the three variant folders each with `method.py` and `VARIANT.json`), made from the template;
`a_p_r_i_r_DEV/tests/test_research_method_E_077.py`. Route 1 uses the standard library only (`math`, complex
numbers); route 2 uses numpy, as other installed families; **no new dependency**; no shared helper; nothing
existing changed (entry 1119); no engine, updater, reporting, installer or root file touched, so no tree
recalculates anything but the three new variants. A forecast holds a float score for every number of each barrel
that has 104 earlier draws; no probabilities; no diagnostics. The trees would then hold 103 methods in 38
families. **After the build, R-046 is raised** (the owner's direction, entries 1246 and 1259).

END.
