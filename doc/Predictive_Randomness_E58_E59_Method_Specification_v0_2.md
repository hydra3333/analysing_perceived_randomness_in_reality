# Method specification: E_58 and E_59 - the Coupled Latent-Wave Field, with and without conditioning (v0.2)

1 December 2026. Written by the Claude web chat (v0.1 on Fable, High; v0.2 on Opus). **Status: RATIFIED by the
project owner, RAT-117 (decision log entry 579, 2 December 2026), with YES to questions 1 to 5 and question 6
answered by his names: the variants are `DBB_PILOT_WAVE_ALL_V1`, `DBB_PILOT_WAVE_W104_V1` and
`DBB_PILOT_WAVE_W52_V1` ("DBB": de Broglie-Bohm), and each family's title ends "(de Broglie-Bohm pilot-wave
inspired)"; and the GO for its implementation.** Its candidate is
`exchange/Claude_E58_E59_Method_Specification_v0_2_20261201.md` (`03f5ccf`), which had the reviewer's FINAL PASS
(the shared stage 6 document, turn 23, `6ff53d5`); only this status paragraph and the three variant names differ.
The owner's decision behind it is decision log entry 574. It follows
`a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md` (RAT-102) and the form of the ratified E_45
specification (RAT-113). Its sources are the catalogue's E_58 and E_59 (R1 v0.4 and R2 v0.5: C-PW2 and C-PW3), and
the pilot-wave mathematics both AIs worked out and reconciled
(`exchange/ChatGPT_Pilot_Wave_Mathematics_v0_1_20261201.md`,
`exchange/Claude_Pilot_Wave_Mathematics_v0_1_20261201.md` and the reply). The scratch calculations behind every
figure here are in `exchange/CLAUDE_WEB_TOOLS/e58_e59/`; they use invented draws only and are not the method's code.
The variant names in this text were changed from the candidate's `WAVE_...` to the owner's `DBB_PILOT_WAVE_...`;
section 12's history and the scratch files keep the old names.

## 0. In short, for the owner

- **The question.** Is there one hidden rhythm, counted in draws, that all the numbers of a barrel rise and fall to,
  each number with its own timing? That is what a coupled wave says, once the mathematics is done (section 2).
- **E_58** finds the one rhythm that best fits the whole history, works out each number's timing from the whole
  history, and ranks the numbers by where each stands on its wave at the next draw. Nothing corrects it draw by draw.
- **E_59** uses the same search for the rhythm over the whole history, but takes each number's timing from the
  latest draws only (the latest 104, or the latest 52), re-estimated afresh at every draw. If the hidden wave keeps
  perfect time for years, E_58 should do better; if its timing drifts, E_59 should. **The comparison is not quite
  one factor:** E_59 also allows only rhythms with two full periods inside its shorter span, so very slow rhythms
  that E_58 may pick are not open to it (section 2.4). It is a fair, paired description, not a clean experiment.
- **Together (agreed by both AIs, turn 21).** One specification, one helper file, one build and one review, with
  E_58 and E_59 as two separate families (separate identities, switches and results): E_59 is E_58's own
  calculation with one extra setting, so a second build would repeat the first. The reviewer's other form of E_59
  (the draw nudging the wave) is kept, named, for later (section 9).
- **Honest expectation.** On fair draws every method's expected hits are exactly chance's, whatever it ranks; the
  invented-world runs agree (section 8). Only strong planted waves were tried, and they were found; nothing here
  shows that weak ones could be. This is the adventurous method you
  asked for, tested properly; it is not a likely winner.

## 1. Identity

- **Family E_58,** Unconditioned Coupled Latent-Wave Field (C-PW2). Folder `src/methods/E_058/`; `METHOD_ID = 'E_58'`.
- **Family E_59,** Draw-Conditioned Coupled Latent-Wave Field (C-PW3). Folder `src/methods/E_059/`;
  `METHOD_ID = 'E_59'`.
- **Variants (names proposed, for the owner to give):**

| Family | Variant | Timing taken from | Slowest rhythm searched | Needs earlier draws |
|---|---|---|---|---|
| E_58 | `DBB_PILOT_WAVE_ALL_V1` (the only one) | all earlier draws | two full periods in the whole history | 104 |
| E_59 | `DBB_PILOT_WAVE_W104_V1` (primary, declared in advance) | the latest 104 draws | a period of 51.2 draws | 104 |
| E_59 | `DBB_PILOT_WAVE_W52_V1` (secondary) | the latest 52 draws | a period of 25.6 draws | 104 |

