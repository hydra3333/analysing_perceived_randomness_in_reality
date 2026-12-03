# Method specification: families E_12 (hidden regimes), E_28 (draw summaries) and E_31 (the drawn order) (v0.2)

3 December 2026. Written by the Claude web chat (v0.1 on Fable; v0.2 on Opus). **Status: RATIFIED by the project
owner, family by family: E_12 RAT-132, E_28 RAT-133 and E_31 RAT-134 (decision log entry 628), with his YES to Q1 to
Q3 and the GO to build all three.** Its candidate is
`exchange/Claude_E12_E28_E31_Method_Specification_v0_2_20261203.md` (`432edc4`), which had the reviewer's FINAL PASS
for all three families (the shared stage 6 document, turn 82, `8d34e1b`); only this paragraph's status words differ.
v0.2 takes in the reviewer's CONDITIONAL PASS of all three families (the shared stage 6 document, turn 80, `3de2c3f`:
C12-01, C28-01, C31-01, C31-02 and its cost point); section 9 lists the changes; no score law changes. The owner chose
E_12, E_28 and E_31 as the next three and gave the go to start the usual process (09:58, decision log entry 624); the
reviewer agreed the three and gave its design considerations (the shared stage 6 document, turn 77, `269a489`), which
are this specification's brief. Each family has its own verdict and its own ratification: a finding on one does not
hold up the others. It follows `a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md` (RAT-102), with the
parts common to the three families written once. Scratch calculation (invented draws only; not the methods' code), in
`exchange/CLAUDE_WEB_TOOLS/next3/`: `scratch_e12_e28_e31.py` (`answers` recomputes and asserts every known answer
below; `constants` the band table and the Plackett-Luce split; `worlds 200` section 5's tables, `tried 200` three side
questions, with `scratch_worlds.py`, and `routes` the second routes of E_12 and E_28, checked and timed from nothing),
`explore_e12_baum_welch.py` (section 2.4's comparison with a fitted model; needs numpy), `explore_e12_library.py`
(section 2.4's library rule), `explore_e12_forms.py` (early trials, kept as run with their output) and
`explore_neighbours.py` (section 5's rank correlations; it runs the installed relatives' own calculations on invented
draws).

## 0. In short, for the owner

- **All three become methods: seven variants in three families.** Nothing here needs a change to the engine, the
  template, the reports or the launchers, and nothing needs a new package.
- **E_12, hidden regimes (two variants).** The idea: for stretches of draws one group of numbers runs above its usual
  rate and another group below, and later they swap, like a see-saw. The method finds the strongest see-saws in the
  history, works out from the latest draws which side is up now, and favours that side's numbers, including those of
  its numbers that have not come up lately. One variant judges "now" from the last draw alone, the other from the last
  eight.
- **E_12 is built without the usual fitted model.** A hidden Markov model is normally fitted by repeated approximate
  passes, in floating point, from a starting guess, and can settle on different answers from different starts. The
  form here goes a direct way: exact, one answer, no starting guess. **It is not free:** on invented histories with
  strong planted regimes that persist, the fitted model did somewhat better (it kept about half of what a forecaster
  who knew the regime could gain; the direct form about four tenths); with longer, fainter regimes the two were level;
  with regimes that alternate the direct form was ahead (section 2.4). I recommend the direct form now, for its
  exactness, with the fitted model kept as a named later step; it is your Q1. The family is regime-inspired, not a
  fitted hidden Markov model, and is named so.
- **E_28, the draw's shape (three variants).** Each draw is reduced to one of three bands: by its total (low, middle,
  high), by how far its numbers lie from the middle of the range (EDGE), or by how many of its numbers are odd. The
  method asks whether the band of one draw says anything about the band of the next, and turns the answer into number
  scores exactly (for example, "a high total is more likely than usual next" favours high numbers). Its tickets look
  odd: often a run of neighbouring numbers. That is the hypothesis speaking, not a fault.
- **E_31, the drawn order (two variants): the first method to use the order the balls came out in.** It rests on your
  standing assumption that the results file lists the main numbers in the order drawn (R2, I-09); the reader has had
  that view from the start and no engine change is needed. **A finding on the way:** the textbook Plackett-Luce model
  with one fixed strength a ball is, to first order, the frequency ranking in disguise: at equal strengths, about 99.6
  per cent of the local information about one ball's strength in a draw comes from whether the ball was drawn and 0.4
  per cent from when it left (section 4.2; a local measure, not a proof that every such fit is frequency). So the
  family asks a question that only the order can answer: **does a ball's exit position say anything about the next
  draw?** One variant uses the exit positions of the previous draw; the other the position at which each ball last
  left the machine, however long ago.
- **Honest about what they can find** (section 5). On fair invented histories all seven sit at chance. With strong
  planted effects each finds its own kind and mostly not the others'. With weak planted effects none finds anything.
  E_12's last-draw variant is a neighbour of E_22, E_46 and E_48 (their rankings are alike on fair histories, 0.3 to
  0.6 where 1 is the same); E_28 and E_31 are unrelated to everything installed. E_31 has nothing to say about a
  barrel that draws one ball (there is no order): its Powerball number is the tie order's alone.
- **Cost and impact.** Exact and cheap: about a minute a family for a first run of the whole history (to be measured
  at the build). Seven variants: 64 methods in 24 families when installed, fourteen more tracks a game.
- **Your decisions** (section 8), after the reviewer's review: Q1 (E_12 in this exact form), Q2 (E_31 on the drawn
  order, as "order carried forward"), Q3 (E_28's three summaries and the seven names); then ratification of each
  family and the separate GO to build.

## 1. Common ground (the three families)

### 1.1 What is read, and the words used

Everything is for **one barrel of one game at one target**. The barrel has the numbers low to high, n of them, and k
are drawn (seven for a main barrel, one for the Powerball barrel). The earlier draws are D_1, ..., D_T, oldest first;
they are the engine's permitted view: the game's accepted draws at consecutive draw numbers up to the one before the
target, no dates. Games are never pooled and barrels are never mixed. Indices count draws, never dates.

- E_12 and E_28 read each draw as a **set** (the unordered view), as every installed family does.
- **E_31 reads each draw in the order drawn** (the reader's `OPERATOR_DRAWN_ORDER` view): D_s = (b_1, ..., b_k), b_1
  the first ball out. Its standing is R2's I-09: the published sequence is
  `OPERATOR_DRAWN_ORDER_ASSUMED_OWNER_DECISION`, the owner's interpretation of the official published views, not an
  independently verified physical order. A Powerball-barrel draw is one ball; it has no order.
- **A position** s is one of the earlier draws. **Its successor** is D_(s+1). "i in D" is 1 if the draw holds the
  number and 0 if not.

### 1.2 Earlier draws only, determinism and the contract

The engine gives the method the draws before the target and nothing else; the method reads `view.simple_rows()`, reads
no file, clock, network or random source, and keeps nothing between calls (no table is remembered from one call to the
next). The last draw used is D_T. The template's `_config(task, view)` checks are kept as they are, with E_31's naming
its own view. Every valid forecast gives every number of the barrel's full range a score and no probability vector.
**Arithmetic is exact** (Python whole numbers and fractions; no floating point until the end, no iteration to
convergence, no starting guess): each score is an exact fraction handed to the engine as one correctly rounded float,
as E_22, E_41, E_46 and E_48 do. **Higher is better.** Scores can be negative; they are not probabilities. Equal
scores are returned as they are; the engine's ratified tie rule orders them, and TOP and WORST come from that one
ranking. **The scores of a forecast add up to exactly nought over the barrel** for E_12, E_28 and `ORDER_PREV_V1`
(`ORDER_LAST_V1` in a weighted form, 4.3), which the tests use.

E_12 and E_31 know numbers only as labels: renaming the numbers of a barrel in every earlier draw renames the scores
and changes nothing else. **E_28 does not:** it uses the numbers' values (their size, their place in the range, odd or
even); that is its hypothesis. It keeps two narrower symmetries (section 3.3).

### 1.3 Refusals

Fewer than 52 earlier draws: `MethodOutput(barrels={})`, recorded by the engine as NO_FORECAST, INSUFFICIENT_HISTORY
(52 as E_22, E_45, E_46 and E_48, so that the families compare from the same first target). With 52 the mathematics
always gives an answer: every division below is by a whole number above nought, or the case is named and answered with
nought. No family raises MethodFailed. A task of another family, an unknown variant, a view of another kind than the
family's (the unordered one for E_12 and E_28, the drawn-order one for E_31), dates in the view, or a view not built
for the task: refused as the template's `_config` refuses them.

### 1.4 No shared helper

The three calculations share nothing but the template's `_common` modules. Each family is self-contained, as E_45,
E_46 and E_48 are; every installed family and helper is untouched.

## 2. Family E_12: Hidden Markov Propensity Regimes (the spectral form; regime-inspired, no fitted model)

### 2.1 Identity

Folder `src/methods/E_012/`; `METHOD_ID = 'E_12'`. Both games; every barrel on its own. The unordered view. Scores
only.

| Variant | The evidence of "now" (window W) | Power P | Needs earlier draws |
|---|---|---|---|
| `REGIME_W1_P3_V1` | the last draw | 3 | 52 |
| `REGIME_W8_P3_V1` | the last eight draws | 3 | 52 |

**Not in this family now:** a fitted hidden Markov model (section 2.4); other windows or powers; a fixed number of
regimes; weights that fade with age inside the window. Each a possible later variant with its own name.

### 2.2 The question and the idea

**The question.** Does the machine have hidden states that last: stretches of draws in which some numbers run above
their own usual rate and others below, with the stretches coming back? R1 and R2 name it "latent switching regimes".
No installed family asks it: decay (E_9), windows (E_7, E_10) and cycles (E_19) follow each number through its own
history; E_22 and E_48 follow pairs of numbers; E_45 and E_46 compare whole situations.

**Established mathematics.** In a hidden Markov model with two regimes, write the regimes' expected draws as m + d/2
and m - d/2 (d is the see-saw: positive for the numbers the first regime favours, negative for the others, adding to
nought) and let the regime persist from draw to draw with correlation r (r near 1: long stretches; r below nought: the
regimes tend to alternate). In the stationary two-regime model with equal time in each regime and the draw depending
on the past only through the regime, for every lag l of one draw or more the covariance between the draw at s and the
draw at s + l is exactly (r to the power l) x d d' / 4: **every lagged covariance matrix has rank at most one (one
when it is not nought), along the see-saw.** With K regimes the rank is at most K - 1, not always equal to it. And
when the regimes differ only a little, the model's own forecast of the next draw is m plus the see-saw times a
weighted sum of how far the recent draws leaned to each side. So hidden regimes imply that the link between what was
up lately and what comes next runs along a few shared directions, and that link can be computed directly from counts.
**The converse does not hold:** a low-rank link need not come from hidden regimes, and the symmetric form used below
(step 5) discards the link's direction in time. The family measures the link; it infers no regime (C12-01).

