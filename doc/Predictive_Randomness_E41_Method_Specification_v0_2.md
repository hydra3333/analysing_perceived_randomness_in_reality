# Method specification: family E_41 - Context-Tree and Compression Prediction (v0.2)

2 December 2026. Written by the Claude web chat (Fable, High). **Status: RATIFIED by the project owner, RAT-122
(decision log entry 590, 2 December 2026), with his YES to the variant names and the GO for its implementation.**
Its candidate is `exchange/Claude_E41_Method_Specification_v0_2_20261202.md` (`8b6de14`), which had the reviewer's
PASS (the shared stage 6 document, turn 31, `79c28d7`, on v0.1; v0.2 made its wording points only); only this status
sentence differs. One of the block of three (the owner's temporary process, decision log entries 585 and 586): the
one with some potential for discovery. It follows `a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`
(RAT-102). Source: the catalogue's E_41 (R1 v0.4); context-tree weighting is Willems, Shtarkov and Tjalkens (1995).
Scratch calculations (invented draws only; not the method):
`exchange/CLAUDE_WEB_TOOLS/block3/scratch_e41_context_tree.py` and `..._slow.py`.

## 0. In short, for the owner

- **The question.** Does a number's recent run of "drawn" and "not drawn" say anything about whether it comes up
  next? Instead of naming one pattern to test (as the hazard methods name "how long absent"), a context tree looks
  at every pattern of a number's last 8 (or 12) draws at once, and weighs short patterns against long ones by how
  well each has predicted so far. It comes with a proof: in the long run it predicts nearly as well as the best
  rule of this kind (one that looks back at most 8, or 12, draws of the number's own history).
- **Two variants:** the last 8 draws (primary), the last 12 (secondary).
- **Honest expectation.** On fair draws the tree learns that no pattern helps, and its scores are almost equal;
  on invented draws with a planted pattern it finds it clearly (section 8).

## 1. Identity

- **Family E_41,** Context-Tree and Compression Prediction. Folder `src/methods/E_041/`; `METHOD_ID = 'E_41'`.

| Variant (names proposed; the owner's to give) | Depth D (draws of memory) | Needs earlier draws |
|---|---|---|
| `CTW_D8_V1` (primary, declared in advance) | 8 | 52 |
| `CTW_D12_V1` (secondary) | 12 | 52 |

- Both games; every barrel of the game, each on its own. The unordered view, no dates. Scores only, no probability.
- **Not in this family:** contexts built from other numbers or from the whole draw (kept for later, section 9); the
  running likelihood ratio as evidence (a reporting idea, section 9).

## 2. The question and the idea

For a barrel, each number j has a history of 0s and 1s: `x_j(t) = 1` if j was drawn at draw t. The **context** of a
symbol is the D symbols before it, most recent first. One tree is kept a barrel, **pooled over its numbers**: the
numbers are treated as interchangeable, so that a pattern learned from one teaches all (35 * (450 - D) symbols
with a full context in Powerball's main barrel at 450 draws, against 450 - D for one number alone; they are not
that many independent observations, since the numbers of one draw depend on one another). That is a declared
assumption, as in the hazard methods. The pooled scores are a composite of one-number models, not a joint law of a
draw of k numbers.

Every node of the binary tree of depth D is a context of length 0 to D, and holds the counts `(a, b)` of 0s and 1s
that followed it. Two standard pieces:
- **The estimator at a node** (Krichevsky-Trofimov): after a zeros and b ones, the chance of a 1 next is
  `(b + 1/2) / (a + b + 1)`; the chance it gave to all its symbols is
  `P_e(a, b) = [1/2 * 3/2 * ... * (a - 1/2)] * [1/2 * ... * (b - 1/2)] / (a + b)!`.
- **The weighting:** a leaf (depth D) has `P_w = P_e`; an inner node has
  `P_w = 1/2 * P_e + 1/2 * P_w(child 0) * P_w(child 1)`: half its belief on "this context is enough", half on
  "the next symbol back matters". A child never visited has `P_w = 1`.

**The score** of number j is the tree's chance that its next symbol is 1: the weighted probability of everything
seen with a 1 added in j's present context, over the weighted probability without it. Numbers in the same present
context get the same score (a true tie, which the engine's tie rule orders).

**Both pieces depend on the counts alone, not on the order in which the symbols came,** so the tree is rebuilt
exactly from the earlier draws at every target, in exact fractions.

## 3. The calculation (one barrel, one target)

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, T >= 52; the variant's depth D.

1. **Counts.** For every number j of the barrel and every position t from D + 1 to T (those with a full context):
   the context is `c = (x_j(t-1), x_j(t-2), ..., x_j(t-D))`; for each length d from 0 to D add 1 to the count of
   `x_j(t)` at the node `c[:d]`. A node exists when it has been visited.
2. **Bottom-up, for every inner node s that exists,** with counts `(a, b)` and its children's counts `(a0, b0)`
   and `(a1, b1)` (a child that does not exist has (0, 0); `a0 + a1 = a`, `b0 + b1 = b`):

       ratio(s) = C(a+b, a0+b0) * C(a, a0) * C(b, b0) / ( C(2a, 2*a0) * C(2b, 2*b0) )
       r(s)     = ratio(s) * q(child 0) * q(child 1)         q(leaf) = 1,  q(inner) = (1 + r) / 2,  q(absent) = 1

   (`ratio` is `P_e(child 0) * P_e(child 1) / P_e(s)` written with binomial coefficients C; `q = P_w / P_e`;
   `r` is how much better the children explain the node's symbols than the node itself.)
3. **The score of number j.** Its present context is `c = (x_j(T), ..., x_j(T-D+1))`. Going along c from depth D
   up to the root, with `kt(s) = (2b + 1) / (2 * (a + b + 1))`:
   - a node that does not exist (a context never seen): `p = 1/2`;
   - a leaf (depth D) that exists: `p = kt(s)`;
   - an inner node that exists: `p = ( kt(s) + r(s) * p_below ) / ( 1 + r(s) )`, where `p_below` is the p of the
     next node down the path.

   `score(j)` is p at the root, an exact fraction, handed to the engine as one correctly rounded float. Higher is
   better.

## 4. Earlier draws only, determinism, and the contract

- Only draws before the target are read; the tree is rebuilt at every target (N-1 isolation).
- No randomness, no seed, no dates, no state kept, no floating point before the last step.
- Each barrel separately; games never pooled; one ranking gives TOP and WORST.
- The template's interface unchanged (template impact: none): `compute` and `verify`; too few earlier draws gives
  `MethodOutput(barrels={})`; scores only, `{'kind': 'NONE'}` (the scores are chances of the pooled model for one
  number at a time; they are not made to add up to the number of balls drawn, so no probability vector is
  claimed); `verify` checks the status, the float type and exact equality with the second route. It never raises
  `MethodFailed`.
- Renaming the numbers renames the scores.

## 5. The second, independent check

Route 1 is section 3: the ratios by binomial coefficients, then the mixture up the path. Route 2 is the
definition: `score = P_w'(root) / P_w(root)`, where the dash means "with a 1 added in j's present context", each
written as `P_e(root) * q(root)` with the estimators taken from tables of factorials and odd products, and q
recomputed along the changed path. Different algebra, the same exact fraction. (The scratch files hold a third,
slow form straight from the definition, with which both agree.)

## 6. Known answers

**By hand (through the calculation itself, D = 1, one sequence).**
- **Toy A, the sequence 0, 1, 1.** Symbols with a context: a 1 after 0, a 1 after 1. Counts: root (0, 2), node "0"
  (0, 1), node "1" (0, 1). Present context "1": `kt = 3/4`. Root: `kt = 5/6`,
  `ratio = C(2,1) * C(0,0) * C(2,1) / (C(0,0) * C(4,2)) = 2/3`, so `p = (5/6 + 2/3 * 3/4) / (5/3)` = **4/5**.
- **Toy B, the sequence 1, 0, 1, 0, 1.** Counts: root (2, 2), node "0" (0, 2), node "1" (2, 0). Present context
  "1": `kt = 1/6`. Root: `kt = 1/2`, `ratio = C(4,2) * C(2,0) * C(2,2) / (C(4,0) * C(4,4)) = 6`, so
  `p = (1/2 + 6 * 1/6) / 7` = **3/14**: the tree has put 6/7 of its belief on "it alternates". Checked from the
  definition: `P_w = 21/256` before and `9/512` with the 1 added; their quotient is 3/14.

**Through the engine (the generic fixture of E_45 and E_22: five blocks of seven in turn; the ball 1 to 4 in
turn).** Every number's history is periodic, so only a handful of contexts occur. The expected scores are worked
out in the test by a separate plain function written from the definition (products of the estimators, no
shortcuts), which the two toys above also prove; it builds its own contexts and counts and imports nothing of
either route. The reviewer's independent orientation values (turn 31): at depth 8 block C about 0.99838 and the
other blocks about 0.00162; ball 1 about 0.98889; at depth 12 about 0.99822 and 0.98780. One property is by
inspection: at target offset 52 the numbers of block C (due next) share one context and one score, the highest.

**Later target, earlier change, short history** (the template's generic cases): by the same separate function.

## 7. Refusals

- Fewer than 52 earlier draws: no forecast. A draw outside the barrel's range: refused by the engine's reader.

## 8. Tests and limits

**Tests (at implementation).** The template's generic cases and named interface check for both variants and both
games; the toys by both routes; both routes and the separate function equal on invented random histories;
relabelling; a number's score depends on its own last D symbols and the pooled counts only; a present context
never seen before; a context that is not its own mirror image; true ties left to the engine; planted faults: the
context read oldest first, the present context taken one draw late, the target's own symbol counted, a child's q
left out, the estimator's half left out, the weighting's half changed, the depth of the secondary variant cut.

**Invented worlds** (the scratch file; 7 from 35, 300 draws, 150 worlds each, depth 8; mean hits of the TOP seven
at the next draw; a fair draw gives exactly 1.400; plus or minus about 0.08):

| Invented world | Hits |
|---|---|
| Fair draws | 1.407 |
| A number drawn two draws ago and not at the last draw has its log-weight raised by 0.5 | 1.953 |
| The same, by 1.0 | 2.460 |

A description only (the seven drawn by Gumbel top-k, that is Plackett-Luce sampling; TOP-seven ties broken at
random). The planted pattern is strong, and it is of exactly the kind the tree is built to find.

**Limits.**
- **On fair draws the scores are nearly equal** (in one invented fair history all 35 lay between 0.2000 and
  0.2001): the ranking then rests on very small differences, exact and repeatable, from which no skill is expected.
  On other histories near-equal scores need not be noise.
- **Ties:** numbers in the same present context tie. With depth 8 about 21 different scores among 35 numbers were
  seen in an invented history, with depth 12 about 30.
- Pooling over the numbers assumes one rule for all; a rule peculiar to one number is not seen.
- It overlaps the hazard methods (E_17 to E_19), which condition on the absence age alone; E_41 sees every pattern
  of the last D draws and nothing older.
- The proven bound is about long-run coding cost against the best binary context tree of depth at most D; it is
  not about rules of any other shape, and it is not a promise of ranking skill.
- The scratch comparison of the quick form with the slow one covers depth 8 at every length and depth 12 only at
  the shorter lengths; both depths and both routes are tested and timed in the build.

## 9. Kept for later

A running likelihood ratio against fair draws (not valid as it stands, even for the Powerball barrel: the pooled
per-number factors are not a normalised law of the draw; it would need its own conditional law and proof);
contexts that include other numbers or a summary of the draw; one tree a number.

## 10. Design choices made by the two AIs' consensus (the owner's delegation, entry 586); for him only the names

One pooled tree a barrel; depths 8 and 12; only symbols with a full context are counted; 52 earlier draws; scores
without a probability vector. **For the owner at ratification:** the variant names.

## 11. Dependencies, cost and output

Standard library only (`fractions`, `math.comb`). No change to the engine, the updater, the reporting part or the
template. Cost on the scratch form: about 0.08 second a forecast at depth 8 and 0.12 at depth 12 for the largest
barrel; the first DEV run adds about 3 to 5 minutes for both variants and both routes (to be measured on the built
routes before the owner is asked to run anything). **Nothing here authorises code, an install or a run.**

## 12. Changes from v0.1 (the reviewer's turn 31: PASS, wording only)

The bound's scope (bounded-depth binary context trees; no skill guarantee); the pooled scores as a composite and
the sample count after the full-context burn-in; the likelihood-ratio idea marked not valid as it stands;
near-equal scores; the invented worlds' sampling law; the scratch comparison's coverage; three more tests; the
separate test function's independence and the reviewer's orientation values.

END.