- Both games; every barrel of the game, each on its own (the Powerball barrel by equality of the number, as E_45).
  The unordered view, no dates. Scores only, no probability (section 2.2 says why a probability is not claimed).
- All three need 104 earlier draws, so all three are scored on exactly the same targets: the comparison is paired
  (a description, not a significance test).
- **Shared code:** one helper, `src/methods/_shared/wave_fit_v1.py`, used by both families and declared by each
  variant in its `VARIANT.json` helper list. It is not part of the engine's fingerprint (the engine leaves out
  `src/methods` except `_common`), so the engine is not rebuilt; it is part of every declaring variant's fingerprint,
  so once installed it is frozen, and any change is a new file (`wave_fit_v2.py`) and new revisions, as usual.
- **Not in these families:** per-number rhythms each with its own frequency (E_33's ground); more than one shared
  rhythm at once, and the back-action form of conditioning (both kept for later, section 9).

## 2. The question and the idea

### 2.1 What a coupled wave says about the numbers (mathematics; agreed by both AIs unless marked)

The catalogue's construction: a barrel of n numbers has a complex state `psi` with one amplitude a number and
`sum |psi_i|^2 = 1`; it moves by `psi(t+1) = U psi(t)` with `U` unitary; the weight of number i at draw t is
`w_i(t) = |psi_i(t)|^2`. A free `U` has far more settings than a few hundred draws can fix, so the catalogue asks
for a restricted first form, and the reviewer proposed low rank: `U = exp(-i H)`, `H = V Lambda V*`.

**The smallest coupling that does anything is rank one:** `H = omega v v*` with `v` a unit vector. Then (Claude's
working; three lines, checked numerically in the scratch folder):

    psi(t) = u + c v exp(-i omega t),   with  c = v* psi(0)  and  u = psi(0) - c v  (so v* u = 0)
    w_i(t) = |u_i|^2 + |c v_i|^2 + 2 Re( conj(u_i) c v_i exp(-i omega t) )
           = a_i + b_i cos(omega t - phi_i),      a_i >= b_i >= 0,   sum a_i = 1
    sum over i of  b_i exp(i phi_i)  =  2 c (u* v)  =  0

In words: **every number's weight is a constant plus one sinusoid, all at the same frequency omega, each with its
own size and timing, and the sinusoids cancel across the barrel at every draw.** The converse holds too: any such
set of weights with `a_i >= b_i` comes from some `psi(0)` and `v` (the reviewer's independent construction, turn 21:
put `d_i = (b_i/2) exp(i phi_i)`; take `x_i, y_i >= 0` with `x_i + y_i = a_i` and `x_i y_i = b_i^2/4`; `u_i =
sqrt(x_i)` and `q_i` with `|q_i|^2 = y_i`, `conj(u_i) q_i = d_i`; then `u* q = sum d_i = 0`, `|u|^2 + |q|^2 = 1`,
and `v = q/|q|`, `c = |q|`, `psi(0) = u + q`; `q = 0` is the constant case). So the whole content of the rank-one
wave field is "one shared rhythm, zero-sum". That is what distinguishes it from E_33-style models, where each number
has its own rhythm: here the evidence for the frequency is pooled across the whole barrel.

Only integer draws are seen, so frequencies are meaningful only from 0 to pi (a period of two draws); a faster
wave looks exactly like a slower one. The time axis is the draw number alone.

### 2.2 The legal reading of the weights (the reviewer's construction, adopted)

Weights are not a draw of k numbers. The reviewer's product-weight law is the legal reading:
`P(S) = prod_{i in S} w_i / e_k(w)` over sets S of k numbers. Under it the chance that number i is drawn rises with
`w_i`, so **ranking the numbers by weight is ranking them by chance of being drawn**; near fair,
`p_i ~ (k/n)(1 + d_i (n-k)/(n-1))` for `w_i = (1 + d_i)/n` (checked numerically: the order is the same and the
formula's error is about 0.0001 for swings of a few percent). For the Powerball barrel (k = 1) the law is simply
`p_i = w_i`.

**No probability is put out.** What the method fits is a first-order surrogate (2.3), meant for the order of the
numbers and not for calibrated chances. Scores only, as E_45; ranks, TOP and WORST come from the one ranking.

**Why the scores are a lawful wave's ranking (the reviewer's interpretation, turn 21; an argument, not a code
path).** Write the fitted harmonic of number i as `r_i(l) = alpha_i cos + beta_i sin` (unscaled regressors);
`sum alpha_i = sum beta_i = 0`. Choose a small common scale, for example
`lambda = 1/(1 + max_i(|alpha_i| + |beta_i|))`, and put `w_i(l) = (1 + lambda r_i(l))/n`: positive at every phase,
summing to one, so by the converse of 2.1 a lawful rank-one wave with a uniform baseline. At the target (`l = 0`) it
orders the numbers exactly as `alpha_i`, which is the score, and the product-weight law keeps that order. This
explains what the scores mean; it is not a fit of that wave, and no `psi`, `lambda` or probability is built.

### 2.3 What is fitted, and why least squares

Under the product-weight law the exact slope of the log-likelihood in the log-weights is `X_i - p_i` (the
reviewer's result), where `X_i` is 1 if number i was drawn and 0 if not. About the fair law the local
log-likelihood is quadratic in the zero-sum directions, proportional to the squared Euclidean norm (the reviewer,
turn 21), so for small waves the best fit is a least-squares fit of the indicators `X_i(t)` on `cos(omega t)` and
`sin(omega t)`. This specification takes that first-order form as the method. **It is a first-order surrogate, not
an exact fit of a normalised wave or of its legal set law**; E_58 is "the rank-one first-order harmonic reference"
and E_59 its windowed counterpart. The full non-linear complex-wave fit is kept for later named variants (section 9):

- for each number, ordinary least squares of its 0/1 history on a constant, a cosine and a sine at one frequency;
- the frequency is the one, from a fixed grid, at which the fit explains most, summed over all numbers of the barrel;
- the score of a number is its fitted wave at the target draw, the constant left out.

Three declared consequences. (1) The zero-sum property of 2.1 holds exactly without being imposed: every draw has
exactly k numbers (so `sum N_i = L k`, `sum P_i = k a`, `sum Q_i = k b`, hence `sum U_i = sum V_i = 0`), and **the
exact scores sum to exactly zero**; the floats handed to the engine, each rounded once, need not. (2) `a_i >= b_i` is
not imposed, and (3) **the constant is fitted and then left out of the score,** so that a number drawn more often
than others over the whole history gains nothing from that alone (E_1's question). **Both are deliberate
restrictions: the order they give can differ from the order of a constrained full fit with its constant kept.** The
scores rank the rhythm alone, which is the question asked; the table in step 2 of section 3 is an exact rational
surrogate for the cosine, not an exact unitary evolution.

### 2.4 What "conditioned" means in E_59

The catalogue allows three kinds of E_59: a Bayesian update, a measurement-like map, or a learned state-space
filter, as distinct versioned variants. **This specification takes the simplest: finite-window re-estimation of
the harmonic state at each forecast origin** (agreed by the reviewer, turn 21). The rhythm (omega) is chosen from
the whole history, as in E_58, and the **state** (each number's size and timing) is estimated afresh from the latest
W draws only. Nothing later than draw N-1 is ever used. It is not exact back-action, not a literal measurement and
not a proved constant-gain state-space recursion; and because the whole-history frequency is chosen anew at each
origin, the estimator as a whole has not forgotten all old draws.

**What the pair compares (W-C03).** With W equal to the whole history E_59 would be E_58 exactly. As specified, E_59
differs from E_58 in **two** things, not one: (1) **coefficient memory**, the timing taken from the latest W draws;
and (2) **frequency eligibility**, since two full periods must fit in the span used: E_58 searches from step
`ceiling(1024/T)` (step 10 at T = 104, step 3 at T = 450), `DBB_PILOT_WAVE_W104_V1` from step 10,
`DBB_PILOT_WAVE_W52_V1` from step 20. When the whole-history best step lies outside an E_59 variant's band, that
variant uses a different rhythm. (At T = 104 `DBB_PILOT_WAVE_W104_V1` equals E_58 exactly; `DBB_PILOT_WAVE_W52_V1`
need not.) Both bands are kept: each refuses rhythms too slow for its own span, and E_58 must not be denied slow
waves. A common-band comparison could be a later diagnostic, never a gate, and is not added now. **So E_58 against
E_59 is a paired description, not a clean single-factor test.**

### 2.5 The reviewer's other form of E_59: kept for later, and why (agreed, turn 21)

The reviewer proposed a measurement-like map: after each draw, `psi_i <- psi_i exp(eta a_i / 2)` renormalised, with
`a_i = X_i - p_i`, then `psi <- U psi`. **v0.1's first-order reading of it was wrong and is withdrawn.** It said the
part across the wave accumulates a hot-or-due count for ever and the part along it is a constant-gain filter with
gain about `2/W`. The reviewer's derivation (turn 21) shows otherwise: about a uniform stationary reference, with
the normaliser and the product-weight feedback included (`E[r] = -B dw`, `B = k(n-k)/(n-1)`), a real non-rotating
direction is damped by `1 - eta B/n` a draw for small positive eta (anti-damped for negative eta); accumulation
appears only if `p` is replaced by a fixed fair `p`, or in special undamped directions; and the along-wave gain
depends on the state, eta, B, the geometry and the phase, so there is no general `eta ~ 2/W` equivalence. The map
can learn a static tilt as well as an oscillation: a legitimate, distinct hypothesis, not a defect.

**The reason for taking the window first is simplicity alone:** the map needs a fitted complex state, its
conventions and a non-linear fit in floating point, where 2.4 is exact whole-number arithmetic that isolates
finite memory. The map, and the reviewer's Bayesian mixture over a frozen set of wave trajectories, are kept as
named later variants (section 9).

## 3. The calculation (one barrel, one target)

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, T >= 104, each a set of k numbers from `low..high`;
and the variant's span W (E_58: W = T; E_59: W = 104 or 52). All arithmetic is in whole numbers and exact fractions.

1. **Lag.** The target is lag 0; the newest earlier draw is lag 1; `D_s` has lag `T + 1 - s`. The engine's reader
   supplies consecutive draw numbers and refuses a gap, so lag is a difference of draw numbers.
2. **The table.** `c[j]` = the nearest whole number to `1,000,000 * cos(pi * j / 256)` for j = 0..511 (so
   `c[0] = 1000000`, `c[128] = 0`, `c[256] = -1000000`). It was worked out once by exact rational arithmetic
   (pi as a fraction to 49 decimal places; the cosine series summed until a term is below `10^-30`; rounding half
   away from zero; the first quarter computed and the rest filled by the symmetries) and is **frozen as a literal
   tuple in the helper**, so it never depends on a PC's mathematics library. Its pin: the SHA-256 of the 512 values
   written as ASCII decimals joined by commas, no spaces, no newline, is
   `8f4425a979028a1030991445770e04b1d342f714e7ccbc3f2ba3f161c58ba3f0`. Tests check that pin, that every entry
   equals `round(1000000 * math.cos(pi * j / 256))`, the symmetries `c[j] = c[512-j]` and `c[j] = -c[j+256]`, and
   the sine's sign (`S(1) = c[0] = +1000000` at step 128). The scale and the table are never changed silently.
3. **The regressors at frequency step m** (m = 1..256; frequency `pi * m / 256`, period `512 / m` draws), at lag l:
   `C(l) = c[(m * l) mod 512]` and `S(l) = c[(m * l - 128) mod 512]`. At m = 256, `S` is 0 at every lag and is left out.
4. **A fit over the L latest draws (lags 1..L) at step m.** Over those lags: `a = sum C`, `b = sum S`,
   `aa = sum C*C`, `bb = sum S*S`, `ab = sum C*S`. For each number i: `N_i` = how many of those draws hold i;
   `P_i` = the sum of `C(l)` over the lags of the draws that hold i; `Q_i` likewise with `S`. Then

       Scc = L*aa - a*a      Sss = L*bb - b*b      Scs = L*ab - a*b      D = Scc*Sss - Scs*Scs
       U_i = L*P_i - N_i*a   V_i = L*Q_i - N_i*b
       explained(L, m) = sum over i of ( Sss*U_i*U_i - 2*Scs*U_i*V_i + Scc*V_i*V_i ) / ( L * D )
       wave_i(L, m)    = 1000000 * ( Sss*U_i - Scs*V_i ) / D

   At m = 256: `explained = sum U_i*U_i / (L * Scc)` and `wave_i = 1000000 * U_i / Scc`. These are the ordinary
   least-squares results with a constant in the fit: `explained` is the regression sum of squares summed over the
   numbers, and `wave_i` is the fitted wave of number i at lag 0 (where the cosine is 1 and the sine 0), in units of
   chance. A step with `D <= 0` (or `Scc <= 0` at m = 256) over either span used (the whole history, or the
   variant's span) is not a candidate, the same way in both routes.
5. **The frequency.** The candidates are the steps m from `ceiling(1024 / W)` to 256: two full periods must fit in
   the span the timing is taken from. Among them `m*` is the step with the greatest `explained(T, m)`, **always
   judged on the whole history** and compared exactly as fractions; equal values go to the lowest m. (E_58 and
   E_59 search the same way; their bands differ at the slow end, 2.4.) If no step is a candidate the method raises
   the declared `MethodFailed` with the reason; it never falls back to a guess.
6. **The scores.** `score(i) = wave_i(W, m*)` for every number of the barrel, as an exact fraction, handed to the
   engine as one correctly rounded finite float each (`float(Fraction)`, as E_3 does). A number not drawn in the
   span scores 0. The exact scores sum to 0 (2.3); the floats need not.

## 4. Earlier draws only, determinism, and the contract

- Only draws before the target are read; the target's own result is never an input (N-1 isolation, unchanged). The
  frequency search and the fit are redone from scratch at every target from that target's earlier draws only.
- No randomness, no seed, no dates, no stored state between targets, no floating point before the last step.
  Ties in the frequency go to the lowest step; ties in the scores are the engine's to break by its own rule.
- Each barrel separately; games never pooled. The ranking is one ranking: TOP and WORST are its two ends.
- The template's interface unchanged (template impact: none): `compute` and `verify`; the template's `_config`,
  task, view, no-date and target checks kept; both games' profiles; with too few earlier draws,
  `MethodOutput(barrels={})`; scores only, `{'kind': 'NONE'}` for probability and no diagnostics; `verify` checks
  the status, the score types and that every float equals the exact score correctly rounded. No engine code.

## 5. The second, independent check

`verify` recomputes the step `m*` and every score by a differently written route and requires exact equality:
the draws held as bit masks and taken lag by lag; the three-by-three normal equations (constant, cosine, sine;
two-by-two at m = 256) built uncentred and solved by elimination in fractions; `explained` taken as the fitted sum
of squares less `N_i * N_i / L`. The scratch folder has both routes; they agree exactly on every case tried. The
scratch second route is about six times slower than the first; the built one is to be laid out to cost about the
same (section 11).

## 6. Known answers (by hand from section 3; checked by the scratch calculation; P, S, A and K also by the reviewer)

Invented draws. Groups of three numbers: `G1 = {1,2,3}`, `G2 = {4,5,6}`, `G3 = {7,8,9}`, `G4 = {10,11,12}`;
`H1 = {13,14,15}`, `H2 = {16,17,18}`, `H3 = {19,20,21}`, `H4 = {22,23,24}`; and a filler of the barrel's four highest
numbers, drawn every time (so each draw has seven numbers). For the Powerball barrel the same with single numbers:
1, 2, 3, 4 for the G groups and 5, 6, 7, 8 for the older wave below.

**Why these can be done by hand.** A cycle of four is a period of four draws: step m = 128, where `C` runs
`0, -1, 0, +1` (times 1,000,000) at lags 1, 2, 3, 4 and `S` runs `+1, 0, -1, 0`. Over a span that is a multiple of 4
both sum to zero and are at right angles, so the fitted wave at lag 0 of a number is `2/L` times (its appearances
at lags divisible by 4, less its appearances at lags that leave remainder 2).

**Answer P (a steady wave; 104 draws: G1, G2, G3, G4 in turn with the filler; the newest draw is G4).** G1 is due
at lag 0. All three variants: `m* = 128`, with `explained = 156` for the main barrel (each of the twelve G
indicators explains `L/8 = 13`). **It is not a perfect fit** (v0.1 said so wrongly): a 0/1 cycle of four also has a
period-two harmonic. Each indicator's centred total is `3L/16 = 19.5`; step 128 explains two thirds of it, and the
remaining third sits at step 256 (`explained = 78` there), so step 128 wins. Scores: **G1 +1/2,
G2 0, G3 -1/2, G4 0, every other number 0, the filler 0** (a number drawn every time has no wave). Powerball barrel:
1 scores +1/2, 3 scores -1/2, the rest 0. Both ranges (to 35 and to 47) give the same.

**Answer S (the old wave stops; 208 draws: the first 156 are G1..G4 in turn, the latest 52 are H1..H4 in turn, the
filler throughout; the newest draw is H4).** `m* = 128` for all three (confirmed by the scratch search). At lag 0
the old cycle would be at G1 and the new one is at H1.

| Variant | G1 | G3 | H1 | H3 | G2, G4, H2, H4, all others |
|---|---|---|---|---|---|
| E_58 `DBB_PILOT_WAVE_ALL_V1` (208 draws) | +3/8 | -3/8 | +1/8 | -1/8 | 0 |
| E_59 `DBB_PILOT_WAVE_W104_V1` (52 old, 52 new) | +1/4 | -1/4 | +1/4 | -1/4 | 0 |
| E_59 `DBB_PILOT_WAVE_W52_V1` (new only) | 0 | 0 | +1/2 | -1/2 | 0 |

By hand: G1 appears 39 times at lags divisible by 4 in the whole history, so `2 * 39 / 208 = 3/8`; H1 appears 13
times, `2 * 13 / 208 = 1/8`; in the latest 104, 13 each, `2 * 13 / 104 = 1/4`; in the latest 52, H1 13 times,
`2 * 13 / 52 = 1/2`, and G1 not at all. **This is the difference between the two families in one table:** E_58 still
puts the wave that stopped a year ago at the top; E_59's shorter span has forgotten it. Powerball barrel: 5..8 as
the old cycle and 1..4 as the new give the same figures.

S's `explained` at step 128 over the whole history is 195 (main barrel); the Powerball barrel's figures are the main
barrel's divided by three (one number a group), with the same steps and scores.

**Answer A (period two; 104 draws alternating `A = {1..7}` and `B = {8..14}`, starting with A, so the newest draw is
B; the Powerball barrel alternating 1 and 2).** The only answer that exercises the step-256 branch. All three
variants: `m* = 256`; every number of A **+1/2**, every number of B **-1/2**, all others 0; `explained = 364` for
the main barrel (14 alternating indicators, each `104/4`) and 52 for the Powerball barrel. Powerball: 1 +1/2, 2 -1/2.

**Answer K (one legal draw repeated 104 times).** Every score 0 and every step's `explained` 0, so every step ties
and the lowest is chosen: **`m* = 10` for E_58 and `DBB_PILOT_WAVE_W104_V1`, `m* = 20` for
`DBB_PILOT_WAVE_W52_V1`**. The test checks the selected step itself (an internal value), not only the scores: it is
the test of the lowest-step rule and of the bands.

**Answer D (it tells the whole-history search from a search on the span; 208 draws: the first 156 are G1..G4 in
turn, the latest 52 alternate H1 and H2, the filler throughout; the newest draw is H2).** P and S cannot catch the
fault "frequency searched on the variant's own span", because there both searches give step 128. Here they differ.
The whole history's best step is 128 (`explained` 175.5 against 107.25 at step 256), so all three use step 128:

| Variant | G1 | G3 | H1, H2, G2, G4, all others |
|---|---|---|---|
| E_58 `DBB_PILOT_WAVE_ALL_V1` | +3/8 | -3/8 | 0 |
| E_59 `DBB_PILOT_WAVE_W104_V1` | +1/4 | -1/4 | 0 |
| E_59 `DBB_PILOT_WAVE_W52_V1` | 0 | 0 | 0 |

By hand: the G figures as in S; H1 and H2 sit at even and odd lags, where step 128's cosine sums to zero over the
span and its sine is zero at even lags, so they score 0. **The fault** (`DBB_PILOT_WAVE_W52_V1` searching its own 52
draws) picks step 256 and gives H1 +1/2 and H2 -1/2, so the test fails it at once. Powerball barrel: 5..8 as the old
cycle and 1, 2 alternating: 5 gives +3/8, +1/4, 0 and 7 gives -3/8, -1/4, 0; the rest 0. Ranges 35 and 47 agree.

**Answer Z.** For any history the exact scores sum to exactly zero, and relabelling the numbers relabels the scores
and leaves `m*` unchanged (checked on invented random draws of 150, 187 and 224 draws, all three variants). Tests
check the exact sum, not the sum of the stored floats.

**Later target, earlier change, short history** (the template's generic cases): the figures are fixed at
implementation from the same scratch calculation and listed in the test file's header, as for E_45.

## 7. Refusals

- Fewer than 104 earlier draws for the barrel: no forecast (the engine's first target takes care of it).
- A draw outside the barrel's range or of the wrong size: refused by the engine's reader before the method runs.
- No admissible step (cannot arise with 104 draws; guarded all the same): the method raises `MethodFailed` with the
  reason, it does not guess.

## 8. Tests and limits

**Tests (at implementation).** The template's generic cases and its named interface check for all three variants
and both games; answers P, S, A, K, D and Z through the core, and at least one through the engine on a fixture tree;
the table's pin, its agreement with the mathematics library, its symmetries and the sine's sign; both routes equal
on invented random histories; planted faults caught: an inconsistent sign of the cross term `Scs` in one route
(v0.1's "a wrong sign of the sine" is withdrawn: reversing the sine everywhere is a change of basis that leaves the
cosine coefficient and `explained` unchanged, so no score test can see it; the sine's sign is tested on the table
directly), the constant left in the score, the frequency judged on the span instead of the whole history (answer
D), the target included, a lag off by one, a tie sent to the highest step (answer K), and the wrong band (answer K).

**What the scratch runs on invented worlds show** (`scratch_invented_worlds.py`; read its header). Its limits: it
is floating point, not the method; ties in the TOP seven are broken by a tiny random jitter; the invented draws are
made by sequential weighted sampling without replacement (Gumbel top-k, i.e. Plackett-Luce), **not** the
product-weight law, so it plants an independently specified effect rather than testing self-recovery of the
method's own law; and each invented world gives one forecast (its last draw), not a walk-forward of hundreds.
Mean hits of the TOP seven at the next draw, 7 from 35, 450 draws:

| Invented world | E_58 all | E_59 W104 | E_59 W52 | W104 minus all (paired) | W52 minus all (paired) |
|---|---|---|---|---|---|
| Fair draws (800 worlds) | 1.401 +/- 0.033 | 1.413 +/- 0.032 | 1.387 +/- 0.032 | +0.011 +/- 0.039 | -0.014 +/- 0.042 |
| A steady shared wave, swing 0.35 in log-weight (600) | 1.668 +/- 0.043 | 1.675 +/- 0.042 | 1.630 +/- 0.042 | +0.007 +/- 0.046 | -0.038 +/- 0.051 |
| Slowly wandering timing, swing 0.45 (600) | 1.665 +/- 0.041 | 1.750 +/- 0.042 | 1.715 +/- 0.042 | +0.085 +/- 0.049 | +0.050 +/- 0.053 |
| Quickly wandering timing, swing 0.6 (600) | 1.498 +/- 0.039 | 1.598 +/- 0.038 | 1.618 +/- 0.042 | +0.100 +/- 0.047 | +0.120 +/- 0.054 |

Reading it as a description only: under fair draws the expected hits of any ranking are exactly 1.400 (7 times
7/35, hypergeometric; the Powerball barrel 1/20 per pick) whatever the history, so the fair row needs no
simulation and only confirms the script. All three find these strong planted waves. The paired differences lean
toward the shorter spans when the timing wanders, by about two of their standard errors at most: a lean, not a
finding. **The planted waves are very strong** (a swing of 0.35 moves a number's chance by roughly 30 percent
either way), and **these runs do not show that weak waves could be detected**; that is not tested here.

**Limits, stated plainly.**
- The method always finds a "best" rhythm, also in pure noise: choosing one frequency of about 250 guarantees a
  fit that looks like something. The fit's size is therefore **never** evidence and has no calibrated significance
  (an adjusted null for it could be studied separately, never as a gate). Evidence is only the forward record of
  ranks against chance, as for every method; a retrospective walk-forward is not the same as forward evidence.
- First-order form: the order of the numbers, not calibrated chances (2.2, 2.3).
- One shared rhythm. Two or more at once, or a rhythm whose frequency itself drifts, are seen only partly.
- The grid's spacing is `pi/256`, about right for up to roughly 500 draws; a longer history could resolve finer
  frequencies than the grid offers (a later revision, not a fault). Rhythms slower than half the span are not
  searched. **Step 256** (a period of exactly two draws) has one regressor where every other step has two, and the
  raw explained sum is deliberately not corrected for that: under fair draws the search leans toward two-regressor
  steps, and a pure alternation inside a mixed span can be taken at step 255 rather than 256.
- E_58 against E_59 is a paired description on the same targets, not a significance test of "conditioning", and
  not a single-factor comparison (2.4: coefficient memory and frequency eligibility both differ). No predictive
  advantage is claimed for either.
- Three variants more in the family of comparisons: the usual caution about many methods applies.

## 9. Kept for later (named, not built now)

- E_59 by the reviewer's measurement-like residual map (a variant such as `RESID_...`; 2.5), and by the Bayesian
  mixture over a frozen set of wave trajectories.
- The full non-linear complex-wave fit (a fitted `psi`, `v` and omega) as named variants of either family.
- A common-band E_58/E_59 comparison, as a diagnostic (2.4).
- Two or more shared rhythms (rank two and up); a finer or adaptive frequency grid; a discounted instead of a
  cut-off span; the constant kept in the score (a deliberate overlap with E_1, as a separately named variant).
- The exact product-weight likelihood fit and stored probabilities (the template documents the interface; not built).
- The catalogue's comparison with E_33 (per-number rhythms), when E_33 exists.

## 10. Questions for the owner (each explained; the reviewer is asked to comment first)

(The reviewer's recommendation, turn 21: YES to all six, after these corrections.)

1. **Together or separately?** *Why it matters:* one build is cheaper; two builds are smaller steps.
   *Recommendation (both AIs):* together, as two separate families sharing one helper, one build and one review.
2. **E_59's form.** *Why:* it decides what "conditioned" means here. *Options:* (a) re-estimate each number's
   timing from the latest draws at every draw (2.4): exact and simple; (b) the reviewer's map, where each draw
   nudges a fitted wave (2.5): closer to "the draw acts on the wave", but needs a non-linear floating-point fit.
   *Recommendation (both AIs):* (a) now; (b) and a Bayesian form kept, named, for later.
3. **Leave the constant out of the score?** *Why:* with it in, a number that has simply come up more often scores
   higher, which is E_1's question, not the rhythm's. The cost: the order can differ from a full fit's.
   *Recommendation (both AIs):* out, deliberately.
4. **Variants and spans:** E_58 one variant; E_59 at 104 draws (primary) and 52. *Why:* 104 is two years of weekly
   draws and gives the paired comparison at the minimum history; 52 asks whether a shorter memory does better.
   *What it does not do:* the shorter spans also may not use very slow rhythms, so E_58 against E_59 compares two
   things at once (2.4). *Recommendation:* as tabled; no more variants now.
5. **Need 104 earlier draws for all three?** *Why:* the same targets for all three makes the comparison paired (a
   description, not a significance test). *Recommendation:* yes.
6. **The names** `DBB_PILOT_WAVE_ALL_V1`, `DBB_PILOT_WAVE_W104_V1`, `DBB_PILOT_WAVE_W52_V1` and folders `E_058`,
   `E_059`: given by the owner (the candidate proposed `WAVE_...`).

## 11. Dependencies, cost and output

- **Dependencies:** the Python standard library only (`fractions`); no new package; no change to the engine, the
  updater, the reporting part or the launchers, so no INFRA flag on account of the code (the operations manual's
  method list and counts change, as they did for E_45, and that does move the launchers' fingerprint).
- **Cost (provisional; measured on the scratch form only, 450 draws, 7 from 35):** the first route about 0.05 to
  0.1 second a forecast, the scratch second route about six times that. The first `Run_Research` after installing
  would compute a few hundred targets for each of three variants and each barrel: **perhaps five to fifteen minutes
  once**, then three forecasts per new draw. Both built routes will be timed on invented histories, all barrels,
  and the figure stated before the owner is asked to run anything.
- **Output:** scores for every number of every barrel, both games; ranks, TOP and WORST by the engine; no
  probability. Reports and switches are the engine's, unchanged; nothing of the retired first system is used.
- **Nothing here authorises code, an install or a run.** After the reviewer's recheck and the owner's answers:
  ratification, then a separate GO for the implementation.

## 12. Changes from v0.1 (the reviewer's turn 21, all taken in)

- **W-C01:** 2.5 rewritten: v0.1's first-order reading of the residual map withdrawn and the reviewer's derivation
  recorded; the window chosen for simplicity alone; E_59 described as finite-window re-estimation (2.4); the map and
  the Bayesian form kept (section 9); question 2 reworded.
- **W-C02:** the converse of 2.1 given (the reviewer's construction); 2.3 says the fit is a first-order surrogate and
  that leaving out the constant and not imposing `a_i >= b_i` can change the order against a full fit; the lawful
  rank interpretation added (2.2); the cosine table called an exact rational surrogate.
- **W-C03:** the zero sum is exact before rounding, not in the stored floats; E_58 and E_59 differ in two things,
  frequency eligibility and coefficient memory (sections 0, 2.4, 8, question 4); both bands kept.
- **W-C04:** answer P's "perfect fit" corrected with the actual figures; answers A (period two), K (all ties) and
  D (whole-history against span search) added; the sine-sign fault replaced; the table frozen, its encoding,
  rounding and algorithm declared and its full SHA-256 pinned (section 3 step 2).
- **W-C05:** the invented-world runs labelled (Plackett-Luce, not the product-weight law; floating point; jitter;
  one forecast a world), paired differences added, the fair figure stated as exact, "by any method" withdrawn, the
  noise-fit and step-256 cautions added; cost marked provisional; the contract's checks, `MethodFailed`, the
  helper's declaration and freezing, and the "Mode H" phrase corrected.
- Scratch files updated: `scratch_known_answers.py` (A, K, D, the table pin, the planted fault of D) and
  `scratch_invented_worlds.py` (its header and the paired differences).

END.
