# Method specification: families E_58 and E_59 - the Coupled Latent-Wave Field, with and without conditioning (v0.1)

1 December 2026. Written by the Claude web chat (Fable, High). **Status: CANDIDATE for the reviewer's independent
reading. Not ratified. No code is written and none is authorised by this paper.** The owner's decision behind it is
decision log entry 574: E_58 is the next method, with E_59, in one go if that is more efficient, and the GO for this
specification. It follows `a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md` (RAT-102) and the form of
the ratified E_45 specification (RAT-113). Its sources are the catalogue's E_58 and E_59 (R1 v0.4 and R2 v0.5: C-PW2
and C-PW3), and the pilot-wave mathematics both AIs worked out and reconciled today
(`exchange/ChatGPT_Pilot_Wave_Mathematics_v0_1_20261201.md`, `exchange/Claude_Pilot_Wave_Mathematics_v0_1_20261201.md`
and the reply). The scratch calculations behind every figure here are in `exchange/CLAUDE_WEB_TOOLS/e58_e59/`; they
use invented draws only and are not the method's code.

## 0. In short, for the owner

- **The question.** Is there one hidden rhythm, counted in draws, that all the numbers of a barrel rise and fall to,
  each number with its own timing? That is what a coupled wave says, once the mathematics is done (section 2).
- **E_58** finds the one rhythm that best fits the whole history, works out each number's timing from the whole
  history, and ranks the numbers by where each stands on its wave at the next draw. Nothing corrects it draw by draw.
- **E_59** uses the same search for the rhythm, but takes each number's timing from the latest draws only (the latest
  104, or the latest 52). Each new draw therefore corrects the picture and old draws drop out. If the hidden wave
  keeps perfect time for years, E_58 should do better; if its timing drifts, E_59 should. That is the comparison.
- **My choice, as you asked: together.** One specification, one helper file, one build and one review, with E_58
  and E_59 as two separate families (separate identities, switches and results). The reason is that E_59, in the
  form I propose, is E_58's own calculation with one extra setting (how many draws the timing is taken from), so a
  second build would repeat the first. **One condition:** the reviewer may prefer a different form of E_59 (its
  own earlier proposal, section 2.5). If we do not agree on E_59's form quickly, E_58 goes ahead alone and E_59
  follows; you are not asked to wait on an argument.
- **Honest expectation.** On fair draws these methods score as chance does (checked on invented fair draws, section
  8). A real wave would have to be strong to be seen in a few hundred draws. This is the adventurous method you
  asked for, tested properly; it is not a likely winner.

## 1. Identity

- **Family E_58,** Unconditioned Coupled Latent-Wave Field (C-PW2). Folder `src/methods/E_058/`; `METHOD_ID = 'E_58'`.
- **Family E_59,** Draw-Conditioned Coupled Latent-Wave Field (C-PW3). Folder `src/methods/E_059/`;
  `METHOD_ID = 'E_59'`.
- **Variants (names proposed, for the owner to give):**

| Family | Variant | Timing taken from | Slowest rhythm searched | Needs earlier draws |
|---|---|---|---|---|
| E_58 | `WAVE_ALL_V1` (the only one) | all earlier draws | two full periods in the whole history | 104 |
| E_59 | `WAVE_W104_V1` (primary, declared in advance) | the latest 104 draws | a period of 51.2 draws | 104 |
| E_59 | `WAVE_W52_V1` (secondary) | the latest 52 draws | a period of 25.6 draws | 104 |

- Both games; every barrel of the game, each on its own (the Powerball barrel by equality of the number, as E_45).
  The unordered view, no dates. Scores only, no probability (section 2.2 says why a probability is not claimed).
- All three need 104 earlier draws, so all three are scored on exactly the same targets: the comparison is paired.
- **Shared code:** one helper, `src/methods/_shared/wave_fit_v1.py`, used by both families and declared by each
  variant. It is not part of the engine's fingerprint (the engine leaves out `src/methods` except `_common`), so the
  engine is not rebuilt.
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
set of weights with `a_i >= b_i` comes from some `psi(0)` and `v`. So the whole content of the rank-one wave field is
"one shared rhythm, zero-sum". That is what distinguishes it from E_33-style models, where each number has its own
rhythm: here the evidence for the frequency is pooled across the whole barrel.

