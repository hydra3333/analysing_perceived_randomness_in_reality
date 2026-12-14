# Method specification v0.3, RATIFIED (RAT-175): E_13 (state-space drift), E_35 (singular spectrum analysis), E_72 (gap-sequence spline)

**RATIFIED by the project owner, RAT-175, 14 December 2026, 13:50 (decision log entry 1148)**, with its differences
list (section 0: seven new, seven carried), the family numbers E_013, E_035, E_072, the six variant names and the
minima 52, 104 and 52; with the separate GO for coding all six variants, with the usual independent code review and
measured computational costs before operational acceptance. The reviewer's final PASS of v0.3 (relayed 13:50).
Unchanged from the candidate `exchange/Claude_E13_E35_E72_Method_Specification_v0_3_20261214.md` (SHA-256
`4c316abab1deac41dc6be7298cdd6b0d7724f5007d46d907c9a0c247758184f0`) except this heading.


Version v0.3, 14 December 2026: **v0.2 with the corrections of the reviewer's focused review**
(`exchange/ChatGPT_E13_E35_E72_Method_Specification_v0_2_Focused_Review_20261214.md`, commit `d9f5cc37`, scientific
design PASS subject to them). They are corrections of wording and indexing, with no change of design: (i) section 5,
E_13's QR keeps transformed right-hand-side rows 2 and 3 (zero-based), not "the last two"; (ii) sections 0 and 3B, only
an isolated hit at the start or end of the history has rank 1; (iii) section 5, E_35's branch agreement is required in
the independent tests, while runtime verify() stays score-only; plus small clarifications (section 5, eigenvalues
materially negative are refused; section 6, the 26/27 example's first appearance; section 8, where costs are
measured). v0.2 (blob `fa91a55c`, entry 1146) is history. Written by the Claude web chat **on Opus 5.5** (Fable away;
the reviewer is asked to stay extra vigilant). It replaces v0.1 (`exchange/Claude_E13_E35_E72_Method_Specification_v0_1_20261214.md`, blob
`7b7d0703`, entry 1144) and answers the reviewer's conditional pass
(`exchange/ChatGPT_E13_E35_E72_Method_Specification_v0_1_Review_20261214.md`, commit `81562d23`): B13-01, C13-02,
B35-01, C35-COST and B72-01. This is a complete description; it does not rely on v0.1. Built from
`a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`. **It authorises no code:** the build needs the
owner's ratification (RAT-175) and then a separate build GO. The standing rule (entry 1119) holds: nothing existing
changes, and each family carries its own code. Each method is judged on its own by the existing measures, rankings
and workbook (entry 1121), using full history where the hypothesis allows (entry 1120).

## 0. Differences from what the owner decided or was shown before (entry 1036)

**New in v0.2** (each with its reason):

1. **E_13's second check is now a square-root batch least-squares solve, by small QR eliminations** (section 5). It
   replaces v0.1's information (normal-equation) solve. The reviewer found an invented, valid Powerball-barrel history
   (memory 208, 52 draws, q = 1/20) on which the v0.1 solve misses the exact answer by more than the agreed tolerance.
   Claude reproduced this independently against an exact fraction filter: the v0.1 solve missed by 8.5e-12, while
   Kalman missed by 3e-17 and the new route by 7e-15. The tolerance is not loosened and no history is capped.
2. **E_13's start is stated exactly:** a state 0 with mean (q, 0) and covariance s2 diag(1, (1/52)^2), then one
   transition before draw 1 is observed (section 3A step 2). v0.1's words "before draw 1" are read this way, and every
   pin rests on it.
3. **E_13's score is not clipped.** It may lie a little below 0 or above 1 (an all-zero history can give -0.0055, an
   all-one history 1.022). It is a ranking score, not a probability.
