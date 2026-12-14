# Method specification v0.1: E_27 (Nearest Neighbour of Historical Draw Sets)

Version v0.1, 14 December 2026. Written by the Claude web chat **on Opus 5.5** (Fable away; the reviewer is asked to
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
   0. It is a ranking score, not a probability. When every candidate is a neighbour (`theta = 0`), `c = b` and every
   score is 0.

## 4. Earlier draws only, and determinism

The engine gives only the draws before the target; nothing is kept between calls; no randomness. Exact `Fraction`
arithmetic; the stored value is `float(s)`.

## 5. The second, independent check (verify())

Route 1 (compute): Python sets, a loop over candidates, `theta` by sorting the overlaps in descending order and
taking the K-th, counts by loops. Route 2 (verify): the integer indicator matrix `X` (T by n, numpy int64);
overlaps `X[:-1] @ X[-1]`; `theta` by a histogram of overlap values counted down from the largest until the
cumulative count reaches K; neighbour counts as the column sums of the selected successor rows `X[1:][mask]`; base
counts as the column sums of `X[1:]`; Fractions only at the end. A score passes only if `float` of route 2's exact
fraction equals the stored score exactly; anything else (or a route-2 failure, MethodFailed -> ValueError) is
refused.

## 6. Known answers (exact; core level, toy barrels below the public minimum, then integration pins in v0.2)

- **Toy A** (numbers 1 .. 6, two a draw): `D_1 .. D_7` = {1,2} {3,4} {1,3} {2,5} {1,2} {4,6} {1,5}. Overlaps with
  {1,5} for t = 1 .. 6: 1 0 1 1 1 0. **K = 3:** theta = 1, neighbours t = 1, 3, 4, 5 (m = 4, the tie kept);
  scores 1: -1/4, 2: 1/6, 3: -1/12, 4: 1/6, 5: -1/12, 6: 1/12 (sum 0). **K = 5:** theta = 0, all six candidates,
  every score 0.
- **Toy B** (a one-ball barrel of 1 .. 8): balls 3 5 3 7 5 3. **K = 1:** theta = 1, neighbours t = 1, 3 (the earlier
  3s); scores 3: -2/5, 5: 1/10, 7: 3/10, others 0. **K = 3:** only two earlier 3s, so theta = 0: every score 0.
- v0.2 adds integration pins at the public minimum on all three barrels, by independent computation.

## 7. Refusals

Fewer than 52 earlier draws: `MethodOutput(barrels={})`. MethodFailed for a non-finite value. Any view but the
unordered view, or a game not declared, refused.

## 8. Tests, cost and limits

The template's generic cases; the known answers; a planted fault for each rule (the tie rule, the self-exclusion of
D_T, the base over successors not over all draws, the theta = 0 zero case, K). **Cost:** one pass over the history a
barrel per target, whole-number work: milliseconds. **Limits:** a single-draw similarity (E_45 has the longer
patterns); equal votes; the Powerball barrel often uninformative (score 0) and close to E_22's lag-1 signal there.

## 9. Dependencies and output

`src/methods/E_027/` with `__init__.py`, `core_v1.py`, `variants.py` and two variant folders from the template; numpy
only (already required); nothing existing changed. Tests `tests/test_research_method_E_027.py`.

END.
