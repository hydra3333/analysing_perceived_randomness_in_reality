# Method specification: family E_57 - Fixed-Size Determinantal Seven-Set Model (v0.1)

2 December 2026. Written by the Claude web chat (Fable). **Status: CANDIDATE v0.1 for the reviewer. Not ratified. No
code is written and none is authorised by this paper.** Chosen by the two AIs' consensus as the next method (the
shared stage 6 document, turns 44 and 45; the owner's direction of 14:48, decision log entry 597). It follows
`a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md` (RAT-102). Source: the catalogue's E_57 (R1 v0.4
section 4.7; R2 v0.5; the operations manual's Appendix D). Scratch calculation (invented draws only; not the method):
`exchange/CLAUDE_WEB_TOOLS/e57/scratch_e57_balance.py` (its `worlds` argument makes section 8's table).

## 0. In short, for the owner

- **The catalogue's idea.** A law for the whole draw of seven at once, of the kind that describes fermions: the
  chance of a set of numbers is a determinant, and numbers that are "alike" avoid being drawn together.
- **What this method asks.** Is there a hidden group of numbers that are **rivals**: when one is drawn the others
  tend to stay out, so that the draw's share of the group is steadier than chance? It looks for the one hidden
  attribute that the draws keep most nearly constant, starting from the two numbers that have avoided each other
  most.
- **What it forecasts.** The seven numbers highest in that attribute (TOP) and the seven lowest (WORST). **It does
  not say these numbers are more likely.** It says the TOP seven compete with one another, so a ticket of them
  should hit **more evenly**: about the usual number of hits on average, but fewer draws with none and fewer with
  three or more. That is what the reports can show (section 8); their measures of average hits cannot.
- **Honest expectation.** Fair draws give chance. On invented draws it finds a strong hidden rivalry clearly, a
  moderate one partly, and a weak one not at all (section 8).
- **One variant.** For the owner at ratification: this restricted form of E_57, the Powerball barrel's rule, the
  name (section 10).

## 1. Identity

- **Family E_57,** Fixed-Size Determinantal Seven-Set Model. Folder `src/methods/E_057/`; `METHOD_ID = 'E_57'`.
  Title proposed: "E_57 - Fixed-Size Determinantal Seven-Set Model (fermion-style; de Broglie-Bohm pilot-wave
  inspired)".