4. **E_35's fallback catches every history whose trajectory has rank below 3**, not only an ill-separated rank 3. That
   includes constants, a strict alternation (a genuine rhythm of rank 2) and a single hit at the very start or end of
   the history (an isolated hit elsewhere has a high rank and does not fall back for that reason). This is a
   disclosed limitation of the fixed rank, for the owner to accept knowingly. The two thresholds are fixed heuristics,
   not numerical guarantees (section 3B step 5).
5. **E_35's route 1 rebuilds only the last L - 1 smoothed values**, the only ones the forecast uses. They come from
   the last L - 1 columns of the trajectory matrix and are the same values as a full rebuild. Route 2 keeps the full
   rebuild, so the two routes now differ in formula as well as in decomposition.
6. **E_72's spline basis is frozen exactly** (section 3C step 4); v0.1 said only "as E_37". The predicted gap is
   checked to be finite before the floor at 1 is applied, so a NaN is never hidden by the floor.
7. **E_72's score is stated as an "overdue" ranking heuristic,** not a hazard or a calibrated chance (section 3C step
   6). Its value is unchanged from v0.1.

**Carried from v0.1, unchanged** (the reviewer broadly accepts all seven):

- (a) The gap-sequence spline (E_37 shortlist item 3) is a new family, numbered E_72 (proposed). It cannot join E_037
  without changing that family's code, which would change its fingerprint and force its recomputation.
- (b) All settings are fixed here, before any run on real draws, and are new to the owner.
- (c) E_13 treats each 0/1 history as a Gaussian observation series: a stated simplification.
- (d) Two fixed fallbacks: E_35's span mean, and E_72's expected gap n / k when there are fewer than 6 completed gaps.
- (e) E_72 scores log((absence + 1) / predicted gap).
- (f) Floating point (float64) throughout; verify() passes within `max(1e-9 |wanted|, 1e-12)`.
- (g) Family numbers and variant names are proposed for the owner.

## 1. Identity

| Family | Variant (proposed) | Fixed settings | Needs |
|---|---|---|---|
| E_013 Latent State-Space Drift | `LLT_MEMORY52_V1` | local linear trend; level ratio (1/52)^2, slope ratio (1/52)^4; every earlier draw | 52 |
| E_013 | `LLT_MEMORY208_V1` | level ratio (1/208)^2, slope ratio (1/208)^4; every earlier draw | 52 |
| E_035 Singular Spectrum Analysis | `SSA_L52_R3_FULL_V1` | embedding 52, components 3, every earlier draw | 104 |
| E_035 | `SSA_L26_R3_FULL_V1` | embedding 26, components 3, every earlier draw | 104 |
| E_072 Gap-Sequence Spline (E_37 item 3) | `GAP_SPLINE_FULL_V1` | every completed gap; knots every 4 gaps; penalty 100 | 52 |
| E_072 | `GAP_SPLINE_LAST26_V1` | the latest 26 completed gaps; same spline | 52 |

The methods run on both games and on each barrel separately, never pooled, in the unordered view. Each gives a float
score for every number and no probability vector. In E_13, "memory" is a name for the variance ratio, not an exact
window: both variants use every earlier draw, so no third, full-history variant is needed (the reviewer agrees).

## 2. The questions

**E_13.** Does each number's chance drift smoothly, with a level and a trend that themselves change slowly? A
local-linear-trend state-space model (Harvey, 1989) answers it, filtered by Kalman's recursion; the score is the
one-step prediction of the level. It is distinct from E_6 and E_9 (exponential forgetting of a level, no trend), from
E_11 (abrupt jumps), from E_12 (discrete regimes), and from E_3 and E_4 (one global polynomial over a window).

**E_35.** Is each number's 0/1 history the sum of a few smooth, data-chosen components (a level, a slow trend, an
oscillation) that continue? Singular spectrum analysis (Golyandina and colleagues) answers it, with the recurrent
(linear) forecast as a real-valued continuation, not a Bernoulli model. It is the data-chosen counterpart of E_33's
fixed-grid rhythms and of E_58 and E_59's shared rhythm.

