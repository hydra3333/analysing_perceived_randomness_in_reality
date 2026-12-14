# Method specification v0.1: E_13 (state-space drift), E_35 (singular spectrum analysis), E_72 (gap-sequence spline)

Version v0.1, 14 December 2026. Written by the Claude web chat **on Opus 5.5** (Fable away; the owner's GO to
specify, 11:23, in force after the installs, decision log entry 1143; the reviewer is asked to be extra vigilant).
Three families in one document, as before. Built from `a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`.
Authorises no code: the build needs its own GO. The owner's standing rule (entry 1119) holds: nothing existing is
changed; each family carries its own code. Each method is judged on its own by the existing measures, rankings and
workbook (entry 1121); full history where the hypothesis allows (entry 1120).

## 0. Differences from what the owner decided or was shown before (entry 1036)

1. **The gap-sequence spline (E_37 shortlist item 3) is a new family, numbered E_72** (proposed): it cannot join
   `E_037` without changing that family's code, and with it E_037's results (entry 1119). E_72 is the next number
   after the provisional E_63 to E_71 (entry 405).
2. All settings below are fixed here, before any run on real draws, and are new to the owner (section 1).
3. E_13 treats each 0/1 history as a Gaussian observation series (a linear model of a binary series): a stated
   simplification, the usual one for a local-linear-trend filter.