| Variant (name proposed; the owner's to give) | Kernel | Steps | Needs earlier draws |
|---|---|---|---|
| `DPP_BALANCE_R1_S8_V1` | diagonal plus rank one | 8 | 104 |

- Both games; every barrel of the game, each on its own. The unordered view, no dates. Scores only.
- 104 earlier draws, as E_58, E_59 and E_61: they share their targets.
- **Not in this family as built:** a general kernel; more than one hidden attribute; a kernel that moves from draw to
  draw (E_58's ground); a native seven-set ticket or a set-likelihood report (section 9).

## 2. The question and the idea

### 2.1 The law (the catalogue's identity, kept)

For a barrel of n numbers from which k are drawn, and a real positive-semidefinite n by n matrix L,

    P(S) = det(L[S,S]) / Z_k(L)      for every set S of k numbers,   Z_k(L) = the sum of det(L[T,T]) over all such T.

L = I is the fair draw. A diagonal L is the product-weight law of a set (not Plackett-Luce). Off-diagonal entries
make numbers alike, and alike numbers repel. The law is the Born statistics of k fermions when L is a projection of
rank k (one Slater determinant); a general L is a mixture of such states. E_68 (a wave on the whole configuration)
is more general still: not every antisymmetric wave gives a law of this kind.

### 2.2 The restricted family: a diagonal plus one direction

`L = D + v v'`, D diagonal with entries `d_i > 0`. By the matrix determinant lemma, with `w_i = v_i^2 / d_i >= 0`,

    det(L[S,S]) = ( product over i in S of d_i ) * ( 1 + sum over i in S of w_i )
    Z_k = e_k(d) + sum over i of d_i * w_i * e_(k-1)(d without d_i)          (e: elementary symmetric polynomials)

No square root appears: the law is exact in fractions. It is uniform when d is constant and w is constant (a
constant added to every w changes nothing on sets of a fixed size). **Its content,** with `a_i` small and
`d_i = 1 / (1 + a_i)`, `1 + sum of w` proportional to `1 + sum of a` (valid while every `a_i > -1/k`):

    P(S) proportional to (1 + A) / product of (1 + a_i),     A = sum of a_i over S
    its logarithm = -A^2 / 2 + (sum of a_i^2 over S) / 2 + smaller terms

**The draw's total A of a hidden attribute a is held nearer its mean than chance would hold it,** and each number's
own chance is left almost alone. Numbers on the same side of a are rivals. The extreme of the family is a group of
which a draw may hold at most one.

### 2.3 The estimate (a moment estimate, not maximum likelihood)

If such a law made the draws, the attribute a is the direction in which the draws' totals vary least, each number's
own variance allowed for. So the method takes the co-occurrence table of the earlier draws, forms the exact
covariance, and finds its direction of least variance by a fixed number of exact inverse-iteration steps. The start
is the pair of numbers with the strongest negative correlation: the two that have avoided each other most. Eight
steps turn that pair into a blend of the few steadiest attributes it belongs to; no single eigenvector is claimed.

### 2.4 The ranking, and what a fixed set law can and cannot rank

A set law that does not change from draw to draw has no opinion about the next draw beyond its own shape. Ranking
its inclusion chances would rank by frequency, which E_1 already does. Its most probable set is a balanced one, and
there are very many of those: no stable order. What the family does single out is each number's place on the
attribute. **The score is that place.** TOP and WORST are the two ends of the one ranking: two groups of rivals (the
sign says which end is TOP and carries no claim: it is fixed by the starting pair, which scores positive).

## 3. The calculation (one barrel, one target)

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, T >= 104, k numbers each from `low..high`. Whole
numbers and exact fractions only.

**A barrel from which one ball is drawn (the Powerball barrel).** With k = 1 the law is `P(j) = L_jj / trace(L)`:
there are no pairs. Its diagonal fitted by maximum likelihood is the ball's frequency: `score(j) = n_j / T`, where
`n_j` is how many earlier draws hold j. Said plainly: this is a frequency ranking, the whole of what the law says
about one ball. The steps below are for k >= 2.

1. **Counts.** `n_i` = how many draws hold i; `N_ij` = how many hold both i and j.
2. **Covariance, in whole numbers.** `G_ij = T * N_ij - n_i * n_j`; `g_i = G_ii = n_i * (T - n_i)`.
3. **Active numbers:** those with `g_i > 0`. A number never drawn, or drawn every time, takes no part and scores 0.
4. **The starting pairs.** Among pairs of active numbers i < j with `G_ij < 0`, those with the greatest
   `G_ij^2 / (g_i * g_j)` (compared exactly by cross-multiplying; every pair equal to the greatest is taken). If
   there is no such pair, every score is 0.
5. **The start.** With `S_g` the sum of g over the active numbers, and `e_i` the unit vector of i:
   `s = sum over the starting pairs (i, j) of [ S_g * (e_i + e_j) - (g_i + g_j) * 1 ]`. (It is orthogonal to the
   constant vector in the g-weighted sense, and stays so.) If s = 0, every score is 0: the history is too
   symmetric to single an attribute out.
6. **Eight steps.** `M = T * G + diag(g)` on the active numbers (positive definite). Repeat 8 times:
   `u <- M^(-1) * (g * u)` (g times u entry by entry), starting from u = s. Any positive factor may be taken out of
   u at any time.
7. **Scores.** `score(i) = u_i / max |u|` for an active number, an exact fraction in -1..1, handed to the engine as
   one correctly rounded float. Higher is the starting pair's side.

## 4. Earlier draws only, determinism, and the contract

- Only draws before the target are read; everything is rebuilt at every target (N-1 isolation).
- No randomness, no seed, no dates, no state kept, no floating point before the last step.
- Each barrel separately; games never pooled; one ranking gives TOP and WORST.
- The template's interface unchanged (template impact: none): `compute` and `verify`; too few earlier draws gives
  `MethodOutput(barrels={})`; scores only, `{'kind': 'NONE'}` (the method gives places on an attribute, not chances);
  `verify` checks the status, the float type and exact equality with the second route. It never raises
  `MethodFailed`: every degenerate history has its declared answer (all scores 0).
- Renaming the numbers renames the scores exactly (nothing uses a number's value; exact linear algebra has one
  answer whatever the order of elimination).
- All scores 0 is a true tie of the whole barrel: the engine's tie rule orders it.

## 5. The second, independent check

Route 1 keeps u: one fraction-free (Bareiss) elimination of M in number order, kept, then for each step the same
updates on the right-hand side and an exact back-substitution, in whole numbers. Route 2 keeps `y = g * u` (so its
operator is `diag(g) * M^(-1)`), eliminates from the last number upwards by a full Gauss-Jordan sweep, and forms u
only at the end. Different intermediate numbers, the same exact scores. The tests add a third, plain form in
fractions (an `L D L'` factorisation and triangular solves) as their own reading of section 3; it is too slow for
the method (0.3 to 1.1 second a forecast).

## 6. Known answers

**Toy B, by hand (two rivals; k = 2 from 1..6; each draw holds one of {1, 2} and one of {3, 4, 5, 6}, the eight
pairings in turn, T = 16).** `n_1 = n_2 = 8`, `n_3 .. n_6 = 4`. `G_12 = -64 = -g_1`: 1 and 2 are perfectly opposed,
`G_12^2 / (g_1 * g_2) = 1`; within {3..6} the same ratio is 1/9; across the two groups G is 0. The starting pair is
(1, 2). `S_g = 2 * 64 + 4 * 48 = 320`, so s is 320 - 128 = 192 on 1 and 2 and -128 on the others. By the fixture's
symmetry every u is constant on {1, 2} and on {3..6} and g-orthogonal to the constant vector; such vectors form one
line, so u stays a multiple of s whatever the number of steps. **Scores: 1 and 2 score 1; 3, 4, 5, 6 score -2/3.**
The attribute is "being 1 or 2", of which every draw holds exactly one.

**Toy S, by hand (too symmetric; k = 2 from 1..4; one of {1, 2} and one of {3, 4}, the four pairings in turn).** Both
pairs tie as starting pairs; g is the same for all four numbers, so `s = S_g * 1 - S_g * 1 = 0`. **Every score 0.**

**The law itself (enumerated, 3 of 6, a = +1/8 on three numbers and -1/8 on three).** The sum of the weights over
all twenty sets equals the closed form of section 2.2 exactly, and the variance of the attribute's total is
75684861/77736245 (about 0.974) of its fair-draw value: below 1, as section 2.2 says. (A test of the law's algebra;
the method's code does not evaluate the law.)

**Through the engine.** The expected scores of both games' fixtures (main barrels of 35 and 47, the minimum history,
a later target, an earlier change, a number never drawn scoring 0) are worked out in the test by the plain form of
section 5, which toys B and S also prove. The Powerball barrel's answers are counts over T, by hand.

## 7. Refusals

- Fewer than 104 earlier draws: no forecast. A draw outside the barrel's range: refused by the engine's reader.

## 8. Tests and limits

**Tests (at implementation).** The template's generic cases and named interface check for both games; toys B and S by
both routes and the plain form; the three equal on invented random histories; relabelling exact; a number never
drawn scores 0; no negatively correlated pair gives all 0; the one-ball barrel is the count over T; the law's closed
form against enumeration; planted faults: the covariance without its centring, the pair chosen by the raw
covariance, a tied pair dropped, the start not g-orthogonal, the ridge left out or wrongly scaled, seven steps for
eight, g left out of the step, the sign reversed, an inactive number given a score, the one-ball rule applied to the
main barrel.

**Invented worlds** (the scratch file; 7 from 35, 450 earlier draws, 300 worlds each, one forecast a world, ties
broken at random; a fair ticket has mean 1.400 hits, variance 0.922, and 3 or more hits in 0.129 of draws; the
standard error of each variance below is about 0.075):

| Invented world | TOP: mean, variance, 3 or more | WORST: mean, variance, 3 or more |
|---|---|---|
| Fair draws | 1.447, 1.020, 0.130 | 1.373, 0.834, 0.113 |
| A hidden half of 17 numbers; every draw holds 3 or 4 of them | 1.370, 0.786, 0.097 | 1.513, 0.830, 0.140 |
| A hidden group of five rivals; every draw holds exactly one | 1.430, 0.332, 0.043 | 1.410, 0.829, 0.100 |
| The balance law itself, a = +0.13 or -0.13 (near its limit of 1/7) | 1.440, 0.906, 0.140 | 1.360, 0.930, 0.127 |

Author's exploratory evidence, a description only. Five strict rivals are found in almost every world, and the TOP
ticket then almost never has three hits. A balanced half is found partly. The smooth law spread over all 35 numbers
is not found at 450 draws: its variance is only a few per cent below fair.

**What the existing reports can and cannot show.** They can: MR16's rates of at least 3 and of at least 4 main hits, and
MR12, each on the low side, with MR7 at chance. They cannot: any measure of average hits or of rank (MR5, MR10) is
expected
at chance even if the hypothesis is true; MR11 (TOP against WORST) has no expected direction. No report measures
the spread of hits directly or the set law's likelihood; both are kept for later (section 9).

**Limits.**
- The search always returns an attribute, also in noise; in-sample steadiness is never evidence. Evidence is the
  forward record of the tickets' spread against chance.
- One attribute only. A law of this kind expresses rivalry, never numbers that travel together.
- A moment estimate with a fixed number of steps: a blend of the steadiest attributes that hold the starting pair,
  which under fair draws is the most extreme of 595 (or 1,081) noisy pairs.
- Theory (a random-matrix rule of thumb, not a bound): at 450 draws of 35 numbers an attribute's variance must be
  roughly 30 per cent below fair before it stands out of the noise.
- The Powerball barrel's ranking is frequency and will track the frequency methods.
- One variant more in the family of comparisons; its mean-based figures are expected at chance.

## 9. Kept for later (named, not built now)

A direct report of the spread of hits and of the set law's likelihood (an interface matter, the owner's); a native
seven-set ticket; two or more attributes (needs irrational entries or another parameterisation); a general or
feature-built kernel fitted by likelihood; the projection (single-wave) form and its link to E_68; kernels that move
from draw to draw.

## 10. Design choices proposed for the two AIs' consensus, and what is for the owner

For consensus: the diagonal-plus-rank-one family; the covariance (moment) estimate; the start from the most opposed
pair; eight steps; the ridge `diag(g) / T`; the ranking by the attribute, both ends rival groups; all scores 0 for
degenerate histories; frequency for a one-ball barrel; 104 earlier draws; one variant. **For the owner at
ratification:** (1) **that E_57 is built in this restricted form,** whose forecast is about the evenness of a
ticket's hits and not about which numbers are likelier (an identity matter, as E_61's was); (2) the Powerball
barrel ranked by frequency; (3) the variant's name and the title.

## 11. Dependencies, cost and output

Standard library only. No change to the engine, the updater, the reporting part or the template. Cost on the scratch
form: 0.02 to 0.08 second a forecast for route 1 and 0.05 to 0.18 for route 2 (rings of 35 and 47; provisional, to
be measured on the built routes): the first DEV run would add about 4 to 6 minutes. Scores for every number of every
barrel, both games. **Nothing here authorises code, an install or a run.**

END.
