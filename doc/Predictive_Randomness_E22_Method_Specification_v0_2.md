# Method specification: family E_22 - Lagged Event-Trigger Matrices (v0.2)

2 December 2026. Written by the Claude web chat (Fable, High). **Status: RATIFIED by the project owner, RAT-121
(decision log entry 590, 2 December 2026), with his YES to the variant names and the GO for its implementation.**
Its candidate is `exchange/Claude_E22_Method_Specification_v0_2_20261202.md` (`8b6de14`), which had the reviewer's
PASS (the shared stage 6 document, turn 31, `79c28d7`, on v0.1; v0.2 made its wording points only); only this status
sentence differs. One of the block of three (the owner's temporary process, decision log entries 585 and 586): the
comparatively easy one. It follows `a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md` (RAT-102).
Source: the catalogue's E_22 (R1 v0.4). Scratch calculation (invented draws only; not the method):
`exchange/CLAUDE_WEB_TOOLS/block3/scratch_e22_trigger_pairs.py`.

## 0. In short, for the owner

- **The question.** Does one number tend to come up in the draw after another? For every ordered pair "A then B"
  the method counts how often B followed A, compares it with how often B comes up anyway, and for the next draw adds
  up, for each number B, the excess it has after the numbers just drawn.
- **Two variants:** looking one draw back (primary), and one to four draws back (secondary).
- **Honest expectation.** Fair draws give chance. A planted "B follows A" effect is found on invented draws when it is
  strong (section 8).

## 1. Identity

- **Family E_22,** Lagged Event-Trigger Matrices. Folder `src/methods/E_022/`; `METHOD_ID = 'E_22'`.

| Variant (names proposed; the owner's to give) | Lags used | Prior strength c | Needs earlier draws |
|---|---|---|---|
| `TRIGGER_LAG1_C52_V1` (primary, declared in advance) | 1 | 52 | 52 |
| `TRIGGER_LAGS4_C52_V1` (secondary) | 1, 2, 3, 4 | 52 | 52 |

- Both games; every barrel of the game, each on its own (the Powerball barrel by the one ball drawn). The unordered
  view, no dates. Scores only, no probability. 52 earlier draws, as E_45: the three share their targets.
- **Not in this family:** a number triggering itself (that is recurrence: E_17 to E_20); triggers across barrels
  (the Powerball ball triggering main numbers, which the catalogue's E_22 also names: kept for a later variant,
  section 9); whole-draw likeness (E_45, E_27).

## 2. The question and the idea

A trigger pair is "i at one draw, j at the draw l later". If draws are fair, j's rate after i is j's rate anyway.
The method estimates each pair's excess from the earlier draws and scores every number by the excess it is owed by
the numbers that were drawn 1 (to 4) draws before the target.

**Its kinship, said plainly.** The unweighted lag-1 sum, `sum over i in the latest draw of N(i then j)`, equals
`sum over past draws s of |D_T and D_s| * [j in D_(s+1)]`: a nearest-neighbour vote with a weight linear in the
overlap (E_27's ground, E_45's relative). E_22 is kept apart by what it measures: **each directed pair's rate, set
against the target's own base rate over the same draws, shrunk toward nought where a trigger has been seen
seldom**, and added over lags. A number's own frequency is therefore not rewarded directly (finite histories and
the exclusion of self-triggers can still move a score a little). It is also the first-order
statistic of the "collapse chain" of the pilot-wave mathematics (its trigger matrix), a small bonus.

**Why the shrinkage has this form (the reviewer's exact reading).** Add c pretend occasions to the trigger's n, in
which j follows at its base rate b: the shrunk rate of j after i is `(N + c*b) / (n + c)`, and its excess over the
base rate is `(N + c*b) / (n + c) - b = (N - n*b) / (n + c)`. c = 52 is a declared prior strength in trigger
occasions (not a length of time: in the Powerball barrel 52 occasions of one ball are many years); it matters
little in the main barrels, where every trigger has been seen about as often.

## 3. The calculation (one barrel, one target)

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, T >= 52; the variant's lags `1..L` and c = 52.
Whole numbers and exact fractions only.

For each lag l from 1 to L:
1. **The successor positions** are `l+1 .. T`. `B_l(j)` = how many of the draws `D_(l+1) .. D_T` hold j.
2. **The triggers** are the numbers of `D_(T+1-l)` (the draw l before the target).
3. For each trigger i: its **occasions** are the positions `s <= T - l` with i in `D_s`; `n` = their count; and
   `N(j)` = how many of those occasions have j in `D_(s+l)`.
4. For every number j of the barrel **other than i**: add `(N(j) * (T - l) - n * B_l(j)) / ((T - l) * (n + c))` to
   `score(j)`. (That is `(N - n*b) / (n + c)` with `b = B_l(j) / (T - l)`.) A trigger never seen before with a
   successor has n = 0 and adds 0.

`score(j)` is the total over lags and triggers, an exact fraction, handed to the engine as one correctly rounded
float. Higher is better. In the Powerball barrel there is one trigger a lag, and it adds nothing to itself.

## 4. Earlier draws only, determinism, and the contract

- Only draws before the target are read; the pair tables are rebuilt from scratch at every target (N-1 isolation).
- No randomness, no seed, no dates, no state kept, no floating point before the last step. Ties are the engine's.
- Each barrel separately; games never pooled; one ranking gives TOP and WORST.
- The template's interface unchanged (template impact: none): `compute` and `verify`; too few earlier draws gives
  `MethodOutput(barrels={})`; scores only, `{'kind': 'NONE'}`; `verify` checks the status, the float type and that
  every float equals the second route's exact score correctly rounded. It never raises `MethodFailed`: the
  mathematics always answers with 52 draws.
- Renaming the numbers renames the scores (the method uses no number's value).

## 5. The second, independent check

Route 1 goes from the triggers: for each trigger its list of occasions, then the successors of each. Route 2 goes
through the history once a lag: with the draws as bit masks it sweeps every pair of positions `(s, s+l)` and
accumulates, for the triggers only, the follow counts by bit; the base counts by a separate sweep; the score as
one fraction over a common denominator. Exact equality is required.

## 6. Known answers (worked by hand from section 3; confirmed by the scratch calculation)

**The generic fixture** (as E_45's): main numbers in five blocks of seven, A = 1..7, B = 8..14, C = 15..21,
D = 22..28, E = 29..35, drawn in turn A, B, C, D, E, A, ...; the Powerball 1, 2, 3, 4 in turn. Target offset 52:
52 earlier draws, offsets 0 to 51; the newest is B (and the ball 4).

**Lag 1, main barrel.** Triggers: the seven numbers of B. Each has 10 occasions (the B draws at offsets 1, 6, ...,
46; the one at 51 has no successor yet), and C follows every time. Successor positions are offsets 1 to 51.
- j in C: N = 10, B_1 = 10 (offsets 2, ..., 47): `(10*51 - 10*10) / (51 * 62) = 410/3162` a trigger; seven triggers:
  **1435/1581**.
- j in A, D or E: N = 0, B_1 = 10: `-100/3162` a trigger; seven triggers: **-350/1581**.
- j in B: N = 0, B_1 = 11 (offsets 1, ..., 51): `-110/3162` a trigger; six triggers (not itself): **-110/527**.
- Oz Lotto's 36 to 47, never drawn: **0**.

**Lag 1, Powerball barrel.** The trigger is 4: 12 occasions (offsets 3, ..., 47), followed by 1 every time.
1: B_1 = 12, `(12*51 - 12*12) / (51 * 64)` = **39/272**. 2 and 3: N = 0, B_1 = 13: **-13/272** each. 4: itself, **0**.
Every other ball: **0**.

**Lags 1 to 4, j in C (main).** The triggers are B, A, E, D at lags 1 to 4, and C follows each at that lag every
time. Lag 2: n = 10, B_2 = 10 of 50: `7 * (10*50 - 100) / (50 * 62)` = 28/31. Lag 3: n = 9, B_3 = 9 of 49:
`7 * (9*49 - 81) / (49 * 61)` = 360/427. Lag 4: n = 9, B_4 = 9 of 48: `7 * (9*48 - 81) / (48 * 61)` = 819/976.
Total with lag 1: **37730449/10801392**. **Powerball ball 1:** 39/272 + 57/400 + 111/784 + 0 (lag 4's trigger is 1
itself) = **142431/333200**. The other figures of this variant come by the same steps and are listed in the test
file's header from the scratch calculation (A -4541251/5400696, B -1549049/1800232, D -4449859/5400696,
E -31869949/37804872; balls 2, 3, 4: -3799/27200, -7495/53312, -11397/78400).

**Later target, earlier change, short history** (the template's generic cases): worked the same way at
implementation and listed in the test file's header.

## 7. Refusals

- Fewer than 52 earlier draws: no forecast. A draw outside the barrel's range: refused by the engine's reader.

## 8. Tests and limits

**Tests (at implementation).** The template's generic cases and named interface check for both variants and both
games; the known answers by both routes; relabelling; a trigger never seen before (n = 0); a history that is not
periodic with a lag above 1; planted faults: the trigger counted as its own target, the
base rate taken over all draws instead of the successor positions, the newest draw counted as an occasion, a lag
off by one, the shrinkage left out, the lags of the secondary variant cut to one.

**Invented worlds** (the scratch file; 7 from 35, 300 draws, 300 worlds each; mean hits of the TOP seven at the next
draw; a fair draw gives exactly 1.400; plus or minus about 0.055):

| Invented world | Lag 1 | Lags 1 to 4 |
|---|---|---|
| Fair draws | 1.337 | 1.423 |
| Each drawn number raises one partner's log-weight by 0.6 at the next draw | 1.570 | 1.467 |
| The same, by 1.0 | 1.987 | 1.597 |

A description only (the seven drawn by Gumbel top-k, that is Plackett-Luce sampling; TOP-seven ties broken at
random; the planted partners are a random permutation, so a number may be its own partner, which this method
ignores). Fair draws sit at chance: the hits of any ticket follow the ordinary fair law whatever is ranked, though
a finite history's estimated excesses are not exactly nought on average. A strong planted lag-1 partner effect is
found, more sharply by the lag-1 variant (the other three lags add noise there); the four-lag variant is kept as a
distinct hypothesis. The planted effects are very strong; nothing here shows that weak ones could be detected.

**Limits.** 1,190 ordered pairs in a barrel of 35 (2,162 of 47) and about 18 follows a pair in 450 draws: each cell
is thin, and the score adds seven of them a lag. Overlap with E_45 is real (section 2). Two variants more in the
family of comparisons.

## 9. Kept for later

Cross-barrel triggers in Powerball (the ball triggering main numbers, and the reverse); pairs pooled by the
difference of the two numbers (a shift kernel; E_61's label ring tests a related idea); longer lags; a decay over
lags.

## 10. Design choices made by the two AIs' consensus (the owner's delegation, entry 586); for him only the names

Excluding self-triggers; centring on the base rate over the successor positions; c = 52; lags 1 and 1 to 4; 52
earlier draws. **For the owner at ratification:** the variant names.

## 11. Dependencies, cost and output

Standard library only. No change to the engine, the updater, the reporting part or the template. Cost: a few
milliseconds a forecast; the first DEV run adds well under a minute. Scores for every number of every barrel, both
games. **Nothing here authorises code, an install or a run.**

## 12. Changes from v0.1 (the reviewer's turn 31: PASS, wording only)

The shrinkage explained as pretend occasions at the base rate; c as occasions, not time; frequency "not rewarded
directly"; the invented worlds' sampling law, ties and self-partners; the fair-null wording; two more tests. The
reviewer's independent arithmetic reproduced every listed answer of both variants.

END.