4. E_35 has a fixed fallback (the span's mean) when its chosen components are not well separated from the next one
   (section 3B step 5); E_72 has a fixed fallback (the barrel's expected gap) with fewer than 6 completed gaps.
5. E_72's score is the logarithm of (the current absence plus one) over the predicted gap: a "due" measure on a
   common scale for every number (section 3C step 5).
6. Floating point (float64) in all three, verify() within `max(1e-9 |wanted|, 1e-12)`, as E_11 and E_37.
7. Family numbers and variant names are proposed for the owner.

## 1. Identity

| Family | Variant (proposed) | Fixed settings | Needs |
|---|---|---|---|
| E_013 Latent State-Space Drift | `LLT_MEMORY52_V1` | local linear trend; level ratio (1/52)^2, slope ratio (1/52)^4 | 52 |
| E_013 | `LLT_MEMORY208_V1` | level ratio (1/208)^2, slope ratio (1/208)^4 | 52 |
| E_035 Singular Spectrum Analysis | `SSA_L52_R3_FULL_V1` | embedding 52, components 3, every earlier draw | 104 |
| E_035 | `SSA_L26_R3_FULL_V1` | embedding 26, components 3, every earlier draw | 104 |
| E_072 Gap-Sequence Spline (E_37 item 3) | `GAP_SPLINE_FULL_V1` | every completed gap; knots every 4 gaps; penalty 100 | 52 |
| E_072 | `GAP_SPLINE_LAST26_V1` | the latest 26 completed gaps; same spline | 52 |

Both games, each barrel separately, never pooled; the unordered view; a float score for every number; no probability
vector.

## 2. The questions

**E_13.** Does each number's chance drift smoothly, with a level and a trend that themselves change slowly? A
local-linear-trend state-space model (Harvey, 1989) filtered by Kalman's recursion; the score is the one-step
prediction of the level. Distinct from E_6 and E_9 (exponential forgetting of a level, no trend), E_11 (abrupt
jumps), E_12 (discrete regimes), E_3 and E_4 (one global polynomial a window).

**E_35.** Is each number's 0/1 history the sum of a few smooth, data-chosen components (a level, a slow trend, an
oscillation) that continue? Singular spectrum analysis (Golyandina and colleagues) with the recurrent forecast. The
data-chosen counterpart of E_33's fixed-grid rhythms and E_58/E_59's shared rhythm.

**E_72.** Are the gaps between a number's appearances trending (lengthening or shortening), so that the gap now in
progress can be predicted, and the number judged due or not? A penalised B-spline of the completed gaps against their
order, extended one gap. Distinct from E_2 (the mean or median gap) and E_17 (hazard by absence age, no trend).

## 3. The calculation

**Common.** A barrel with `n` numbers, `k` drawn a draw, fair rate `q = k / n`; the earlier draws `D_1 .. D_T` oldest
first; `y(t)` = 1 if the number is in `D_t`, else 0; the target is draw `T + 1`. Higher scores are better; ties kept.

### 3A. E_13, the local linear trend

1. **Model.** State `(level, slope)`. `y(t) = level(t) + e(t)`; `level(t + 1) = level(t) + slope(t) + u(t)`;
   `slope(t + 1) = slope(t) + w(t)`; independent zero-mean errors with variances `s2`, `ratio_level * s2`,
   `ratio_slope * s2`, where `s2 = q (1 - q)` (the fair Bernoulli variance) and the ratios are the variant's.
2. **Start.** Before draw 1: mean `(q, 0)`, covariance `s2 * diag(1, (1/52)^2)`.
3. **Route 1 (Kalman's recursion), draws 1 .. T:** predict, update with `y(t)`; standard equations. The gains do not
   depend on the data, so one recursion serves every number of the barrel (the means are carried as a vector).
4. **Score:** the predicted level for the target, `level(T|T) + slope(T|T)`.

### 3B. E_35, singular spectrum analysis

1. The number's 0/1 history over every earlier draw, length `N = T`; embedding `L` (52 or 26), `K = N - L + 1`.
2. The trajectory matrix `X` (L by K, `X[i][j] = y(i + j + 1)`); its singular value decomposition; the first `r = 3`
   left singular vectors `U_1 .. U_3` (by singular value, descending).
3. **Reconstruction:** the rank-3 approximation of `X`, averaged along its anti-diagonals (diagonal averaging) into a
   series `z(1) .. z(N)`.
4. **Recurrent forecast:** with `pi_i` the last entry of `U_i`, `nu2 = sum pi_i^2`, and `U_i'` its first `L - 1`
   entries, the coefficients `R = sum pi_i U_i' / (1 - nu2)`; the score is
   `z(N + 1) = sum over j = 1 .. L - 1 of R_j z(N - L + 1 + j)`.
5. **Fallback, fixed:** when the third and fourth singular values are not separated (`(s_3 - s_4) <= 1e-6 s_1`) or
   `nu2 >= 1 - 1e-9`, the components are not well defined: the score is the mean of `y` over the history. Both routes
   apply the same test to their own singular values or eigenvalues.

### 3C. E_72, the gap-sequence spline

1. **Gaps.** The number's appearances at draws `a_1 < a_2 < ... < a_m` in `1 .. T`; the completed gaps
   `g_i = a_(i+1) - a_i` for `i = 1 .. m - 1` (the stretch before the first appearance is not a gap: its start is
   unknown); the current absence `A = T - a_m` (0 if drawn at `T`); never drawn: `A = T`, no gaps.
2. **The gaps used:** all of them (FULL), or the latest 26 (LAST26). Positions `p = 1 .. G` in order; the next gap at
   `G + 1`.
3. **Fallback, fixed:** with `G < 6`, the predicted gap is the barrel's expected gap `n / k`.
4. **Otherwise the spline:** cubic B-splines with knots every 4 positions covering `[1, G + 1]`, second-order
   difference penalty 100, fitted to `g_1 .. g_G` (as E_37's P-spline, with knots every 4 gaps); the predicted gap
   `h = f(G + 1)`, floored at 1 (a gap is at least one draw).
5. **Score:** `log((A + 1) / h)`: 0 when the target would end a gap of exactly the predicted length; positive when the
   number is overdue by that prediction, negative when early. On one scale for every number.

## 4. Earlier draws only, and determinism

The engine gives only the draws before the target; nothing is kept between calls. No randomness, no seeds. float64 in
a fixed order of operations, as the installed floating-point methods.

## 5. The second, independent check (verify())

**E_13:** the same prediction from the batch form: the joint posterior mean of the states given `y(1 .. T)`, by
solving the model's block-tridiagonal information system (one banded factorisation a barrel, one right-hand side a
number); the filter's last estimate equals the smoother's last estimate, so `level(T) + slope(T)` from the batch
solution must equal route 1's.

**E_35:** the eigen-decomposition of the lag-covariance matrix `X X'` (`numpy.linalg.eigh`) in place of the SVD,
with the anti-diagonal averaging written as an explicit sum; the same fallback test on the eigenvalues
(`sqrt` of them).

**E_72:** least squares on the augmented system `[B; sqrt(100) D] c = [g; 0]` against route 1's Cholesky solve of the
normal equations, as E_37.

**All:** a score passes when `|found - wanted| <= max(1e-9 |wanted|, 1e-12)`; route 2's MethodFailed becomes
ValueError in verify() (E11-B01); non-finite stored scores refused.

## 6. Known answers (simple cases now; curved and exact cases pinned in v0.2 by independent exact computation)

- **E_13:** a history of one draw is pinned in v0.2 in exact fractions (the recursion is rational). A history that is
  all 1: the prediction rises from `q` towards 1 (pinned in v0.2).
- **E_35:** a history that is all 1: rank 1 is exact; the forecast is 1. A history of period 4 (1, 0, 0, 0
  repeated): pinned in v0.2.
- **E_72:** a number drawn exactly every 5th draw, last drawn at `T`: every gap 5, so `h = 5` (constants lie in the
  penalty's null space) and the score is `log(1/5)`; last drawn at `T - 4`: `log(5/5) = 0`. Fewer than 6 gaps: `h`
  is `n / k` (5 in Powerball's main barrel, 20 in its Powerball barrel, 47/7 in Oz Lotto).

## 7. Refusals

Fewer earlier draws than "Needs": `MethodOutput(barrels={})`. MethodFailed for a non-finite value. Any view but the
unordered view, or a game not declared, refused.

## 8. Tests, cost and limits

The template's generic cases (the interface check of every variant); the known answers; a planted fault for each
rule. **Cost** (estimates, measured before the build is committed; the owner decides): E_13 one shared recursion
and one banded solve a barrel per target: milliseconds; E_35 one SVD (52 by about 400) and one eigen-decomposition a
number per target: of the order of 0.05 to 0.2 s a call; E_72 a few small solves a number: milliseconds.
**Limitations:** E_13's Gaussian treatment of 0/1 data and its fixed variance ratios; E_35's fixed rank and fallback;
E_72's ordinal gap axis (gap order, from draw numbers) and the floor at one draw.

## 9. Dependencies and output

`src/methods/E_013/`, `E_035/`, `E_072/`, each with `__init__.py`, `core_v1.py`, `variants.py` and two variant
folders, made from the template; numpy and scipy only (already required); no helper of another family declared;
nothing existing changed. Tests `tests/test_research_method_E_013_E_035_E_072.py`.

END.
