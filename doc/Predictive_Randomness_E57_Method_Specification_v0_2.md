# Method specification: family E_57 - Fixed-Size Determinantal Seven-Set Model (v0.2)

2 December 2026. Written by the Claude web chat (Fable). **Status: RATIFIED by the project owner, RAT-124 (decision
log entry 600, 2 December 2026), with the GO for its implementation; the identity, the variant names and the
Powerball rule settled by the two AIs' consensus at his direction (entry 599).** Its candidate is
`exchange/Claude_E57_Method_Specification_v0_2_20261202.md` (`3e9338c`), which had the reviewer's FINAL PASS (the
shared stage 6 document, turn 49, `6384889`); only this status sentence differs. v0.2 takes in the reviewer's C57-01
to C57-04 (the shared stage 6 document, turn 47, `be6585b`: recheck required), its supplement
(`exchange/ChatGPT_E57_Turn47_Supplement_Temporal_Balance_20261202.md`) and the owner's question and direction of
15:33 and 15:45 (decision log entry 599): **two variants, the second one predictive.** Section 12 lists the changes.
It follows `a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md` (RAT-102). Source: the catalogue's E_57
(R1 v0.4 section 4.7; R2 v0.5; the operations manual's Appendix D). Scratch calculations (invented draws only; not
the method), in `exchange/CLAUDE_WEB_TOOLS/e57/`: `scratch_e57_balance.py` (the attribute; the static variant) and
`scratch_e57_dynamic.py` (the law's chances; the dynamic variant); `worlds` as an argument makes section 8's tables.

## 0. In short, for the owner

- **The catalogue's idea.** A law for the whole draw of seven at once, of the kind that describes fermions: the
  chance of a set of numbers is a determinant, and numbers that are "alike" avoid being drawn together.
- **Step one, shared by both variants: find the rivals.** The method looks for the one hidden attribute that the
  draws keep most nearly constant: a group of numbers of which a draw holds a steady share, so that when one of them
  is drawn the others tend to stay out. It starts from the two numbers that have avoided each other most.
- **Variant 1, static (the rivals themselves).** TOP is the seven numbers highest in the attribute, WORST the seven
  lowest. It does not say they are likelier. It says each is a group of rivals, so a ticket of them should hit more
  evenly: fewer draws with three or more. The reports' measures of average hits cannot show that; a few others can.
- **Variant 2, dynamic (the predictive one; your question of 15:33).** It supposes the machine also balances the
  attribute from one draw to the next: if the latest draw took more than its usual share of one side, the next is
  tilted to the other. It builds the determinantal law with that tilt and ranks every number by its exact chance
  under it. This one is measured by all our usual measures.
- **Honest expectation.** Fair draws give chance for both: under fair draws nothing is ever "owed". We look in case
  something is hidden, not expecting it. On invented draws each variant finds its own planted effect when it is
  strong (section 8).

## 1. Identity

- **Family E_57,** Fixed-Size Determinantal Seven-Set Model. Folder `src/methods/E_057/`; `METHOD_ID = 'E_57'`.
  Title: "E_57 - Fixed-Size Determinantal Seven-Set Model (fermion-style; de Broglie-Bohm pilot-wave inspired)".

| Variant | What it scores | Needs earlier draws |
|---|---|---|
| `DPP_BALANCE_DYNAMIC_V1` (primary, declared in advance) | each number's exact chance under the tilted law | 104 |
| `DPP_RIVALS_STATIC_V1` (secondary) | each number's place on the attribute | 104 |

- Both games; every barrel of the game, each on its own. The unordered view, no dates. Scores only.
- 104 earlier draws, as E_58, E_59 and E_61: they share their targets.
- **What each is, said exactly (C57-02).** The dynamic variant computes with a real, normalised fixed-size
  determinantal law, whose direction is a moment estimate and whose strengths are declared constants: a
  declared-amplitude kernel, not a likelihood fit. The static variant is a moment diagnostic of rival groups
  inspired by that law; its code never evaluates the law. Neither forecasts "the chance of every seven-set" as an
  output.
- **Not in this family as built:** a kernel fitted by likelihood; more than one attribute; a native seven-set ticket
  or a set-likelihood report (section 9).

## 2. The question and the idea

### 2.1 The law (the catalogue's identity, kept)

For a barrel of n numbers from which k are drawn, and a real positive-semidefinite n by n matrix L,

    P(S) = det(L[S,S]) / Z_k(L)      for every set S of k numbers,   Z_k(L) = the sum of det(L[T,T]) over all such T.

L = I is the fair draw. A diagonal L is the product-weight law of a set (not Plackett-Luce). Off-diagonal entries
make numbers alike, and alike numbers repel. When L is a projection of rank k the law is the Born statistics of one
Slater determinant; a general L is a mixture of such states. E_68 (a wave on the whole configuration) is more general
still: not every antisymmetric wave gives a law of this kind.

### 2.2 The restricted family: a diagonal plus one direction

`L = D + v v'`, D diagonal with entries `d_i > 0`. By the matrix determinant lemma, with `w_i = v_i^2 / d_i >= 0`,

    det(L[S,S]) = ( product over i in S of d_i ) * ( 1 + sum over i in S of w_i )

The set weights need no square root (an explicit v would). **The gauge (C57-01):** with d fixed, the law is
unchanged by `w_i -> c * w_i + (c - 1) / k` for any c > 0 that leaves every w non-negative; adding a constant to w
alone is not a gauge. **The balance form.** Take signed numbers `a_i > -1/k`, `b = max(0, -min a_i)` (so b < 1/k),
`d_i = 1 / (1 + a_i)` and `w_i = (a_i + b) / (1 - k * b)`. Then `1 + sum of w = (1 + A) / (1 - k * b)` with A the
sum of `a_i` over S, so the law is

    P(S) proportional to (1 + A) / product over i in S of (1 + a_i)

(`a_i > -1/k` is sufficient for a legal kernel, not necessary). To second order in small a its logarithm is
`-A^2 / 2 + (sum of a_i^2 over S) / 2`: **the draw's total A of the attribute is held nearer its mean than chance
would hold it,** and numbers on the same side of a compete. Each number's own chance is nearly, not exactly, left
alone: enumerated for 3 of 6 with a = +1/8 three times and -1/8 three times, the chances are 19747/39430 and
19683/39430, and the variance of A is 75684861/77736245 of its fair value (the reviewer's independent figures). A
group of which a draw may hold at most one is a limiting case of the family, given as an illustration.

### 2.3 The attribute (a moment estimate; motivation, not a theorem)

In simple symmetric or weak cases of such a law, a is the direction in which the draws' totals vary least once each
number's own variance is allowed for. That motivates the estimate; it is not an identification result. Unequal
frequencies, group sizes, repeated eigenvalues, the start and plain noise all bend it, and other causes than this
law can make a steady direction. The method takes the exact covariance of the earlier draws and applies eight
exact inverse-iteration steps to a start made from the most opposed pair of numbers. In the weighted coordinates
this multiplies each non-constant eigen-direction of the correlation matrix C by `(1 + T * lambda)^(-8)`: a blend of
the steadiest directions present in the start, not one eigenvector. The sign is that of the start and the linear
operator; it is not guaranteed that every starting number ends positive.

### 2.4 The static readout

The score is each number's place on the attribute; TOP and WORST are its two ends. **Hypothesis, conditional on
strong rivalry and equal frequencies:** each end is a group of rivals whose ticket hits less variably than chance
at the same average. The sign carries no claim of likelihood.

### 2.5 The dynamic law

The hypothesis added: the attribute is also balanced from draw to draw. With u the attribute rounded to 64ths
(`m_i` whole, `-64..64`), the kernel's amplitude is declared: `a_i = m_i / (128 k)`, so every `a_i >= -1/(2k)`. The
lean of the latest draw is `z = (A_T - mean of A_t over the earlier draws) / (128 k)`, A in 64ths, so `-1 <= z <= 1`.
The tilt is `q_i = 1 - z * (m_i / 64) / 2`, between 1/2 and 3/2, and the law for the next draw is

    P_next(S) proportional to (1 + A_S) * product over i in S of q_i / (1 + a_i)

again a positive diagonal plus rank one (the static L under a positive diagonal congruence). A positive lean
lowers the weights of the side the draw leaned to. **The score of a number is its exact chance of inclusion under
this law;** the chances sum to k. They are the law's own answer: a number on the favoured side need not outrank
every number on the other. With no lean the scores are the static law's chances; with no attribute every chance is
k/n, a true tie. If the sign of the attribute were reversed, z would reverse and the tilt would not change.

## 3. The calculation (one barrel, one target)

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, T >= 104, k numbers each from `low..high`. Whole
numbers and exact fractions only. Every division said to be exact is checked to leave no remainder.

**A barrel from which one ball is drawn (the Powerball barrel), both variants.** With k = 1 the law is
`P(j) = L_jj / trace(L)`: there are no pairs and no attribute. Its diagonal fitted by maximum likelihood is the
ball's frequency: `score(j) = n_j / T`. Said plainly: a frequency ranking, all that the law says of one ball; it
will track the frequency methods. The steps below are for k >= 2.

**The attribute (both variants).**
1. **Counts.** `n_i` = how many draws hold i; `N_ij` = how many hold both i and j.
2. **Covariance, in whole numbers.** `G_ij = T * N_ij - n_i * n_j`; `g_i = G_ii = n_i * (T - n_i)`.
3. **Active numbers:** those with `g_i > 0`. A number never drawn, or drawn every time, is inactive: u = 0.
4. **The starting pairs.** Among pairs of active numbers i < j with `G_ij < 0`, those with the greatest
   `G_ij^2 / (g_i * g_j)` (compared exactly by cross-multiplying; every pair equal to the greatest is taken). (An
   active number always has such a partner, since its row of G sums to 0; with no active number u = 0 everywhere.)
5. **The start.** With `S_g` the sum of g over the active numbers and `e_i` the unit vector of i:
   `s = sum over the starting pairs (i, j) of [ S_g * (e_i + e_j) - (g_i + g_j) * 1 ]`. If s = 0 (the tied pairs
   cancel), u = 0 everywhere; that says only that this start singles nothing out.
6. **Eight steps.** `M = T * G + diag(g)` on the active numbers (positive definite). Repeat 8 times:
   `u <- M^(-1) * (g * u)` (g times u entry by entry), from u = s. A positive factor may be taken out at any time.
7. **Normalise.** `u_i <- u_i / max |u|`, exact fractions in -1..1.

**`DPP_RIVALS_STATIC_V1`:** `score(i) = u_i`, handed to the engine as one correctly rounded float.

**`DPP_BALANCE_DYNAMIC_V1`:**
8. **Round.** `m_i` = `64 * u_i` to the nearest whole number, halves away from nought.
9. **The lean.** `A_t` = the sum of `m_i` over `D_t`; `z = (T * A_T - sum of all A_t) / (128 * k * T)`.
10. **Weights, in whole numbers.** With `Zn = T * A_T - sum of A_t` and `Zd = 128 * k * T`: taking i in weighs
    `b_i = 128 * Zd - Zn * m_i`, leaving it out weighs `c_i = 128 * k + m_i` (both positive). The weight of a set
    S is `(128 * k + sum of m over S) * product of b over S * product of c over the rest`, which is the law of
    section 2.5 times a constant.
11. **Scores.** `score(i)` = (the sum of the weights of the sets that hold i) / (the sum of all the weights): an
    exact fraction, handed to the engine as one correctly rounded float. No set is listed: the sums come from
    polynomials in one variable built number by number (section 5).

## 4. Earlier draws only, determinism, and the contract

- Only draws before the target are read; everything is rebuilt at every target (N-1 isolation). The dynamic
  variant's "latest draw" is the newest earlier draw.
- No randomness, no seed, no dates, no state kept, no floating point before the last step.
- Each barrel separately; games never pooled; one ranking gives TOP and WORST.
- The template's interface unchanged (template impact: none): `compute` and `verify`; too few earlier draws gives
  `MethodOutput(barrels={})`; scores only, `{'kind': 'NONE'}` (the dynamic chances are those of a declared-amplitude
  law and are not offered as calibrated probabilities); `verify` checks the status, the float type and exact
  equality with the second route. It never raises `MethodFailed`: every degenerate history has its declared answer.
- Renaming the numbers renames the scores exactly.
- Equal scores (all 0 in the static variant, all k/n in the dynamic one) are true ties: the engine's rule orders them.

## 5. The second, independent check

**The attribute.** Route 1 keeps u: one fraction-free (Bareiss) elimination of M in number order, kept, then for
each step the same updates on the right-hand side and an exact back-substitution, in whole numbers. Route 2 keeps
`y = g * u` (its operator is `diag(g) * M^(-1)`), eliminates from the last number upwards by a full Gauss-Jordan
sweep, and forms u only at the end. **Each route builds its own counts, active numbers and tied start** (C57-03).
**The chances.** Route 1 builds, in whole numbers, the polynomials of the numbers before and after each number and
joins the two that leave it out. Route 2 makes, for each number, one pass over all the others in fractions with
`d = b / c` (the reviewer's recurrence `E_r' = E_r + d_j E_(r-1)`, `B_r' = B_r + d_j (B_(r-1) + a_j E_(r-1))`).
**The tests' own plain forms:** an `L D L'` solve in fractions for the attribute, and for the chances every set
listed with its weight (small barrels only).

## 6. Known answers

**Toy B, by hand (two rivals; k = 2 from 1..6; each draw holds one of {1, 2} and one of {3, 4, 5, 6}, the eight
pairings in turn, T = 16).** g = (64, 64, 48, 48, 48, 48); `G_12 = -64`, so `G_12^2 / (g_1 g_2) = 1`; within {3..6}
the ratio is 1/9; across the groups G is 0. The start is the pair (1, 2): s = (192, 192, -128, -128, -128, -128).
`G s = 0`, so `M^(-1) (g * s) = s` at every step. **u: 1 and 2 at 1; 3, 4, 5, 6 at -2/3** (the static scores). Dynamic:
m = (64, 64, -43, -43, -43, -43); every draw has A = 21, so z = 0 and there is no tilt; the chances are the static
law's, by the plain form.

**Toy S, by hand (the tied start cancels; k = 2 from 1..4; one of {1, 2} and one of {3, 4} in turn).** Both pairs
tie; g is equal, so s = 0. **Static: every score 0. Dynamic: every chance 1/2.** A history in which every number is
inactive (the same draw every time) gives the same scores by the other path: a separate test.

**The law of three, by hand (the reviewer's; n = 3, k = 2, a = (0, 1/4, 1/4), no tilt).** Set weights 1, 1, 24/25:
**chances 25/37, 49/74, 49/74.** **A tilt of three, by hand (a = 0, q = (1, 1, 2)).** Sets weigh 1, 2, 2: **chances
3/5, 3/5, 4/5.** Both are answers of the chance calculation alone (steps 10 and 11 given m, b, c).

**A lopsided fixture (C57-03),** at implementation: a small invented history without symmetry, in which seven steps
and eight give different exact answers and so do a wrong ridge, sign or placing of g; its answers by the plain
forms. **Through the engine:** both games' fixtures (rings of 35 and 47, the minimum history, a later target, an
earlier change, a number never drawn) by the plain `L D L'` form for the attribute and, for the chances, by a
plain per-number recurrence checked against full listing on a small barrel. The Powerball barrel: counts over T.

## 7. Refusals

- Fewer than 104 earlier draws: no forecast. A draw outside the barrel's range: refused by the engine's reader.

## 8. Tests and limits

**Tests (at implementation).** The template's generic cases and named interface check for both variants and both
games; the toys and the two laws of three by both routes and the plain forms; all equal on invented random
histories; relabelling exact; opposite leans tilt opposite ways; no lean gives the static law; the chances sum to
k; an inactive number; the cancelled start and the all-inactive history; the one-ball barrel; exact divisions
checked; planted faults: the covariance without its centring, the pair chosen by the raw covariance, a tied pair
dropped, the start not g-orthogonal, the ridge left out or wrongly scaled, seven steps for eight, g left out of the
step, the rounding rule, the lean taken from the wrong draw or with the target counted, the tilt's sign, the
`(1 + A)` factor left out, b and c exchanged, the dynamic variant given the static scores.

**Invented worlds, static variant** (7 from 35, 450 earlier draws, 300 worlds each, one forecast a world, ties
broken at random; fair: mean 1.400, variance 0.922, three or more hits in 0.129 of draws; a rough standard error
of a variance is 0.075, and it differs from row to row):

| Invented world | TOP: mean, variance, 3 or more | WORST: mean, variance, 3 or more |
|---|---|---|
| Fair draws | 1.447, 1.020, 0.130 | 1.373, 0.834, 0.113 |
| A hidden half of 17 numbers; every draw holds 3 or 4 of them | 1.370, 0.786, 0.097 | 1.513, 0.830, 0.140 |
| A hidden group of five rivals; every draw holds exactly one | 1.430, 0.332, 0.043 | 1.410, 0.829, 0.100 |
| The balance law itself, a = +0.13 or -0.13 | 1.440, 0.906, 0.140 | 1.360, 0.930, 0.127 |

**Invented worlds, dynamic variant** (the same sizes; the standard error of a mean is about 0.055):

| Invented world | TOP mean | WORST mean | Worlds where TOP beat WORST, and lost |
|---|---|---|---|
| Fair draws | 1.423 | 1.403 | 110, 114 |
| The hidden half, 3 or 4 of it a draw, no memory | 1.450 | 1.337 | 116, 97 |
| The hidden half taking turns (the count changes at the next draw with chance 0.85) | 1.527 | 1.213 | 129, 74 |

Author's exploratory evidence, a description only; not rerun by the reviewer. Strong strict rivalry is found and the
TOP ticket then rarely has three hits; a balanced half is found partly; the smooth law is not found at 450 draws.
The dynamic variant finds a half that takes turns. **It tests a compound hypothesis:** that the attribute kept
steady within a draw is the one balanced between draws. A turn-taking with no steadiness inside a draw would not be
found (it makes the totals vary more, and the estimate looks for less).

**What the existing reports can and cannot show (C57-04).**
- **Dynamic:** every measure applies as for any method (MR7, MR5, MR10, MR11, the prize measures).
- **Static:** its hypothesis is about spread, under strong rivalry and equal frequencies. MR16's rates of at least
  3 and at least 4 main hits and MR12 are indirect probes expected on the low side then, with MR7 near chance; MR8
  may read low. None is a direct test of variance, a smaller variance does not force every tail down, and with
  unequal frequencies the means need not be at chance. MR11 has no predicted direction. No report measures the
  spread of hits or a set law's likelihood directly (section 9).

**Limits.**
- The search always returns an attribute, also in noise; in-sample steadiness is never evidence. Under fair draws
  the start is the most extreme of 595 (or 1,081) noisy pairs, and nothing is ever "owed".
- One attribute; a law of this kind expresses rivalry, never numbers that travel together.
- The dynamic amplitude and tilt are declared, not estimated: the ranking matters, the size of the chances does not.
- A rule of thumb from random-matrix theory (a heuristic, the more so for fixed-size draws and a chosen pair): at
  450 draws of 35 numbers an attribute's variance must be roughly 30 per cent below fair to stand out.
- The Powerball barrel's ranking is frequency. Two variants more in the family of comparisons.

## 9. Kept for later (named, not built now)

A direct report of the spread of hits and of the set law's likelihood (an interface matter, the owner's); a native
seven-set ticket; amplitude and tilt estimated by likelihood; two or more attributes (rational feature entries are
possible, at more cost); a between-draw attribute estimated from the draws' succession itself; longer memory than
one draw; the projection (single-wave) form and the bridge to E_68 as a moving law on configurations.

## 10. Decisions

**By the owner (15:45, entry 599):** both variants are written; the remaining choices (what E_57 is, the names, the
Powerball rule) are for the two AIs' consensus. **Proposed for that consensus:** the diagonal-plus-rank-one family;
the covariance estimate, its start, eight steps and ridge; rounding to 64ths; amplitude `1/(2k)` at full scale; the
lean from the latest draw alone, scaled by `128 k`; the tilt's strength 1/2; the dynamic variant primary; frequency
for a one-ball barrel; 104 earlier draws; the names of section 1. **Reserved to the owner:** ratification and the GO
to build, and any change to an interface.

## 11. Dependencies, cost and output

Standard library only. No change to the engine, the updater, the reporting part or the template. Cost on the scratch
forms, both routes, attribute and chances together: about 0.15 second a forecast for a ring of 35 and 0.35 for 47
(provisional; to be measured on the built routes, with both games' whole histories): the first DEV run would add
about 6 to 10 minutes for the two variants. **Nothing here authorises code, an install or a run.**

## 12. Changes from v0.1

- **The owner's question (15:33) and direction (15:45):** a second, predictive variant; both written.
- **C57-01:** the gauge corrected; `a_i > -1/k` shown sufficient through b; the balance weights named as proportional
  to the determinants; the reviewer's exact chances and variance for 3 of 6 quoted; strict rivalry called a limiting
  illustration; higher rank "possible at more cost".
- **C57-02:** each variant's identity said exactly; the dynamic variant computes a normalised determinantal law and
  ranks by its exact chances (the reviewer's recurrence as the second route); the static readout kept as the
  secondary variant.
- **C57-03:** the estimate called motivation, not a theorem; the filter's form stated; the sign and the cancelled
  start described exactly; independent construction in each route; exact divisions checked; the lopsided fixture and
  the two degenerate cases added to the tests.
- **C57-04:** the reports' reading made conditional and indirect; the standard error called rough; the 30 per cent
  rule called a heuristic.

END.
