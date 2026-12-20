# Method specification v0.3 (RATIFIED, RAT-191): E_29 First Out and E_30 Exit Link (the exit order)

**Status: RATIFIED by the project owner as RAT-191** (20 December 2026, 21:49, decision log entry 1333: "yes ratify
per your joint recommendations"), with D1(i) both forms, D2(i) two catalogue families (E_29 `FIRST_OUT_V1`, E_30
`EXIT_LINK_V1`, the names as proposed) and the five differences of section 9, after the reviewer's FINAL PASS
(`exchange/ChatGPT_Exit_Order_Specification_Focused_Recheck_20261220.md`, commit `dec802c7`). **v0.3 is v0.2 with
these status lines and the reviewer's non-blocking points** (the independence of section 3.1 a sufficient
hypothesis; the 52-draw extension of the counterexample; the two-route E_22 statement of section 4A citing the
recheck; section 5's "neither moved" an observation near chance), made by Claude on Opus with
`exchange/CLAUDE_WEB_TOOLS/exit_order/make_v0_3.py`. No algorithm changed. **No build is authorised:** the build,
its review and its runs each need the owner's separate word. v0.2 stays in `exchange/` as passed.

**Version:** v0.3 (from v0.2 of 20 December 2026). **Written by:** the Claude web chat, as the project's designer
and coder, on Opus 5.5 (the owner's Fable allowance had run out). (v0.2's status: for the reviewer's focused recheck,
then the owner's ratification; superseded above.)

**What the owner asked:** "Lets start that now please" (B of RAT-187, entry 1285). His lean (20:29): "i lean to your
recommendations in D1 and D2".

**What changed from v0.1** (`3c0fa794`, entry 1327), answering the reviewer's CONDITIONAL PASS (`b5cc8ea8`, with
its script `13bc4338`):
- **EO-C01:** the fair reference now conditions on the whole sequence of sets, with each draw's order independently
  uniform (section 3.1). The reviewer's counterexample, in which orders are uniform one by one but tied together,
  is cited. Section 9 item 4 becomes a clarification.
- **EO-C02:** the laws of sections 3.2 and 3.3 are stated exactly, with the quantities measured.
- **EO-C03:** claims of categorical blindness are replaced by two exact separation examples (new section 4A).
  Section 4 says which columns were compared, and indirect effects are allowed for.
- **EO-C04:** the evidence wording is corrected (the float check, the tie rule, the standard errors, the 7 of 47
  ratio, the approximate size comparison). The note on no shrinkage is corrected, and the build-time tests are listed.
- The reviewer kept both formulas, the linear weight of E_30 and no shrinkage, and recommends D1(i) and D2(i).

**Evidence** (the rule of entry 1257): `exchange/CLAUDE_WEB_TOOLS/exit_order/`.
- **From v0.1, unchanged, and rerun by the reviewer with identical output:** `exit_order_forms.py`,
  `exit_order_exact_checks.py` ("exact output") and `exit_order_invented_worlds.py` ("worlds output").
- **New:** `exit_order_separation_check.py` with `exit_order_separation_check_output_20261220.txt` ("v0.2 output").
  I wrote it from the reviewer's descriptions, independently of the reviewer's script. It imports the installed E_022
  and E_031 calculations as modules, using both of E_031's routes and both of E_022's lag settings.

## 0. In short, for the owner

- **What you asked for.** One short specification of a small family on the exit order, comparing two forms, with
  at most two variants. The reviewer's condition: it must show a forecast of the next draw's numbers that E_31 and
  E_22 do not give. If it cannot, it is parked.
- **The two forms.**
  - **E_29 FIRST_OUT** asks: is any ball a favourite to leave the machine first? Its score for a ball is seven
    times its first-out count, less its drawn count.
  - **E_30 EXIT_LINK** asks: does the place where one ball left the last draw change another ball's chance in
    the next draw? It learns a link for each ordered pair of balls, from the order alone.