**E_72.** Are the gaps between a number's appearances lengthening or shortening, so that the gap now in progress can be
predicted and the number judged overdue or not? A penalised B-spline of the completed gaps against their order,
extended one gap, answers it. It is distinct from E_2 (the mean or median gap) and from E_17 (hazard by absence age,
with no trend).

## 3. The calculation

**Common.** A barrel has `n` numbers, with `k` drawn each draw, so the fair rate is `q = k / n`. The earlier draws are
`D_1 .. D_T`, oldest first, and the target is draw `T + 1`. For one number, `y(t)` is 1 if it is in `D_t`, else 0,
with `t` counted from 1. Higher scores rank higher, and ties are kept. Anything not finite raises MethodFailed.

### 3A. E_13, the local linear trend

1. **Model.** The state is `x = (level, slope)`, with `y(t) = level(t) + e(t)`, `level(t+1) = level(t) + slope(t) +
   u(t)` and `slope(t+1) = slope(t) + w(t)`. In matrices, `F = [[1, 1], [0, 1]]` and `H = [1, 0]`. The errors are
   independent, zero-mean, with variances `s2`, `s2 / M^2` and `s2 / M^4`, where `s2 = q (1 - q)` and `M` is 52 or
   208. The common scale `s2` cancels from every mean, so both routes work in units of `s2`: observation variance 1,
   `Q = diag(M^-2, M^-4)`.
2. **Start (exact convention).** State 0 has mean `m0 = (q, 0)` and covariance `P0 = diag(1, (1/52)^2)` (in units of
   `s2`). The first transition comes before draw 1 is observed: `m1|0 = F m0`, `P1|0 = F P0 F' + Q`. The same
   `P0` serves both variants: a common a priori choice.
3. **Route 1, Kalman's recursion (covariance form), for t = 1 .. T:** predict `m = F m`, `P = F P F' + Q`; then
   update with `S = P[0,0] + 1`, `K = P[:,0] / S`, `m = m + K (y(t) - m[0])`, `P = P - K P[0,:]`. The gains do not
   depend on the data, so one recursion serves every number of the barrel (the means are carried as a 2 by n array).
4. **Score:** the predicted level for the target, `level(T|T) + slope(T|T)`. It is not clipped (difference 3).

### 3B. E_35, singular spectrum analysis

1. The number's 0/1 history over every earlier draw has length `N = T`. The embedding is `L` (52 or 26), and
   `K = N - L + 1` (at least 53, since N is at least 104).
2. **Trajectory matrix:** `X` is L by K, with `X[i, j] = y(i + j + 1)` for zero-based `i, j` (so `X[0, 0] = y(1)`
   and `X[L-1, K-1] = y(N)`).
3. **Decomposition:** the singular values `s_1 >= s_2 >= ...` and the left singular vectors `U_1, U_2, U_3` of the
   first three. Route 1 uses `scipy.linalg.svd(X, full_matrices=False, lapack_driver='gesdd')`.
4. **Branch tests, in this order, with the same inclusive thresholds in both routes:**
   (a) `s_1 == 0` (an all-zero history): fallback;
   (b) `s_3 - s_4 <= 1e-6 * s_1` (the third component is not separated from the fourth): fallback;
   (c) with `pi_i` the last entry of `U_i` and `nu2 = pi_1^2 + pi_2^2 + pi_3^2`: `nu2 >= 1 - 1e-9`: fallback;
   otherwise the recurrent forecast.
5. **Fallback, fixed:** the score is the mean of `y` over the history. Every history whose trajectory has rank below
   3 takes it at test (b) (all zero at test (a)), including constants, a strict alternation and a single hit at the
   first or last draw (difference 4). The
   thresholds are fixed heuristics: close to them, small rounding differences are amplified. Each route decides its
   own branch from its own values; no branch is shared or forced.
6. **Recurrent forecast:** `U_i'` is the first L - 1 entries of `U_i`, and the coefficients are
   `R = (pi_1 U_1' + pi_2 U_2' + pi_3 U_3') / (1 - nu2)`, a vector of L - 1. The rank-3 projection of `X` is
   `Xr = Ur Ur' X`, where `Ur = [U_1 U_2 U_3]`. Its diagonal average `z(p)` is the mean of `Xr[i, j]` over
   `i + j + 1 = p`. The score is `z(N + 1) = sum over j = 1 .. L - 1 of R_j z(N - L + 1 + j)`, which uses the last
   L - 1 values `z(N - L + 2) .. z(N)` in chronological order. **Route 1** rebuilds only those values, from
   `Ur Ur' X[:, K-L+1 .. K-1]` (the last L - 1 columns hold every term of those anti-diagonals). Rotations or sign
   changes of the basis within the three-dimensional subspace change neither the projection nor `R`.