**What the family does with it.** It builds the link matrix between "which numbers were above their own rate in the
last W draws" and "which numbers were above their own rate in the next draw" from every earlier position (step 5
below), sharpens it toward its strongest shared directions by applying it three times, and applies it to the present
evidence. Applying it once would be a forecast along every direction the history offers, noise included; each further
application multiplies a direction by its strength again, so strong shared directions (regimes, if there are any) come
to dominate. An odd power keeps the sign of each direction's strength: a see-saw that tends to persist forecasts "the
same side again", one that tends to alternate forecasts "the other side next".

**The speculative hypothesis.** That lottery draws have regimes at all. Under fair draws the next draw is independent
of the past, the link matrix is noise, and the method has no edge.

**How it differs from the window families, in one sentence.** A window method favours the very numbers that came up
lately; E_12 favours the whole side of the see-saw that the latest draws point to, including its numbers that have not
come up lately, and it leaves each number's own long-run rate out (step 2), so that a plain bias toward some numbers
is not its business.

### 2.3 The calculation

For one barrel, with the earlier draws D_1, ..., D_T, a window W and the power P = 3:

1. **Each number's own rate.** f_i = (how many of the T earlier draws hold i) / T.
2. **Departures.** For every earlier draw and every number, y_s(i) = (1 if i is in D_s, else 0) - f_i: how far the
   draw was above or below the number's own rate. Over the numbers a draw's departures add to k - k = 0; over the
   draws a number's departures add to 0.
3. **The evidence before a position.** For s = W + 1, ..., T + 1: g_s = y_(s-1) + y_(s-2) + ... + y_(s-W), the
   departures of the W draws just before s, added. **The present evidence** is g_(T+1): the last W draws.
4. **The library.** The positions s = W + 1, ..., T - W: each pairs the evidence before it, g_s, with what came next,
   y_s. There are N = T - 2W of them (at least 36). **The last W draws are left out of the library:** they are the
   present evidence, and the library is what the history before them says (section 2.4).
5. **The link matrix.** C = (1/N) x the sum over the library of (g_s y_s' + y_s g_s'): for two numbers i and j, C(i,
   j) is the average of g_s(i) y_s(j) + y_s(i) g_s(j). It is symmetric. It is never needed entry by entry: applied to
   any vector v it is C v = (1/N) x the sum over the library of [ g_s (y_s . v) + y_s (g_s . v) ], where "." is the
   sum of products over the numbers.
6. **The scores.** score = C C C g_(T+1): the link matrix applied three times to the present evidence. One score for
   every number.

**Exactness.** Every quantity is a fraction whose denominator divides a power of T times a power of N. The code holds
the whole numbers T y_s(i) = T [i in D_s] - (the count of i), applies the unscaled sums, and divides once at the end
by T to the power 7 times N to the power 3; the result is exact and is handed to the engine as one correctly rounded
float.

**Properties** (each a test):

- The scores add to exactly nought (every g_s and y_s adds to nought over the numbers).
- A number never drawn in the earlier draws scores exactly nought (all its departures are nought).
- Renaming the numbers renames the scores.
- With one application (P = 1) the score is the sum of two votes: every past successor y_s weighted by how like the
  present evidence its own evidence was (g_s . g_(T+1)), and every past evidence g_s weighted by how like the present
  evidence its successor was (y_s . g_(T+1)). The first is a relative of the analogue families (E_45, E_46) and, for W
  = 1, of the pair families (E_22, E_48). Said plainly in section 5.

### 2.4 Why these choices (each a question for the reviewer, section 8)