- **Both meet the condition, and the reviewer agrees.**
  - **Exact examples:** for each form there are two 52-draw histories with the same sets but different orders.
    E_22, both E_31 variants and frequency give the same forecast for both histories, while the form's TOP changes
    completely.
  - **Invented worlds:** in the world built for each form, its TOP rises and its WORST falls, while E_22 and E_31
    stay near chance.
  - **E_30's relationship is new in kind.** E_29's is a lasting favourite: frequency also sees it, but diluted, and
    in the Powerball-size worlds E_29 gains about twice as much.
- **The reviewer's limit holds.** If the machine drew fresh fair sets and only ordered them unfairly, no method could
  gain.
- **Size, said plainly.** Even in these gross worlds, the gains would give Z of about 0.8 to 1.6 today on Powerball,
  and 0.3 to 0.7 on Oz Lotto. Only a gross effect would show, and a null is weak evidence about the machine (I-09).
- **Recommended, by both AIs, and your lean:** both forms, one variant each, as the catalogue families E_29 and E_30.
  They run on the main barrels; the Powerball barrel scores nought.
- **Ratified (RAT-191)** with D1(i), D2(i), the two variant names and section 9's differences (section 8). It
  builds nothing: the build, its review and its runs each need your separate word.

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
  Ties are broken by the engine's rule (TIE_SHA256_V1), and TOP and WORST come from one ranking.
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
- **Its distinctive statistic** is each label's accumulated first-out excess over the whole history.
  - E_31 ORDER_LAST_V1 also reads individual places, but differently: each ball's latest exit place, pooled by class
    over all balls.
  - E_31 ORDER_PREV_V1 reads only the last draw's places.
  - No installed family accumulates a place for each label.
- **Why the contrast.** Under fair draws, k F_i - A_i has mean nought and is exactly uncorrelated with A_i (exact
  output section 2). It reads only what the order adds; the frequency families read A_i.
- **Why the first exit only.** Take a persistent first-exit favourite followed by a fair remainder (section 3.2).
  Then a ball that leaves first with chance q is drawn at all with chance q + (1 - q)(k - 1)/(n - 1), so a high
  first-out contrast points the right way for the next draw's set.
  - A ball's average exit position has no such sign. A ball favoured at the last of seven selections is also drawn
    more often, yet it leaves late. That is why E_31's specification declined average position; the first exit
    keeps the sign.
  - It is one cell a ball, not seven. That is about 13 first exits a ball on Powerball and about 5 on Oz Lotto: the
    noise E_31 section 4.4 named. It is accepted here because, for a first-exit bias, the contrast is about 2.7
    times as sharp as the drawn count (2.74 for 7 of 35, 2.66 for 7 of 47; the priorities arithmetic,
    `exchange/CLAUDE_WEB_TOOLS/priorities/`).
- **What it is not.** It is not a frequency method. For a constant-strength favourite, its sharpness is 3.9 per cent
  of the drawn count's for 7 of 35, and 2.8 per cent for 7 of 47 (exact output section 5). It does respond a little
  where a stronger ball also leaves earlier (section 4).

### 2.2 E_30, `EXIT_LINK_V1`: does where one ball left change another ball's next chance?

- **The weights.** In a draw D_s that holds ball i at exit position p, w_(i,s) = 2p - (k + 1). For seven balls the
  weights run from -6 (first out) to +6 (last out), in steps of 2. The weights of one draw add up to nought.
- **The library** is the positions s = 1 .. T - 1, each with its successor D_(s+1). D_T enters the library only as a
  set, as the last successor.
- **The link from each trigger i to each other ball j:**
  - O_i is the set of library positions that hold i, and m_i is how many there are.
  - W_i is the sum of i's weights over O_i.
  - The centred weights are u_(i,s) = m_i w_(i,s) - W_i, and V_i = the sum of u_(i,s)^2 over O_i.
  - G_ij = the sum over O_i of u_(i,s) [j in D_(s+1)].
  - The link is g_ij = m_i G_ij / V_i. It is nought if V_i = 0, which includes m_i of 0 or 1, and every occasion of
    i at the same place.
  - g_ij is the least-squares slope of "j in the next draw" on i's weight, over i's occasions.
