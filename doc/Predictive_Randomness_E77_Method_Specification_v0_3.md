# Method specification v0.3 (RATIFIED, RAT-185): E_77 - Mobius Memory (a rhythm in which events act on one another)

**Status: RATIFIED by the project owner as RAT-185** (17 December 2026, 15:32, decision log entry 1263: "if you
concur then go for build"), with the ten differences of section 0A, after the reviewer's FINAL SPECIFICATION
PASS (`exchange/ChatGPT_E77_Specification_v0_2_Focused_Recheck_20261217.md`, commit `4be55196`, blob
`3aab347f`). **v0.3 is v0.2 with these status lines and the reviewer's wording points** (its section 4: the
factor of 2.2 item 1; "need not" in 2.6; what is fitted from the data, in 4; E_41 in 2.5; the second refusal of
the fourth variant, in 7; "can", in 8; the extreme histories, in 5; the paired contrast's conditions, in 9), by
Claude on Opus, with `exchange/CLAUDE_WEB_TOOLS/e77/make_e77_v0_3.py` at 15:34. No algorithm, rule or
variant changed. The build GO was given with the ratification. v0.2 stays in `exchange/` as passed.

Version v0.2, 17 December 2026, 15:22. Written by the Claude web chat **on Fable (High)**. It is v0.1 (`0f2aea2`,
on the owner's GO of 14:22, entry 1260) with two things added (decision log entry 1262):

- the answers to the reviewer's review of v0.1
  (`exchange/ChatGPT_E77_Specification_v0_1_Review_And_Comparison_Turn_2_20261217.md`, `968c42a`: CONDITIONAL
  PASS; findings E77-B01, E77-B02, E77-C01, E77-C02), with every one of which Claude concurs;
- **the owner's decision of 15:02 on the comparison question**
  (`exchange/Claude_E77_Comparison_Question_Turn_1_20261217.md`, `55582ad`): **option (a), a fourth variant,
  approved** ("if you concur then option (a) Fourth residual variant, approved and go").

Built from v0.1 by named replacements (`exchange/CLAUDE_WEB_TOOLS/e77/make_e77_v0_2.py`); v0.1 is not edited.
**Section 0B says where each finding is settled.** Fifth idea of the R-040 programme (RAT-179 as amended by
RAT-183; `exchange/OWNER_REMINDERS.md`, R-044): the idea that came from the owner's Smith chart question (R-045),
in the form both AIs recommended and the owner adopted.
(v0.2's status: for the reviewer's focused recheck, then the owner's ratification; superseded above.) Built from
`a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`. The standing rule (entry 1119) holds: nothing
existing changes; the family carries its own code; template impact none. Judged on its own by the existing
measures, rankings and workbook (entry 1121); full history (entry 1120).

What was decided: the joint recommendation v0.2 (`exchange/Smith_Chart_Joint_Recommendation_v0_2_20261216.md`,
`6f2ca5a`; RAT-183, entry 1243: A(i), B(i), C). Behind it: the reviewer's turn 1 (`95dea49`), Claude's turn 2
(`f72e194`), the reviewer's turn 3 (`8c1e935`) and its confirmation (`d210017`). This paper settles what the
recommendation left for the specification: the identity, the minimum history, the exact indexing, the arithmetic
and the two routes, the rules for a fit that cannot be made, the behaviour at the rim of the disk; and it adds
the fourth variant.

Every figure below comes from invented draws only, by scripts committed with their printed output (the standing
rule of entry 1257), all under `exchange/CLAUDE_WEB_TOOLS/e77/`: v0.1's `scratch_e77_mobius.py` with
`scratch_e77_outputs_v0_1_20261217.txt`; the comparison paper's `scratch_e77_beyond.py` with
`scratch_e77_beyond_outputs_20261217.txt`; and for this version `scratch_e77_v0_2.py` with
`scratch_e77_v0_2_outputs_20261217.txt`. The fading figures of section 2.4 come from
`exchange/CLAUDE_WEB_TOOLS/smith/check_mobius_memories_26_52.py` and its output. Figures quoted from the
reviewer's own run are marked as its (`exchange/CHATGPT_WEB_TOOLS/e77/check_e77_review_1262.js` and its output;
Claude ran that script again and its output was identical to the committed one). No real draw was read.

## 0. In short, for the owner

- **The question** (yours, from the Smith chart): does a number keep a rhythm at its own return period in which
  events act on one another? An appearance that falls in step with the rhythm builds it; one out of step turns it.
- **How.** Every number carries a point inside a disk, starting at the centre. After each draw the point is
  turned by a fixed angle (one full turn for every average wait of a number: 5 draws in Powerball's main barrel,
  6.7 in Oz Lotto's, 20 for the Powerball), then moved by the chart's own kind of move, one way if the number
  was drawn and the other way if not. Where a point stands depends on the order of the number's appearances, not
  only on how many there were. The forecast reads each point's two coordinates and fits two strengths to the
  earlier draws: in effect it learns at what point of the rhythm a number tends to come out, and how strongly.
  TOP and WORST come from the one ranking.
- **Four variants.** The three you adopted: memory scales of 26 and 52 draws, and the plain "no interaction"
  control at 52 (a fading wave of the same rhythm, read and fitted the same way). **And the fourth, which you
  approved today:** what the Mobius 52 form holds *beyond* the control. It is the comparison you asked about,
  made as a forecast of its own: it scores a number only by the part of the Mobius 52 reading that a
  straight-line fit on the control's reading does not already give (section 2.6).
- **What the invented draws showed** (section 8; suggestive only): on fair draws all four behaved as chance. Each
  of the first three found a world made by its own law. **The first three overlap a good deal:** a straight-line
  fit on the control's readings fixes about half of the *variance* of a Mobius reading (that is a statement about
  variance, not about information), and in the worlds tried each saw the others' at half to three-quarters of
  the strength. The fourth variant is how that overlap is set aside: in the worlds tried it stayed near its fair
  value where the control's own law, or a plain repeat or avoidance of the last draw, had been planted, and it
  rose where a Mobius law had been planted.
- **In the worlds tried, the first three respond to "repeat or avoid the last draw"** (weakly: a number just
  drawn has just been moved), unlike reflection memory. That is disclosed, not removed.
- **Arithmetic:** ordinary floating point in both calculations, with the usual tolerance between them. E_76's
  exactness is not available here (the settings are irrational numbers). Section 5 says what stands in its
  place, with the evidence; it is a measured margin and is said to be no more than that.
- **One change from v0.1 that you should know of (the reviewer's finding, and it was right):** v0.1 said no rule
  was needed where a point reaches the rim of the disk. The reasoning I gave for that was wrong in one step, so
  there is now a simple guard: a point is still never clipped or reset, but if rounding ever put one more than a
  billionth outside the disk, or produced something that is not a number, the method stops with an error for that
  forecast instead of carrying on. Nothing in any invented history came within a factor of 350 of it.
- **Cost:** trivial: about 0.01 second a forecast in the cloud for each of the first three, a few hundredths for
  the fourth.
- **Ratified** (RAT-185) with the ten differences of section 0A; the build GO was given with it. The trees would
  then hold 104 methods in 38 families.

## 0A. Differences from what the owner decided or was shown before (entry 1036)

Claude's recommendation is to accept each as written. Items 5 and 8 to 10 are new or changed in v0.2.

1. **A new identity, E_77** (family folder `E_077`), with variants `MOBIUS_MEMORY26_V1`, `MOBIUS_MEMORY52_V1`,
   `LINEAR_MEMORY52_V1` and (item 8) `MOBIUS_BEYOND_LINEAR52_V1`. RAT-183 assigned no number; numbers used in
   chat were illustrative. (Claude proposes.)
2. **The minimum is 104 earlier draws** for every variant, as for the programme's other families. The
   recommendation left it "to be fixed at specification". (Claude; the reviewer supports.)
3. **Both routes are floating point, compared within a tolerance; they are not exact as E_76's are.** The
   rotation and the moves are irrational numbers. (Claude; section 5; the reviewer supports.)
4. **A fit that cannot be made is refused by E_040's ratified rule** (the 2 by 2 V must have
   `trace > 1e-12` and `det > 1e-9 (trace / 2)^2`); the recommendation said "refused or neutral by a stated rule".
   The fourth variant applies the same rule twice (to the control's V, then to its own). (Claude; the reviewer
   supports.)
5. **CHANGED in v0.2. At the rim of the disk there is a guard, not "no rule".** The recommendation promised "an
   explicit, rounding-aware rule"; v0.1 proposed none and argued that an excursion outside the disk does not
   grow. That argument was wrong (E77-B01; 2.2 item 1). The rule now: the point is carried as computed, never
   clipped, reset or shrunk; a state that is not finite, a denominator that is zero or not finite, or a modulus
   above `1 + 1e-9`, is MethodFailed, in both routes. (The reviewer proposed it; Claude concurs.)
6. **The sums over the numbers are exactly rounded sums** (`math.fsum`) in the first route, so that renaming the
   numbers renames the scores to the last bit (as intended, and as tested on the supported runtime). A small
   point of determinism, not discussed before. (Claude; the reviewer supports.)
7. **Disclosed findings that qualify the recommendation's account:** in the worlds tried the first three
   variants respond weakly to a plain repeat or avoidance of the last draw; the scores do not depend on which way
   the point is turned; and a straight-line fit on the control fixes about half of the variance of each Mobius
   readout (section 2.4). None changes what was adopted. (Claude; the reviewer supports, with the wording of
   E77-C01, which is taken.)
8. **NEW in v0.2. A fourth variant, `MOBIUS_BEYOND_LINEAR52_V1`** (section 2.6). RAT-183 adopted three. The
   owner asked how the Mobius forms and the control would be compared (14:40), Claude put four options
   (`55582ad`) and recommended (a), the reviewer strongly recommended (a), and **the owner approved (a) at
   15:02.** The trees would hold 104 methods in 38 families, not 103. (The owner's decision.)
9. **NEW in v0.2. The fourth variant is computed from residual rows in both routes,** not by the subtraction
   formulas the comparison paper showed (`G_b = G_M - B G_L`, `V_b = V_MM - B V_LM`). The two are the same in
   exact arithmetic; the subtraction loses accuracy when little is left after it. The reviewer recommended the
   subtraction in route 1 and the rows in route 2, and allowed rows in both if the subtraction proved
   ill-conditioned; the scratch shows that it is, near the floor (section 5). The subtraction formulas are kept
   as tests. (Claude; for the reviewer's recheck.)
10. **NEW in v0.2. What the fourth variant shows is stated more narrowly than the comparison paper put it.**
    That paper said the residual is "blind" to what the control sees. The accurate statement is the reviewer's
    (E77-B02): it takes out the part a straight-line fit on the control's features explains over the earlier
    draws; it is not exactly blind to every linear law, and its statistic is only approximately chi-square
    (section 2.6). (The reviewer; Claude concurs.)

## 0B. The reviewer's findings on v0.1, and where each is settled

| Finding | What v0.2 does | Where |
|---|---|---|
| E77-B01 (i) "an excursion does not grow" is false | withdrawn; the exact factor given; a guard added | 2.2; 3; 4; 7 |
| E77-B01 (ii) section 5 claimed too much for the floor | rewritten as measured margins; no "only if" | 5 |
| E77-B01 (iii) one `try` around both routes | each route's outcome taken on its own; stress; floor fixtures | 5; 8 |
| E77-B02 (a) the residual's statistical meaning | the reviewer's wording taken; its toy result quoted | 2.6 |
| E77-B02 (b) the residual's arithmetic | two refusals; B by a solve; rows (0A item 9); known answer | 3A; 5 to 8 |
| E77-C01 wording | every item taken | 0; 2.2; 2.4; 2.5; 4; 6; 8 |
| E77-C02 the planted faults | the two "equivalent mutants" withdrawn; each fault named for its scope | 8 |
| Option (d), a paired hit-count contrast | kept for later, as a reporting lead | 9 |
| No residual at 26, no linear 26; name and minimum kept | as advised | 1; 9 |

## 1. Identity

| Family | Variant | The memory | Arithmetic | Needs |
|---|---|---|---|---|
| E_077 | `MOBIUS_MEMORY26_V1` | Mobius moves, nominal scale m = 26 draws | float64 | 104 |
| E_077 | `MOBIUS_MEMORY52_V1` | Mobius moves, nominal scale m = 52 draws | float64 | 104 |
| E_077 | `LINEAR_MEMORY52_V1` | the control: a fading linear wave, m = 52 (rho = 51/52) | float64 | 104 |
| E_077 | `MOBIUS_BEYOND_LINEAR52_V1` | Mobius 52's readout with the control's part taken out (2.6) | float64 | 104 |

Games POWERBALL and OZLOTTO; every barrel; view UNORDERED_SET, no dates. Scores only, higher is better; no
probability. Each barrel on its own; nothing is read across barrels or games; every number's point depends on
that number's own drawn / not-drawn history only. No arithmetic on the numbers' labels is used.

## 2. The question and the idea

### 2.1 The state, the moves and the readout

A barrel has n numbers, k drawn each time; `p = k / n`. One rotation serves every variant:

    theta = 2 pi p                R = cos(theta) + i sin(theta)          (one turn every 1/p draws)

**Mobius variants** (m = 26 or 52). `eta = 1 / sqrt(m p (1 - p))`; the two boosts are
`a_drawn = tanh(eta (1 - p))` and `a_missed = tanh(-eta p)`. Every number j carries a complex state `z_j`,
starting at 0. After a draw is known, with `a_j` the boost that fits what happened to j:

    w_j = R z_j                   z_j  <-  (w_j + a_j) / (1 + a_j w_j)

**The control** (m = 52). `rho = 1 - 1/52`; `d_j = 1 - p` if j was drawn and `-p` if not; state `l_j`, from 0:

    w_j = R l_j                   l_j  <-  rho w_j + d_j

**The readout,** for both: the state as the next draw meets it, `w_j = R z_j` (or `R l_j`), its two coordinates
each centred over the barrel:

    x_j = Re w_j - mean of Re w             y_j = Im w_j - mean of Im w

The settings (the scratch's first section):

| Barrel | Period | Mobius 26: eta, a_drawn, a_missed | Mobius 52: eta, a_drawn, a_missed |
|---|---|---|---|
| Powerball main (35, 7) | 5 draws | 0.4903, +0.3733, -0.0977 | 0.3467, +0.2705, -0.0692 |
| The Powerball (20, 1) | 20 draws | 0.8998, +0.6936, -0.0450 | 0.6363, +0.5402, -0.0318 |
| Oz Lotto main (47, 7) | 6.71 draws | 0.5508, +0.4372, -0.0819 | 0.3895, +0.3199, -0.0579 |

### 2.2 Properties (each a test)

1. **Inside the disk, in exact arithmetic.** `1 - |z'|^2 = (1 - a^2)(1 - |w|^2) / |1 + a w|^2 > 0`: a state
   never leaves the open disk. (Checked to 5.8e-16.) **In floating point** a state can be left a hair outside,
   and the same identity says what happens next: the excess `|z|^2 - 1` is multiplied at each move by
   `(1 - a^2) / |1 + a w|^2`. On the rim (`|w| = 1`) that factor lies between `(1 - |a|) / (1 + |a|)` and
   `(1 + |a|) / (1 - |a|)`; a hair outside it is bounded through `|1 + a w| >= 1 - |a| |w|`. So an excursion can
   grow at a move as well as shrink: by about 5.53 at one move in the Powerball barrel at m = 26, when w is near
   -1 (the reviewer's figure, E77-B01; an approximate local expansion, not a strict global bound). v0.1's claim
   that it does not grow is withdrawn; section 4 gives the guard.
   The denominator: `|1 + a w| >= 1 - |a| |w|`, at least 0.30 here for any state the guard lets pass.
2. **Order matters, through interaction.** Two histories with the same counts end at different states (the
   reviewer's toy, known answers A and B), where the unfaded linear wave ends at the same state, `-1/2 - i/2`,
   after both (the Smith chart scratch's first section).
3. **No rotation, a count.** With R = 1 the state is `tanh(eta * sum of d)` exactly: counting, in odds. (Checked
   to 1.1e-14.) The rotation is what makes it more than a count.
4. **Weak moves, the unfaded wave.** As eta goes to nought, `w / eta` tends to the control's readout with
   rho = 1 (the difference falls as eta squared: 8.4, 0.28, 0.0028 at m = 26, 5,200, 520,000). At the strengths
   used here the two are far apart: the interaction is not a small correction.
5. **The sense of rotation cannot be seen in the scores.** Turning the other way (R replaced by its conjugate)
   conjugates every state, so x is unchanged and y changes sign; the fitted strength for y changes sign with it;
   algebraically every score is the same. (Tested: equal to the bit in route 1; within the tolerance in route 2,
   whose arithmetic does not promise the bit.) So the sense of rotation is pinned at the raw state, **in each
   route separately** (known answers A to C), never at the scores.
6. **Renaming the numbers renames the scores, to the bit,** in route 1 (difference 6; tested on the supported
   runtime).
7. **Fading is typical, not guaranteed.** A common run of the same moves keeps two states' hyperbolic distance
   exactly; it is their Euclidean distance, which the readout sees, that typically shrinks. A single move can
   stretch it. There is no hard horizon. (The reviewer's qualification, kept.)
8. **What kind of move each is** (the scratch's settings). In both main barrels a number drawn every time, or
   never, circles an interior point for ever (the maps are elliptic); in the Powerball barrel a ball drawn every
   time runs to the rim (hyperbolic). The drift to the rim under ordinary histories comes from the mixing of
   the two kinds of event, not from either alone.

### 2.3 The law and what is fitted

As E_040's clocks: at each earlier origin t the features `f_t(j) = (x_j, y_j)` are formed from the draws before
`D_t` only;

    G = sum over origins of (the sum of f_t(j) over j in D_t)                         (two numbers)
    V = c * sum over origins of (the sum over all j of f_t(j) f_t(j)^T)               (2 by 2)
    c = k (n - k) / (n (n - 1))          beta = V^-1 G          score(j) = beta . f_target(j)

One Newton step from the fair law, for the set law `P(S) proportional to exp(sum over j in S of beta . f(j))`.
Under fair draws each origin's part of G has mean nought and covariance equal to its part of V, given the draws
before it. Two numbers are fitted, of either sign: together they are a strength and a phase (the point of the
rhythm at which a number tends to be drawn). Nothing else is fitted or chosen: the rotation comes from the game,
and the two memory scales and the control were fixed by RAT-183 before any real draw was used. No grid. (The
fourth variant fits one thing more, a 2 by 2 map from the control's features to Mobius 52's; section 2.6.)

### 2.4 What the forms can see, and how much they share (invented draws; section 8 for the tables)

Everything here describes the worlds, strengths and sample sizes tried, and nothing wider.

- **Fair draws:** in the samples, `Q = G^T V^-1 G` lay close to chi-square on 2 (means 1.81 to 2.11 over the
  nine cells of the first three variants; 1.93 to 2.12 for the fourth); the lists hit at chance.
- **Planted worlds** (Powerball main sizes): each of the first three found a world made by its own law most
  strongly; the two Mobius forms found each other's with a Q of 69% and 75% of the own-law variant's, and the
  control found theirs at 53% and 65%; the Mobius forms found the control's world at 58% and 70%. All three
  responded weakly to "repeat the last draw" at the strength tried (Q about 7 to 10 against 2) and more weakly to
  "avoid"; none responded to the fixed hot numbers tried.
- **How much of a Mobius readout a straight-line fit on the control fixes** (shares of feature variance, not of
  information about the next draw): 46% to 51% of the variance of each coordinate of a Mobius 26 readout and 55%
  to 60% of each coordinate of a Mobius 52 readout, in all three barrels. Mobius 52's two coordinates fix 56% to
  66% of the variance of Mobius 26's in-phase coordinate (that one coordinate only was measured).
- **The fourth variant** (2.6) in planted worlds: near its fair value under the control's own law at two
  strengths (Q 1.8 and 2.0 where the control's Q was 12.4 and 49.9) and under repeat and avoid (1.7, 1.7); 14.7
  under Mobius 52's own law and 9.6 under Mobius 26's.
- **Fading** (the committed check of entry 1244; the figures are averages over histories of within-history
  medians): at the end of invented histories the barrier `-log(1 - |z|^2)` stood near its nominal `T / m` (17.2
  and 8.8 for Powerball main at m = 26 and 52); two histories agreeing in their last m, 2m and 4m draws ended
  0.5 to 0.6, 0.2 and 0.02 to 0.05 apart.
- **What a null would mean:** no detected advantage, at these two scales, for a rhythm at a number's return
  period in which events act on one another; with a null from the control as well, no detected advantage for
  that rhythm in this form at all. It would not speak for other rhythms. **What a difference would mean:** the
  fourth variant doing better than chance is evidence that Mobius 52's readout carries something beyond a
  straight-line function of the control's at the same scale; it is informative, not an isolated test of cause
  (the two differ in their decay law as well as in the interaction).

### 2.5 Relationships (disclosed; novelty not overstated)

- **E_33** (each number's own rhythm): fits an unfaded wave at the best step of a grid, per number. Here one
  rhythm, fixed by the game, the same for every number; the control is a fading wave of that rhythm.
- **E_040** (pulse-coupled clocks): a phase on a circle, reset toward the top when drawn; its middle period is
  this rhythm; the same two-strength fit. An analogy, not an equivalence: on the rim a Mobius move acts on the
  angle alone, by `tan(phi'/2) = tan(phi/2) (1 - a) / (1 + a)`, which is a clock-like reset but not E_040's
  rule; inside the disk the state also has a strength.
- **E_9** (exponentially decayed rates): with no rotation the control's *state* is an exponentially decayed
  rate. That is a kinship of state only: with no rotation the second coordinate vanishes and this method's
  two-coordinate fit could not be made, so the forecasts are not equivalent. **E_41** (context tree): an analogy
  of typical sensitivity to recent history, strongest where the moves are strong (the Powerball barrel), not a
  claim that a number's last dozen draws determine its state; no E_41 work follows from it.
  **E_58, E_59** (latent waves) fit a shared rhythm; this fixes it.
- **E_52** (reservoir computing; catalogued) is wider; this is one fixed construction with no random or trained
  weights.
- **Reflection memory (E_76)** is the companion of the other kind: a common run of reflections keeps Euclidean
  distance, a common run of these maps keeps hyperbolic distance.
- Not claimed: any impedance, wave or reflection in a draw machine; that a fitted strength shows physical cause;
  that the four variants are four independent tests.

### 2.6 The fourth variant: what Mobius 52 holds beyond the control

**The question it answers** (the owner's, 14:40): the first three variants give three sets of forecasts, not a
comparison. This variant is the comparison made as a forecast. With `f_M` Mobius 52's features and `f_L` the
control's, at the same origins, and every sum taken over the earlier origins and all the numbers:

    S_LL = sum of f_L f_L^T        S_ML = sum of f_M f_L^T        B = S_ML S_LL^-1            (each 2 by 2)
    r_t(j) = f_M,t(j) - B f_L,t(j)                               (every origin, and the target)
    G_b = sum over origins of (the sum of r_t(j) over j in D_t)        V_b = c * sum of r r^T
    beta_b = V_b^-1 G_b        score(j) = beta_b . r_target(j)

B is the least-squares map from the control's features to Mobius 52's over the earlier origins, so over those
origins the residual rows r have no straight-line relation left with the control's features (their cross sum is
nought). In exact arithmetic `G_b = G_M - B G_L`, `V_b = V_MM - B V_LM` (the Schur complement), and

    Q_b = G_b^T V_b^-1 G_b = Q(the control's two features and Mobius 52's two, fitted together) - Q(the control)

the gain in the one-step fit when Mobius 52's features are added to the control's. **B is fitted afresh for
every target, from that target's earlier draws only; it is never kept from one forecast to another.** Each
origin's raw states and features use only the draws before that origin; B, by contrast, is fitted once for the
target from all its permitted earlier origins, so it is not what could have been fitted at each historical
origin. Nothing of the target draw enters it.

**What it is and is not** (the reviewer's statement, E77-B02, with which Claude concurs; the comparison paper's
word "blind" is withdrawn):

- It projects out the first-order linear drift in the historical fair-law information metric: the part of
  Mobius 52's readout, and of its evidence, that a straight-line fit on the control's features explains over the
  earlier draws.
- **For the target draw, B and beta_b are fixed by the past.** So under fair draws the expected hits of TOP and
  of WORST are `k^2 / n` whatever B is: the fairness of the forecast does not rest on any property of B.
- **`E[G_b]` need not equal nought in a finite history, even under fair draws,** because B is estimated from
  the same history that G is summed over (not every setting must give a non-zero mean).
  The reviewer's exhaustive toy (n 3, k 1, six draws, all 729 histories)
  gives a mean G_b of (0.0016, -0.0135), not nought. So Q_b is approximately chi-square on 2 in the samples tried
  (means 1.93, 1.97, 2.12 and, in a second sample of 600, 1.93), not exactly; it is a difference of two one-step
  quadratic improvements, not a likelihood-ratio test and not an efficient score test.
- **It is not exactly blind** to every linear law, nor to a repeat or avoidance of the last draw. In the worlds
  tried it stayed near its fair value under them (2.4); that is what was seen, not a theorem.
- A positive result is informative, not causal (2.4).
- It speaks for m = 52 only. There is no residual at 26 and no control at 26: the family stays at four (the
  reviewer's advice).

## 3. The calculation (one barrel, one target): the first three variants

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, `T >= 104`, k numbers each from `low .. high`,
`n = high - low + 1`, `n >= 2`, `1 <= k < n`; the variant (its kind and its m).

1. `p = k / n`; `theta = 2 pi p`; `R = complex(cos(theta), sin(theta))`; `c = k (n - k) / (n (n - 1))`.
   Mobius: `eta = 1 / sqrt(m p (1 - p))`, `a_drawn = tanh(eta (1 - p))`, `a_missed = tanh(-eta p)`.
   Control: `rho = 1 - 1/m`, `d_drawn = 1 - p`, `d_missed = -p`.
2. Every state 0; `G_x = G_y = S_xx = S_xy = S_yy = 0`.
3. For each origin `t = 1 .. T + 1` (origin t forecasts `D_t`; the target is `T + 1`):
   1. the readout `w_j = R * state_j`, every j;
   2. `x_j = Re w_j - (the sum of Re w) / n` and `y_j = Im w_j - (the sum of Im w) / n`;
   3. if `t = T + 1`, these are the target's features: stop;
   4. `G_x += ` the sum of `x_j` over j in `D_t`; `G_y` likewise; `S_xx += ` the sum of `x_j^2` over all j;
      `S_xy += ` the sum of `x_j y_j`; `S_yy += ` the sum of `y_j^2`;
   5. take `D_t` in. Mobius: `b_j = 1 + a_j w_j`; if any `b_j` is zero or not finite, MethodFailed;
      `state_j = (w_j + a_j) / b_j`; if any state is not finite, or its modulus is above `1 + 1e-9`,
      MethodFailed (the guard; section 4). Control: `state_j = rho w_j + d_j`; a state that is not finite is
      MethodFailed.
4. `V_xx = c S_xx`, `V_xy = c S_xy`, `V_yy = c S_yy`; `trace = V_xx + V_yy`; `det = V_xx V_yy - V_xy^2`.
5. If any of the five sums is not finite, MethodFailed. If not (`trace > 1e-12` and
   `det > 1e-9 (trace / 2)^2`), MethodFailed (section 7).
6. `beta_x = (V_yy G_x - V_xy G_y) / det`, `beta_y = (V_xx G_y - V_xy G_x) / det`;
   `score(j) = beta_x x_j + beta_y y_j`, a nought as +0.0; a score that is not finite is MethodFailed.

In the first route every sum over the numbers (the two means, the five sums of step 3.4) is an exactly rounded
sum (`math.fsum`); the sums over origins are ordinary additions, oldest first. (Origin 1 has every state at the
centre, so its features are nought and it adds nothing.)

## 3A. The calculation: the fourth variant

**Given:** as section 3, with m = 52.

1. By steps 1 to 3 of section 3, once with the Mobius moves and once with the control's, form and keep the
   centred features of both at every origin `t = 1 .. T + 1`: `f_M,t(j) = (xM_j, yM_j)` and
   `f_L,t(j) = (xL_j, yL_j)`. The guard of step 3.5 applies to both.
2. Over the earlier origins `t = 1 .. T` and all j, the sums `L_xx, L_xy, L_yy` of `xL^2, xL yL, yL^2` and the
   four sums `M_xx, M_xy, M_yx, M_yy` of `xM xL, xM yL, yM xL, yM yL` (the first letter of each pair is Mobius
   52's coordinate, the second the control's).
3. **The control must itself be usable:** the rule of step 5 of section 3 on `c L_xx, c L_xy, c L_yy`; if it
   fails, MethodFailed.
4. `B = S_ML S_LL^-1` by the closed form, with `D = L_xx L_yy - L_xy^2`:
   `B_xx = (M_xx L_yy - M_xy L_xy) / D`, `B_xy = (M_xy L_xx - M_xx L_xy) / D`,
   `B_yx = (M_yx L_yy - M_yy L_xy) / D`, `B_yy = (M_yy L_xx - M_yx L_xy) / D`. Any of the four not finite:
   MethodFailed.
5. The residual rows, at every origin and at the target:
   `rx_j = xM_j - B_xx xL_j - B_xy yL_j` and `ry_j = yM_j - B_yx xL_j - B_yy yL_j`. (They are already centred
   over the barrel, being sums of centred features; nothing is centred again.)
6. Steps 3.4 and 4 to 6 of section 3 on the residual rows in place of `(x_j, y_j)`: `G_b`, `V_b`, the rule of
   step 5 (if it fails, MethodFailed), `beta_b`, and `score(j) = beta_b . r_target(j)`.

In the first route the sums over the numbers are `math.fsum` sums, as in section 3. `V_MM`, Mobius 52's own V,
is not formed and not tested: the two refusals are the control's V (step 3) and `V_b` (step 6), as the reviewer
advised. No ridge, no clipping, no floor other than the rule's own.

## 4. Earlier draws only, determinism, and the rim

- Only draws before the target are read; everything is built again from the first draw at every target;
  nothing is kept between calls. At every earlier origin the features use only draws before that origin's own
  draw: a draw is scored against the readout first, and only then taken into the states (step 3.4 before 3.5).
- No randomness, no seed, no dates, no clock of the PC. No grid. Nothing is chosen from the data but beta in the
  first three variants, and B and beta_b in the fourth.
- **Floating point,** float64 throughout: `cos`, `sin`, `tanh` and `sqrt` from the standard library, complex
  multiplication and division, the fit by the closed form of step 6. As for the other floating families (E_040
  among them), the same figures are expected on the owner's two PCs under the same Python; no claim is made for
  other runtimes. In route 1, numbers with the same history are meant to get exactly the same score (the same
  operations on the same values) and renaming the numbers is meant to rename the scores exactly (difference 6):
  both are tested on the supported runtime, and neither is claimed of every runtime's `fsum`.
- **The rim, and the guard.** Nothing is clipped, reset or shrunk: a state is carried as computed. In exact
  arithmetic it is strictly inside the disk; rounding can leave its modulus a hair above 1, and an excursion can
  then grow at a single move as well as shrink (2.2 item 1). There is therefore a guard, the same in both routes
  (step 3.5): a state that is not finite, a denominator that is zero or not finite, or a modulus above
  `1 + 1e-9`, is MethodFailed (in `verify`, a ValueError). The readout does not use the modulus; the barrier
  `-log(1 - |z|^2)` is not computed and not read. **Measured, not proved:** over every history of this version's
  scratch, the constant and alternating histories of 3,000 draws included, the largest modulus was 1 + 2.8e-12
  in route 1 and 1 + 8.0e-13 in route 2 (v0.1's scratch: 1 + 5.0e-13 and 1 + 4.1e-13 on fair histories of 3,000
  draws), some 350 times clear of the bound. A guard that fired on real draws would be a STOP to be looked into,
  not a forecast.
- Each barrel separately; games never pooled; one ranking gives TOP and WORST.
- The template's interface unchanged: `compute` and `verify`; fewer than 104 earlier draws gives
  `MethodOutput(barrels={})`; scores only, `{'kind': 'NONE'}`.

## 5. The second, independent check (and why floating point is sound here)

**Why not exact, as E_76.** E_76's two routes are exact because its arithmetic is rational and because its
refusal and its neutral forecasts are decided by exact noughts, which its first, floating second route could
not see (E76-B01). Here the rotation and the boosts are irrational, so no exact route exists. What matters is
whether anything in this method is decided by an exact nought:

- **A neutral forecast is not a defined outcome.** With G near nought the scores are near nought in both routes,
  and the tolerance has an absolute floor for exactly that.
- **The refusals are wide-margin rules, not exact tests; and the margin is a measured one** (E77-B01: v0.1's
  "rounding moves the shape by about 1e-15, so the routes can disagree only if" claimed more than can be shown,
  and is withdrawn). V is refused unless `trace > 1e-12` **and** `det > 1e-9 (trace / 2)^2`; each route checks
  both parts on its own figures, and checks that its sums, its B and its scores are finite, for every number.
  Nothing guarantees that two floating routes fall on the same side of a floor when a V lies at it. What can be
  given is how far this method's own V lies from the floor, and what happens when the routes are each run on
  their own:
  - **The shape `det / (trace / 2)^2`** was 0.995 to 1.000 on fair histories of the three barrels, all four
    variants; at least 0.017 for the first three and 0.059 for the fourth over 24 degenerate histories (a
    constant history, an alternating one, a constant one with a changed ending, a cycle of five sets, at 104
    and at 3,000 draws, each barrel): seven orders of magnitude above the floor of 1e-9 at the least.
  - **Each route on its own, then compared** (the scratch's `outcome` and `compare`: scores or a refusal from
    each, taken separately, and "one refused, one scored" reported as a mismatch): at every prefix from 1 to
    130 draws of a fair history of each barrel, all four variants, the two routes either both refused or both
    scored within the tolerance. Both refused at 1 and 2 draws (and the fourth variant at 3, in two barrels);
    both scored from there on. All 16,384 seven-draw histories of a toy barrel were scored by both, all four
    variants. No mismatch of either kind arose from any history of draws.
  - **The floor itself** is a unit test of the rule on contrived figures at and around both thresholds (section
    8), not something the method's own histories were seen to approach.
- **The fourth variant near its floor** (features given directly to both routes' fits; the scratch's section 4).
  Mobius features that are an exact copy of the control's, twice it, or it turned and stretched: refused by both
  routes. The control plus a thousandth of an unrelated table, or plus all of it: scored by both, in agreement.
  **Between, the routes can disagree:** with the control plus a hundred-thousandth of another table (what is
  left is 1e-10 of the Mobius trace) both routes scored and their scores differed by more than the tolerance,
  so `verify` would refuse that record. That is the safe direction, and it is far from the method's own
  histories, where what is left was 30% to 48% of the Mobius trace on fair draws and never below 1.2% in the
  degenerate ones. The rule's trace floor is absolute, as E_040's is; it serves here because the features are
  bounded by construction (a Mobius coordinate within the disk, the control's within `(1 - p) m`).
- **Why rows and not the subtraction** (0A item 9). In the same fixtures `V_MM - B V_LM` came out with a
  negative trace (-0.2 for a table scaled by 1e6, -1.3e-12 for the turned one) and a third too large just under
  the floor (8.3e-13 against 6.2e-13), where the rows gave the small non-negative figure each time. On fair
  histories the two ways agreed to 7e-15 of V_b. The subtraction is therefore a test of the rows (section 8),
  not the calculation.
- **Where the tolerance is nearest** (disclosed): on constant and alternating histories the control takes out
  nearly all of a very large drift, so `G_b` is a small difference of large numbers (the ratio `|G_M| / |G_b|`
  reached 328). The fourth variant's routes then agreed to 0.08 of the tolerance or better at up to 1,000 draws,
  but only to 0.40 at 2,000 and 0.66 at 3,000. These are tested extreme hypothetical histories (no real draw
  was inspected), and at an ordinary invented history of 3,000 draws the figure was 0.0005;
  it is the conditioning of the question on such a history, not a fault of
  a route. Were it ever passed, `verify` would refuse the record.
- If the routes ever did disagree, at a floor or anywhere else, `verify` refuses the record (a route-2
  MethodFailed becomes a ValueError): the safe direction. Nothing that is not a number is ever written.

**Route 2 (`verify`),** float64 with numpy, by other algebra and its own fit:

- **Mobius: the ordered matrix product.** A state is `z = P_01 / P_11`, where `P` is the product, newest on the
  left, of the matrices `[[R, a], [a R, 1]]` of the draws taken in (`P` starts as the identity). After each
  multiplication the four entries are divided by `|P_11|`, which changes no ratio and stops them growing. No
  state is ever fed back through the scalar move.
- **The control: the closed form.** `l_j` after t draws is the sum over the earlier draws s of
  `(rho R)^(t-1-s) d_j(s)`: one convolution of the number's d with the kernel `(rho R)^lag`.
- **Its own guard:** the state `P_01 / P_11` at every origin must be finite with modulus at most `1 + 1e-9`,
  and `|P_11|` finite and above nought before the division by it; the control's table must be finite.
- **Its own fit:** the whole table of features; G and V by array sums (ordinary summation, not `fsum`); its own
  finiteness check; its own `trace` and `det`; beta by `numpy.linalg.solve`; scores by a matrix product.
- **The fourth variant:** its own two feature tables as above; its own sums and its own check of the control's
  V; B by `numpy.linalg.solve` on `B S_LL = S_ML` (a solve, not an inverse); the residual table
  `F_M - F_L B^T`; `G_b` and `V_b` by array sums over the residual rows; its own rule and its own solve.

It shares with route 1 only the input checks and the setting of the variant (theta, eta, the boosts, rho: the
definition). `verify` requires: the record's status and barrels; one finite float a number; and for every number
`|score_1 - score_2| <= max(1e-9 * max(|score_1|, |score_2|), 1e-12)`. Measured, each route run on its own: the
worst difference over every prefix from 3 to 130 draws of the three barrels was 0.0028 of that tolerance for the
first three variants and 0.042 for the fourth; at full length on 30 fair histories a barrel the fourth's was
0.0010; on the toy barrel's 16,384 histories 0.0013 and 0.14; on fair histories of 3,000 draws 0.0008 and
0.0005. Compared directly at full length, the two routes' feature tables differed by at most 9.5e-13, their G by
1.2e-13 of its size and their V by 9.9e-15. The rescaling keeps the product in range; it does not cure every
conditioning problem, and none is claimed cured: the evidence is the measured agreement, and bit equality
between the routes is not demanded. These runs are evidence, not a guarantee.

## 6. Known answers

Exact Gaussian rationals (the scratch's `exact`), with a quarter turn (R = i) so that everything is rational; the
core takes the rotation and the values as arguments so that these can be tested, in each route. Both floating
routes gave the exact scores of A to D to within 4.7e-16 and those of F and G to within 1.4e-14. The "raw
readout" below is `w = R * state` before it is centred; each route is tested against it separately, which is
what pins that route's sense of rotation.

- **A and B. The reviewer's toy** (one number; boosts 2/5 drawn, -1/10 not). History A (drawn, then four misses,
  drawn, two misses): `z = (-384156051349940 - 284699115304560 i) / 728869537515041`. History B (miss, drawn,
  two misses, drawn, three misses): `z = (-280127228509940 - 438114999904560 i) / 767518038315041`. The same
  counts, different states.
- **C. A whole forecast,** toy barrel n = 5, k 2 (numbers 0 to 4; `c = 3/10`), three earlier draws
  {0,1}, {1,2}, {2,3} (the public minimum set aside):
  - **Mobius, boosts 1/2 and -1/4:** the raw readout at the target (before centring)
    `3/13 - 17/26 i`, `-75/164 - 101/164 i`, `-51/164 + 115/164 i`, `51/325 + 439/650 i`, `255/916 - 17/458 i`;
    `G = (686184/1419925, 1696587/5679700)`;
    `V = (287529400404/2016187005625, -50586512202/2016187005625, 14654539841841/32258992090000)` (xx, xy, yy);
    `beta = (8189783720/2314348929, 45405028420/53230025367)`; scores
    `691575188020072/2165699068739973`, `-4511565971108303/2165699068739973`,
    `-318988918669981/721899689579991`, `860389744065784/721899689579991`,
    `2195788306900822/2165699068739973` (0.31933115639304305, -2.0831915367323774, -0.44187429815293616,
    1.1918411331723497, 1.0138935453199207).
  - **The control, d = 3/5 and -2/5, rho = 3/4:** the raw readout (before centring) `3/10 - 59/80 i`, `-9/20 - 59/80 i`,
    `-9/20 + 33/40 i`, `3/10 + 33/40 i`, `3/10 - 7/40 i`; `G = (3/5, 2/5)`; `V = (81/400, -9/200, 18/25)`;
    `beta = (2000/639, 160/213)`; scores `82/213, -418/213, -56/71, 332/213, 172/213`.
- **D. Eight earlier draws** {0,1}, {1,2}, {2,3}, {0,4}, {1,3}, {0,2}, {3,4}, {1,4}, the same settings (the
  exact values, rounded; the Mobius fractions are too long to print): Mobius scores 0.14036563311258465,
  -0.03766286399769759, 1.1076962386532891, -0.11699247205126512, -1.0934065357169112 with beta
  (1.0807309957627014, -0.9351313851165575); the control's scores `85715292843924433/92215296415983144`,
  `27038483544653953/92215296415983144`, `45869245947969029/46107648207991572`,
  `-3944986625938417/15369216069330524`, `-30137058088147657/15369216069330524` with
  `G = (9369/5120, -74569/20480)`.
- **E. The limits and identities of 2.2:** no rotation gives `tanh(eta * sum of d)`; the disk identity; the
  conjugate rotation gives the same scores (to the bit in route 1, within the tolerance in route 2) and the
  conjugate raw states in each route; the weak limit; renaming.
- **F. The fourth variant, a whole forecast,** the toy barrel and the three earlier draws of C, the settings of
  C for both kinds (the scratch's `exact_beyond`):
  - `B = (16828008/20162935, 37032/4032587; -279594/20162935, 3191553/4032587)` (xx, xy; yx, yy);
  - `G_b = (-427056/20162935, -769863/80651740)`;
  - `V_b = (62594861184/28629855479875, 49784564898/28629855479875, 1034665746471/458077687678000)` (xx, xy,
    yy); `beta_b = (-207955/12744, 13280/1593)`;
  - scores `-194041707181/245422451040`, `55624852897/122711225520`, `-31594943207/30677806380`,
    `348624372049/245422451040`, `-6536412503/122711225520` (-0.7906436691457142, 0.45329881322009963,
    -1.0298957759769263, 1.4205072542127766, -0.05326662231023573).
- **G. The fourth variant, longer** (the exact values, rounded; the fractions are too long to print). Four
  earlier draws {0,1}, {1,2}, {2,3}, {0,4}: B (0.822538002380748, 0.013418417373164779; 0.0035142300211260047,
  0.8158089654442563); scores -1.0727098328128517, 1.580943751185402, 0.4077060495791231, -0.4765566914754059,
  -0.43938327647626746. The eight earlier draws of D: B (0.9116902245843806, -0.0869985916774311;
  0.07033777221210025, 0.8444439079431757); scores 0.8884094205114238, 0.2690780569490671,
  -0.47088881161448576, -0.1676663933397092, -0.5189322725062959.

## 7. Refusals

1. **Too little history:** fewer than 104 earlier draws: `MethodOutput(barrels={})`, each barrel by its own
   count.
2. **A fit that cannot be made:** the rule of step 5 on V. MethodFailed. It would need the features of every
   earlier origin to lie along one line of the plane (or to vanish); with a rotation that is not a half turn
   and 103 or more origins that is not to be expected, and it did not happen in any history tried (section 5).
   No "only when" is claimed. **The fourth variant has two such refusals:** the control's V (3A step 3) and
   `V_b` (3A step 6). The second means that, over the earlier draws, no usable two-dimensional fit was
   detected under the rule beyond the control: the residual rows vanish, lie along one line (rank one), or are
   nearly singular. It is not proof that nothing beyond the control is there.
3. **A value that is not finite** (a sum, an entry of B, or a score): MethodFailed.
4. **The guard at the rim** (step 3.5): a state that is not finite, a denominator that is zero or not finite,
   or a Mobius modulus above `1 + 1e-9`: MethodFailed. Not expected from valid draws (section 4); it is there so
   that a numerical failure stops the forecast instead of passing through it.

There is no neutral forecast defined by rule: evidence near nought gives scores near nought. Route 2 applies the
same rules to its own figures. In `verify` each of these is a ValueError.

## 8. Tests, what the invented draws showed, cost and limits

**Tests (the build).**

- The known answers A to D, F and G by both routes (the exact values as fractions in the test, compared as
  floats within 1e-12), with **the raw states of A to C checked in each route separately**; and E's limits and
  identities.
- **Each route's outcome on its own** (E77-B01). The test helper runs route 1 and route 2 in separate `try`
  blocks, records from each either its scores or its refusal, and then asserts: both refused, or both finite
  and within the tolerance. One refusing while the other scores is a failure, and so is any score that is not
  a number. Used at every prefix from 1 draw of invented histories of the three barrels and of toy barrels, all
  four variants, with the expected refusals of the shortest histories asserted as refusals by both routes.
- **The routes' workings compared directly, not only their scores:** the feature tables at every origin, G and
  V; and for the fourth variant B, the residual rows, `G_b` and `V_b`.
- **Stress histories,** each real barrel: a constant history; an alternating one; a constant one with a changed
  ending; a cycle of five sets; an ordinary one. At 104 and at 1,000 draws, all four variants: finite scores
  from both routes within the tolerance, with the shape of V (and, for the fourth, the share of the Mobius trace
  left) reported. At 3,000 draws: the first three variants on all five, the fourth on the ordinary one; the
  largest modulus held at or below `1 + 1e-9`; the product finite. (The fourth variant on constant and
  alternating histories of 3,000 draws is left out for the reason given in section 5, and that is a disclosed
  limit, not a pass.) **These runs are evidence, not a guarantee.**
- **The floor** (unit tests of the rule, fed to each route's fit): a trace of exactly 1e-12 and one just above;
  a shape of exactly 1e-9, one just above, one just below; a negative trace; nought; not a number; infinite.
  The refusal shown on histories of one and of two draws (refused by both routes) against three (scored by
  both, for the first three variants).
- **The guard** (fixtures fed to each route's recurrence): a "boost" of 1.5, which is not a map of the disk; a
  boost of exactly 1 with a rotation of -1 (a zero denominator); a boost that is not a number: MethodFailed
  from both routes, each time.
- **The fourth variant:** the cross sum of the residual rows with the control's features is nought to a scaled
  tolerance (measured 4e-15 of its bound); `G_b = G_M - B G_L` and `V_b = V_MM - B V_LM` to a scaled tolerance
  (measured 7e-15); `Q_b = Q(joint) - Q(control)` with the joint four-feature fit made in the test by its own
  4 by 4 solve (measured 3e-14); the refusal fixtures of section 5 (an exact copy, twice the control, the
  control turned and stretched: refused by both routes; the control plus a thousandth of another table, and an
  unrelated table: scored by both in agreement), with the share of the trace left and the shape reported; B is
  fitted afresh at every call (two histories forecast one after the other each get their own); renaming to the
  bit in route 1.
- The properties of 2.2: the disk identity; the count limit; the weak limit; the sense of rotation; renaming to
  the bit; equal histories give equal scores.
- **No leakage:** two histories that agree up to an origin give the same readouts, G and V up to it, whatever
  follows, and for the fourth variant the same B, rows, `G_b` and `V_b` for a target whatever follows that
  target; a draw is scored before it is taken into the states.
- **Independent final arithmetic** (E75-B01's lesson): a wrong scale or sign planted in route 1's fit and held
  through `compute` and `verify` is refused by `verify`, for all four variants.
- Minimum 103 / 104, both games, each variant; `verify` refuses an altered score; MethodFailed becomes
  ValueError; malformed draws; wrong method id; the template's interface check.
- **Planted faults,** each compiled first, each shown to bite on a substantive assertion, **each named for
  exactly what it changes and in which route** (E76-C04, E77-C02):
  - the recurrences: the draw taken into the states before it is scored; the boosts swapped; `eta` without
    `p (1 - p)`; the rotation applied after the move; half the rotation; the control without its rotation; the
    control with rho = 1; the readout not centred; the guard removed; the zero-denominator check removed;
  - the sense of rotation: reversed in route 1 only; in route 2 only; in both. The scores cannot show any of
    the three (2.2 item 5); each is caught by that route's raw-state known answers, and the plants are named so;
  - the fit: c left out; G of origin t summed over the numbers of the draw before it (`D_(t-1)`) instead of
    `D_t`; the off-diagonal sign; the V rule removed; route 2 sharing route 1's fit; the tolerance widened;
  - route 2: the matrix multiplied on the wrong side; the kernel one lag late;
  - the fourth variant: B from the transposed block (`S_LM` for `S_ML`); B applied transposed; the target's
    rows included in B's sums; the residual step left out (`r = f_M`); `r = f_M + B f_L`; B scaled by 2;
    Mobius 52's own beta used on the residual rows; the control's refusal removed; B kept from the call before.
  - **Not planted, and not called equivalent** (E77-C02): the product's rescaling removed. At lengths up to
    60,000 invented draws its removal changed no readout by more than 1e-10 and refused nothing, so no test of
    practical length shows it; but at some length an unscaled product can leave the floating range, so no
    equivalence is claimed. What is tested is that the rescaled route stays finite and in agreement at 3,000
    draws.

**What the invented draws showed** (the scratch; suggestive).

- **Fair draws** (200 histories a cell; Q against chi-square on 2, whose mean is 2 and 5% point 5.99; the
  fourth column from the comparison paper's scratch, its own samples):

  | Barrel | Mobius 26 | Mobius 52 | linear 52 | beyond |
  |---|---|---|---|---|
  | Powerball main: Q mean, share above 5.99 | 2.11, 0.055 | 2.02, 0.060 | 2.06, 0.060 | 1.93, 0.030 |
  | The Powerball | 2.02, 0.050 | 1.81, 0.030 | 1.84, 0.040 | 1.97, 0.045 |
  | Oz Lotto main | 1.84, 0.020 | 2.00, 0.050 | 2.00, 0.030 | 2.12, 0.065 |

  TOP and WORST lists hit at chance within sampling error in the nine cells of the first three variants (the
  furthest, Oz Lotto's Mobius 52 WORST list, 2 standard errors out). The fourth variant's TOP list: 1.402 +/-
  0.004 against 1.400; 0.051 +/- 0.001 against 0.050; and for Oz Lotto 1.056 +/- 0.005 against 1.043 (2.6
  standard errors), which a second sample of 600 histories under another seed put at 1.043 +/- 0.003 with Q
  1.93. These describe the samples: Q is approximately chi-square in them, and no exact law of Q is claimed
  (for the fourth variant none holds: 2.6).
- **Planted worlds** (Powerball main sizes, 452 draws, 30 histories a world; every draw exactly from a
  product-weight set law of one fixed strength, by conditional inclusion; Q at the end, mean; in brackets the TOP
  list's hits a draw, chance 1.400). The three "own" worlds use the in-phase readout of that variant as the
  field, with strength 0.18 (Mobius) and 0.04 (control):

  | World | Mobius 26 | Mobius 52 | linear 52 |
  |---|---|---|---|
  | fair | 2.3 (1.405) | 1.6 (1.390) | 1.5 (1.382) |
  | hot numbers, fixed | 2.0 (1.409) | 2.0 (1.416) | 2.0 (1.422) |
  | repeat the last draw | 9.3 (1.487) | 6.7 (1.454) | 9.7 (1.484) |
  | avoid the last draw | 5.4 (1.417) | 4.2 (1.425) | 6.6 (1.455) |
  | its own Mobius 26 law | 35.9 (1.571) | 24.8 (1.529) | 19.2 (1.506) |
  | its own Mobius 52 law | 27.0 (1.545) | 36.2 (1.573) | 23.4 (1.553) |
  | its own linear 52 law | 7.2 (1.450) | 8.7 (1.461) | 12.4 (1.495) |

  **The fourth variant in planted worlds** (the comparison paper's scratch: the same sizes, 40 histories a
  world, its own samples; the strength in brackets after the world):

  | World | Mobius 52 | linear 52 | beyond |
  |---|---|---|---|
  | fair | 1.9 (1.395) | 2.3 (1.402) | 1.6 (1.391) |
  | repeat the last draw (0.40) | 5.1 (1.451) | 7.8 (1.478) | 1.7 (1.404) |
  | avoid the last draw (0.40) | 4.0 (1.422) | 5.7 (1.442) | 1.7 (1.391) |
  | its own linear 52 law (0.04) | 8.2 (1.454) | 12.4 (1.493) | 1.8 (1.397) |
  | its own linear 52 law (0.08) | 30.6 (1.570) | 49.9 (1.631) | 2.0 (1.399) |
  | its own Mobius 52 law (0.18) | 38.8 (1.590) | 26.4 (1.541) | 14.7 (1.513) |
  | its own Mobius 26 law (0.18) | 28.8 (1.552) | 21.9 (1.516) | 9.6 (1.477) |

  The scratch ranks with a random second key, so its ties are not the engine's (`TIE_SHA256_V1`). Planted worlds
  show what a form responded to at these strengths and sizes; they prove no predictive merit, say nothing about
  real draws, and do not show that a form is blind to a law at other strengths.
- **The control's share of the Mobius readouts** (30 fair histories a barrel; straight-line fits; shares of
  variance, not of information): each coordinate of Mobius 26, 0.46 to 0.51; of Mobius 52, 0.55 to 0.60; Mobius
  26's in-phase coordinate from Mobius 52's two, 0.56 to 0.66. Consistently, what the fourth variant keeps of
  Mobius 52's trace was 0.30 to 0.48 on fair histories.

**Cost** (the cloud; one forecast at full invented length; route 1 + route 2, seconds): Powerball main 0.010 +
0.006; the Powerball 0.007 + 0.006; Oz Lotto main 0.008 + 0.004; the control a little less. The fourth variant
(it runs both recurrences and sums over the residual rows): 0.051 + 0.013, 0.031 + 0.015 and 0.027 + 0.007.
Among the quickest methods. Measured natively after the build, as usual.

**Limits.**

- One rhythm only, the game's return period; two scales only. A null says nothing of other rhythms or scales.
- The first three variants overlap (2.4): their results will be correlated, and are to be read together. The
  fourth is the one that speaks to the difference between Mobius 52 and the control, and only at m = 52.
- In the worlds tried the first three respond to a repeat or avoidance of the last draw, and they may respond
  to anything else a fading rhythm at this period can carry; a positive result from one of them would need the
  fourth variant and the installed short-memory families read beside it before it meant "interaction".
- The fourth variant removes a straight-line part estimated from the same history: it is not exactly blind to
  any law, its statistic is only approximately chi-square, and a positive result from it is informative, not
  causal (2.6).
- The agreement of the two routes, the distance of V from its floor and the distance of the states from the
  guard are measured margins on invented histories, not guarantees; where one failed, the forecast would be
  refused, not written.
- Fading is typical behaviour, not a guarantee; the oldest draws are not excluded from the state.
- beta is one Newton step from the fair law, not a maximum-likelihood fit.

## 9. Kept for later (named, not built now), dependencies and output

**Kept for later** (the joint recommendation's section 4, unchanged): the reviewer's candidate B, under E_21; the
modulus, the response readout and the barrier as readouts; other rhythms (half and double the return period);
states that tug one another; a control at 26; the n-port chart; memory with a rhythm in log time. **Added in
v0.2:** a residual variant at 26 (it would need a control at 26); and **the reviewer's option (d), a lead for
reporting and not a method:** a paired contrast of two variants' lists by the hits each scores at a draw,
`|A and the draw| - |B and the draw|`, which for two lists of equal size in the same barrel, given the earlier
draws, has mean nought under fair draws and variance `2 c r`, with r the count of numbers in the one list and not
the other. It would be a reporting design of its own, for
any two methods, on its own GO.

**Files** (the build, on its own GO): `a_p_r_i_r_DEV/src/methods/E_077/` (`__init__.py`, `core_v1.py`,
`variants.py`, the four variant folders each with `method.py` and `VARIANT.json`), made from the template;
`a_p_r_i_r_DEV/tests/test_research_method_E_077.py`. Route 1 uses the standard library only (`math`, complex
numbers); route 2 uses numpy, as other installed families; **no new dependency**; no shared helper; nothing
existing changed (entry 1119); no engine, updater, reporting, installer or root file touched, so no tree
recalculates anything but the four new variants. A forecast holds a float score for every number of each barrel
that has 104 earlier draws; no probabilities; no diagnostics. The trees would then hold 104 methods in 38
families. **After the build, R-046 is raised** (the owner's direction, entries 1246 and 1259).

END.