### 3C. E_72, the gap-sequence spline

1. **Gaps, from the full history.** The number's appearances are at draws `a_1 < ... < a_m` in `1 .. T`. The
   completed gaps are `g_i = a_(i+1) - a_i` for `i = 1 .. m - 1`. The stretch before the first appearance is not a
   gap, since its start is unknown. The current, incomplete gap is never entered as a gap. The current absence is
   `A = T - a_m` (0 if the number was drawn at `T`). A number never drawn has `A = T` and no gaps.
2. **The gaps used:** all of them (FULL), or the latest 26 (LAST26), counted in gaps, not draws, after the gaps and
   `A` have been found from the full history. The selected gaps are numbered `p = 1 .. G` in order; the next gap is at
   position `G + 1`.
3. **Fallback, fixed:** if `G < 6`, the predicted gap is the barrel's expected gap `n / k` (5, 20 and 47/7).
4. **Otherwise, the spline (exact convention).** `N = ceil(G / 4)` intervals; knots `1 + 4j` for `j = -3 .. N + 3`;
   `N + 3` uniform cubic B-splines, covering `[1, 1 + 4N]`, which contains `G + 1`. To evaluate at `x`, let
   `t = (x - 1) / 4`, `m = min(floor(t), N - 1)` and `u = t - m`. The four non-zero basis values, at indices `m ..
   m + 3` (zero-based), are `(1 - u)^3 / 6`, `(3u^3 - 6u^2 + 4) / 6`, `(-3u^3 + 3u^2 + 3u + 1) / 6` and `u^3 / 6`.
   When `G` is divisible by 4, `G + 1 = 1 + 4N` is evaluated in the last interval with `u = 1`. `B` holds the rows at
   `p = 1 .. G`. `D` holds the second differences of the coefficients ((N + 1) by (N + 3)). **Route 1** solves
   `(B'B + 100 D'D) c = B'g` by Cholesky (`scipy.linalg.cho_factor`, `cho_solve`). The fit reproduces constant and
   linear gap sequences exactly (they lie in the penalty's null space). E_037's code is neither called nor changed.
5. **Predicted gap:** `h_raw` is the basis row at `G + 1` times `c`. If it is not finite, MethodFailed (before any
   floor). Then `h = max(1, h_raw)`: a gap is at least one draw.
6. **Score:** `log((A + 1) / h)` (natural log). It is 0 when the target would end a gap of exactly the predicted
   length, positive when the number is overdue by that prediction, and negative when it is early. It is a relative
   "overdue" ranking heuristic, not a conditional hazard or a calibrated chance. It assumes that more overdue ranks
   higher, even long after the predicted gap, with no survival adjustment. The score is not clamped. Rare or
   never-seen numbers take the common fallback and may rank as very overdue, a disclosed effect. The ranking is the
   same as that of the ratio; the log only compresses the scale.

## 4. Earlier draws only, and determinism

The engine gives only the draws before the target, and nothing is kept between calls. There is no randomness and no
seed. The calculations run in float64 in a fixed order of operations, as the installed floating-point methods do.

## 5. The second, independent check (verify())

**E_13: square-root batch weighted least squares** (difference 1). This route minimises the whitened batch
objective over states 1 .. T and does not use the covariance recursion. Work in units of `s2`, with
`W = diag(M, M^2)` (so that `W'W = Q^-1`). Let `Rt` be the inverse of the lower Cholesky factor of `P1|0`, so that
`Rt P1|0 Rt' = I`, and `d = Rt m1|0` (one column a number). For each `t = 1 .. T - 1`:

- form the 5 by 4 design `[[Rt, 0], [H, 0], [-W F, W]]`, with right-hand sides `[d; y(t); 0; 0]`;
- take its complete Householder QR (`numpy.linalg.qr(..., mode='complete')`, so `Q` is 5 by 5 and `R` 5 by 4) and form
  `b = Q' rhs` (five rows);
- `R[2:4, 2:4]` (zero-based rows and columns 2 and 3) becomes the next `Rt`, and `b[2:4]` (zero-based rows 2 and 3)
  becomes the next `d`. Row 4 of `b` is a residual that does not involve the remaining states and is discarded.
  (Keeping the literal last two rows, `b[3:5]`, is wrong: the reviewer showed it fails the counterexample.)

At the end, solve the 3 by 2 least-squares problem `[Rt; H] x = [d; y(T)]` by reduced QR and a triangular solve
(`scipy.linalg.solve_triangular`). The score is `x[0] + x[1]`. When `T = 1` the loop is empty. The QR depends only on
the barrel, so it is shared by every number. The work is linear in `T`, with no dense 2T solve and no persistent
state. In exact arithmetic it equals route 1, because the last state of the batch posterior is the filter's last
state.

**E_35:** the eigen-decomposition of `X X'` (`numpy.linalg.eigh`), with eigenvalues sorted in descending order.
All eigenvalues must be finite. When the largest is positive, one below `-1e-9` times the largest is materially
negative and raises MethodFailed; any other negative eigenvalue is rounding and is clipped to 0 before `s = sqrt(eigenvalue)`. The same tests
(a)-(c), on these singular values, follow. Then comes the full rebuild of `Xr = (Ur Ur') X`, with the anti-diagonal
averages written as an explicit double loop, and the same forecast from the last L - 1 values. **Runtime verify()
is score-only**, as for every installed method (and E_33's precedent): the engine stores only float scores, so verify
cannot know route 1's branch without extra calculation or metadata, and no engine or contract change is made. A route
that raises or gives a non-finite value fails the score. **Branch agreement between the two routes is required in
the independent tests** (every pin's branch in both routes, and the seeded random barrels). No branch or fallback is
shared between the routes.

**E_72:** least squares on the augmented system `[B; 10 D] c = [g; 0]` (`numpy.linalg.lstsq`), against route 1's
Cholesky solve, with the same finite check, floor and score.

**All:** a score passes when `|found - wanted| <= max(1e-9 |wanted|, 1e-12)`. Route 2's MethodFailed becomes
ValueError in verify() (E11-B01), and non-finite stored scores are refused.

## 6. Known answers and pins (independently reproduced by Claude; to be pinned in the tests)

Claude's independent evidence, in the cloud (Python 3.13, numpy and scipy, invented inputs only, not the project
code) comes first, then the pins.

**Evidence.** For E_13, an exact `Fraction` Kalman filter served as ground truth:
- **The reviewer's counterexample.** Exact score 6.1173439199364276e-06. The v0.1 information solve missed by
  8.5e-12 (fails), float Kalman by 3.4e-17, and the square-root route by 7.1e-15.
- **Longer histories.** Exact against both float routes at T = 52, 104 and 239, both M, three histories each: worst
  error 1.5e-6 of the tolerance for Kalman, 3.3e-4 for the square-root route.
- **Whole invented barrels.** Route 1 against route 2 on barrels (35, 7, 452), (20, 1, 452), (47, 7, 239) and
  (35, 7, 1000), both M, with all-zero, all-one and last-only columns: worst error 2.6e-4 of the tolerance.

For E_35 (SVD route against eigh route), random barrels (35, 7) and (20, 1) at T = 452 and 104, and (47, 7) at 239,
both L, gave 314 forecasts: 0 branch mismatches (307 recurrent, 7 fallback), worst error 2.6e-3 of the tolerance.

For E_72 (Cholesky against lstsq), 2,200 random gap sequences of 6 to 200 gaps gave a worst error in `h` of 1.2e-2 of
the tolerance. In the score domain, with `A` chosen so that the score is near 0 (the absolute floor) and for FULL and
LAST26, the worst was 6.3e-2 of the tolerance.

**E_13 pins (exact fractions; state-0 convention; q = 1/5, one observation; core-level, below the public minimum):**

| M | y(1) = 0 | y(1) = 1 |
|---|---|---|
| 52 | 2703/27050 | 8119/13525 |
| 208 | 43248/432725 | 259733/432725 |

These four agree with the reviewer's. A non-trivial core pin: q = 1/5, y = (0, 1, 1, 0, 0, 0, 1, 0). For M 52 it is
0.3538825365252405 (exactly
24705479465151097986492748348322547358757748089894867/69812655090961214945032009650325173802167868529231565); for
M 208 it is 0.3540943870649729.

**E_13 integration pins (T = 52, at the public minimum; float values of the exact fractions):**

| History | M 52 | M 208 |
|---|---|---|
| Powerball barrel, q = 1/20, hits at draws 3, 10, 12, 22, 31 (the counterexample) | -0.00041454809569412904 | 6.1173439199364276e-06 |
| Main barrel, q = 1/5, hit at every 5th draw | 0.20953586404135152 | 0.2099440122605741 |
| Oz Lotto, q = 7/47, hit at every draw with t = 3 mod 7 | 0.16974082218896858 | 0.16836242374573246 |
| All zero, q = 1/5 | | -0.005510464736821641 |
| All one, q = 1/5 | | 1.0220418589472866 |

**E_35 pins (both routes agree; the branch is pinned too):**

| History | N | L 52 | L 26 |
|---|---|---|---|
| y = 1 iff t = 1 mod 3 | 104 | about 0 (recurrent; target 105 is a 0) | about 0 (recurrent) |
| y = 1 iff t = 1 mod 3 | 105 | 1 (recurrent) | 1 (recurrent) |
| y = 1 iff t = 1 mod 4 | 104, 452 | 1/4 (fallback b) | 1/4 (fallback b) |
| y = 1 iff t = 1 mod 4 | 239 | 60/239 (fallback b) | about 0 (recurrent) |
| all zero / all one / alternation / a single hit at N | 104 | 0 (a) / 1 (b) / 1/2 (b) / 1/104 (b) | the same |
| y = 1 iff (t^2 + 3t) mod 11 is 0 or 4 | 120 | 0.7290292763092545 (recurrent) | 0.744843949538607 (recurrent) |
| y = 1 iff t mod 7 is 1 or 3, or t mod 13 = 5 | 130 | 0.46560527957819625 (recurrent) | 0.3965278134243266 (recurrent) |

All of these agree with the reviewer's. A period-4 fallback is not evidence that the recurrent forecast works; the
last two rows are the non-periodic, non-trivial pins. Test (c) is reached by no natural history found so far, so it
is tested by a unit test of the forecast step on a small constructed basis whose last row gives `nu2 >= 1 - 1e-9`.

**E_72 pins (exact rationals; the convention of section 3C step 4; these agree with the reviewer's):**

| Gaps | Raw predicted gap | h |
|---|---|---|
| 5, 5, 5, 5, 5, 5 | 5 | 5 |
| 2, 4, 3, 7, 6, 9 | 78485844079642522867/8119084909313843235 = 9.666833757287986 | the same |
| 9, 7, 6, 3, 2, 1 | -9200225486367232028/8119084909313843235 | 1 (floor) |
| 8, 7, 6, 5, 4, 3, 2, 1 (G divisible by 4) | 0 | 1 (floor) |
| 3, 4, 5, 6, 7, 8, 9 (linear) | 10 | 10 |
| 2, 3, 5, 8, 6, 4, 7, 9, 12 (curved) | 38526452309407031752/3484271888608912215 = 11.057246260075482 | the same |
| 4, 6, 5, 9, 3, 7, 8, 2, 6, 10, 5, 7 (G = 12) | 6.95418220144601 (exact rational in the tests) | the same |

**E_72 integration pins (whole histories, at least 52 draws):**
- **Appearances 10, 12, 16, 19, 26, 32, 41, with T = 52.** Gaps (2, 4, 3, 7, 6, 9), A = 11, score
  log(12 / 9.666833757287986) = 0.21620582338233585.
- **Every 5th draw, T = 60.** 11 gaps of 5, A = 0, score log(1/5) = -1.6094379124341003. With T = 64 the absence is
  4, so the score is log(5/5) = 0.
- **The 26/27 boundary.** First appearance at draw 1, a first gap of 40, then 26 gaps of 3 (last appearance at
  draw 119), T = 121, so A = 2. FULL: h_raw = 0.934691394314227,
  floored to 1, score log 3. LAST26: h = 3, score 0.
- **The 5/6 boundary.** 5 completed gaps give the fallback, and 6 give the spline.
- **The same gaps with different absence.** A never-drawn number (A = T), and the same gaps with a different A, show
  that only A changes the score.

## 7. Refusals

With fewer earlier draws than "Needs", the method returns `MethodOutput(barrels={})`. A non-finite value raises
MethodFailed. Any view but the unordered view, or a game not declared, is refused.

## 8. Tests, cost and limits

**Tests:**
- the template's generic cases (the interface check of every variant);
- every pin in section 6, and both branches of E_35 in both routes;
- the E_13 counterexample, with near-zero scores, slope sign, the first prediction, the three barrels at full length,
  and one invented history of 1000 draws;
- a seeded sample of invented barrels for route agreement in each family;
- a planted fault for each rule.

The tolerance is never widened.

**Cost.** The figures below were measured in the cloud before any commit (single process, not native). After an
authorised pull and run, both routes and the full-fill cost are measured natively in DEV, and the owner accepts the
cost.
- **E_13:** about 2 ms (route 1) and 6 ms (route 2) per call on a 35-number barrel of 452 draws.
- **E_35, 452 draws, per call over all numbers of a barrel, route 1 / route 2:**
  - Powerball main barrel (35 numbers), L 52: 0.089 / 0.222 s; L 26: 0.037 / 0.115 s.
  - Powerball barrel (20 numbers), L 52: 0.052 / 0.127 s; L 26: 0.021 / 0.066 s.
  - Oz Lotto (47 numbers, 239 draws), L 52: 0.067 / 0.136 s; L 26: 0.026 / 0.082 s.

  The reviewer's figures are of the same order. A full fill of E_35, assuming both routes run for every target, is
  about 300 worker-seconds (some minutes of wall time with the usual workers).
- **E_72:** under 0.01 s per barrel for both variants.

The thread behaviour of the numerical library under the workers follows the existing environment policy; nothing is
added.

**Limits:** E_13's Gaussian treatment of 0/1 data, its fixed variance ratios and its common start; E_35's fixed rank
(lower-rank rhythms fall back) and its heuristic thresholds; E_72's ordinal gap axis (gap order, from draw numbers),
the floor at one draw, and an overdue score that is not a hazard.

## 9. Dependencies and output

The code goes in `src/methods/E_013/`, `E_035/` and `E_072/`. Each has `__init__.py`, `core_v1.py`, `variants.py`
and two variant folders, made from the template. They use numpy and scipy only (already required), declare no helper
of another family, and change nothing existing. The tests go in `tests/test_research_method_E_013_E_035_E_072.py`.

## 10. What the owner is asked

- Ratify v0.3 as RAT-175, approving its differences list in section 0 (recommended).
- Then give a separate build GO.

END.
