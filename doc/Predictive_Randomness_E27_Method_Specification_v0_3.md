# Method specification v0.3, RATIFIED (RAT-176): E_27 (Nearest Neighbour of Historical Draw Sets)

**RATIFIED by the project owner, RAT-176, 14 December 2026, 17:13 (decision log entry 1162)**, with its seven
differences, the family number E_027, the variants `NN_OVERLAP_K3_V1` and `NN_OVERLAP_K12_V1` and the minimum 52 in
both games; with the separate build GO. The reviewer's FINAL PASS (`7a44e956`). Unchanged from the candidate
`exchange/Claude_E27_Method_Specification_v0_3_20261214.md` (SHA-256
`082bfdce91f13651aa5e1a54e86b81ff56e8777004d5dd43ebe3c420aa58eb54`) except this heading.


Version v0.3, 14 December 2026: v0.2 (blob `c132fb41`, entry 1159) with the reviewer's focused confirmation taken in
(`exchange/ChatGPT_E27_Method_Specification_v0_2_Focused_Review_20261214.md`, `7a44e956`, FINAL PASS subject to
it): difference 7's Powerball-barrel clause corrected, section 8's limit qualified, "(theta = 0)" removed from
section 3 step 6's first sentence, and the cost wording made exact. No change of design.

v0.2's header, kept: Version v0.2, 14 December 2026:
v0.1 (blob `a49f17ec`, entry 1158) with the reviewer's PASS taken in
(`exchange/ChatGPT_E27_Method_Specification_v0_1_Review_20261214.md`, `a9d3d7fa`): its clarifications (section 3
step 6, section 5), the disclosure of how often the variants coincide (difference 7), its 52-draw integration pins,
reproduced independently by Claude (section 6), and its test list (section 8). No change of design.
Written by the Claude web chat **on Opus 5.5** (Fable away; the reviewer is asked to
be extra vigilant). The owner's GO to specify (16:48), after both AIs chose E_27 (the reviewer's concurrence,
relayed 16:38). Built from `a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`. **It authorises no
code:** the build needs the owner's ratification and then a separate build GO. The standing rule (entry 1119) holds:
nothing existing changes (E_045, E_022, shared helpers, engine, template untouched); the family carries its own code.
Judged on its own by the existing measures, rankings and workbook (entry 1121); full history (entry 1120).

## 0. Differences from what the owner decided or was shown before (entry 1036)

1. All settings below are fixed here, before any run on real draws, and are new to the owner: similarity = the
   count of numbers shared with the latest draw; two neighbour counts, K = 3 and K = 12; every boundary tie kept.
2. The score is conditional uplift: a number's frequency in the draws that followed the neighbours minus its
   frequency in all known successors (so it does not merely rediscover historically frequent numbers).
3. In the Powerball barrel (one ball) overlap is only 0 or 1: when fewer than K earlier draws share the latest ball,
   every earlier draw is a neighbour and every score is exactly 0 (an honest "no information" outcome, disclosed).
4. Relationships disclosed, not novelty overstated: E_45 already compares whole sets across two or three
   consecutive draws with overlap-weighted votes; E_27 is the single-draw, equal-vote analogue. In the Powerball
   barrel E_27 is close to E_22's lag-1 signal ("which ball follows the same ball").
5. Exact rational arithmetic; the stored score is the float of an exact fraction; verify() requires exact equality.
6. Family number and variant names proposed for the owner.
7. **The two variants often coincide** (the same theta, so the same neighbours and scores), disclosed, with no
   artificial differentiation. The reviewer's simulation of fair draws (40,000 trials each; neighbour selection
   only): identical neighbourhoods in about 13% of targets for Powerball's main barrel at 452 draws, 56% for Oz
   Lotto's at 239, and about 99.5% for the Powerball barrel at 452 draws, where both variants usually select the same
   earlier draws holding the latest ball (not every candidate: K = 12 took every candidate in only about 0.5% of
   trials, K = 3 in none), so their scores need not be 0. At 52 draws K = 12 took every candidate in all 40,000
   trials (all scores 0) and K = 3 in about 52%. In E_22 the Powerball barrel's lag-1 signal is shrunk and excludes
   self-triggers, so E_27 is not a duplicate there, only close.

## 1. Identity

| Family | Variant (proposed) | Fixed settings | Needs |
|---|---|---|---|
| E_027 Nearest Neighbour of Historical Draw Sets | `NN_OVERLAP_K3_V1` | overlap count; K = 3, ties kept; uplift score | 52 |
| E_027 | `NN_OVERLAP_K12_V1` | overlap count; K = 12, ties kept; uplift score | 52 |

Both games, each barrel separately (Powerball: MAIN and POWERBALL; Oz Lotto: MAIN), never pooled; the unordered view;
a float score for every number; no probability vector.

## 2. The question

