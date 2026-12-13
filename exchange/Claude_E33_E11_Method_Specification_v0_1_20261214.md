# Method specification v0.1: E_33 (each number's own rhythm) and E_11 (abrupt changes in a number's rate)

Version v0.1, 14 December 2026. Written by the Claude web chat **on Opus 5.5** (Fable exhausted; the owner's GO to
specify, 00:11, decision log entry 1120; the reviewer is asked to be extra vigilant). One document for two families,
as E_12, E_28 and E_31 shared one. Selected under the owner's batch rule (entries 1116 to 1118). Built from
`a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`. Authorises no code: the build needs its own GO.

## 0. Differences from what the owner decided or was shown before (entry 1036)

1. E_33 scores the rhythm alone (each number's fitted wave at the target, the constant left out), as E_58 does; the
   constant would be the number's frequency in the window, which E_1 and E_7 already measure.
2. E_33's only restraint on capacity is "two whole periods in the span" (the slowest rhythm allowed); no amplitude
   shrinkage (earlier described as "a minimum of whole periods and/or shrinkage"; the reviewer advised against
   piling up regularisers).
3. E_11's settings not shown before: a prior strength of 2 draws centred on the barrel's fair rate; a minimum of 52
   earlier draws; floating point (as the installed floating-point methods, E_6, E_9 and others).
4. E_11's cost: the estimate shown (about 3 to 5 minutes elapsed for a first fill) was route 1 alone; verify()'s
   second route about doubles it (section 8). Still once only; about two seconds a new draw.
5. Family numbers and variant names are proposed here for the owner (section 1).
6. E_33 imports public constants and one public function of `_shared/wave_fit_v1.py` (section 9), unchanged, so
   E_58 and E_59 are untouched (the owner's standing rule, entry 1119).

## 1. Identity

| Family | Variant (proposed) | Fixed settings | Needs |
|---|---|---|---|
| E_033 Fourier and Harmonic Occurrence Forecasts | `HARMONIC_OWN_FULL_V1` | span: every earlier draw | 104 |
| E_033 | `HARMONIC_OWN_W104_V1` | span: the latest 104 draws | 104 |
| E_033 | `HARMONIC_OWN_W52_V1` | span: the latest 52 draws | 104 |
| E_011 Change-Point Segmented Propensities | `BOCPD_H52_V1` | hazard 1/52 | 52 |
| E_011 | `BOCPD_H208_V1` | hazard 1/208 | 52 |

Both games, each barrel the game defines (Powerball: main and Powerball; Oz Lotto: main), never pooled. The
unordered view. "Needs" is the same in both games.

## 2. The question and the idea

**E_33.** Does each number rise and fall on a rhythm of its own, counted in draws? E_58 and E_59 test one rhythm
shared by the whole barrel (their specification leaves "per-number rhythms each with its own frequency" to E_33).
With E_33 the four variants form a two-by-two: shared or own rhythm, whole history or recent window. Established
mathematics: least-squares harmonic regression. The hypothesis is speculative. **Known weakness, stated plainly:**
choosing each number's frequency from about 250 steps fits noise; the chosen wave's amplitude is inflated by the
choice. That is what the walk-forward measures; a null is the expected outcome.

**E_11.** Is each number's chance of being drawn constant for stretches and then changed abruptly at draws no one
announces? No installed method tests abrupt change (E_6 and E_9 forget smoothly; E_8 pools fixed periods; E_10
contrasts two fixed windows; E_12 is a cross-number link). Established mathematics: Bayesian online change-point
detection (Adams and MacKay, 2007) with a Beta-Bernoulli rate, computed exactly over every possible time of the last
change (no cap: the owner, 00:06; the reviewer, entry 1119). The hypothesis is speculative.

## 3. The calculation

**Common.** For a barrel with `n` numbers of which `k` are drawn each draw, the earlier draws `D_1 .. D_T` (oldest
first); `x_i(t)` is 1 if number `i` is in `D_t`, else 0. Higher scores are better. Exact ties between numbers arise
and are kept; the engine's tie order applies.

**E_33**, per number `i`, with span `L` = `T` (FULL) or `min(T, 104)` or `min(T, 52)`:

1. Lags: `D_s` has lag `l = T + 1 - s`; the target is lag 0; the span is lags 1 .. L.
2. The grid of E_58: step `m` from `lowest_step(L)` = ceiling(1024 / L) to 256 (frequency pi m / 256; period 512 / m
   draws; two whole periods must fit in the span). Regressors `C(l) = COSINE[(m l) mod 512]` and
   `S(l) = COSINE[(m l - 128) mod 512]`; at `m = 256` (the Nyquist step, period 2) `S` is 0 at every lag and is left
   out, so the fit has a constant and `C` only.
3. For each `m`: ordinary least squares of `x_i(1..L)` on a constant, `C` and `S`, in exact fractions. The fit is
   possible when its normal-equation matrix has a non-zero determinant (exactly); a step where it is not is
   ineligible for that number.
4. Explained sum of squares `ESS_i(m)` = the residual sum of squares of the constant alone minus that of the fit.
   **Each number's step:** the eligible `m` with the largest `ESS_i(m)`; equal values go to the lowest `m`.
5. **Score:** the fitted wave at lag 0 without the constant: `b_C * COSINE[0] + b_S * COSINE[384]` =
   `b_C * 1000000` (the sine is 0 at lag 0), returned as a float of the exact fraction, as E_58 does.
6. A number never drawn, or drawn every time, in the span has `ESS_i(m) = 0` at every step and `b_C = 0`: step
   `lowest_step(L)`, score 0. No eligible step for a number (not expected with `L >= 52`): MethodFailed naming the
   number, span and target.

**E_11**, per number `i`, with hazard `H`, fair rate `q = k / n`, prior `Beta(a0, b0)`, `a0 = 2q`, `b0 = 2(1 - q)`:

1. **The model.** Draws fall into segments; within a segment the number's chance is a constant `p`, drawn afresh from
   `Beta(a0, b0)` when the segment begins. Before each draw after the first, a new segment begins with chance `H`,
   independently of everything else; **a change is placed before the draw it starts** (the reviewer's point 2). The
   first draw starts the first segment.
2. **Route 1 (the forward recursion).** `w_t(r)`, r = 1 .. t: after `x_i(1..t)`, the chance that the segment holding
   draw `t` holds exactly its last `r` draws; with `k_r` = the number of 1s among them. Before draw `t + 1`:
   `pi(0) = H`, `pi(r) = (1 - H) w_t(r)` (for t = 0: `pi(0) = 1`). Each state's chance of a 1:
   `rho(r) = (a0 + k_r) / (a0 + b0 + r)`. Update: `w_{t+1}(r + 1)` proportional to `pi(r) rho(r)` if the draw holds the
   number, else `pi(r)(1 - rho(r))`, normalised. Every r is kept: no cap, no pruning.
3. **Score:** the predictive chance at the target, `sum over r of pi(r) rho(r)` at `t = T`. It includes the chance
   `H` of a change just before the target (which then scores `q`) (the reviewer's point 2). Scores, not a probability
   vector (the marginals of a seven-number draw do not form one).
4. **Floating point** (float64), in a fixed order of operations; as the installed floating-point methods.
5. **The reviewer's points carried:** no cap, so its mass question does not arise (points 1 and 3; the hazard's
   expected segment lengths, 52 and 208 draws, hold exactly in this uncapped model); with no real change the score is
   not exactly the shrunk long-run rate, since chance runs raise the chance of a change (point 4); a planted change
   shows a responsive score, not guaranteed detection (point 5).

## 4. Earlier draws only, and determinism

The engine gives each call only the draws before the target; neither family keeps anything between calls; each
recomputes from the earliest draw. E_33 is exact: identical on every PC. E_11 has no randomness and no seeds; its
floating point is reproducible on a given numpy build, like the installed floating-point methods.

## 5. The second, independent check (verify())

**E_33:** the same fits solved a second way: Gaussian elimination on the raw (uncentred) normal equations, against
route 1's centred sums and Cramer's rule; the chosen steps and the scores must be equal exactly.

**E_11:** a different route to the same posterior, in logs: `F(t)` = the chance of `x_i(1..t)`, by
`F(t) = sum over s = 1..t of F(s - 1) c_s (1 - H)^(t - s) ML(s..t)`, `F(0) = 1`, `c_1 = 1`, `c_s = H` for s > 1,
`ML(s..t)` the Beta-Bernoulli marginal likelihood of draws s..t in closed form (Beta functions of the counts). The
last segment starts at `s` with chance proportional to `F(s - 1) c_s (1 - H)^(T - s) ML(s..T)`; the score is
`H q + (1 - H) sum over s of that chance times (a0 + k_s) / (a0 + b0 + T - s + 1)`. Equal to route 1 within a
relative 1e-9 for every number, else verify() refuses.

## 6. Known answers

**E_11** (Powerball main: q = 1/5, a0 = 2/5, b0 = 8/5), worked by enumerating every segmentation in exact fractions,
not by either route:

| Earlier draws of the number | Hazard 1/52 | Hazard 1/208 |
|---|---|---|
| 1 | 6/13 = 0.461538462 | 121/260 = 0.465384615 |
| 0 | 7/52 = 0.134615385 | 139/1040 = 0.133653846 |
| 1, 0 | 6207/18200 = 0.341043956 | 20107/57824 = 0.347727587 |
| 1, 1 | 9223/15600 = 0.591217949 | 30091/50336 = 0.597802765 |
| 0, 0, 1 | 2236421/7795450 = 0.286887992 | 138171623/490321000 = 0.281798297 |

Check of the first by hand: after one draw holding the number, `pi(0) = 1/52` scores `1/5`, `pi(1) = 51/52` scores
`(2/5 + 1)/3 = 7/15`: `1/260 + 357/780 = 6/13`. The tests call the core at these short histories (below the
variant's minimum, so through the core, not compute()), and add: a planted jump (a long stretch at the fair rate,
then a stretch drawn every draw) raises the score sharply within a few draws; a change to an earlier draw changes a
score.

**E_33:** (a) a number drawn exactly every second draw in a span of 104, last drawn at lag 2: its step is 256, its
fit is `1/2 + (1/2)(C/1000000)`, its score exactly 1/2; last drawn at lag 1 instead: score exactly -1/2. (b) a
number never drawn in the span: score 0, step `lowest_step(L)`. (c) a known pure rhythm at step 26 (period about
19.7) planted as a 0/1 pattern: step 26 chosen. (d) two numbers whose histories differ only in the earliest draw of
the span: different scores in FULL and W104; for W52 a draw outside the span changes nothing. The exact table of (c)
is worked with an independent exact least-squares solve in the test file, not by the core.

## 7. Refusals

Too little history: fewer earlier draws than the variant's "Needs" gives `MethodOutput(barrels={})`, as the
template. MethodFailed: E_33 with no eligible step for a number; E_11 with a non-finite value. Both refuse a view
other than the unordered view and a game not declared.

## 8. Tests and limits

The template's generic cases; the known answers above; a planted fault for each rule (E_33: the tie to the lowest
step, the Nyquist sine left out, the constant left out of the score, the span; E_11: the change before the draw, the
target's `H q` term, no cap, the prior's centre and strength, verify's tolerance).

**Cost, measured in the cloud on invented draws** (E_11 route 1, one Powerball main pass over 1595 draws: 0.43 s on
one core): a first fill of both E_11 variants in both games, verify() included, about 6 to 10 minutes elapsed on
the 3900X at 10 workers; about two seconds a new draw. E_33: about E_58's cost per variant at most (E_58 already
fits every number at every step over the whole history); measured before the build is committed. Accepted by the
owner (00:11).

**How the ideas and settings were chosen:** with the history in view, as for every method; the hazards (52 and 208,
matching E_9's and E_17's memories), the prior strength (2) and E_33's spans (matching E_59's) were fixed before any
run on real draws and are not tuned.

## 9. Dependencies and output

`src/methods/E_033/` and `src/methods/E_011/`, each: `__init__.py`, `core_v1.py`, `variants.py`, and one folder per
variant with `method.py` and `VARIANT.json`, made from the template. **E_033 declares `_shared/wave_fit_v1.py` as a
helper and imports only its public names** (`COSINE`, `STEPS`, `QUARTER`, `lowest_step`, `cosine_digest`), unchanged;
its per-number fit is its own code in `E_033/core_v1.py`. E_011 imports numpy and scipy's `betaln` (both already
required). No other file changes: no engine, template, helper or existing method (entry 1119). A forecast holds a
score for every number of each barrel; no probability vector. Tests: `tests/test_research_method_E_011_E_033.py`.
The method template README's step 7 (the retired `Install.bat`) is corrected with the build.

END.
