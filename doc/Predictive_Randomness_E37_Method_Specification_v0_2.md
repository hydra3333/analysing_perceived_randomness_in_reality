# Method specification v0.2, RATIFIED (RAT-173): E_37 Spline and Local-Polynomial Extrapolation

**RATIFIED by the project owner, RAT-173, 14 December 2026 (decision log entry 1130)**, with the nine differences,
the names and the minima 38 and 64. The reviewer's scientific PASS: `2d66c761`. Only these editorial corrections,
which it listed, were made to the candidate (`exchange/Claude_E37_Method_Specification_v0_2_20261214.md`): section
0 difference 6 names the absolute floor 1e-12; section 3A steps 6 and 7 and section 6 (the score's `P*` is step 4's;
"distinct points" means the retained, consecutively merged knots); section 5 (lstsq an independent least-squares
solution); section 8 (no linearity claim for the P-spline; the plane's scaling stated as a limitation).

Version v0.2, 14 December 2026: v0.1 with the reviewer's conditional pass taken in
(`exchange/ChatGPT_E37_Method_Specification_v0_1_Review_20261214.md`, `094dc84d`: B01 to B03 and its
qualifications).
Written by the Claude web chat **on Opus 5.5** (Fable exhausted; the owner's GO to
specify, 01:45, decision log entry 1127; the reviewer is asked to be extra vigilant). Items 1 and 2 of the agreed
E_37 shortlist, in one family. Built from `a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`.
Authorises no code: the build needs its own GO. The owner's standing rule (entry 1119) holds: nothing existing is
changed; this family carries all its own code.

## 0. Differences from what the owner decided or was shown before (entry 1036)

1. Both shortlist items are one family, `E_037`, with one core (the catalogue's E_37 is one family; the variants
   say which kind each is).
2. The parametric spline's plane, scaling, trajectory length, extrapolation distance and score are defined here for
   the first time (section 3A); the owner has seen only "recent rate against current absence".
3. The parametric spline's score is the extrapolated point's relative closeness to the two possible next points
   (drawn, not drawn), each known exactly; no other combination of the two measures is made.
4. The P-spline has two spans (the latest 104 draws and the whole history) and two readings (the value and the slope
   at the target): four variants.
5. Settings fixed here, before any run on real draws: rate window 13 draws; trajectories of 26 and 52 draws; knot
   spacing 13 draws; cubic B-splines; second-order difference penalty with lambda 100.
6. Both kinds use floating point (float64), as the installed floating-point methods; verify() compares within a
   relative 1e-9 with an absolute floor of 1e-12.
7. Family number and variant names are proposed for the owner (section 1).
8. The parametric variants need 38 and 64 earlier draws (the mathematical minimum, M + 12), not 52 and 104, giving more
   forecasts (the owner's preference at RAT-172 for W52); **recommended**; the owner may choose 52 and 104.
9. The parametric spline is extended along its end tangent explicitly (section 3A step 4), not by evaluating the natural
   spline beyond its end (which continues as its last cubic piece, not a straight line: B01).

## 1. Identity

| Variant (proposed) | Kind | Fixed settings | Needs |
|---|---|---|---|
| `PARAM_SPLINE_M26_V1` | parametric spline | trajectory of the latest 26 draws; rate window 13 | 38 |
| `PARAM_SPLINE_M52_V1` | parametric spline | trajectory of the latest 52 draws; rate window 13 | 64 |
| `PSPLINE_END_W104_V1` | P-spline, value | span 104 | 104 |
| `PSPLINE_SLOPE_W104_V1` | P-spline, slope | span 104 | 104 |
| `PSPLINE_END_FULL_V1` | P-spline, value | every earlier draw | 104 |
| `PSPLINE_SLOPE_FULL_V1` | P-spline, slope | every earlier draw | 104 |

Family `E_037` (method ID `E_37`). Both games, each barrel separately, never pooled; the unordered view; a score for
every number; no probability vector. Each method is judged on its own by the existing measures, rankings and
workbook (the owner, 00:29).

## 2. The question and the idea

**The parametric spline (item 1; the owner's interest).** Does a number's recent behaviour trace a smooth path that
can be followed one step further? Each draw gives the number a point in a plane of two measures of its recent
behaviour, both in the same unit (13-draw windows): how often it was drawn lately, and how long it has been absent.
The latest points form a trajectory; a parametric cubic spline through it, parameterised by chord length (the
discrete arc length), is extended along its end tangent by one draw's typical distance;
the extended point is compared with the two points
the target draw can actually produce. Established mathematics: parametric cubic splines with chord-length
parameterisation. The hypothesis (that the path's geometry carries information) is speculative.

**The P-spline (item 2).** Does a number's smoothed recent occurrence, followed past the last draw, say anything about
the next? A penalised B-spline (Eilers and Marx, 1996) of the number's 0/1 history: many fixed knots and a fixed
roughness penalty, so the curve bends locally where the global polynomials of E_3 and E_4 cannot; past the last data
point the coefficients the data do not reach are set by the penalty, so the curve continues smoothly and nearly
straight, though not in general exactly straight (its second derivative at the target need not be 0: B02). Two readings:
the value at the target (as E_3 reads its polynomials) and the slope there (as E_4).
Established mathematics; speculative hypothesis.

**Distinct from installed methods:** E_3 and E_4 fit one global polynomial over a window; E_9 and E_6 smooth by
exponential forgetting; E_45 and E_46 work in a delay-embedding space of whole draws, not a per-number plane of two
measures. Chosen with the history in view, as every method; settings fixed before any real run.

## 3. The calculation

**Common.** A barrel with `n` numbers, `k` drawn a draw; the earlier draws `D_1 .. D_T` oldest first; `x(t)` = 1 if
the number is in `D_t`, else 0; the target is draw `T + 1`. Higher scores are better; exact ties are kept.

### 3A. The parametric spline (variants `PARAM_SPLINE_M*`)

1. **The plane.** For each draw `t`, the point `P(t) = (u(t), v(t))`: `u(t)` = the number of the draws `t-12 .. t`
   holding the number, divided by 13 (its recent rate, 0 to 1); `v(t)` = (`t` minus the last draw at or before `t`
   holding the number) divided by 13 (its absence in windows; 0 if drawn at `t`); if it was never drawn in draws
   `1 .. t`, `v(t)` = `t` divided by 13. Same unit on both axes, no other weighting.
2. **The trajectory.** The points `P(t)` for `t = T - M + 1 .. T` (`M` = 26 or 52), in order. Consecutive equal points
   are merged into one (a stationary step: the curve does not move on it); the merged list `Q_0 .. Q_J`.
3. **The parameter.** `s_0 = 0`, `s_j = s_(j-1) + |Q_j - Q_(j-1)|` (Euclidean; the discrete arc length). The step
   one draw is worth: `h = s_J / (M - 1)` (the average distance per draw over the whole trajectory, stationary steps
   counting 0). Arc length is not draw time; `h` is the bridge between them, stated as such.
4. **The spline and its extension.** Natural cubic splines `u(s)` and `v(s)` through `(s_j, Q_j)` (second derivative 0
   at both ends). The extension follows the end tangent explicitly: `P* = Q_J + h (u'(s_J), v'(s_J))`, the derivatives
   of the natural splines at their last knot. With the moments `M_j` (`M_0 = M_J = 0`) and `d = s_J - s_(J-1)`: `y'(s_J)
   = (y_J - y_(J-1)) / d + d M_(J-1) / 6` for each coordinate `y`.
5. **The two possible next points.** Drawn: `P_1 = (u(T) + (1 - x(T - 12))/13, 0)`. Not drawn:
   `P_0 = (u(T) - x(T - 12)/13, v(T) + 1/13)`. Both exactly known from the history.
6. **Score:** `|P* - P_0|^2 - |P* - P_1|^2`, with `P*` of step 4: positive when the extended path points
   nearer to "drawn" than to "not drawn". In the same squared unit for every number.
7. **Degenerate trajectories:** with `J < 2` (fewer than three retained knots after consecutive equal points are merged)
or `s_J = 0`, the spline is
   undefined: the score is the score of `P* = Q_J` (the path is taken to stand still). Not expected for `M >= 26`.

### 3B. The P-spline (variants `PSPLINE_*`)

1. **Positions.** Within the span (`L` = 104, or `T` for FULL) the draws sit at positions `p = 1 .. L` (oldest
   first); the target at `p = L + 1`.
2. **Basis.** Cubic B-splines on equally spaced knots with spacing 13 covering `[1, L + 1]`: `N = ceil(L / 13)`
   intervals, knots at `1 + 13 j` for `j = -3 .. N + 3`, `N + 3` basis functions `B_i`. (The interval holding the
   target has no data beyond `p = L`.)
3. **Fit.** Coefficients `a` minimising `sum over p = 1..L of (x(p) - sum_i a_i B_i(p))^2 + lambda |D a|^2`, `D`
   the second-order difference matrix, `lambda = 100`: `(B'B + lambda D'D) a = B'x`, a symmetric positive-definite
   system (the penalty fixes the coefficients the data do not reach).
4. **Scores:** END: `f(L + 1) = sum_i a_i B_i(L + 1)`; SLOPE: `f'(L + 1)`, per draw.
5. A number never drawn in the span: `a = 0`, both scores 0. Drawn every draw: `f = 1` exactly in exact arithmetic
   (constants lie in the penalty's null space), END 1 and SLOPE 0 within rounding.

## 4. Earlier draws only, and determinism

The engine gives only the draws before the target; nothing is kept between calls. No randomness, no seeds. float64
in a fixed order of operations, reproducible on a given numpy build, as the installed floating-point methods.

## 5. The second, independent check (verify())

**Parametric spline:** the end derivatives computed a second way, by `scipy.interpolate.CubicSpline` with
`bc_type='natural'`, its first derivative at `s_J` (route 1 solves the moments' tridiagonal system itself), then the
same tangent extension and score.

**P-spline:** the same coefficients by least squares on the augmented system `[B; sqrt(lambda) D] a = [x; 0]`
(`numpy.linalg.lstsq`, an independent least-squares solution), against route 1's normal-equation solve (Cholesky).
**Tolerance,
both kinds:** a score passes when `|found - wanted| <= max(1e-9 |wanted|, 1e-12)`. A mathematical failure in either
route (a non-finite
value) is a MethodFailed in compute() and a ValueError in verify() (the E11-B01 lesson).

## 6. Known answers

**Parametric spline**, a number never drawn in the earlier draws (`T >= M + 13`): every `u = 0`, `v(t) = t / 13`; the
trajectory is a straight line of `M` distinct points spaced `1/13`; `h = 1/13`; `P* = (0, (T + 1)/13)`;
`P_1 = (1/13, 0)`, `P_0 = (0, (T + 1)/13)`; the score is `0 - ((1/13)^2 + ((T + 1)/13)^2)` = `-(1 + (T + 1)^2)/169`;
for `T = 100`: `-10202/169` = -60.366863905... . A number drawn at every draw: every point is `(1, 0)`; one merged
point; the degenerate rule gives `P* = (1, 0)` = `P_1`, `P_0 = (12/13, 1/13)`; score `2/169` = 0.011834319... .
Curved paths, pinned by an independent 50-digit computation (mpmath; the moments solved by LU; not either route), for a
number drawn exactly at the draws `t` with `t mod 7 = 0`, `t = 1 .. T`: `T = 60`, `M = 26` (26 retained knots): score
-0.192448618398992; `T = 90`, `M = 52` (52 retained knots): score -0.322275132408864 (agreement required within the
tolerance above).

**P-spline**, pinned by an independent exact solve (the cubic B-spline values as exact fractions, the normal equations
solved by elimination in fractions; not either route): never drawn: END 0, SLOPE 0. Drawn every draw: END 1, SLOPE 0.
Drawn in the last 13 draws of a 104-draw span only: END 0.6789575099808797, SLOPE 0.017599104500512816 (the exact
fractions are in the test file). FULL span of 110 draws (not divisible by 13; 9 intervals), drawn at positions `p` with
`p mod 5 = 0`: END 0.22730236264018744, SLOPE 0.0008178122647595338. A change to the earliest draw of the span changes
END; for W104 a draw outside the span changes nothing.

## 7. Refusals

Fewer earlier draws than "Needs": `MethodOutput(barrels={})`. MethodFailed for a non-finite value. Any view but the
unordered view, or a game not declared, refused.

## 8. Tests and limits

The template's generic cases (the interface check of every variant); the known answers; planted faults for each rule
(the plane's unit, the merge of equal points, `h`, the natural end conditions, the two next points, the score's sign;
the knot spacing, lambda, the penalty order, the target position, END against SLOPE, the span). Cost (to be
measured before the build is committed; the owner decides): Estimates: the P-spline's matrix `B'B + lambda D'D` is the
same for every number of a barrel, so one solve of at most about 40 unknowns a barrel, both routes: milliseconds a call.
The parametric spline: per number one tridiagonal solve of at most 51 unknowns (route 1) and one scipy spline (route 2):
of the order of 10 to 50 ms a call. Both far under E_033's measured 1.2 s; a first fill of all six variants of the order
of a minute of calculation, seconds elapsed. Limitations: rate and scaled absence are different dimensionless
quantities; their relative scaling (both in 13-draw windows) is a stated choice, and the absence axis is unbounded, so a
long absence can dominate; the score, a difference of squared distances, is a separation-weighted signed projection, not
a probability; `h` is a fixed exploratory step, not a true map from arc length to draw time. The P-spline's continuation
past the data is set by the penalty and is not guaranteed straight.

## 9. Dependencies and output

`src/methods/E_037/` with `__init__.py`, `core_v1.py`, `variants.py` and six variant folders, made from the template.
numpy and scipy only (already required). No helper declared; nothing existing changed. Tests
`tests/test_research_method_E_037.py`. A forecast holds a float score for every number of each barrel.

END.