Do draws that resemble the latest draw, as whole sets, tend to be followed by particular numbers more often than
those numbers follow draws in general? (R2's E_27: nearest neighbour of historical draw sets.) A local (K = 3) and a
broader (K = 12) neighbourhood.

## 3. The calculation (per barrel)

The barrel's numbers `low .. high`; the earlier draws `D_1 .. D_T` as sets, oldest first (T >= 52); the target is
draw `T + 1`.

1. **Candidates:** every `t = 1 .. T - 1` (each has a known successor `D_(t+1)`). The latest draw `D_T` is never its
   own neighbour.
2. **Similarity:** `o(t) = |D_t intersect D_T|`, a whole number.
3. **Neighbours:** `theta` = the K-th largest of the T - 1 values `o(t)` (counted with repetition); the neighbours
   are every `t` with `o(t) >= theta` (all boundary ties kept; their number `m >= K`; no chronological preference).
4. **Conditional frequency:** `c(x) = #{t in neighbours : x in D_(t+1)} / m`.
5. **Base frequency:** `b(x) = #{t = 1 .. T - 1 : x in D_(t+1)} / (T - 1)` (each number's frequency among all known
   successors, `D_2 .. D_T`).
6. **Score:** `s(x) = c(x) - b(x)`, an exact fraction; higher ranks higher; ties kept. The scores of a barrel sum to
   0. It is a ranking score, not a probability. When every candidate is a neighbour, `c = b` and every
   score is 0. Precisely: theta = 0 implies every candidate is a neighbour (and all scores 0), but every candidate can
   also be a neighbour at a positive theta (for example when every earlier draw equals `D_T`), and equal
   conditional and base frequencies can give 0 too. K is the least number of neighbours, not their exact number.
   The scores sum to exactly 0 as fractions (each draw holds the barrel's fixed count), not necessarily as the
   stored floats. Equivalently `s(x) = ((T - 1) c_count(x) - m b_count(x)) / (m (T - 1))`.

## 4. Earlier draws only, and determinism

The engine gives only the draws before the target; nothing is kept between calls; no randomness. Exact `Fraction`
arithmetic; the stored value is `float(s)`.

## 5. The second, independent check (verify())

Route 1 (compute): Python sets, a loop over candidates, `theta` by sorting the overlaps in descending order and taking
the K-th, counts by loops. Route 2 (verify): the integer indicator matrix `X` (T by n, numpy int64); overlaps `X[:-1] @
X[-1]`; `theta` by a histogram of overlap values counted down from the largest until the cumulative count reaches K;
numpy integers converted to Python `int` before any `Fraction`; neighbour counts as the column sums of the selected
successor rows `X[1:][mask]`; base counts as the column sums of `X[1:]`; Fractions only at the end. A score passes only
if `float` of route 2's exact fraction equals the stored score exactly; anything else (or a route-2 failure,
MethodFailed -> ValueError) is refused. Each variant determines its own neighbourhood from its own K; nothing is shared
between the variants.

## 6. Known answers (exact; core level, toy barrels below the public minimum, then integration pins in v0.2)

- **Toy A** (numbers 1 .. 6, two a draw): `D_1 .. D_7` = {1,2} {3,4} {1,3} {2,5} {1,2} {4,6} {1,5}. Overlaps with
  {1,5} for t = 1 .. 6: 1 0 1 1 1 0. **K = 3:** theta = 1, neighbours t = 1, 3, 4, 5 (m = 4, the tie kept);
  scores 1: -1/4, 2: 1/6, 3: -1/12, 4: 1/6, 5: -1/12, 6: 1/12 (sum 0). **K = 5:** theta = 0, all six candidates,
  every score 0.
- **Toy B** (a one-ball barrel of 1 .. 8): balls 3 5 3 7 5 3. **K = 1:** theta = 1, neighbours t = 1, 3 (the earlier
  3s); scores 3: -2/5, 5: 1/10, 7: 3/10, others 0. **K = 3:** only two earlier 3s, so theta = 0: every score 0.
- **Integration pins at the public minimum (T = 52), the reviewer's, reproduced exactly by Claude:** draw A at t in
  {1, 5, 11, 19, 52}, draw B at t in {2, 3, 6, 7, 12, 13, 20, 21}, draw C at every other t. **Main barrels (the same
  in 1 .. 35 and 1 .. 47):** A = {1..7}, B = {1, 8..13}, C = {14..20}. K = 3: theta 7, m 4 (all four successors B):
  number 1: 13/17; 2..7: -4/51; 8..13: 43/51; 14..20: -13/17; all others 0. K = 12: theta 1, m 12 (8 B and 4 C
  successors): 1: 22/51; 2..7: -4/51; 8..13: 26/51; 14..20: -22/51; others 0. **Powerball barrel (1 .. 20):** A =
  {3}, B = {5}, C = {7}. K = 3: theta 1, m 4: 3: -4/51; 5: 43/51; 7: -13/17; others 0. K = 12: theta 0, m 51: all
  0.

## 7. Refusals

Fewer than 52 earlier draws: `MethodOutput(barrels={})`. MethodFailed for a non-finite value. Any view but the
unordered view, or a game not declared, refused.

## 8. Tests, cost and limits

The template's generic cases; the known answers; a planted fault for each rule (the tie rule, the self-exclusion of
D_T, the base over successors not over all draws, the theta = 0 zero case, K); explicit minimum 51/52 for both
variants and games; seeded legal fixed-cardinality histories for route agreement; the all-same positive-theta zero
case; a repeated latest draw and an adjacent successor; no future leakage; exact-score refusal in verify(). Not a
large campaign. **Cost:** a pass over the history and a sort of the
T - 1 overlaps (O(T log T)) a barrel per target, whole-number work: of the order of milliseconds (measured before
the build is accepted; no guarantee). **Limits:** a single-draw similarity (E_45 has the longer
patterns); equal votes; the two variants often identical (difference 7); in the Powerball barrel, close to E_22's
lag-1 signal, and early in a history (near the minimum) K = 12 usually selects every candidate, so its scores
are 0 there.

## 9. Dependencies and output

`src/methods/E_027/` with `__init__.py`, `core_v1.py`, `variants.py` and two variant folders from the template; numpy
only (already required); nothing existing changed. Tests `tests/test_research_method_E_027.py`.

END.