- **The score:** score_j = the sum, over the balls i of D_T other than j, of w_(i,T) g_ij. In words: for each ball
  of the last draw, how far from the middle it left, times what that ball's exit position has said about j before.
- **Why centre within the ball.** The link then ignores two things: how often j follows i at all (E_22's question),
  and how often i leaves early (E_29's). Adding a constant to every outcome, or to every weight of i, leaves g_ij
  unchanged.
- **Why the last draw's weights are centred on the fair middle instead.** It gives the simple, stronger statement of
  section 3.1, which holds even with the links fixed.
  - A weight centred within the ball would also average to nought given the sets alone, as the reviewer showed by
    exchangeability (checked by enumeration, v0.2 output section 2).
  - But it would not have that simple argument given the links, so the fair middle is kept.
- **Why ball by ball.** Pooled over balls, the link collapses. This point is from the joint recommendation (section
  2.2), and the reviewer confirmed it. For a ball outside the last draw, the pooled link vanishes. For a ball inside
  it, the pooled link is that ball's own exit position, which is E_31's question. For the same reason, the link from
  a ball to its own return (i = j) is left out.
- **No shrinkage: unshrunk slopes are the simple baseline** (the reviewer agrees).
  - Equal expected counts do not mean equal precision. At T = 52 a trigger has, on average under fair draws, only
    51k/n earlier occasions (10.2 on 7 of 35, 7.6 on 7 of 47), and the spread of its places varies.
  - The Powerball barrel has no order.
- **Reversing every order leaves E_30 unchanged** (exact output section 6). Every weight changes sign, so both the
  links and the last draw's weights change sign. E_30 therefore reads how the order spreads the balls, not which end
  is called first. E_29 does change under reversal.

## 3. The condition: algebra (exact output sections 1 to 4; v0.2 output sections 2 and 3)

### 3.1 The fair reference

- **The statement.** Take the whole sequence of sets as given, and let each draw's order be uniform, independently
  of every other draw's.
  - **E_29:** each draw's increment k[i first] - [i drawn] has conditional mean nought for every ball, since
    P(first | drawn) = 1/k.
  - **E_30:** condition also on every order through D_(T-1). The links are then fixed, because they use D_T only
    as the last successor set. Each weight w_(i,T) of the last draw has conditional mean nought. So every score has
    conditional mean nought, even given the links.
- **Independence from draw to draw is needed.** The reviewer's counterexample: fix the sets 123, 123 and 145. Order
  the first uniformly, reverse it for the second, and relabel the first by 1, 4, 5 for the third. Each order is
  uniform on its own, yet ball 2's mean E_30 score is 1/3 (v0.2 output section 2). Prepending 49 independently ordered
  copies of 456 extends it to 52 draws and keeps the 1/3. Independence is a sufficient hypothesis for the proof, not
  a necessary one: some dependent orders also give means of nought.
- **The check.** All 7,776 independent orderings of three five-draw histories (3 from 6) were enumerated. One history
  is a strong "2 follows 1" set pattern, which is E_22's world. Every mean score is exactly nought, and E_22's scores
  were the same under every ordering.
- **What follows and what does not.**
  - By iterated expectation, a conditional mean of nought implies zero covariance with any statistic of the set
    history. That includes each unordered method's raw score, under the fair reference.
  - It gives neither independence nor the same conclusion after ranking: TOP and WORST can still lean together
    (section 4).

### 3.2 What reaches the next draw: E_29 (v0.2 output section 3; exact output section 3)

- **The first-out favourite law, 3 from 6.**
  - At every draw, the first exit is chosen with worth 8/5 for the favourite against five unit worths, so q = 8/33.
  - The other two balls are then drawn uniformly from the five left, in uniform order.
  - For the favourite, E[contrast] = (k - 1)(nq - 1)/(n - 1) = 2/11 a draw, and P(drawn) = q + (1 - q)(k - 1)/(n -
    1) = 6/11, against a fair 1/2.
  - The sign link to inclusion needs both that fair remainder and the persistence of the favourite.
- **The pure order law, 3 from 6.**
  - At every draw the set is fresh and fair, given the entire observable past.
  - Among the three drawn, the favourite has first-exit worth 3 against 1 and 1, so its first chance when drawn is
    3/5.
  - Its contrast is (3 x 3/5 - 1)/2 = 2/5 a draw, while every ball's next inclusion, given the past, is exactly 1/2.
- **The limit, stated exactly.** For expected hits it is enough that every next inclusion given the past is k/n.
  Equal marginal inclusion alone would not be enough: it would still allow prediction. Under this law no ranking of
  any method gains. E_29's scores seeing an order bias is not a result, because its TOP and WORST are scored on sets.

### 3.3 What reaches the next draw: E_30 (v0.2 output section 3; exact output section 4)

- **The cross law, 3 from 6.**
  - The previous draw is fair, in set and order.
  - If ball 1 was not in it, ball 2 is in the next draw with chance k/n.
  - If ball 1 left at position p (weight w), ball 2 is in the next draw with chance k/n + e (k + 1 - 2p)/(k - 1),
    that is k/n - e w/(k - 1).
  - The rest of the next set is uniform, given ball 2's inclusion or absence, and its order is fresh and uniform.
- **The quantities.** Let I = [1 in the previous draw], Y = [2 in the next] and w = ball 1's weight.
  - E_22's population contrast is E[I (Y - k/n)] = 0.
  - E[I w Y] = -(k/n) e Var(w)/(k - 1) = -1/15 at e = 1/10, with Var(w) = 8/3.
  - The population slope of Y on w, given I = 1, is -e/(k - 1) = -1/20.
- **What they do not promise.** Neither figure promises a particular fitted score, and a finite sample can give a
  nonzero E_22 estimate.
- **The echo.** Because a draw holds k balls, the other balls' changes must add up to the opposite change. Sharing it
  equally needs the symmetric remainder; that is what gives ball 1's own return (E_31's question) the share
  -1/(n - 1): 1/75 here. The partner race of section 4 is a separate law.

## 4. Invented worlds (author's exploratory evidence; not a gate)

**The set-up.** This follows E_31's specification, section 5, but with 1,000 worlds of each kind (it had 200). Every
draw is made with its order.
- A cell is the mean hits of the TOP ticket / the WORST ticket, over every tenth target: from the 260th draw of 450
  for 7 of 35, and from the 140th draw of 238 for 7 of 47.
- The standard errors clustered by world have rounded maxima of 0.007 (7 of 35) and 0.009 (7 of 47) per cell. They
  are not paired errors and not strict bounds.
- The same worlds serve every column, so no difference is claimed as significant.
- **The columns.** Both forms, E_31 ORDER_PREV_V1, E_22 TRIGGER_LAG1_C52_V1 and frequency. E_31 ORDER_LAST_V1 and
  E_22 TRIGGER_LAGS4_C52_V1 were not simulated; section 4A covers them.
- **The float check.** Four of the floating implementations (not frequency, a plain count) were compared with their
  exact scores on three histories: the largest difference was 1.1e-16 (worlds output).
- **What the worlds approximate.** Ties were broken by a random permutation and scores were computed in floating
  point, so the worlds only approximate the adapter. The installed readout uses TIE_SHA256_V1 and one ranking, and
  close scores alone do not prove identical tickets.

**The worlds:**
- **First-out favourites:** at the first exit, seven balls have worth 1.6 (or 2) against 1 for the rest. The other
  six balls are fair, in random order.
  - On 7 of 35 that makes each favourite's first-out chance 1.43 (1.67) times fair, and its chance of being drawn
    0.210 (0.216) against 0.200. A TOP of the seven favourites, known in advance, would score 1.471 (1.510).
  - On 7 of 47 the first-out chance is 1.47 (1.74) times fair, and the oracle TOP would score 1.103 (1.138) (exact
    output section 3).
- **Pure order bias:** the sets are fresh and fair; among the balls drawn, the seven favourites are three times as
  likely to leave first.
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
  1.421 / 1.403 and 1.432 / 1.389, and E_30, E_31 PREV and E_22 LAG1 stay near chance. E_29's TOP gain is about
  twice frequency's (0.039 against 0.021, and 0.078 against 0.032): about half to three quarters of what an oracle
  would gain. On 7 of 47 its TOP is 1.061 and 1.087, against frequency's 1.043 and 1.046.
- **Pure order bias:** every column is near chance, E_29 included (1.413 / 1.408). This is the limit.
- **Static half:** frequency gets 1.667 / 1.149.
  - E_29 gets 1.447 / 1.399: here a stronger ball also leaves earlier.
  - E_30 (1.428 / 1.419) and E_31 PREV (1.426 / 1.407) have TOP and WORST both above chance. A plausible
    explanation is that often-drawn balls have more variable scores, so they reach both ends of the ranking. It is
    not shown: the static race changes the order law too, so this world does not isolate a frequency mechanism.
- **Cross-exit:** E_30 gets 1.459 / 1.340, while E_29, E_31 PREV (1.406 / 1.402), E_22 LAG1 (1.395 / 1.392) and
  frequency stay near chance. On 7 of 47, E_30 is weaker (1.062 / 1.025): 2,162 links learnt from 238 draws.
- **Trigger and previous-exit:** E_22 and E_31 move in their own worlds. E_30 stays near chance in both, and E_29 in
  E_22's.
  - In E_31's world E_29 moves a little (1.418 / 1.387). This is an indirect effect: there, the ball that left first
    in the last draw is favoured next, and its first-out count has just gone up by one.
  - On 7 of 47, E_29 does not move in E_31's world (1.052 / 1.050).
- **Indirect effects of this kind** (the echo of section 3.3 among them) are allowed for. The worlds show responses,
  not exclusive detection.

## 4A. Exact separation (the reviewer's examples, rechecked; v0.2 output sections 0 and 1)

Each example is a pair of 52-draw histories, on either main barrel (1 to 35 or 1 to 47), with the same sets but
different orders. A, B, C and D are the disjoint blocks of seven labels starting at 1, 8, 15 and 22.

**Why the installed families give the same forecast for both histories:**
- Of the 104 installed methods, 102 read the unordered view (every VARIANT.json in DEV; v0.2 output section 0), so
  each gives the same forecast for both histories. The other two are E_31's.
- E_31 gives nought to every ball under both class rules, in both histories. Under PREV no ball repeats from one draw
  to the next. Under LAST each block seen before contributes one exposure for each position at each step, and a
  returning block contributes one hit for each position.
- Checked with the installed modules (v0.2 output section 1): E_22's two routes at lags 1 to 4, its first route at
  lag 1 against the exact reference, E_31 PREV and LAST with both routes, and frequency, all identical across each
  pair, and E_31 all nought. The reviewer's recheck (`dec802c7`) added E_22's second route at lag 1: both routes
  agree at both lag settings, for both examples and both barrel sizes. The two-route statement rests on both.

**The examples:**
- **E_29.** Cycle A, B, C, D thirteen times.
  - In each of A, B and C, the first-out place alternates from cycle to cycle between the block's first two labels;
    in D it is always the block's first label.
  - The second history uses the third and fourth labels instead, and D's third.
  - The seven designated labels score above nought (29 to 78), and every other score is nought or below. So the TOPs
    are 1, 2, 8, 9, 15, 16, 22 against 3, 4, 10, 11, 17, 18, 24: disjoint, with no tie at the boundary.
- **E_30.** Alternate B, A, C, A for thirteen cycles.
  - The A before each B is in natural order. The A before each C has its places 2 and 6 swapped.
  - The two histories differ only in that swap on the final A.
  - Only two triggers (the labels at places 2 and 6) have varying weights. In the natural final order each gives +1/2
    to every B label and -1/2 to every C label; the swap reverses both signs.
  - So TOP and WORST exchange B and C, with no tie at either boundary, while E_29's scores are the same for the two
    histories.

**What this proves.** A different ranking response from each form where every installed family, ORDER_LAST_V1
included, gives the same forecast. It establishes no real advantage. The reviewer's own script (`13bc4338`) gives the
same TOPs.

## 5. The verdict on the condition

- **E_30 EXIT_LINK meets it fully.** It responds to a cross-number relationship of next inclusion: another ball's
  chance moved by where one ball left.
  - By algebra, E_22's population contrast for that law is nought (section 3.3).
  - In the invented world, its TOP rises and its WORST falls while E_22 LAG1, E_31 PREV, frequency and E_29 stay near
    chance.
  - In section 4A's example its tickets change where every installed family's forecast is the same.
  - Its cost is E_22's sparseness, and more: 1,190 links on Powerball and 2,162 on Oz Lotto. Each link is learnt from
    the spread of one ball's exit positions, over about 90 occasions on Powerball and about 36 on Oz Lotto.
- **E_29 FIRST_OUT meets it in the narrower sense the reviewer allowed:** "in THAT law first-out bias reaches
  inclusion rankings, and the contrast may estimate it more efficiently than frequency".
  - The relationship, a lasting favourite, is not new in kind: frequency sees its diluted part.
  - What is new is the evidence: each label's accumulated first-out excess, which no installed family keeps.
  - In its world, its TOP gains about twice what frequency's does. Under a pure order bias it gains nothing, by
    construction.
  - In section 4A its tickets change where every installed family's forecast is the same.
- **Each responds in its own world, and neither moved in the other's** (an observation near chance in those
  simulations). Each asks its own question.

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

  These figures are illustrative and generous, because the early targets learn from less history.
