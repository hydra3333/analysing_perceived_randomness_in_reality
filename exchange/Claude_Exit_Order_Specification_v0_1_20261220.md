# The exit order: a short specification of the first-out contrast (E_29) and the cross-number exit link (E_30)

**Version:** v0.1, 20 December 2026 (turn 1). **Written by:** the Claude web chat, as the project's designer and coder.
**Status: for the reviewer, then for the owner's decisions (section 8).** No code is written. No build is authorised
(RAT-187 B). **Model:** written on Opus 5.5 (the owner's Fable allowance ran out at 15:49 today). **Reviewer, please
be extra vigilant.**

**What the owner asked:** "Lets start that now please" (B of RAT-187, entry 1285).

**Evidence** (the rule of entry 1257): `exchange/CLAUDE_WEB_TOOLS/exit_order/`: `exit_order_forms.py` (both forms
and E_22 lag 1 and E_31 ORDER_PREV_V1, plainly in exact fractions), `exit_order_exact_checks.py` with its output
`exit_order_exact_checks_output_20261220.txt` ("exact output" below, by section), and
`exit_order_invented_worlds.py` with `exit_order_invented_worlds_output_20261220.txt` ("worlds output").

## 0. In short, for the owner

- **What you asked for.** One short specification of a small family on the exit order, comparing two forms, with
  at most two variants. The reviewer's condition: it must show a forecast of the next draw's numbers that E_31 and
  E_22 do not give. If it cannot, it is parked.
- **The two forms.**
  - **E_29 FIRST_OUT** asks: is any ball a favourite to leave the machine first? Its score for a ball is seven
    times its first-out count, less its drawn count.
  - **E_30 EXIT_LINK** asks: does the place where one ball left the last draw change another ball's chance in
    the next draw? It learns a link for each ordered pair of balls, from the order alone.
- **Both meet the condition, each in its own way.** This is shown by exact algebra and by 1,000 invented worlds of
  each kind. In the world built for each form, its TOP rises and its WORST falls, while E_22 and E_31 do not move.
  - E_30's relationship is new in kind: nothing installed can see it.
  - E_29's relationship is a lasting favourite, which frequency also sees, but diluted. In the Powerball-size
    worlds, E_29 gains about twice as much as frequency does.
- **The reviewer's limit holds, and is shown.** If the machine drew fair sets and only ordered them unfairly, no
  method could gain. E_29's scores would see the bias, but its TOP would not gain.
- **Size, said plainly.** Even in these gross worlds, the gains would give Z of about 0.8 to 1.6 today on
  Powerball, and 0.3 to 0.7 on Oz Lotto. Only a gross effect would show. The published order is assumed to be the
  drawn order (I-09), so a null is weak evidence about the machine.
- **Recommended:** both forms, one variant each, as the catalogue families E_29 and E_30 (two variants in all). They
  run on the main barrels. The Powerball barrel scores nought, because one ball has no order.
- Your decisions are in section 8, and the differences from what you decided or were shown before are in section 9.
  Nothing is built without your separate authorisation.

## 1. What was decided, and what must be shown

- **RAT-187 B (entry 1285):** "one short specification of a small exit-order family, comparing the first-out
  contrast (E_29) and the order-conditioned cross-number contrast (E_30), at most two variants, with the reviewer's
  condition: it must show a forecast of next-draw inclusion that E_31 and E_22 do not give, or it is parked there.
  No build is authorised by it."
- **The reviewer's terms** (`7f18f66`, section 3):
  - Compare both forms by algebra and small invented examples.
  - First prove that the rank adapter responds to a next-inclusion relationship the installed families miss; only
    then consider effort. If neither form does, park it with the reason.
  - Leave E_31 and E_22 as they are.
  - Use the drawn order of I-09; no sorted order.
  - No order evaluator, and no new input or measure.
  - The Powerball barrel all nought if the question concerns the main barrel only.
  - No promise of cost or yield. The author's arithmetic is illustrative, and there is no synthetic power gate.
  - **The limit:** an order bias can be real while the sets stay fair. Then no ranking of sets gains. A first-out
    score test is not a TOP/WORST result, and E_30 must predict other numbers' next inclusion, not the next order.
- **What is already ratified** (the E_12/E_28/E_31 specification, `doc/..._E12_E28_E31_..._v0_2.md`):
  - Section 4.1 lists "a strength for each ball at each exit position (R2's E_29)" and "pairs of neighbours in the
    exit order (E_30)" as not part of E_31.
  - Section 4.2 shows that a constant-strength model is frequency in disguise: the order carries 0.42 per cent of
    its local information. A ranking by average exit position has no model linking it to the next draw.
  - Section 4.4 sets aside a strength for each ball at each position as noise: 35 x 7 cells, about 13 appearances
    each.

## 2. The two forms

**Common to both.**
- One barrel of one game at one target.
- The drawn-order view exactly as E_31 reads it (`OPERATOR_DRAWN_ORDER`, I-09): the main numbers in the order drawn.
  Oz Lotto's supplementary numbers are never seen.
- The earlier draws D_1 .. D_T, at consecutive draw numbers, with no dates. Fewer than 52 earlier draws gives
  NO_FORECAST.
- Whole numbers and exact fractions; each score is handed over as one correctly rounded float. Higher is better.
  Ties are broken by the engine's rule, and TOP and WORST come from one ranking.
- Nothing random, no file and no clock, nothing kept between calls, and no shared helper. The template's `_config`,
  with E_31's check of the view.
- **A barrel that draws one ball has no order, so every score is exactly nought in both forms.** This is the
  formulas' own value, not a special case. The Powerball barrel's ranking is the tie order alone, so its result is
  chance by construction (as for E_31).

### 2.1 E_29, `FIRST_OUT_V1`: is any ball a favourite to leave first?

- **The calculation.** For each ball i of the barrel:
  - F_i = the number of draws among D_1 .. D_T whose first ball out is i.
  - A_i = the number of those draws that hold i.
  - score_i = k F_i - A_i (k = 7 for a main barrel).
  - The scores add up to exactly nought.
- **Why the contrast.** Under fair draws, k F_i - A_i has mean nought and is exactly uncorrelated with A_i (exact
  output section 2). It reads only what the order adds; the frequency families read A_i.
- **Why the first exit only.** A favourite at the first exit is also more likely to be drawn at all. If i leaves
  first with chance q and the rest of the draw is fair, i is drawn with chance q + (1 - q)(k - 1)/(n - 1). This is
  the reviewer's law, checked exactly in section 3.2. So a high first-out contrast points the right way for the
  next draw's set.
  - A ball's average exit position has no such sign. A ball favoured at the last of seven selections is also drawn
    more often, yet it leaves late. That is why E_31's specification declined average position; the first exit
    keeps the sign.
  - It is one cell a ball, not seven. That is about 13 first exits a ball on Powerball and about 5 on Oz Lotto: the
    noise E_31 section 4.4 named. It is accepted here because, for a first-exit bias, the contrast is about 2.7
    times as sharp as the drawn count (2.74 for 7 of 35, 2.66 for 7 of 47; the priorities arithmetic,
    `exchange/CLAUDE_WEB_TOOLS/priorities/`).
- **What it is not.** It is not a frequency method. For a constant-strength favourite, its sharpness is 3.9 per cent
  of the drawn count's for 7 of 35, and 2.8 per cent for 7 of 47 (exact output section 5). It does see the small
  order part of such a strength (section 4).

### 2.2 E_30, `EXIT_LINK_V1`: does where one ball left change another ball's next chance?

- **The weights.** In a draw D_s that holds ball i at exit position p, w_(i,s) = 2p - (k + 1). For seven balls the
  weights run from -6 (first out) to +6 (last out), in steps of 2. The weights of one draw add up to nought.
- **The library** is the positions s = 1 .. T - 1, each with its successor D_(s+1).
- **The link from each trigger i to each other ball j:**
  - O_i is the set of library positions that hold i, and m_i is how many there are.
  - W_i is the sum of i's weights over O_i.
  - The centred weights are u_(i,s) = m_i w_(i,s) - W_i, and V_i = the sum of u_(i,s)^2 over O_i.
  - G_ij = the sum over O_i of u_(i,s) [j in D_(s+1)].
  - The link is g_ij = m_i G_ij / V_i. It is nought if V_i = 0, which includes m_i of 0 or 1.
  - g_ij is the least-squares slope of "j in the next draw" on i's weight, over i's occasions.
- **The score:** score_j = the sum, over the balls i of D_T other than j, of w_(i,T) g_ij. In words: for each ball
  of the last draw, how far from the middle it left, times what that ball's exit position has said about j before.
- **Why centre within the ball.** The link then ignores two things: how often j follows i at all (E_22's question),
  and how often i leaves early (E_29's). Adding a constant to every outcome, or to every weight of i, leaves g_ij
  unchanged.
- **Why the last draw's weights are centred on the fair middle instead.** The fair reference is then exact
  (section 3.1): given the sets, the last draw's order is independent of everything the links were learnt from.
  Centring them within the ball would break that.
- **Why ball by ball.** Pooled over balls, the link collapses. This point is from the joint recommendation (section
  2.2), and the reviewer confirmed it. For a ball outside the last draw, the pooled link vanishes. For a ball inside
  it, the pooled link is that ball's own exit position, which is E_31's question. For the same reason, the link from
  a ball to its own return (i = j) is left out.
- **No shrinkage.** In the main barrels every ball is a trigger about equally often; E_22's specification says the
  same of its own links. The Powerball barrel has no order. So none is added.
- **Reversing every order leaves E_30 unchanged** (exact output section 6). Every weight changes sign, so both the
  links and the last draw's weights change sign. E_30 therefore reads how the order spreads the balls, not which end
  is called first. E_29 does change under reversal.

## 3. The condition: algebra (exact output sections 1 to 4)

### 3.1 The fair reference

- **The statement.** Suppose the order inside every earlier draw is uniform given its set. Then both forms' expected
  scores are exactly nought for every ball, whatever the sets.
  - For E_29, each draw adds k x P(first | drawn) - 1 = 0 for a ball it holds.
  - For E_30, the last draw's weights have mean nought and are independent of the links.
- **The check.** All 7,776 orderings of three five-draw histories (3 from 6) were enumerated. One history is a strong
  "2 follows 1" set pattern, which is E_22's world. Every mean score is exactly nought, and E_22's scores were the
  same under every ordering.
- **What this does not say.** As the reviewer said, it is a statement about the fair reference given the sets. It
  does not say that TOP and WORST are independent of every unordered method; section 4 shows where they are not.

### 3.2 What reaches the next draw: E_29

- **The first-out favourite law,** exact on 3 from 6. For the favourite, E[contrast] = (k - 1)(nq - 1)/(n - 1) and
  P(drawn) = q + (1 - q)(k - 1)/(n - 1). At worth 8/5 these are 2/11 and 6/11, against a fair 1/2.
- **The pure order law:** the sets are fair, and the favourite leaves first more often among the balls drawn. Then
  E[contrast] = 2/5, above nought, while every ball is drawn at exactly 1/2. No ranking of any method can gain.
  E_29's scores seeing an order bias is therefore not a result; its TOP and WORST are scored on sets.

### 3.3 What reaches the next draw: E_30

- **The cross law.** If ball 1 left at position p of the previous draw, ball 2 is in the next draw with chance
  k/n + e (k + 1 - 2p)/(k - 1). Over the positions, this averages to k/n.
- **What each family sees.** E_22's evidence for the link 1 -> 2 is exactly nought, because the rate of 2 after 1
  is unchanged. E_30's evidence is not nought: -1/15 at e = 1/10, negative because an early exit has a negative
  weight.
- **A small echo.** Because a draw always holds k balls, a share -1/(n - 1) of the effect echoes into ball 1's own
  return, which is E_31's question: -1/5 here, -1/34 on Powerball.

## 4. Invented worlds (author's exploratory evidence; not a gate)

**The set-up.** This follows E_31's specification, section 5, but with 1,000 worlds of each kind (it had 200). Every
draw is made with its order.
- A cell is the mean hits of the TOP ticket / the WORST ticket, over every tenth target: from the 260th draw of 450
  for 7 of 35, and from the 140th draw of 238 for 7 of 47.
- The standard error is clustered by world: at most 0.007 (7 of 35) and 0.009 (7 of 47).
- The same worlds serve every column, so no difference is claimed as significant.
- The five methods are both forms, E_31 ORDER_PREV_V1, E_22 TRIGGER_LAG1_C52_V1 and frequency. Each was checked
  against its exact form (worlds output: largest difference 1.1e-16).

**The worlds:**
- **First-out favourites:** at the first exit, seven balls have worth 1.6 (or 2) against 1 for the rest. The other
  six balls are fair, in random order. That makes each favourite's first-out chance 1.43 (1.67) times fair, and its
  chance of being drawn 0.210 (0.216) against 0.200. A TOP of the seven favourites, known in advance, would score
  1.471 (1.510) on 7 of 35 (exact output section 3).
- **Pure order bias:** the sets are fair; among the balls drawn, the seven favourites are three times as likely to
  leave first.
- **Static half:** a fixed random half of the balls has worth 1.2, and the rest 0.8. Every draw is a race.
- **Cross-exit:** each ball has one partner, never itself. If the partner was in the previous draw, the ball's
  worth is 1.5 if the partner left first, 1 if fourth and 0.5 if seventh, evenly in between; otherwise it is 1. This
  is E_31's previous-exit world, moved from the ball to its partner.
- **Trigger** (E_22's world): the ball's worth is 1.5 whenever its partner was in the previous draw.
- **Previous-exit:** E_31's own world.

**Seven of 35, 450 draws (fair 1.400):**

| World | E_29 FIRST_OUT | E_30 CROSS | E_31 PREV | E_22 LAG1 | frequency |
|---|---|---|---|---|---|
| Fair | 1.385 / 1.411 | 1.397 / 1.394 | 1.388 / 1.395 | 1.392 / 1.398 | 1.392 / 1.405 |
| First-out favourites, 1.6 times | 1.439 / 1.373 | 1.396 / 1.392 | 1.396 / 1.403 | 1.403 / 1.397 | 1.421 / 1.403 |
| First-out favourites, 2 times | 1.478 / 1.388 | 1.401 / 1.393 | 1.400 / 1.409 | 1.407 / 1.397 | 1.432 / 1.389 |
| Pure order bias (sets fair) | 1.413 / 1.408 | 1.413 / 1.399 | 1.398 / 1.398 | 1.396 / 1.401 | 1.403 / 1.404 |
| Static half, worth 1.2 / 0.8 | 1.447 / 1.399 | 1.428 / 1.419 | 1.426 / 1.407 | 1.406 / 1.414 | 1.667 / 1.149 |
| Cross-exit (partner), size 0.5 | 1.399 / 1.391 | 1.459 / 1.340 | 1.406 / 1.402 | 1.395 / 1.392 | 1.400 / 1.408 |
| Trigger (partner drawn), 1.5 | 1.394 / 1.400 | 1.395 / 1.413 | 1.395 / 1.391 | 1.489 / 1.333 | 1.392 / 1.401 |
| Previous-exit (own), size 0.5 | 1.418 / 1.387 | 1.394 / 1.399 | 1.561 / 1.219 | 1.418 / 1.406 | 1.402 / 1.402 |

**Seven of 47, 238 draws (fair 1.043):**

| World | E_29 FIRST_OUT | E_30 CROSS | E_31 PREV | E_22 LAG1 | frequency |
|---|---|---|---|---|---|
| Fair | 1.033 / 1.047 | 1.052 / 1.046 | 1.032 / 1.044 | 1.052 / 1.042 | 1.022 / 1.033 |
| First-out favourites, 1.6 times | 1.061 / 1.027 | 1.049 / 1.045 | 1.036 / 1.042 | 1.047 / 1.042 | 1.043 / 1.033 |
| First-out favourites, 2 times | 1.087 / 1.029 | 1.042 / 1.045 | 1.044 / 1.039 | 1.038 / 1.042 | 1.046 / 1.034 |
| Pure order bias (sets fair) | 1.040 / 1.032 | 1.021 / 1.033 | 1.044 / 1.039 | 1.048 / 1.059 | 1.036 / 1.050 |
| Static half, worth 1.2 / 0.8 | 1.077 / 1.064 | 1.061 / 1.089 | 1.049 / 1.060 | 1.062 / 1.087 | 1.243 / 0.865 |
| Cross-exit (partner), size 0.5 | 1.057 / 1.028 | 1.062 / 1.025 | 1.041 / 1.036 | 1.048 / 1.035 | 1.040 / 1.044 |
| Trigger (partner drawn), 1.5 | 1.036 / 1.054 | 1.055 / 1.041 | 1.028 / 1.043 | 1.071 / 1.012 | 1.032 / 1.043 |
| Previous-exit (own), size 0.5 | 1.052 / 1.050 | 1.045 / 1.033 | 1.162 / 0.913 | 1.036 / 1.041 | 1.048 / 1.040 |

**Reading (on 7 of 35 unless said).** An order effect shows as TOP and WORST moving apart.
- **E_29 in its own world.** TOP / WORST are 1.439 / 1.373 (worth 1.6) and 1.478 / 1.388 (worth 2). Frequency gets
  1.421 / 1.403 and 1.432 / 1.389, and E_22, E_31 and E_30 stay at chance. So E_29 gives a forecast that E_31 and
  E_22 do not, with about twice frequency's TOP gain (0.039 against 0.021, and 0.078 against 0.032). That is about
  half to three quarters of what an oracle would gain. On 7 of 47 its TOP is 1.061 and 1.087, against frequency's
  1.043 and 1.046.
- **Pure order bias:** every column is at chance, E_29 included (1.413 / 1.408). This is the limit.
- **Static half:** frequency gets 1.667 / 1.149.
  - E_29 gets 1.447 / 1.399. It sees the order part of a constant strength: under that law a stronger ball also
    leaves earlier.
  - E_30 (1.428 / 1.419) and E_31 (1.426 / 1.407) have TOP and WORST both above chance. This is a plain frequency
    effect seen through the ends of the ranking, not an order effect: often-drawn balls have more variable scores,
    so they reach both ends. It is the reviewer's caution, in numbers.
- **Cross-exit:** E_30 gets 1.459 / 1.340. Every other column is at chance, including E_22 (1.395 / 1.392) and E_31
  (1.406 / 1.402). On 7 of 47, E_30 is weaker (1.062 / 1.025): 2,162 links learnt from 238 draws.
- **Trigger and previous-exit:** E_22 and E_31 move in their own worlds; E_30 does not, and E_29 does not in E_22's.
  In E_31's world E_29 moves a little (1.418 / 1.387), an echo: there the ball that left first in the last draw is
  favoured next, and its first-out count has just gone up by one. On 7 of 47 it does not move (1.052 / 1.050).

## 5. The verdict on the condition

- **E_30 EXIT_LINK meets it fully.** It sees a next-inclusion relationship, another ball's chance moved by where one
  ball left, that E_22, E_31, frequency and E_29 cannot see. This holds by algebra (section 3.3) and in the invented
  world, where its TOP rises and its WORST falls.
  - Its cost is E_22's sparseness, and more: 1,190 links on Powerball and 2,162 on Oz Lotto.
  - Each link is learnt from the spread of one ball's exit positions, over about 90 occasions on Powerball and about
    36 on Oz Lotto.
- **E_29 FIRST_OUT meets it in the narrower sense the reviewer allowed:** "in THAT law first-out bias reaches
  inclusion rankings, and the contrast may estimate it more efficiently than frequency".
  - The relationship, a lasting favourite, is not new in kind: frequency sees its diluted part.
  - What is new is the evidence: the order, which no installed method reads ball by ball.
  - In its world, its TOP gains about twice what frequency's does. Under a pure order bias it gains nothing, by
    construction.
- **Neither form sees the other's world, and neither moves in E_22's.** In E_31's world only E_29 moves, and only a
  little (section 4). Each asks its own question.

## 6. Size, said plainly (worlds output, last lines)

- **If these worlds' TOP gains held over every scored draw today** (for a method that needs 52 earlier draws:
  Powerball 401 scored draws, Oz Lotto 188):

  | Method, world | Powerball Z | Oz Lotto Z |
  |---|---|---|
  | E_29, first-out favourites, worth 1.6 | +0.82 | +0.29 |
  | E_29, first-out favourites, worth 2 | +1.63 | +0.69 |
  | E_30, cross-exit | +1.23 | +0.31 |
  | E_22 in its own world (for comparison) | +1.86 | +0.44 |
  | E_31 in its own world (for comparison) | +3.36 | +1.87 |

  These figures are generous, because the early targets learn from less history.
- **Only a gross effect would show.** The published order is assumed to be the drawn order (I-09), so a null is weak
  evidence about the machine.
- **The worth-2 world** (a first-out chance 1.67 times fair) is about the size the joint recommendation called "about
  60 per cent likelier than fair" for Z = 2. E_29 reaches 1.63 there, not 2, because it must learn the favourites;
  the earlier figure assumed them known.
- **The yardstick** moves from 4.485 to 4.489 (Powerball) and from 4.412 to 4.416 (Oz Lotto) if both forms are added
  (exact output section 7).
- **The cost:** counts and one small table a target. No shared code, and no new input, view, report or measure.

## 7. Properties, the second route, tests and known answers

**Properties (each a test):**
- **The fair reference:** given the sets, both forms' mean scores are exactly nought (enumeration on a small barrel,
  one history carrying an E_22 set pattern).
- **Sums:** E_29's scores add up to exactly nought. E_30's need not, because the links from a ball to itself are
  left out.
- **A one-ball barrel:** every score is exactly nought in both forms.
- **Renaming** the numbers renames the scores.
- **The order matters:** changing the order inside one earlier draw, with its set unchanged, can change both forms'
  scores. Every installed family but E_31 is blind to it.
- **Reversal:** E_30 is unchanged by reversing every order; E_29 is not.

**The second route:**
- **E_29:** the first route counts draw by draw (running first-out and drawn counts). The second works ball by
  ball, from each ball's list of (draw, exit position).
- **E_30:** the first route uses running moments. For each i it keeps m_i, W_i and the sum of w^2; for each pair it
  keeps the sum of w [j next] and the sum of [j next]. It then uses V_i = m_i (m_i x the sum of w^2 - W_i^2) and
  G_ij = m_i x the sum of w y - W_i x the sum of y. The second route builds the explicit occasion lists of u_(i,s),
  as in section 2.2.

**Known answers** (exact output section 8). The barrel is 1 to 5, three drawn, and the draws in order are D_1 .. D_6
= [3,1,4], [1,5,2], [2,3,5], [4,1,3], [5,2,1], [1,4,2].
- **E_29:** scores 1: 1, 2: -1, and 3, 4, 5: 0. Ball 1 left first twice and was drawn 5 times (3 x 2 - 5 = 1); ball
  2 left first once and was drawn 4 times.
- **E_30, ball 1 as trigger:**
  - Its library occasions are D_1 (w 0), D_2 (-2), D_4 (0) and D_5 (+2). So m = 4, W = 0, u = 0, -8, 0, 8 and
    V = 128.
  - The next draws are D_2, D_3, D_5 and D_6. So g_(1,3) = 4 x (-8)/128 = -1/4 (3 is in D_3 only), g_(1,4) = +1/4,
    g_(1,5) = -1/4 and g_(1,2) = 0.
- **E_30, the other triggers:** the nonzero links are g_(2,1) = -1/4, g_(2,4) = -1/4, g_(2,5) = +1/4,
  g_(5,2) = -1/4 and g_(5,3) = +1/4. The links from 3 and 4 are all nought.
- **E_30, the scores:** D_6's weights are 1: -2, 4: 0 and 2: +2. So score_5 = (-2)(-1/4) + 0 + (2)(1/4) = 1, and the
  scores are 1: -1/2, 2: 0, 3: 1/2, 4: -1 and 5: 1.

**Refusals:** the template's, as for E_31.

## 8. Decisions for the owner (after the reviewer's review)

- **D1. Which forms go forward:**
  - (i) both, one variant each **(recommended)**: each meets the condition, and each is blind to the other's world;
  - (ii) E_30 only, the relationship that is new in kind;
  - (iii) E_29 only, the cheaper one;
  - (iv) park both, with section 5's reasons.
- **D2. Their identity:**
  - (i) two catalogue families, E_29 with `FIRST_OUT_V1` and E_30 with `EXIT_LINK_V1`, two variants in all
    **(recommended)**: each keeps its catalogue name and its own question;
  - (ii) one family, under E_29, with both variants.
- The variant names are yours to give. A ratification makes this a specification. It authorises no build: the build,
  its review and its runs each need your separate word.

## 9. Differences from what you decided or were shown before

1. **RAT-187 B said "a small exit-order family".** D2(i) makes it two catalogue families of one variant each: two
   variants in all, within "at most two".
2. **The ratified E_31 specification (section 4.4) set aside a strength for each ball at each exit position as
   noise.** E_29 takes one of those cells a ball, the first exit, for its sign link to the next draw (section 2.1).
   It is still only about 13 first exits a ball on Powerball, and 5 on Oz Lotto.
3. **Narrower than the catalogue.** E_29 is the first exit only, not "early or late positions" in general. E_30 is the
   reviewer's restricted cross-number link, not R1's neighbour pairs, distances or reversals within one draw's
   order. The rest of each catalogue entry stays a retained lead.
4. **A correction to the joint recommendation (section 3.2),** which said either form's scores are "uncorrelated with
   every unordered method's" under fair draws. Corrected, as the reviewer said: their mean given the sets is nought,
   but their TOP and WORST can both lean toward often-drawn numbers (section 4, static world).
5. **The earlier size,** "seven first-out favourites about 60 per cent likelier than fair" for Z = 2, assumed the
   favourites known. Learning them, E_29 would reach about Z 1.6 in a world of that size (section 6).

## 10. For the reviewer

1. Is section 3.1 the right statement of the fair reference? Is E_30's mix right for it: links centred within the
   ball, and the last draw's weights centred on the fair middle?
2. Do you accept section 5's verdict: E_30 meets the condition fully, and E_29 in the narrower sense you allowed?
3. Which weight for E_30? I chose the linear 2p - (k + 1), which uses the whole order with one number. The
   alternative is the first-out weight k[p = 1] - 1, which would ask "does the first ball out move other balls
   next?".
4. Do you agree with no shrinkage for E_30's links (section 2.2)?
5. Is there anything that should park either form?