Only integer draws are seen, so frequencies are meaningful only from 0 to pi (a period of two draws); a faster
wave looks exactly like a slower one. The time axis is the draw number alone.

### 2.2 The legal reading of the weights (the reviewer's construction, adopted)

Weights are not a draw of k numbers. The reviewer's product-weight law is the legal reading:
`P(S) = prod_{i in S} w_i / e_k(w)` over sets S of k numbers. Under it the chance that number i is drawn rises with
`w_i`, so **ranking the numbers by weight is ranking them by chance of being drawn**; near fair,
`p_i ~ (k/n)(1 + d_i (n-k)/(n-1))` for `w_i = (1 + d_i)/n` (checked numerically: the order is the same and the
formula's error is about 0.0001 for swings of a few percent). For the Powerball barrel (k = 1) the law is simply
`p_i = w_i`.

**No probability is put out.** What the method fits is a first-order picture (2.3), good for the order of the
numbers and not for calibrated chances. Scores only, as E_45; ranks, TOP and WORST come from the one ranking.

### 2.3 What is fitted, and why least squares

Under the product-weight law the exact slope of the log-likelihood in the log-weights is `X_i - p_i` (the
reviewer's result), where `X_i` is 1 if number i was drawn and 0 if not. Near fair that makes the best-fitting
small wave the least-squares fit of the indicators `X_i(t)` on `cos(omega t)` and `sin(omega t)`. This
specification takes that first-order form as the method:

- for each number, ordinary least squares of its 0/1 history on a constant, a cosine and a sine at one frequency;
- the frequency is the one, from a fixed grid, at which the fit explains most, summed over all numbers of the barrel;
- the score of a number is its fitted wave at the target draw, the constant left out.

Three declared consequences. (1) The zero-sum property of 2.1 holds exactly without being imposed: every draw has
exactly k numbers, so the fitted waves cancel across the barrel and **the scores always sum to exactly zero**.
(2) `a_i >= b_i` is not imposed; it does not affect the order. (3) **The constant is fitted and then left out of the
score,** so that a number drawn more often than others over the whole history gains nothing from that alone: that
is E_1's question, and mixing it in would make any result here unreadable.

### 2.4 What "conditioned" means in E_59

The catalogue allows three kinds of E_59: a Bayesian update, a measurement-like map, or a learned state-space
filter, as distinct versioned variants. **This specification proposes the filter.** In the wave picture the rhythm
(omega, the evolution U) is learned from the whole history, exactly as in E_58, and the **state** (each number's
size and timing) is estimated from the latest W draws only. Each new draw enters the estimate and the oldest drops
out: the state is corrected by every observed draw, and nothing later than draw N-1 is ever used. With W equal to
the whole history E_59 is E_58 exactly, so the pair isolates one thing: whether correcting the state by recent
draws helps.

### 2.5 The reviewer's other form of E_59, and why it is not the first form (for the reviewer to answer)

The reviewer proposed a measurement-like map: after each draw, `psi_i <- psi_i exp(eta a_i / 2)` renormalised, with
`a_i = X_i - p_i`, then `psi <- U psi`. My reading of it, to first order near fair:

- its part **along the wave** adds, at each draw, a step proportional to the residual, turned by the wave's phase.
  That is a constant-gain filter of the wave's state, which forgets old draws at a rate set by eta: the same family
  as the window of 2.4, with gain about `2/W`. On this part the two forms agree in kind.
- its part **across the wave** (everything `U` does not turn, since a rank-one `U` turns one direction only) is never
  forgotten: it accumulates `eta * (times drawn - times expected)` for ever. That is a hot-numbers tilt for
  `eta > 0` and a due-numbers tilt for `eta < 0`: the questions of the frequency and gap families already built,
  entering a wave method by the side door.
- it needs a fitted `psi(0)`, `v` and `omega` as a full state (a search with many local best fits), a gauge
  convention, and floating point throughout, where 2.4 is exact whole-number arithmetic.

So I propose the window as E_59's first variants and keep the map as a named later variant (section 9), which is how
the catalogue asks for the kinds to be handled. **This is the one open design choice in this paper.**

## 3. The calculation (one barrel, one target)

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, T >= 104, each a set of k numbers from `low..high`;
and the variant's span W (E_58: W = T; E_59: W = 104 or 52). All arithmetic is in whole numbers and exact fractions.

1. **Lag.** The target is lag 0; the newest earlier draw is lag 1; `D_s` has lag `T + 1 - s`. The engine's reader
   supplies consecutive draw numbers and refuses a gap, so lag is a difference of draw numbers.
2. **The table.** `c[j]` = the nearest whole number to `1,000,000 * cos(pi * j / 256)` for j = 0..511 (so
   `c[0] = 1000000`, `c[128] = 0`, `c[256] = -1000000`). It is worked out by whole-number arithmetic, not by the
   PC's mathematics library, so it is the same on every PC; a test pins its SHA-256.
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
   chance. A step with `D <= 0` (or `Scc <= 0` at m = 256) over either span used is not a candidate.
5. **The frequency.** The candidates are the steps m from `ceiling(1024 / W)` to 256: two full periods must fit in
   the span the timing is taken from. Among them `m*` is the step with the greatest `explained(T, m)`, **always
   judged on the whole history**; equal values go to the lowest m. (E_58 and E_59 search the same way; their bands
   differ only at the slow end.)
6. **The scores.** `score(i) = wave_i(W, m*)` for every number of the barrel, as an exact fraction, handed to the
   engine as a float (as E_3 does). A number not drawn in the span scores 0. The scores sum to exactly 0.

## 4. Earlier draws only, determinism, and the contract

- Only draws before the target are read; the target's own result is never an input (N-1 isolation, unchanged). The
  frequency search and the fit are redone from scratch at every target from that target's earlier draws only.
- No randomness, no seed, no dates, no stored state between targets, no floating point before the last step.
  Ties in the frequency go to the lowest step; ties in the scores are the engine's to break by its own rule.
- Each barrel separately; games never pooled. The ranking is one ranking: TOP and WORST are its two ends.
- The template's interface unchanged: `compute` and `verify`, scores only, `{'kind': 'NONE'}` for probability.

## 5. The second, independent check

`verify` recomputes the step `m*` and every score by a differently written route and requires exact equality:
the draws held as bit masks and taken lag by lag; the three-by-three normal equations (constant, cosine, sine;
two-by-two at m = 256) built uncentred and solved by elimination in fractions; `explained` taken as the fitted sum
of squares less `N_i * N_i / L`. The scratch folder has both routes; they agree exactly on every case tried. The
scratch second route is about six times slower than the first; the built one is to be laid out to cost about the
same (section 11).

## 6. Known answers (worked by hand from section 3; confirmed by the scratch calculation, which is not the method)

Invented draws. Groups of three numbers: `G1 = {1,2,3}`, `G2 = {4,5,6}`, `G3 = {7,8,9}`, `G4 = {10,11,12}`;
`H1 = {13,14,15}`, `H2 = {16,17,18}`, `H3 = {19,20,21}`, `H4 = {22,23,24}`; and a filler of the barrel's four highest
numbers, drawn every time (so each draw has seven numbers). For the Powerball barrel the same with single numbers:
1, 2, 3, 4 for the G groups and 5, 6, 7, 8 for the older wave below.

**Why these can be done by hand.** A cycle of four is a period of four draws: step m = 128, where `C` runs
`0, -1, 0, +1` (times 1,000,000) at lags 1, 2, 3, 4 and `S` runs `+1, 0, -1, 0`. Over a span that is a multiple of 4
both sum to zero and are at right angles, so the fitted wave at lag 0 of a number is `2/L` times (its appearances
at lags divisible by 4, less its appearances at lags that leave remainder 2).

**Answer P (a perfect wave; 104 draws: G1, G2, G3, G4 in turn with the filler; the newest draw is G4).** G1 is due
at lag 0. All three variants: `m* = 128` (the fit is perfect there, and no other step's is). Scores: **G1 +1/2,
G2 0, G3 -1/2, G4 0, every other number 0, the filler 0** (a number drawn every time has no wave). Powerball barrel:
1 scores +1/2, 3 scores -1/2, the rest 0. Both ranges (to 35 and to 47) give the same.

**Answer S (the old wave stops; 208 draws: the first 156 are G1..G4 in turn, the latest 52 are H1..H4 in turn, the
filler throughout; the newest draw is H4).** `m* = 128` for all three (confirmed by the scratch search). At lag 0
the old cycle would be at G1 and the new one is at H1.

| Variant | G1 | G3 | H1 | H3 | G2, G4, H2, H4, all others |
|---|---|---|---|---|---|
| E_58 `WAVE_ALL_V1` (208 draws) | +3/8 | -3/8 | +1/8 | -1/8 | 0 |
| E_59 `WAVE_W104_V1` (52 old, 52 new) | +1/4 | -1/4 | +1/4 | -1/4 | 0 |
| E_59 `WAVE_W52_V1` (new only) | 0 | 0 | +1/2 | -1/2 | 0 |

By hand: G1 appears 39 times at lags divisible by 4 in the whole history, so `2 * 39 / 208 = 3/8`; H1 appears 13
times, `2 * 13 / 208 = 1/8`; in the latest 104, 13 each, `2 * 13 / 104 = 1/4`; in the latest 52, H1 13 times,
`2 * 13 / 52 = 1/2`, and G1 not at all. **This is the difference between the two families in one table:** E_58 still
puts the wave that stopped a year ago at the top; E_59's shorter span has forgotten it. Powerball barrel: 5..8 as
the old cycle and 1..4 as the new give the same figures.

**Answer Z.** For any history the scores sum to exactly zero, and relabelling the numbers relabels the scores and
leaves `m*` unchanged (checked on invented random draws of 150, 187 and 224 draws, all three variants).

**Later target, earlier change, short history** (the template's generic cases): the figures are fixed at
implementation from the same scratch calculation and listed in the test file's header, as for E_45.

## 7. Refusals

- Fewer than 104 earlier draws for the barrel: no forecast (the engine's first target takes care of it).
- A draw outside the barrel's range or of the wrong size: refused by the engine's reader before the method runs.
- No admissible step (cannot arise with 104 draws; guarded all the same): the method raises, it does not guess.

## 8. Tests and limits

**Tests (at implementation).** The template's generic cases for all three variants and both games; answers P, S and
Z through the core and through the engine on a fixture tree; the table's SHA-256 and its agreement with the
mathematics library; both routes equal on invented random histories; planted faults caught (a wrong sign of the
sine, the constant left in the score, the frequency judged on the span instead of the whole history, the target
included, a lag off by one, a tie sent to the highest step).

**What the scratch runs on invented worlds show** (floating point; 7 from 35; 450 draws; mean hits of the TOP seven
at the next draw, where a fair draw gives 1.400; each figure plus or minus about 0.04):

| Invented world | E_58 all | E_59 W104 | E_59 W52 |
|---|---|---|---|
| Fair draws (800 worlds) | 1.401 | 1.413 | 1.387 |
| A steady shared wave, swing 0.35 in log-weight (600) | 1.668 | 1.675 | 1.630 |
| The same with slowly wandering timing, swing 0.45 (600) | 1.665 | 1.750 | 1.715 |
| The same with quickly wandering timing, swing 0.6 (600) | 1.498 | 1.598 | 1.618 |

Reading it honestly: on fair draws all three sit at chance; all three find a planted wave; the shorter spans hold
up better as the timing wanders, by two to three standard errors, which is a lean and not a proof. **The planted
waves are very strong** (a swing of 0.35 moves a number's chance by roughly 30 percent either way); a wave of a few
percent would not be seen in 450 draws by these or by any method.

**Limits, stated plainly.**
- The method always finds a "best" rhythm, also in pure noise: choosing one frequency of about 250 guarantees a
  fit that looks like something. The fit's size is therefore **never** evidence. Evidence is only the walk-forward
  record of ranks against chance, as for every method.
- First-order form: the order of the numbers, not calibrated chances (2.2, 2.3).
- One shared rhythm. Two or more at once, or a rhythm whose frequency itself drifts, are seen only partly.
- The grid's spacing is `pi/256`, about right for up to roughly 500 draws; a longer history could resolve finer
  frequencies than the grid offers (a later revision, not a fault). Rhythms slower than half the span are not
  searched. A period of exactly two draws has only one regressor and is slightly disadvantaged against its
  neighbours.
- E_58 against E_59 is a paired description on the same targets, not a significance test of "conditioning".
- Three variants more in the family of comparisons: the usual caution about many methods applies.

## 9. Kept for later (named, not built now)

- E_59 by the reviewer's measurement-like residual map (a variant such as `RESID_...`), if the reviewer and the
  owner want it after 2.5; and the Bayesian mixture over a frozen set of wave trajectories.
- Two or more shared rhythms (rank two and up); a finer or adaptive frequency grid; a discounted instead of a
  cut-off span; the constant kept in the score (a deliberate overlap with E_1, as a separately named variant).
- The exact product-weight likelihood fit and stored probabilities (the template documents the interface; not built).
- The catalogue's comparison with E_33 (per-number rhythms), when E_33 exists.

## 10. Questions for the owner (each explained; the reviewer is asked to comment first)

1. **Together or separately?** *Why it matters:* one build is cheaper; two builds are smaller steps.
   *Recommendation:* together, as two separate families sharing one helper, provided the reviewer accepts E_59's
   form; otherwise E_58 first.
2. **E_59's form.** *Why:* it decides what "conditioned" tests. *Options:* (a) the span of latest draws (2.4), exact
   and cheap, isolating one thing; (b) the reviewer's residual map (2.5), closer to "the draw acts on the wave" but
   bringing a hot-or-due tilt with it. *Recommendation:* (a) now, (b) kept as a named later variant.
3. **Leave the constant out of the score?** *Why:* with it in, a number that has simply come up more often scores
   higher, which is E_1's question. *Recommendation:* out.
4. **Variants and spans:** E_58 one variant; E_59 at 104 draws (primary) and 52. *Why:* 104 is two years of weekly
   draws and gives the paired comparison at the minimum history; 52 asks whether a shorter memory does better.
   *Recommendation:* as tabled; no more variants now.
5. **Need 104 earlier draws for all three?** *Why:* the same targets for all three makes the comparison paired.
   *Recommendation:* yes.
6. **The names** `WAVE_ALL_V1`, `WAVE_W104_V1`, `WAVE_W52_V1` and folders `E_058`, `E_059`: yours to give.

## 11. Dependencies, cost and output

- **Dependencies:** the Python standard library only (`fractions`); no new package; no change to the engine, the
  updater, the reporting part or the launchers, so no INFRA flag on account of the code (the operations manual's
  method list and counts change, as they did for E_45, and that does move the launchers' fingerprint).
- **Cost (measured on the scratch form, 450 draws, 7 from 35):** the first route about 0.05 to 0.1 second a
  forecast. With the check, the first `Run_Research` after installing would compute a few hundred targets for each of
  three variants and each barrel: **roughly five to fifteen minutes once**, then three forecasts per new draw. The
  figure will be measured and stated before the owner is asked to run anything.
- **Output:** scores for every number of every barrel, both games; ranks, TOP and WORST by the engine; no
  probability. Reports, switches and Mode H are the engine's, unchanged.
- **Nothing here authorises code, an install or a run.** After the reviewer's reading and the owner's answers:
  ratification, then a separate GO for the implementation.

END.