- **Why no fitted hidden Markov model now (R1; the owner's Q1).** The usual fit (Baum-Welch) repeats approximate
  passes in floating point from a starting guess; it can stop at different answers from different starts and its
  regimes have no fixed labels. The reviewer asked that the fit be deterministic, regularised and qualified if it is
  floating-point or iterative; the direct form is neither floating-point nor iterative. It has no fitted parameter:
  the link matrix is an average of products of counts, and the power is a chosen spectral filter: it emphasises the
  strong directions relative to the weak ones; it is not a calibrated shrinkage or regularisation, and it infers no
  regime. **Is anything lost? Yes, some.** On invented histories with two planted regimes (seven of 35, 450 draws;
  mean hits of the top seven; chance 1.4; naive standard error about 0.034 for 960 forecasts and 0.020 for 2,880),
  against a two-regime model fitted by Baum-Welch with the usual independent-inclusion emissions, from three random
  starts keeping the most likely fit, and again from a start at the spectral direction:

| World | Forecasts | E_12 W1 | E_12 W8 | Fitted, three random starts | Fitted, started at the spectral direction | hot 8 | frequency | Knows the regime |
|---|---|---|---|---|---|---|---|---|
| See-saw, stays 0.9, size 0.3 | 2,880 | 1.549 | 1.545 | 1.606 | 1.605 | 1.505 | 1.443 | 1.778 |
| See-saw, stays 0.97, size 0.2 | 960 | 1.460 | 1.497 | 1.491 | 1.458 | 1.492 | 1.460 | 1.598 |
| See-saw, stays 0.1 (alternates), size 0.3 | 960 | 1.604 | 1.397 | 1.482 | 1.575 | 1.422 | 1.415 | 1.752 |
| Fair | 960 | 1.421 | 1.398 | 1.367 | 1.377 | 1.441 | 1.301 | 1.414 |

  Read plainly. **Where strong regimes persist (the first row), the fitted model is ahead:** 1.61 against 1.55, in
  each of the three seeds that make up the row (by 0.04 to 0.09). A forecaster who knew the regime and its numbers
  would gain 0.38 hits over chance there; the fitted model keeps 0.21 of it, the direct form 0.15, "hot 8" 0.10. With
  longer and fainter regimes (the second row) the four are level. With regimes that alternate, the last-draw variant
  is ahead, and the fit finds them only when started well. So the choice is a real one, and it is put to the owner as
  Q1: the direct form gives up some sensitivity in the fitted model's home case and gains exactness, one answer, no
  start, a second route that must agree exactly, and the alternating case. A fit could be made repeatable (a pinned
  start, for which the direct form's own scores would serve; a fixed number of passes; plain arithmetic only), but its
  two routes could agree only to a tolerance or by repeating one another's steps, and a first run of the whole history
  would take the better part of an hour in plain Python. This is the author's exploratory evidence on invented draws,
  with one simple fitted model, and it carries four qualifications (the reviewer's C12-01), kept here with the results
  as run and not rerun: (1) the fitted model is an approximate surrogate: independent in-or-out emissions for each
  number, not a legal fixed-k law of seven distinct numbers, on draws made by a race; (2) the script's fit returns a
  forecast that mixes adjacent iterates (the filter and the likelihood come from the last pass's E-step, before its
  final M-step; the transition and rates after it), so the chosen start's likelihood is the one before the final step;
  (3) the spectral start uses the whole last-draw link matrix, its last pair included, unlike the library of step 4;
  (4) no paired, world-level uncertainty is given. So the table is no verdict on a properly fitted hidden Markov
  model, which (a legal fixed-k emission, a deterministic start, a regularised fit and an independent likelihood and
  filter check) might well beat both forms. Neither dominance nor equivalence is shown; the fitted model's lead in its
  home case is real in these runs and is kept, not explained away. The frequency column's low fair figure is no
  finding: its ticket barely changes inside a world, so its error is far above the naive one.
- **Why both directions are added in the link matrix (R2).** g_s y_s' alone is "what followed such evidence"; its
  mirror y_s g_s' is "what evidence came before such a draw". For a see-saw the two have the same expectation (the
  lagged covariance of a two-regime model is symmetric), so adding them uses the history twice over. And a symmetric
  matrix has plain real strengths in every direction, which is what makes "apply it three times" mean "sharpen": a
  non-symmetric one can rotate. For regimes that follow one another in a fixed circle the mirror blurs the forecast;
  in the author's early trials of three regimes in a circle the symmetric form and a one-directional form (sharpened
  by C'C) scored the same (`explore_e12_forms.py`, an earlier form kept with its output; indicative only).
- **Why the power three, and no more (R3).** One application is the unsharpened forecast; three is the smallest odd
  power above it. In the invented regime worlds three scored a little above one (section 5: 1.571 against 1.520, and
  1.517 against 1.502), five no better than three in the early trials. The gain from sharpening is small; it is kept
  because it is what makes the family "shared directions" and not "every pair".
- **Why each number's own rate is taken out (R4).** So that a standing bias toward some numbers, which the frequency
  families already measure, does not enter. It is taken out by the rate over the same earlier draws, so the rate is an
  estimate; in an invented world with a strong standing bias and no regimes, both variants score a little above chance
  (section 5: 1.44 and 1.43 against 1.40; frequency itself 1.68). The cause is plain: often-drawn numbers have larger
  departures, so they land a little more often at both ends of the ranking, TOP and WORST alike.
- **Why the present window is left out of the library (R5).** If the last W draws were also library successors, the
  score would hold their products with themselves: a built-in vote for the numbers that were up just before them,
  whatever the history says. Tried both ways on invented draws: with the last eight draws in the library the
  eight-draw variant's ranking correlated 0.39 with "hot 8" on fair histories; with them left out 0.18, and it found
  planted regimes equally well (left out against kept: 1.553 against 1.538 and 1.515 against 1.521 in the two
  persisting see-saw worlds; the last-draw variant 1.487 against 1.515 and 1.407 against 1.409; 1,200 forecasts each,
  naive standard error about 0.03). The cause of what is left (0.18) has not been isolated by a separate comparison.
  The last-draw variant shows no such lean (correlation with the last draw's own numbers 0.00). Leaving the last W
  draws out of the library does not leave them out of everything: they still count in each number's own rate (step 1).
  That is no breach of the earlier-draws rule; it means the prefix has no separate training and test parts.
- **Why windows of one and eight (R6).** The last draw alone sees regimes that alternate draw by draw, where a window
  of eight (an even number of strictly alternating draws) cancels; that is a reason for the last-draw variant, not a
  claim that no other window could see alternation. It also serves short stretches; eight draws serves long stretches
  (section 5). In the early trials windows of two and four scored much as eight does where regimes persist (within the
  trials' noise); like eight, they add draws whose departures cancel when regimes alternate. Equal weights inside the
  window: a fading weight is the model's own answer for one known persistence, which is not known.
- **No number of regimes is fixed.** The power keeps every direction, weighted by the cube of its strength.

### 2.5 The second, independent check

`verify()` works the scores out again and refuses the record if any differs.

- compute: never forms the matrix. Whole numbers T y_s(i), held sparsely (each draw as its k numbers and one shared
  vector of counts; each window as its counts); for each of the three applications, one pass over the library taking
  the two sums of products and adding the two multiples; one division at the end.
- verify: forms the matrix. Dense vectors of the whole numbers T y_s(i), each evidence by adding its W departures
  afresh (no running window); the n x n matrix A = the sum over the library of g_s y_s', then M = A + A', then the
  matrix M M by ordinary matrix multiplication, then (M M) (M g_(T+1)), and one division at the end. A different order
  of operations (the matrix squared first) and no sparse bookkeeping; the test file's third route (2.7) works in
  fractions from the definition.

### 2.6 Known answers (worked by hand from 2.3; cross-checked by the scratch, which is not the method)

**Answers A12 and B12** use a toy barrel 1 to 4, two drawn, and eight earlier draws: {1,2}, {2,4}, {1,3}, {2,4},
{1,2}, {1,3}, {3,4}, {3,4}. Every number is in four of the eight, so every rate is 1/2 and every departure is +1/2 or
-1/2. Write p = (1, 1, -1, -1) and q = (1, -1, 1, -1): the draws {1,2} and {3,4} have departures p/2 and -p/2, the
draws {1,3} and {2,4} have q/2 and -q/2; p . p = q . q = 4 and p . q = 0. The eight departures are p/2, -q/2, q/2,
-q/2, p/2, q/2, -p/2, -p/2.

**Answer A12** (W = 1). The library is positions 2 to 7 (N = 6); each pairs the departure before with the departure
at: (p, -q), (-q, q), (q, -q), (-q, p), (p, q), (q, -p), each times 1/2 twice over. A pair (u, v) adds (1/4)(u v' + v
u'); the six add to -q q' - (1/2)(p q' + q p'), so C = (1/6) [ -q q' - (1/2)(p q' + q p') ]: **C p = -q/3 and C q =
-p/3 - 2q/3.** The present evidence is the eighth draw's departure, -p/2. One application: C(-p/2) = q/6 = (1/6, -1/6,
1/6, -1/6) (the scores if P were 1). Two: C(q/6) = -p/18 - q/9. Three: C(-p/18 - q/9) = q/54 + p/27 + 2q/27 = p/27 +
5q/54. **The scores: (7/54, -1/18, 1/18, -7/54).** They add to nought.

**Answer B12** (the same draws, W = 2). The library is positions 3 to 6 (N = 4). The evidence before positions 3, 4,
5, 6 is the two departures before, added: (p - q)/2, 0, 0, (p - q)/2; the successors are q/2, -q/2, p/2, q/2. Only the
first and the last add anything, each (1/4)(p q' + q p' - 2 q q'), so C = (1/8)(p q' + q p' - 2 q q'): **C p = q/2 and
C q = p/2 - q.** The present evidence is the last two departures added, -p. C(-p) = -q/2; C(-q/2) = -p/4 + q/2; C(-p/4
+ q/2) = -q/8 + p/4 - q/2 = p/4 - 5q/8. **The scores: (-3/8, 7/8, -7/8, 3/8).**

**Answer C12** (full size: seven of 35, 60 earlier draws: the sets P = {1, ..., 7} and Q = {8, ..., 14}, five draws of
P, then five of Q, and so on). Every number of P and of Q has rate 1/2, so every departure is +1/2 or -1/2 times h,
where h is +1 on P, -1 on Q and 0 elsewhere (h . h = 14). Write the draws as signs, + for P. Then C = kappa h h' with
kappa = (1 / (2N)) x the sum over the library of sign(s) x (the sum of the W signs before s), the evidence is (the sum
of the last W signs) x h/2, and every score is kappa^3 x 14^2 x (h . evidence) x h.
- W = 1: the library is positions 2 to 59 (N = 58); sign(s) x sign(s - 1) is +1 inside a block (47 times) and -1 at a
  change of block (11 times): the sum is 36 and kappa = 9/29. The evidence is -h/2 (the 60th draw is Q). **Scores:
  (9/29)^3 x 196 x (-7) = -1000188/24389 for each of 1 to 7; +1000188/24389 for each of 8 to 14; exactly 0 for 15 to
  35** (never drawn). The last draw's side is favoured: inside a block, the same side comes again.
- W = 8: the library is positions 9 to 52 (N = 44); kappa = -35/44 (eight draws reach back over a change of block, so
  a lean one way has been followed by the other side). The last eight draws are three of P and five of Q: the evidence
  is -h. **Scores: (-35/44)^3 x 196 x (-14) = +14706125/10648 for each of 1 to 7; -14706125/10648 for each of 8 to 14;
  0 for 15 to 35.** The two variants disagree here, as they should: the 61st draw of this pattern would be P.
- The Powerball barrel of the same fixture is given the same pattern on the numbers 3 and 5 (h . h = 2): W = 1 gives
  3: -2916/24389; 5: +2916/24389; every other number 0.

### 2.7 Tests (beyond the template's generic cases), each rule with its planted fault

| Rule | The fault planted |
|---|---|
| departures are from the number's own rate over the earlier draws | from the fair rate k/n; from the rate over the library only |
| the evidence before s is the W draws before it, never D_s itself | the window taken to include D_s; a window of W - 1 or W + 1 |
| the library is W + 1 .. T - W | the last W positions included (answers A12 and C12 change); position W included |
| both directions are added | one direction only (answer A12 changes) |
| three applications | one (A12 would be (1/6, -1/6, 1/6, -1/6)); two |
| the present evidence is the last W draws | the last W - 1; the evidence before T |
| a number never drawn scores exactly nought; the scores add to nought | (answer C12; random invented histories) |
| every number gets a score; barrels are separate; labels only | as E_45's three faults |
| a change before the target changes a score; one at or after it changes nothing | (the generic case) |
| the two routes agree | each route altered in turn, so that verify() refuses |

Also: answers A12, B12 and C12 exactly, for both windows and the one-number barrel; a third route in the test file
alone (the matrix of step 5 entry by entry from its definition, then three matrix-vector products in fractions)
compared with both routes on A12, B12 and random invented histories; renamed numbers; complete score vectors of float
type for every barrel, the short-history answer, and no probability. Planted faults are ones that change a quantity
the calculation uses; each must make a known answer or verify() fail.

## 3. Family E_28: Markov Transitions of Draw Summaries

### 3.1 Identity

Folder `src/methods/E_028/`; `METHOD_ID = 'E_28'`. Both games; every barrel on its own. The unordered view. Scores
only.

| Variant | A number's weight in the summary | The summary of a draw says | Needs earlier draws |
|---|---|---|---|
| `SUMMARY_SUM_B3_V1` | the number itself | how high the draw's numbers are (its total) | 52 |
| `SUMMARY_EDGE_B3_V1` | twice its distance from the middle of the range, \|2 x number - (low + high)\| | how far out the draw's numbers lie (toward both ends, or toward the middle) | 52 |
| `SUMMARY_ODD_B3_V1` | 1 if odd, 0 if even | how many of the draw's numbers are odd | 52 |

Each variant puts a draw into one of **three bands** of its summary (B3). **Not in this family now:** more bands; a
chain that looks two draws back; two summaries at once (a joint state); the spread (highest minus lowest; tried,
section 3.4); summaries of the overlap with the draw before (those belong with E_45 and E_22). The standing
counterpart, "is one band simply commoner than fair?", is R2's E_26 and is left to it (section 3.4).

### 3.2 The question and the idea

**The question.** Does the *shape* of one draw say anything about the shape of the next? After a draw of high numbers,
is another more likely than usual, or less? After a draw with many odd numbers? R1: "reduce each draw to a categorical
state and model state transitions; predict the next state, then estimate conditional number rankings."

**Established mathematics.** A Markov chain on a small alphabet, its transition rates estimated by counting; and, for
the fair law of k numbers from n, the exact chance that a number is in the draw given the draw's band (a count of
k-sets).

**The speculative hypothesis.** That a draw's summary carries over. Under fair draws the bands of successive draws are
independent and the method has no edge.

**How it turns a forecast band into number scores (the reviewer's "meaningful label decoder").** If the next draw's
band had chances q(c), and within a band every k-set of that band were equally likely, the next draw would have a
legal law (a mixture of the fair law's bands), and the chance that number i is in it would be the sum over the bands
of q(c) x g_c(i), where g_c(i) is the fair chance that i is drawn given band c. The method's score is that sum **with
the transition's own part of q only**: the chance of band c after the present band, less band c's usual chance in the
same history. So the score is the difference between two legal laws' chances for the number: how much the chain's
forecast moves the number's chance away from "the usual mix of bands".

**How it differs.** Every installed family scores a number from which numbers were drawn. E_28 is the first to score
it from where numbers lie: their size, their place in the range, odd or even. (E_61 uses the ring of the labels, as
the reviewer notes; no installed family uses a summary of the whole draw.) It is not E_45 or E_46: those compare whole
situations number by number; here two draws with no number in common can be the same state. And it is a forecast of
numbers, not only of the summary: the decoder is exact.

### 3.3 The calculation

For one barrel and one variant, with the weight w(i) of each number as in 3.1:

1. **The summary value** of a draw is the total of its numbers' weights, a whole number.
2. **The bands, from the fair law alone** (never from the history). Count, for every possible value v, the k-sets of
   the barrel with that value. Edge j (j = 1, 2) is the value v at which 3 x (the number of k-sets with value v or
   less) is nearest to j x (the number of all k-sets); of two equally near, the lower. **A draw's band is the number
   of edges strictly below its value: 0, 1 or 2.** (So the bands are as near to equal thirds of the fair law as whole
   values allow. If the two edges fall on one value there are two bands.) For the real barrels:

| Barrel | SUM: bands 0, 1, 2 (fair shares) | EDGE: bands 0, 1, 2 (fair shares) | ODD: bands 0, 1, 2 (fair shares) |
|---|---|---|---|
| seven of 35 | to 115, 116 to 136, from 137 (0.3359, 0.3282, 0.3359) | to 110, 112 to 132, from 134 (0.3228, 0.3425, 0.3347) | 0 to 3 odd, 4, 5 to 7 (0.4656, 0.3094, 0.2249) |
| seven of 47 | to 153, 154 to 182, from 183 (0.3357, 0.3286, 0.3357) | to 148, 150 to 178, from 180 (0.3259, 0.3390, 0.3351) | 0 to 3 odd, 4, 5 to 7 (0.4751, 0.2992, 0.2257) |
| one of 20 | 1 to 7, 8 to 13, 14 to 20 (0.35, 0.30, 0.35) | 8 to 13, 4 to 7 and 14 to 17, 1 to 3 and 18 to 20 (0.30, 0.40, 0.30) | band 0 even, band 2 odd (0.5, 0.5); band 1 empty, never a state |

3. **The decoder.** For every band c that has a k-set and every number i: g_c(i) = (the k-sets of band c that hold i)
   / (the k-sets of band c). For each band the g_c(i) add to k over the numbers.
4. **The chain's counts.** The state of position s is the band of D_s. The library is the positions s = 1, ..., T - 1
   with their successors (N = T - 1). Let a be the present state (the band of D_T). N_a = how many library positions
   are in state a; N_ac = how many of those are followed by band c; B_c = how many library positions are followed by
   band c.
5. **The excess of each band.** e_c = N_ac / N_a - B_c / N: the rate of band c after the present state, less its rate
   after any state. If N_a = 0 (the present state has not been seen at a library position) every score is 0. The e_c
   add to exactly nought.
6. **The scores.** score(i) = the sum over the bands of e_c x g_c(i). Exact fractions.

**Properties** (each a test): the scores add to exactly nought (each band's g adds to k, and the e_c add to nought). A
history that stays in one band gives every score 0. **Mirror symmetry.** EDGE's weights are the same at a number i and
at its mirror low + high - i, so EDGE always gives a number and its mirror the same score, and mirroring every earlier
draw changes none of its scores. For the three real barrels SUM's bands fall symmetrically (the table above), so
mirroring every earlier draw turns SUM's scores end for end; the edge rule does not promise that for every barrel (the
toy of 3.6 is not symmetric). ODD gives every odd number one score and every even number another. No shrinkage is
needed: every e_c has the same denominator N_a N, so a prior strength would multiply all the scores of a forecast by
one factor and change no ranking.

### 3.4 Why these choices

- **Why these three summaries (R7).** Level, spread toward the ends, and parity are the plain descriptions of a draw's
  shape, and all three are totals of a weight for each number, so one exact counting serves them all. **The spread
  proper (highest minus lowest) was tried and replaced by EDGE:** it depends on two numbers of the seven only, its
  decoder is weak except at the very ends of the range, and in an invented world built for it (a regime that favours
  the ends or the middle) it scored 1.51 where EDGE scored 1.68 and E_12 1.54 and 1.61 (4,000 forecasts; chance 1.40;
  the scratch's `tried`).
- **Why the excess over the band's usual rate, and not the fair share (R8).** With the fair share as the base, a band
  that is simply commoner than fair in the history (a standing tilt of the machine toward high numbers, say) would
  enter every forecast, whatever the present state: that is another hypothesis, R2's E_26 (draw-level geometry), and a
  worthwhile one, but it is not "transitions". With the history's own rate as the base, only the dependence of the
  next band on the present one is left.
- **Why three bands.** Nine transitions from at least 51 pairs at the first target (about 150 a state at Powerball's
  present length; about 80 for Oz Lotto). Five bands would leave ten pairs a transition for Oz Lotto.
- **The tickets are coarse, and that is the hypothesis.** SUM's scores run along the numbers: its TOP ticket is
  usually the seven highest or the seven lowest numbers, or seven around the middle. EDGE scores a number and its
  mirror alike: its TOP ticket is usually numbers from both ends, or a block in the middle. ODD has two scores: its
  TOP ticket is seven odd (or seven even) numbers chosen by the tie rule. A method that forecasts a draw's shape can
  say no more than that about single numbers. The reports' tracks will show such tickets; nothing is wrong.
- **One number drawn.** For the Powerball barrel the summary is of the one number: its third of the range (SUM), its
  distance from the middle (EDGE), odd or even (ODD: both edges are 0, so the states are band 0 (even) and band 2
  (odd); band 1 has no k-set, is never a state and is never divided by). Every number of a band then has the same
  score.

### 3.5 The second, independent check

- compute: the counts of k-sets by one table built number by number (ways[j][v]: how many j-sets of the barrel's
  numbers have weights totalling v); the sets that do not hold a number by taking it out of the table again
  (without[j][v] = ways[j][v] - without[j - 1][v - w(i)]); those that hold it are the rest. The chain by one pass over
  the positions.
- verify: for each number i, the k-sets holding i counted from two tables that never contain i (one over the numbers
  below i, one over the numbers above i, each built up number by number), joined at every split of the other k - 1
  numbers between them; for each band, the count of the upper table's sets whose value completes the band is a
  difference of two running sums over that table, so each band is counted directly without listing values; the bands'
  totals from those by adding over the numbers and dividing by k (each k-set is counted once for each of its k
  numbers); the chain from a 3 x 3 table of pairs filled in a separate pass, the base rates from its column sums.

The band edges are recomputed by each route from its own counts and must agree with the table of 3.3 for the real
barrels (a test pins them).

### 3.6 Known answers (worked by hand from 3.3; cross-checked by the scratch)

A toy barrel 1 to 6, two drawn: fifteen 2-sets. The eight earlier draws: {2,4}, {1,6}, {2,4}, {2,5}, {1,5}, {2,4},
{4,5}, {4,5}.

**Answer A28, SUM.** Fair counts by total 3 to 11: 1, 1, 2, 2, 3, 2, 2, 1, 1. Edge 1: the running counts at totals 5
and 6 are 4 and 6, both 3 from a third of 15 (3 x 4 = 12, 3 x 6 = 18, against 15), so the lower, 5; edge 2 likewise 7.
Band 0 (totals to 5) has 4 sets, band 1 (6, 7) has 5, band 2 (8 to 11) has 6. The decoder: band 1: (2/5, 2/5, 1/5,
2/5, 2/5, 1/5) for the numbers 1 to 6; band 2: (0, 1/6, 1/3, 1/3, 1/2, 2/3). The draws' totals are 6, 7, 6, 7, 6, 6,
9, 9, so the states are 1, 1, 1, 1, 1, 1, 2, 2. The present state is 2; among positions 1 to 7 only position 7 is in
state 2 (N_a = 1) and it is followed by band 2. The successors of positions 1 to 7 are in bands 1, 1, 1, 1, 1, 2, 2.
So e_2 = 1 - 2/7 = 5/7, e_1 = 0 - 5/7 = -5/7, e_0 = 0, and score(i) = 5/7 x (g_2(i) - g_1(i)): **(-2/7, -1/6, 2/21,
-1/21, 1/14, 1/3)**, adding to nought.

**Answer A28, EDGE.** The weights of 1 to 6 are 5, 3, 1, 1, 3, 5. Fair counts by value 2, 4, 6, 8, 10: 1, 4, 5, 4, 1;
the edges are 4 and 6 (running counts 5 and 10: exact thirds). Band 0: {3,4}, {2,3}, {2,4}, {3,5}, {4,5}; band 1:
{1,3}, {1,4}, {2,5}, {3,6}, {4,6}; band 2: {1,2}, {1,5}, {2,6}, {5,6}, {1,6}. The decoder: band 0: (0, 2/5, 3/5, 3/5,
2/5, 0); band 1: (2/5, 1/5, 2/5, 2/5, 1/5, 2/5); band 2: (3/5, 2/5, 0, 0, 2/5, 3/5). The draws' values are 4, 10, 4,
6, 8, 4, 4, 4: states 0, 2, 0, 1, 2, 0, 0, 0. The present state is 0; positions 1, 3, 6, 7 are in state 0 (N_a = 4),
followed by bands 2, 1, 0, 0. The successors of positions 1 to 7 are in bands 2, 0, 1, 2, 0, 0, 0 (four, one and two
of bands 0, 1, 2). So e_0 = 2/4 - 4/7 = -1/14, e_1 = 1/4 - 1/7 = 3/28, e_2 = 1/4 - 2/7 = -1/28, and the scores are
**(3/140, -3/140, 0, 0, -3/140, 3/140)**: a number and its mirror alike.

**Answer A28, ODD.** Fair counts by the number of odd numbers 0, 1, 2: 3, 9, 3; edges 0 and 1; three bands. The
decoder: band 0: even numbers 2/3, odd 0; band 1: every number 1/3; band 2: odd numbers 2/3, even 0. The draws'
states: 0, 1, 0, 1, 2, 0, 1, 1. The present state is 1; positions 2, 4, 7 are in state 1 (N_a = 3), followed by bands
0, 2, 1. The successors of positions 1 to 7: two of band 0, four of band 1, one of band 2. So e_0 = 1/3 - 2/7 = 1/21,
e_1 = 1/3 - 4/7 = -5/21, e_2 = 1/3 - 1/7 = 4/21, and **every odd number scores 1/21 and every even number -1/21.**

**Answer B28** (the present state never seen before). The draws {1,2}, {1,3}, {1,2}, {5,6} with SUM: states 0, 0, 0,
2; N_a = 0; **every score is 0.**

**Answer C28** (one of 20, SUM). Eight earlier draws 3, 15, 4, 16, 9, 2, 18, 5: bands 0, 2, 0, 2, 1, 0, 2, 0. The
present state is 0; positions 1, 3, 6 are in state 0, each followed by band 2. The successors of positions 1 to 7:
three of band 0, one of band 1, three of band 2. So e_2 = 1 - 3/7 = 4/7, e_0 = -3/7, e_1 = -1/7; within a band every
number has the fair chance 1/7 (bands 0 and 2, seven numbers each) or 1/6 (band 1). **Scores: -3/49 for 1 to 7, -1/42
for 8 to 13, 4/49 for 14 to 20.**

**Full size.** The build's fixture for the generic cases alternates three kinds of invented draw chosen so that every
summary changes band; each answer is then (the excesses, from counts as small as those above, by hand) times (the
decoder of the real barrel). The decoder is pinned in the test file by a count of its own, and by the identities that
each band's chances add to k, that the bands' chances weighted by their fair shares give k/n for every number, and
SUM's and EDGE's mirror symmetries.

### 3.7 Tests, each rule with its planted fault

| Rule | The fault planted |
|---|---|
| the weights of the three summaries | EDGE measured from low instead of the middle; ODD's weight replaced by "a multiple of 3" (a different partition: on answer A28's draws the scores become -5/756 for 1, 2, 4 and 5 and 5/378 for 3 and 6, instead of +1/21 and -1/21). Not "ODD counting even numbers": with the edges recomputed that only relabels the same partition and gives the same scores, so no test could catch it; the weights are pinned directly instead |
| the edges: nearest to a third and two thirds, the lower of two equally near | the higher of two equally near (A28 SUM changes); edges from the history's own values |
| a draw's band is the number of edges strictly below its value | "at or below" |
| the decoder is of the band, over k-sets of the whole barrel | the chance given the exact value; a decoder that leaves the number's own weight out |
| the library is 1 .. T - 1; the present state is D_T's | position T counted as a library position; the present state taken from D_(T-1) |
| the excess is over the rate after any state, in the same library | over the fair share; over the rate of the state itself (not of its successors) |
| the present state never seen: every score 0 | a division by nought, or the fair chances returned (answer B28) |
| the one-of-20 ODD states are bands 0 and 2; band 1 is empty and excluded | (asserted directly: the active states, the empty band's absence from the decoder, no division by an empty band; not a numerical difference in a state that is never used) |
| every number gets a score; barrels are separate | as E_45's faults |
| a change before the target changes a score; one at or after it changes nothing | (the generic case) |
| the two routes agree | each route altered in turn, so that verify() refuses |

Also: answers A28 (three variants), B28 and C28 exactly; the band table of 3.3 for the three real barrels; the decoder
against a listing of every k-set on five small barrels (as the scratch does) and against the identities of 3.6; the
mirror symmetries; a one-band history; the scores adding to nought on random invented histories; complete score
vectors of float type for every barrel, the short-history answer, and no probability.

## 4. Family E_31: Plackett-Luce Sequential Selection (the order carried forward)

### 4.1 Identity

Folder `src/methods/E_031/`; `METHOD_ID = 'E_31'`. Both games; every barrel on its own. **The drawn-order view**
(`"observation_view": "OPERATOR_DRAWN_ORDER"` in every `VARIANT.json`). Scores only.

| Variant | A ball's class at a position | Needs earlier draws |
|---|---|---|
| `ORDER_PREV_V1` | its exit position in that draw, 1 to k (a ball not in that draw has no class) | 52 |
| `ORDER_LAST_V1` | its exit position at its latest appearance up to and including that draw, however long ago (a ball not yet seen has no class) | 52 |

**Not in this family now:** the constant-strength Plackett-Luce model (a finding, section 4.2); positions two or more
draws back; classes that also use how long ago the ball last appeared; a strength for each ball at each exit position
(R2's E_29); pairs of neighbours in the exit order (E_30); the pattern of the order itself (E_32).

### 4.2 The question and the idea

**Established mathematics.** The Plackett-Luce model: each ball has a strength; the first ball out is chosen with
chances in proportion to the strengths, the second likewise among those left, and so on. It is the law of a race in
which each ball's time to the exit is random with a rate equal to its strength.

**A finding: the constant-strength model is, to first order, frequency in disguise.** Take one ball in one fair draw
of k from n and the model's score for it (the derivative of the log likelihood in the ball's log strength, at equal
strengths): 1 less C(p) if the ball left at position p, and minus C(k) if it was not drawn, where C(p) = 1/n + 1/(n-1)
+ ... + 1/(n-p+1). To first order, the model ranks the balls by the total of these over the history. For seven of 35
an appearance counts 0.971, 0.942, 0.912, 0.880, 0.848, 0.815, 0.780 by exit position and an absence -0.220: **a
frequency count in which leaving first weighs a quarter more than leaving last.** Split the score's variance into the
part fixed by whether the ball was drawn and the part that depends on when it left: 0.192915 and 0.000811. **The order
carries 0.42 per cent of this local information (0.22 per cent for seven of 47).** These are one-coordinate shares of
the local Fisher information at equal strengths: they show where a constant-strength fit's first step gets its
information, not that every Plackett-Luce fit learns only frequency or is exactly equivalent to it (C31-01). The
reason is the race: among balls that all arrived in the first seven of 35, which arrived first says almost nothing
about their rates. The reviewer's caution ("ordinary fixed-weight PL may simply rank frequencies") is right, with a
number. A constant-strength variant would be one more frequency method, and is not built. For the same reason a
ranking of balls by their average exit position has no model behind it that links it to the next draw, and is not
built.

**The question that only the order can answer.** Does a ball's exit position say anything about *the next draw*? A
mechanism is easy to imagine and unverified: the order in which balls leave could affect where they sit when the
machine is next loaded. In Plackett-Luce terms: let a ball's strength in the next draw depend on its class (4.1), one
strength for each class, whatever the ball's label. From equal strengths, one Newton (Fisher scoring) step of the
class model ranks the classes by the mean score of their balls in the next draw when the classes' sizes are fixed, as
they are for `ORDER_PREV_V1`; and that mean score is, but for the 0.42 per cent, the rate at which the class's balls
are drawn next. That argument motivates the inclusion count; it does not cover `ORDER_LAST_V1`, whose classes change
size and exposure from position to position. **So the family is an explicit empirical class-inclusion score, not a
fitted Plackett-Luce model or its full likelihood:** it counts, for each class, how often its balls were in the next
draw.

**How the legal ranking comes out of it (the reviewer's question).** Under a Plackett-Luce law a ball with a larger
strength has a larger chance of being among the k drawn, so ranking the balls by their class's strength would rank
them by their chance of inclusion under a legal law of ordered draws. The scores themselves are differences of
empirical inclusion rates; the Plackett-Luce law is the motivation, not a fitted model.

**Only the order is scored.** A plain "numbers of the last draw come back more (or less) often" needs no order and is
other families' business (E_22, E_45, E_48). So each class's rate is taken as its excess over **all the classified
balls together**: for `ORDER_PREV_V1`, over the seven balls of the previous draw as a group. A ball without a class
scores nought. Taking out the pooled rate does not isolate a cause: in `ORDER_LAST_V1` a class can stand in part for
how long ago the ball left (age and class may be confounded), and in `ORDER_PREV_V1` a plain repeat effect raises both
ends of its ranking (4.4). A TOP and WORST that move apart are suggestive of an order effect, not proof of one. A
useful later control, kept as an optional research lead (no new report and no runtime change): the same calculation on
the history with the order inside every earlier draw shuffled, all sets kept and the classes recomputed.

**The speculative hypothesis.** That exit order carries anything forward. Under fair draws it does not, and the
published order may not be the physical order at all (I-09): a null result here is weak evidence about the machine.

### 4.3 The calculation

For one barrel, with the earlier draws in the order drawn:

1. **Classes.** At a position s every ball has a class 1, ..., k or none, by the variant's rule (4.1). For
   `ORDER_PREV_V1` exactly k balls have a class at each position, one in each class. For `ORDER_LAST_V1` every ball
   seen in D_1, ..., D_s has one.
2. **The library** is the positions s = 1, ..., T - 1 with their successors. For each class c: seen_c = the number of
   (position, ball) pairs with the ball in class c at that position; hit_c = how many of those balls are in the
   successor D_(s+1) (in any exit position). S and H are the totals of seen_c and hit_c over the classes.
3. **The excess of each class.** x_c = hit_c / seen_c - H / S. (seen_c is at least T - 1: at every position the ball
   that left c-th is in class c, under either rule.)
4. **The scores.** A ball's score is the excess of its class at position T (its class from D_T for `ORDER_PREV_V1`;
   from its latest appearance in D_1, ..., D_T for `ORDER_LAST_V1`); a ball with no class scores 0. Exact fractions.

**Properties** (each a test):

- `ORDER_PREV_V1`: the seven excesses add to exactly nought (every seen_c is T - 1), so the scores add to nought; the
  28 balls not in the last draw score 0 and tie. Its TOP ticket is the last draw's balls from the positions with a
  positive excess, filled up by the tie rule; its WORST ticket the last draw's balls from the positions with a
  negative excess, filled likewise.
- `ORDER_LAST_V1`: the sum over the classes of seen_c x x_c is exactly nought; the scores themselves need not add to
  nought (the classes' present sizes differ from their average sizes). Usually every ball has a class after a few
  dozen draws, and the ranking has seven levels.
- **The order matters:** changing the order inside one earlier draw, its set unchanged, can change scores (answer B31
  is a pinned case where it does). No installed family has this property; every installed family must be blind to it.
  Not every change of order does: reversing every exit position in both the library and the present classification
  only renames the classes, and leaves every score as it was.
- Renaming the numbers renames the scores.
- **A barrel that draws one ball has one class; every score is exactly 0** under either rule. E_31 says nothing about
  the Powerball barrel: the ranking there is the engine's tie order alone, and the family's Powerball number is chance
  by construction. Said in the manual when built.
- No shrinkage is needed: no class is small (seen_c is at least 51 at the first target).

### 4.4 Why these choices

- **Why the dynamic form (R9).** Section 4.2: the constant form is frequency. The dynamic form is the reviewer's
  "past-order-conditioned propensity".
- **Why the response is inclusion only.** The model's own score for the next draw would weigh an early exit there a
  little more (4.2's weights). It is left out: 0.42 per cent of the information, at the cost of harmonic sums in every
  hand answer. So the order of a draw is used when the draw is the evidence and not when it is the successor. For the
  reviewer (R9): keep it out, or use the full score?
- **Why the excess over the classified balls together (R10).** To score the order and nothing else. One consequence
  must be said: `ORDER_PREV_V1` always puts some of the last draw's balls at the top and the rest at the bottom, so
  **if the last draw's balls as a group came back more often than chance, both its TOP and its WORST would gain**
  (section 5: in the "repeat" world its TOP scored 1.56 and its WORST 1.58, against 1.40). An order effect shows as
  TOP and WORST moving apart; both moving together is a plain repeat effect seen through this family, not an order
  effect.
- **Why two class rules.** The previous draw is the nearest evidence and classifies seven balls; the latest appearance
  classifies every ball and asks whether an exit position is a lasting property of where a ball sits until it is next
  drawn. They answer to different mechanisms (section 5).
- **Why no label.** A strength for each ball at each position is 35 x 7 cells with about 13 appearances each: noise.
  One strength a class pools every ball.

### 4.5 The second, independent check

- compute: draw by draw. A running table "ball: its class", updated as each draw is read; at each library position
  every classified ball adds to its class's seen and, if it is in the next draw's set, to its hit.
- verify: ball by ball. For each ball, the list of its appearances (position in the history, exit position); for each
  library position the ball's class by the latest appearance at or before it (for `ORDER_PREV_V1`: only when that
  appearance is at the position itself), and the hit by looking the next position up in the same list. The totals S
  and H are checked against their closed forms where they have one (`ORDER_PREV_V1`: S = k (T - 1) and H = the sum
  over the library of the size of D_s and D_(s+1) in common, counted from sets).

### 4.6 Known answers (worked by hand from 4.3; cross-checked by the scratch)

A toy barrel 1 to 6, three drawn; six earlier draws in the order drawn: (1,2,3), (3,4,1), (5,1,6), (1,5,2), (2,3,1),
(4,2,5).

**Answer A31, `ORDER_PREV_V1`.** The library is positions 1 to 5. Position 1: the balls 1, 2, 3 left first, second,
third; the next draw holds 3, 4, 1: first yes, second no, third yes. Position 2 (3, 4, 1; next 5, 1, 6): no, no, yes.
Position 3 (5, 1, 6; next 1, 5, 2): yes, yes, no. Position 4 (1, 5, 2; next 2, 3, 1): yes, no, yes. Position 5 (2, 3,
1; next 4, 2, 5): yes, no, no. So hit = 4, 1, 3 of 5 each; H / S = 8/15; the excesses are 4/5 - 8/15 = 4/15, 1/5 -
8/15 = -1/3, 3/5 - 8/15 = 1/15. The last draw is (4, 2, 5): **scores 4: 4/15; 2: -1/3; 5: 1/15; 1, 3, 6: 0.**

**Answer A31, `ORDER_LAST_V1`.** Classes after each position (ball: class): after 1: 1:1, 2:2, 3:3; after 2: 1:3, 2:2,
3:1, 4:2; after 3: 1:2, 2:2, 3:1, 4:2, 5:1, 6:3; after 4: 1:1, 2:3, 3:1, 4:2, 5:2, 6:3; after 5: 1:3, 2:1, 3:2, 4:2,
5:2, 6:3. Counting each class's balls and how many are in the next draw, position by position: class 1: 1 of 1, 0 of
1, 1 of 2, 2 of 2, 1 of 1: 5 of 7. Class 2: 0 of 1, 0 of 2, 2 of 3, 0 of 2, 2 of 3: 4 of 11. Class 3: 1 of 1, 1 of 1,
0 of 1, 1 of 2, 0 of 2: 3 of 7. In all 12 of 25. The excesses: 5/7 - 12/25 = 41/175; 4/11 - 12/25 = -32/275; 3/7 -
12/25 = -9/175. After the last draw (4, 2, 5) the classes are 1:3, 2:2, 3:2, 4:1, 5:3, 6:3: **scores 1: -9/175; 2:
-32/275; 3: -32/275; 4: 41/175; 5: -9/175; 6: -9/175.**

**Answer B31** (the order matters). Change the second draw from (3, 4, 1) to (1, 4, 3): the same set. `ORDER_PREV_V1`
becomes 4: 7/15; 2: -1/3; 5: -2/15; others 0. `ORDER_LAST_V1` becomes 1: -11/75; 2: -32/275; 3: -32/275; 4: 13/25; 5:
-11/75; 6: -11/75. Every unordered family gives the same scores for both histories.

**Answer C31** (full size: seven of 35, 52 earlier draws, alternating (1, 2, 3, 4, 5, 6, 7) and (1, 8, 9, 10, 11, 12,
13); the 52nd is the second kind). Ball 1 always leaves first and is always in the next draw; no other ball is ever in
the next draw. `ORDER_PREV_V1`: hit = 51, 0, 0, 0, 0, 0, 0 of 51 each; H / S = 1/7; **scores 1: 6/7; 8 to 13: -1/7;
every other number 0.** `ORDER_LAST_V1`: class 1 holds ball 1 alone: 51 of 51. Each class 2 to 7 holds, at position 1,
one ball (not in the next draw), and at each of the 50 later positions two balls, of which the one not in the present
draw is in the next: 50 of 101. In all 351 of 657. The excesses: 1 - 351/657 = 34/73, and 50/101 - 351/657 =
-289/7373. **Scores 1: 34/73; 2 to 13: -289/7373; 14 to 35 (never seen): 0.** The Powerball barrel of any fixture:
every score 0.

### 4.7 Tests, each rule with its planted fault

| Rule | The fault planted |
|---|---|
| the view is the drawn order | the draws sorted before use (answer B31 no longer differs from A31); the unordered view declared |
| a class is the exit position, counted from 1 | the positions reversed in the library only, or in the present classification only (one-sided); the order of one earlier draw corrupted (answer B31); a pinned test of the class index of each ball in A31. Not "the position counted from the end" everywhere: that is a renaming of the classes and changes no score, so no test could catch it |
| `ORDER_LAST_V1`: the latest appearance up to and including the position | the appearance before the latest; the first appearance |
| `ORDER_PREV_V1`: only balls of that draw have a class | the class kept from an older draw |
| the hit is "in the next draw", in any position | "in the same position of the next draw"; the draw after next |
| the library is 1 .. T - 1; the present classes are those at T | position T counted; the present classes taken at T - 1 |
| the excess is over the classified balls together | over the fair rate k/n; over all the barrel's balls |
| a ball with no class scores 0; a one-ball barrel scores all 0 | the pooled rate returned instead |
| every number gets a score; barrels are separate; labels only | as E_45's three faults |
| a change before the target changes a score; one at or after it changes nothing | (the generic case, on ordered draws) |
| the two routes agree | each route altered in turn, so that verify() refuses |

**The template's generic cases and the drawn order (the reviewer's "do not assume a generic unordered template test
suffices").** The template's files are not changed. Its cases write invented draws exactly as given and build each
view with the variant's declared view, so they run on ordered fixtures as they are, with two exceptions that E_31's
own test file replaces: (1) the generic refusal case offers `OPERATOR_DRAWN_ORDER` as "another view", which for E_31
is its own, so E_31's file has its own refusal case with the unordered view as the other one; (2) the template's
interface check (`check_named_variant`, and the owner's `diagnose.py`) covers the unordered view only and answers "NOT
CHECKED" for an E_31 variant, truthfully; E_31's file makes the same checks itself, for both variants, on ordered
invented draws (found and loaded from a copy; a forecast at the first target that verify() accepts; the same when
asked again; unchanged when the target and later draws change; refused when a score is altered): family-specific
evidence equivalent to the interface check. Whether the template should learn the drawn-order view is a template
change, for the owner, and is not asked for here (section 6). **The engine:** the reviewer read the reader, the
variant folders and the forecast engine and found no change needed (turn 77); the proof at the build is a whole-job
test running each E_31 variant through a research job on ordered invented draws, checking the declaration and the view
digest, the exact expected stored content, and the refusal of the wrong (unordered) view. If the engine refuses
anywhere, that is a STOP and goes to the owner; nothing in the engine is changed under this specification.

Also: answers A31, B31 and C31 exactly; **order sensitivity:** on random invented histories, permuting the order
inside earlier draws leaves the sets, and so every unordered quantity, unchanged, and at least one such permutation is
found that changes E_31's scores (the existence of a discriminating permutation, not a change under every permutation;
B31 is the pinned one); the closed forms of S and H; `ORDER_PREV_V1`'s scores adding to nought; renamed numbers;
complete score vectors of float type for every barrel, the short-history answer, and no probability.

## 5. What the three families can and cannot find (author's exploratory evidence; invented draws)

Two hundred invented worlds of each kind; every draw made as a race (each number waits a random time, shorter the
larger its worth; the first k out are the draw, in that order), so every world has a drawn order. A cell is the TOP
ticket's mean hits over every tenth target from the 260th draw (from the 140th for seven of 47). "Naive standard
error" is that of one cell's hits pooled over forecasts; it is no paired uncertainty of the difference between two
cells (the same worlds serve every column, and successive hits in a planted world are dependent), so no difference
here is claimed as significant. Two plain yardsticks stand beside the seven variants: "frequency" (the count over the
whole history) and "hot 8" (the count over the last eight draws); "(W8, power 1)" is E_12 with one application instead
of three, shown to say what the sharpening adds, and is not a variant.

The worlds. **See-saw:** two hidden regimes that favour opposite random halves of the numbers (worths 1 + size and 1 -
size); the regime stays from one draw to the next with the chance given. **Static:** one fixed random half favoured
for ever (no regimes). **Tilt, edge, parity:** a see-saw whose two sides are high against low numbers, the ends
against the middle, odd against even (worths from 0.61 to 1.65 for tilt and edge; 1.3 and 0.7 for parity); it stays
with chance 0.9. **Previous-exit:** the ball that left first in the previous draw has worth 1.5 in the next, the
fourth 1, the seventh 0.5, evenly between; balls not in the previous draw 1. **Last-exit:** the same by each ball's
latest exit position, kept until it is drawn again. **Repeat:** every ball of the previous draw has worth 1.5,
whatever its position.

**Seven of 35, 450 draws (fair 1.400; 4,000 forecasts a cell; naive standard error about 0.015):**

| World | E_12 W1 | E_12 W8 | (W8, power 1) | E_28 SUM | E_28 EDGE | E_28 ODD | E_31 PREV | E_31 LAST | frequency | hot 8 |
|---|---|---|---|---|---|---|---|---|---|---|
| Fair | 1.400 | 1.391 | 1.389 | 1.411 | 1.402 | 1.399 | 1.387 | 1.424 | 1.419 | 1.401 |
| See-saw, stays 0.9, size 0.3 | 1.545 | 1.571 | 1.520 | 1.445 | 1.401 | 1.370 | 1.453 | 1.385 | 1.426 | 1.500 |
| See-saw, stays 0.97, size 0.2 | 1.452 | 1.517 | 1.502 | 1.405 | 1.414 | 1.365 | 1.402 | 1.380 | 1.424 | 1.468 |
| See-saw, stays 0.1 (alternates), size 0.3 | 1.554 | 1.388 | 1.377 | 1.402 | 1.361 | 1.385 | 1.373 | 1.425 | 1.409 | 1.405 |
| See-saw, stays 0.9, size 0.1 (weak) | 1.396 | 1.405 | 1.402 | 1.420 | 1.426 | 1.395 | 1.419 | 1.399 | 1.392 | 1.424 |
| Static, size 0.2 | 1.441 | 1.433 | 1.442 | 1.392 | 1.381 | 1.409 | 1.398 | 1.403 | 1.677 | 1.504 |
| Tilt | 1.548 | 1.556 | 1.519 | 1.649 | 1.411 | 1.390 | 1.411 | 1.379 | 1.425 | 1.475 |
| Parity | 1.528 | 1.569 | 1.531 | 1.400 | 1.390 | 1.566 | 1.457 | 1.403 | 1.427 | 1.477 |
| Edge | 1.580 | 1.588 | 1.542 | 1.455 | 1.665 | 1.392 | 1.448 | 1.413 | 1.441 | 1.519 |
| Previous-exit | 1.379 | 1.397 | 1.375 | 1.418 | 1.403 | 1.388 | 1.579 | 1.493 | 1.411 | 1.372 |
| Last-exit | 1.455 | 1.453 | 1.448 | 1.406 | 1.407 | 1.396 | 1.647 | 2.099 | 1.414 | 1.516 |
| Repeat | 1.506 | 1.439 | 1.402 | 1.433 | 1.412 | 1.442 | 1.520 | 1.392 | 1.403 | 1.544 |

**Seven of 47, 238 draws (fair 1.043; 2,000 forecasts a cell; naive standard error about 0.020):**

| World | E_12 W1 | E_12 W8 | (W8, power 1) | E_28 SUM | E_28 EDGE | E_28 ODD | E_31 PREV | E_31 LAST | frequency | hot 8 |
|---|---|---|---|---|---|---|---|---|---|---|
| Fair | 1.034 | 1.046 | 1.046 | 1.050 | 1.055 | 1.030 | 1.069 | 1.038 | 1.049 | 1.042 |
| See-saw, stays 0.9, size 0.3 | 1.139 | 1.151 | 1.123 | 1.033 | 1.087 | 1.009 | 1.090 | 1.046 | 1.079 | 1.110 |
| See-saw, stays 0.97, size 0.2 | 1.087 | 1.084 | 1.058 | 1.058 | 1.054 | 1.044 | 1.042 | 1.008 | 1.069 | 1.091 |
| See-saw, stays 0.1 (alternates), size 0.3 | 1.105 | 1.025 | 1.039 | 1.028 | 1.026 | 1.048 | 1.018 | 1.042 | 1.024 | 1.013 |
| See-saw, stays 0.9, size 0.1 (weak) | 1.044 | 1.038 | 1.025 | 1.032 | 1.032 | 1.036 | 1.099 | 1.019 | 1.043 | 1.059 |
| Static, size 0.2 | 1.092 | 1.077 | 1.035 | 1.067 | 1.059 | 1.026 | 1.063 | 1.022 | 1.236 | 1.133 |
| Tilt | 1.139 | 1.129 | 1.114 | 1.286 | 1.055 | 1.050 | 1.084 | 1.027 | 1.065 | 1.117 |
| Parity | 1.142 | 1.107 | 1.135 | 1.089 | 1.075 | 1.184 | 1.104 | 1.062 | 1.038 | 1.115 |
| Edge | 1.081 | 1.132 | 1.123 | 1.020 | 1.286 | 1.022 | 1.065 | 1.041 | 1.017 | 1.079 |
| Previous-exit | 1.065 | 1.044 | 1.033 | 0.974 | 1.010 | 1.036 | 1.174 | 1.101 | 1.026 | 1.004 |
| Last-exit | 1.057 | 1.036 | 1.032 | 1.048 | 1.081 | 1.016 | 1.212 | 1.577 | 1.083 | 1.125 |
| Repeat | 1.085 | 1.032 | 1.038 | 1.020 | 1.042 | 1.069 | 1.206 | 1.044 | 1.026 | 1.111 |

**One of 20, 450 draws (fair 0.050; 4,000 forecasts a cell; naive standard error about 0.003):**

| World | E_12 W1 | E_12 W8 | (W8, power 1) | E_28 SUM | E_28 EDGE | E_28 ODD | E_31 PREV | E_31 LAST | frequency | hot 8 |
|---|---|---|---|---|---|---|---|---|---|---|
| Fair | 0.058 | 0.049 | 0.047 | 0.053 | 0.050 | 0.049 | 0.055 | 0.044 | 0.044 | 0.053 |
| See-saw, stays 0.9, size 0.3 | 0.051 | 0.051 | 0.050 | 0.054 | 0.050 | 0.051 | 0.050 | 0.050 | 0.050 | 0.052 |
| See-saw, stays 0.97, size 0.2 | 0.052 | 0.056 | 0.053 | 0.051 | 0.052 | 0.050 | 0.044 | 0.050 | 0.051 | 0.057 |
| See-saw, stays 0.1 (alternates), size 0.3 | 0.047 | 0.048 | 0.051 | 0.050 | 0.046 | 0.054 | 0.046 | 0.051 | 0.049 | 0.057 |
| See-saw, stays 0.9, size 0.1 (weak) | 0.048 | 0.050 | 0.046 | 0.048 | 0.050 | 0.048 | 0.050 | 0.044 | 0.056 | 0.045 |
| Static, size 0.2 | 0.056 | 0.057 | 0.056 | 0.051 | 0.048 | 0.052 | 0.056 | 0.046 | 0.055 | 0.055 |
| Tilt | 0.054 | 0.049 | 0.048 | 0.053 | 0.046 | 0.046 | 0.048 | 0.051 | 0.053 | 0.046 |
| Parity | 0.045 | 0.046 | 0.050 | 0.051 | 0.051 | 0.053 | 0.051 | 0.046 | 0.051 | 0.054 |
| Edge | 0.053 | 0.058 | 0.052 | 0.049 | 0.052 | 0.047 | 0.051 | 0.048 | 0.054 | 0.057 |
| Previous-exit | 0.051 | 0.044 | 0.045 | 0.051 | 0.048 | 0.052 | 0.049 | 0.048 | 0.046 | 0.052 |
| Last-exit | 0.045 | 0.050 | 0.051 | 0.053 | 0.050 | 0.055 | 0.053 | 0.056 | 0.050 | 0.049 |
| Repeat | 0.051 | 0.055 | 0.055 | 0.049 | 0.057 | 0.045 | 0.044 | 0.051 | 0.048 | 0.054 |

**Rank correlation of the scores on fair histories** (seven of 35, 300 draws, 40 histories; 1 = the same ranking, 0 =
unrelated; ties share their mean rank). The installed relatives are run by their own calculations (`E_022`, `E_045`,
`E_046`, `E_048` of `a_p_r_i_r_DEV/src/methods`), on invented draws:

| | E_12 W1 | E_12 W8 | E_28 SUM | E_28 EDGE | E_28 ODD | E_31 PREV | E_31 LAST | frequency | hot 8 | E_22 lag 1 | E_45 E2 | E_46 GLOBAL | E_48 E2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_12 W1 |  | 0.04 | 0.03 | 0.03 | 0.02 | -0.04 | 0.02 | -0.01 | -0.04 | 0.56 | 0.16 | 0.41 | 0.33 |
| E_12 W8 |  |  | 0.05 | -0.02 | 0.01 | -0.01 | -0.00 | 0.02 | 0.15 | -0.03 | -0.01 | 0.02 | 0.01 |
| E_28 SUM |  |  |  | 0.04 | -0.00 | -0.00 | 0.01 | -0.06 | -0.03 | -0.01 | -0.05 | -0.05 | -0.04 |
| E_28 EDGE |  |  |  |  | 0.00 | 0.02 | 0.03 | -0.02 | 0.01 | 0.02 | -0.04 | 0.02 | 0.01 |
| E_28 ODD |  |  |  |  |  | 0.03 | 0.02 | 0.04 | -0.03 | -0.00 | 0.01 | 0.00 | -0.00 |
| E_31 PREV |  |  |  |  |  |  | 0.15 | 0.05 | 0.00 | -0.07 | -0.02 | -0.02 | -0.02 |
| E_31 LAST |  |  |  |  |  |  |  | -0.01 | 0.01 | 0.01 | -0.02 | 0.01 | 0.01 |

**Read plainly.**

- **No built-in edge.** On fair histories every variant is at the fair mean within about two naive standard errors, in
  all three barrels. That is descriptive: pooled naive errors make it neither a test of the null nor evidence of
  sensitivity. Whatever the history, a ticket chosen from earlier draws has exactly the fair law under fair draws; the
  figures are a sanity check, not the null.
- **Each finds its own kind.** E_12 finds the see-saws (1.55 and 1.57 in the first; 1.45 and 1.52 in the stickier,
  smaller one; the last-draw variant alone finds the one that alternates, 1.55). E_28 SUM finds the tilt (1.65), EDGE
  the edge world (1.67), ODD the parity world (1.57). E_31 finds the exit-order worlds: the previous-draw variant 1.58
  in its own, the latest-appearance variant 2.10 in its own (that world is strong: a ball's worth lasts until it is
  next drawn).
- **And mostly not the others'.** E_28 and E_31 show little or nothing in the see-saws on random halves; E_12 shows
  nothing in the previous-exit world. But E_12 does find the tilt, edge and parity worlds (1.53 to 1.59): they are
  see-saws too. SUM and EDGE beat it there by pooling along a direction named in advance; **ODD does not** (1.57
  against 1.53 and 1.57), which is why R7 asks whether ODD earns a variant.
- **Weak effects: nothing.** With the see-saw's size cut from 0.3 to 0.1 every column is at chance. The planted
  effects that show are far larger than anything plausible in a lottery machine; the tables say the instruments point
  the right way, not that they are sensitive enough.
- **What the sharpening adds: a little.** Three applications against one: 1.571 against 1.520, 1.517 against 1.502,
  and 0.04 to 0.05 more in the tilt, parity and edge worlds.
- **The static world:** frequency 1.68, as it should; E_12 a little above chance (1.44 and 1.43: the pull of 2.4, R4;
  in a separate run its TOP scored 1.44 and 1.42 and its WORST 1.41 and 1.43); E_28 and E_31 at chance.
- **The repeat world, and E_31's two tickets.** `ORDER_PREV_V1` scores 1.52 there with no order effect in the world.
  In a separate run its TOP scored 1.56 and its WORST 1.58: both up together, the mark of a plain repeat effect (4.4).
  In the previous-exit world its TOP scored 1.56 and its WORST 1.25: apart, the mark of an order effect. The same
  reading explains its 1.45 in the persisting see-saws: there the last draw's balls come from the favoured side.
- **One number drawn:** nothing, old or new, finds any of these planted worlds in a one-number barrel at this length;
  one ball a draw carries too little. E_31 is at chance there by construction.
- **Neighbours.** The last-draw variant of E_12 correlates 0.56 with E_22 (lag 1), 0.41 with E_46 GLOBAL and 0.33 with
  E_48 E2 on fair histories; the eight-draw variant 0.15 with "hot 8"; the two E_12 variants 0.04 with each other.
  **E_28's and E_31's variants are unrelated to everything shown** (within 0.07 of nought), E_31's two with each other
  0.15. Correlation shows neither redundancy nor a cause.
- Two hundred worlds a kind prove no sensitivity; they show the instruments behave as designed.

## 6. Limits, and what is kept for later

- **Chosen with no history in view.** The ideas are the catalogue's (R1 and R2: E_12, E_28, E_31); the exact forms,
  the windows 1 and 8, the power 3, the three summaries, three bands, the two class rules and the minimum 52 are
  choices of this specification, made on invented draws only. No setting was tried on a real draw: the cloud copy of
  the repository holds no results file since the tidy. The walk-forward history is exploratory; draws after
  installation give the confirmatory evidence.
- **E_12 is regime-inspired, not a fitted hidden Markov model.** It gives no regime labels, no regime chances and no
  number of regimes. It sees regimes only through the link between the last W draws and the next; regimes that show in
  no such link are outside it.
- **E_28 is three chosen descriptions of a draw.** A dependence between draws that shows in none of the three is
  outside it; and its tickets are coarse by nature (3.4).
- **E_31 rests on I-09.** If the published order is not the order the balls left the machine, E_31 measures a property
  of the publication. It says nothing about a barrel that draws one ball.
- **Neighbours.** E_12's first step is a relative of the analogue and pair families; section 5's correlations say how
  near. Fourteen more tracks a game that will sometimes move with tracks we have; the reports' yardstick lines count
  tests and are an illustrative scale, not a calibrated error bound.
- **Kept for later, named and not built:** a fitted hidden Markov model, started from the direct form's own scores,
  with a fixed number of passes and plain arithmetic (it did better on strong persisting planted regimes, 2.4; unless
  the owner asks for it now, Q1); E_12 with a fading window; E_26, the standing counterpart of E_28 (is a band simply
  commoner than fair?), which E_28's decoder would serve unchanged; E_28 with joint states or more bands; E_29, E_30
  and E_32 on the drawn order; E_31 with positions two draws back, or with classes that also use how long ago the ball
  last left; **teaching the template's interface check the drawn-order view** (a template change, the owner's to
  decide, not needed for E_31's own tests); E_37 and E_62, which the owner keeps available for a later round.

## 7. Files, cost and impact

- `src/methods/E_012/`: `__init__.py`, `core_v1.py` (compute and verify), `variants.py` (the window, the power, the
  minimum), `REGIME_W1_P3_V1/` and `REGIME_W8_P3_V1/` (each a `method.py` and a `VARIANT.json`). `src/methods/E_028/`:
  likewise, `variants.py` (the summary, the bands, the minimum), `SUMMARY_SUM_B3_V1/`, `SUMMARY_EDGE_B3_V1/`,
  `SUMMARY_ODD_B3_V1/`. `src/methods/E_031/`: likewise, `variants.py` (the class rule, the minimum), `ORDER_PREV_V1/`,
  `ORDER_LAST_V1/`, each `VARIANT.json` declaring `OPERATOR_DRAWN_ORDER`. `tests/test_research_method_E_012.py`,
  `tests/test_research_method_E_028.py`, `tests/test_research_method_E_031.py`. No helper beyond the template's
  `_common` modules; nothing shared with or changed in any installed family.
- A forecast holds, for each barrel, a score for every number, the ranking, TOP and WORST, and no probability.
- **Cost (cloud measure of the scratch, provisional):** measured with nothing kept between calls, both routes
  (`routes`): E_12 at 450 draws of seven of 35, about 0.005 seconds a target by the first route and 0.04 by the second
  (the matrix formed in full); E_28's tables, made afresh at every call, 0.005 to 0.01 seconds by the first route and
  0.02 to 0.04 by the second (prefix and suffix tables joined by band with running sums), seven of 47 the dearest;
  E_31 under 0.002 seconds. So a first run of the whole history, both games, every barrel and both routes, about a
  minute a family. (v0.1's scratch kept E_28's tables between calls inside a run of worlds; the timings here do not.)
  The family keeps nothing between calls; caching the fair tables as immutable constants would need a change to this
  specification and is not proposed. To be measured at the build for both routes, every barrel, every variant and both
  games, with the reports' remaking. Standard library only.
- **Impact:** no engine, updater, reporting or launcher file changes, so no rebuild of installed variants. The owner's
  three trees hold 53 methods in 19 families; DEV on GitHub holds 57 in 21 (E_46 and E_48, built and passed, wait for
  his install); with these seven, 64 methods in 24 families. The operations manual and README gain the three families,
  so the launchers' fingerprint moves and the install needs INFRA, as before. Fourteen more tracks a game (128 a game
  in all at 64 variants); the reports' yardstick lines move with the number of tracks. **Method template impact:
  none** (its files are unchanged; E_31's test file carries its own versions of the two view-bound checks, section
  4.7). **E_31 is the first variant to declare the drawn-order view:** the engine supports it by design and by the
  reviewer's reading; the build proves it or stops (4.7).

## 8. Decisions

**For the owner, after the reviewer's review (each a YES or a NO):**

- **Q1. E_12 in the direct, exact form now** (the link between what was up lately and what comes next, sharpened
  toward its strongest shared directions; no fitted model, no floating point, no starting guess), named
  regime-inspired, **knowing that a fitted hidden Markov model did somewhat better on strong, persisting planted
  regimes** (section 2.4); the fitted model kept as a named later step. The other answers open to you: the fitted
  model instead (floating point, a long first run, a looser second check), or both.
- **Q2. E_31 on the drawn order, as "the order carried forward":** the first use of the drawn-order view, on your
  standing assumption that the results file lists the main numbers in the order drawn (I-09); the constant-strength
  Plackett-Luce model recorded as a finding (frequency in disguise) and not built; E_31 silent on the Powerball
  barrel.
- **Q3. E_28's three summaries** (level, edge, odd; three bands each) **and the seven names:** `REGIME_W1_P3_V1`,
  `REGIME_W8_P3_V1`, `SUMMARY_SUM_B3_V1`, `SUMMARY_EDGE_B3_V1`, `SUMMARY_ODD_B3_V1`, `ORDER_PREV_V1`, `ORDER_LAST_V1`.
- **The reviewer's view (turn 80):** Q1 the direct form now, both windows, the fitted model a retained later lead
  ("merit, not a rule that exactness always beats complexity"); Q2 yes, both variants, assumption-labelled; Q3 all
  three summaries and the seven names.
- Then his: ratification of each family, and the separate GO to build. A PASS is not a GO.

**Choices I made, for the reviewer to test (each could have gone another way):**

- R1. E_12 as the direct form instead of a fitted hidden Markov model (2.4): is it rightly offered as E_12, named
  "regime-inspired", with the evidence given, the fitted model's lead in its home case included? Which would you
  build: the direct form, the fit, or both? If the fit, say what fit you would accept as deterministic and how its
  second route should agree.
- R2. The link matrix symmetric (both directions added).
- R3. The power 3; one application shown beside it in section 5.
- R4. Departures from each number's own rate over the earlier draws; the small pull toward often-drawn numbers at both
  ends.
- R5. The present window left out of the library; the lean of 0.18 that the cube keeps for the eight-draw variant.
- R6. Windows of one and eight; equal weights inside the window; both worth a variant, or one?
- R7. E_28's summaries: SUM, EDGE and ODD; EDGE in place of the spread. Is ODD worth a variant (its ranking has two
  levels, and E_12 found the parity world as well)? Three, or fewer?
- R8. E_28's excess over the band's own usual rate, leaving the standing tilt to E_26; no shrinkage; three bands by
  the fair law, the lower of two equally near edges.
- R9. E_31 as the dynamic form with classes by exit position; inclusion as the response (the model's own order weights
  for the successor left out).
- R10. E_31's excess over the classified balls together (the order only); the two class rules; silence on a one-ball
  barrel instead of a repeat count there.
- R11. E_31's tests replacing two view-bound generic checks instead of a template change; the engine proved at the
  build, a refusal there a STOP for the owner.
- R12. No shared helper; the minimum of 52 for all three (E_12's eight-draw variant then has a library of 36 positions
  at its first target).

The reviewer gave each family a CONDITIONAL PASS (turn 80) and accepted R1 to R12 in substance, with the corrections
taken in here (section 9).

## 9. Changes from v0.1

No score law, variant, setting or known answer changes; every answer of v0.1 was reproduced by the reviewer's own
calculations.

- **C12-01 (E_12's claims and the fitted comparison):** 2.2: the rank of a lagged covariance is at most one for the
  stationary two-regime model with equal time in each regime and the draw depending on the past only through the
  regime, at most K - 1 for K regimes; hidden regimes imply a low-rank link, not the converse; the symmetric form
  discards the link's direction in time; the family infers no regime. 2.4: the cube a chosen spectral filter, not a
  calibrated regularisation; the alternating case a reason for the last-draw window, not a claim that no other window
  sees alternation; the present window still counts in each number's own rate (no breach of N-1; no separate training
  and test parts); the residual lean of 0.18 not attributed to the cube (not isolated); the fitted comparison's four
  qualifications stated (a surrogate emission; the script's mixed iterates and pre-final likelihood; the spectral
  start's full matrix; no paired uncertainty), its results kept as run, not rerun.
- **C28-01 (E_28's tests):** the planted fault "ODD counting even numbers" replaced (with recomputed edges it relabels
  the same partition, so no test could catch it) by a different partition (multiples of 3) with a pinned fixture and a
  direct check of the weights; the one-of-20 ODD states pinned as bands 0 and 2, band 1 empty and excluded (3.3, 3.4,
  3.7).
- **C31-01 (E_31's claims):** the 0.42 per cent a one-coordinate share of the local Fisher information at equal
  strengths, not a proof that every Plackett-Luce fit is frequency (sections 0, 4.2); the Newton-step argument covers
  fixed class sizes (`ORDER_PREV_V1`), not `ORDER_LAST_V1`; the family an explicit empirical class-inclusion score,
  not a fitted model; the pooled rate does not isolate a cause (age and class in `ORDER_LAST_V1`; a repeat effect at
  both ends of `ORDER_PREV_V1`); TOP and WORST apart suggestive, not proof; an order-shuffle control kept as an
  optional later lead.
- **C31-02 (E_31's tests):** the fault "positions counted from the end" replaced (reversed everywhere it only renames
  the classes) by one-sided reversals, a corrupted order in one draw (B31) and a pinned class-index test; order
  sensitivity the existence of a discriminating permutation, not a change under every permutation; the interface
  evidence for both variants; the whole-job test checks the declaration, the view digest, the exact stored content and
  the refusal of the wrong view.
- **Cost:** both routes of E_12 and E_28 timed with nothing kept between calls (the new scratch command `routes`,
  which also checks that the two routes agree); v0.1's scratch had kept E_28's tables between calls; no constant
  caching proposed. Section 3.5's second route described as built (running sums by band).
- **Section 5:** "within about two" said to be descriptive. **Section 7:** 128 tracks a game at 64 variants.
- **Section 8:** the reviewer's view of Q1 to Q3 recorded.

END.