- **Only a gross effect would show.** The published order is assumed to be the drawn order (I-09), so a null is weak
  evidence about the machine.
- **The worth-2 world** (a first-out chance 1.67 times fair on 7 of 35) is roughly the size the joint recommendation
  called "about 60 per cent likelier than fair" for Z = 2. E_29 reaches about 1.6 there, not 2, because it must learn
  the favourites; the earlier figure assumed them known. The comparison is approximate.
- **The yardstick** moves from 4.485 to 4.489 (Powerball) and from 4.412 to 4.416 (Oz Lotto) if both forms are added
  (exact output section 7).
- **The cost:** counts and one small table a target. No shared code, and no new input, view, report or measure.

## 7. Properties, the second route, tests and known answers

**Properties (each a test):**
- **The fair reference:** given the whole sequence of sets, with independent uniform orders, both forms' mean scores
  are exactly nought. This is checked by enumeration on a small barrel, with one history carrying an E_22 set
  pattern. For E_30 it also holds given every order through D_(T-1).
- **Sums:** E_29's scores add up to exactly nought. E_30's need not, because the links from a ball to itself are
  left out.
- **A one-ball barrel:** every score is exactly nought in both forms.
- **Renaming** the numbers renames the scores.
- **The order matters:** changing the order inside one earlier draw, with its set unchanged, can change both forms'
  scores (section 4A). Every installed family but E_31 is blind to it.
- **Reversal:** E_30 is unchanged by reversing every order; E_29 is not.

**Build-time tests for E_30** (the reviewer's list):
- V = 0 with repeated identical positions;
- exactly two distinct positions;
- the diagonal (i = j) excluded;
- the final successor boundary (D_T as a set in the library, as weights in the score);
- the one-ball case.

**The second route:**
- **E_29:** the first route counts draw by draw (running first-out and drawn counts). The second works ball by
  ball, from each ball's list of (draw, exit position).
- **E_30:** the first route uses running moments. For each i it keeps m_i, W_i and the sum of w^2; for each pair it
  keeps the sum of w [j next] and the sum of [j next]. It then uses V_i = m_i (m_i x the sum of w^2 - W_i^2) and
  G_ij = m_i x the sum of w y - W_i x the sum of y. The second route builds the explicit occasion lists of u_(i,s),
  as in section 2.2.

**Known answers** (exact output section 8; the reviewer checked them). The barrel is 1 to 5, three drawn, and the
draws in order are D_1 .. D_6 = [3,1,4], [1,5,2], [2,3,5], [4,1,3], [5,2,1], [1,4,2].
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

## 8. The owner's decisions (RAT-191, decision log entry 1333)

**Decided on 20 December 2026 at 21:49: "yes ratify per your joint recommendations"**: ratified; D1(i); D2(i); the
variant names as proposed; section 9's five differences approved. The options as they were put:

- **Ratify this specification as RAT-191:** yes **(recommended)**, or no. Ratifying builds nothing.
- **D1. Which forms go forward:**
  - (i) both, one variant each **(recommended, by both AIs; your lean)**: each meets the condition, and each responds
    in its own world;
  - (ii) E_30 only, the relationship that is new in kind;
  - (iii) E_29 only, the cheaper one;
  - (iv) park both, with section 5's reasons.
- **D2. Their identity:**
  - (i) two catalogue families, E_29 with `FIRST_OUT_V1` and E_30 with `EXIT_LINK_V1`, two variants in all
    **(recommended, by both AIs; your lean)**: each keeps its catalogue name and its own question;
  - (ii) one family, under E_29, with both variants.
- **The variant names are yours to give.** The build, its review and its runs each need your separate word.

## 9. Differences from what you decided or were shown before

1. **RAT-187 B said "a small exit-order family".** D2(i) makes it two catalogue families of one variant each: two
   variants in all, within "at most two".
2. **The ratified E_31 specification (section 4.4) set aside a strength for each ball at each exit position as
   noise.** E_29 takes one of those cells a ball, the first exit, for its sign link to the next draw (section 2.1).
   It is still only about 13 first exits a ball on Powerball, and 5 on Oz Lotto.
3. **Narrower than the catalogue.** E_29 is the first exit only, not "early or late positions" in general. E_30 is the
   reviewer's restricted cross-number link, not R1's neighbour pairs, distances or reversals within one draw's
   order. The rest of each catalogue entry stays a retained lead.
4. **A clarification of the joint recommendation (section 3.2),** which said either form's scores are "uncorrelated
   with every unordered method's" under fair draws. That holds for raw scores under the fair reference, since a
   conditional mean of nought gives zero covariance with any statistic of the sets. It gives neither independence
   nor the same conclusion after ranking (section 3.1). The reviewer corrected its own earlier caution here; v0.1
   called this item a correction.
5. **The earlier size,** "seven first-out favourites about 60 per cent likelier than fair" for Z = 2, assumed the
   favourites known. Learning them, E_29 would reach about Z 1.6 in a world of roughly that size (section 6).

## 10. For the reviewer (focused recheck; answered: FINAL PASS, `dec802c7`)

1. Do sections 3.1, 3.2, 3.3 and 9 item 4 now say what EO-C01 and EO-C02 asked?
2. Do section 4A and the rewording of sections 0, 4, 5 and 8 meet EO-C03?
3. Does section 4's wording, with the shrinkage note and the build-time tests, meet EO-C04?
4. Do the v0.2 script and its output (`exit_order_separation_check.py`) agree with yours?
