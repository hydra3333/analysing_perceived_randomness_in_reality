# Method specification v0.4 (RATIFIED, RAT-182): E_56 - The Fortunes of Simple Predictors (follow or fade)

**Status: RATIFIED by the project owner as RAT-182** (16 December 2026, 17:27, decision log entry 1235: "if you
concur then go for build"), with the five differences of section 0A, after the reviewer's FINAL PASS
(`exchange/ChatGPT_E56_Specification_v0_3_Confirmation_20261216.md`, commit `f3ec5ef`). **v0.4 is v0.3 with these
status lines and the reviewer's four points of wording polish** (its section 4: what is fitted in section 3; the
direct variant's "none" in section 1; the turn-about sentence of section 0 qualified; no change to an algorithm
or test), by Claude on Opus. The build GO was given with the ratification. v0.3 stays in `exchange/` as
confirmed.

Version v0.3, 16 December 2026. Written by the Claude web chat **on Fable (High)**. **v0.3 is v0.2 with one
addition, by the owner's decision** (17:11, "ok option b, please adjust things including the blurb to include the
4th variant"; decision log entry 1234): **the direct first-order comparator, which v0.2 ran in the scratch only,
becomes a fourth installed variant, `FORTUNES_DIRECT_V1`.** He had asked (17:09) whether there was a reason both AIs
kept it out; there was none of substance (scope), and Claude changed its recommendation to (b): on the real draws it
is the matched control for the three memories, on the same three rules, which nothing installed provides. Nothing
else of v0.2 changes, and every figure of v0.1 and v0.2 stands. **v0.2 answered the reviewer's CONDITIONAL PASS of
v0.1** (`exchange/ChatGPT_E56_Specification_v0_1_Review_20261216.md`, commit `9106b40`: all three algorithms PASS;
the three variants, the panel and the memories retained; one finding of substance, E56-B01, and C01 to C03, **all
accepted**; decision log entry 1233). **In v0.2 no formula, setting or variant changed.** v0.1 was written on the
owner's GO (16:14, "please update handover then go e_56"; his go on the model, 16:16; decision log entries 1231,
1232). Third idea of the R-040 programme (RAT-179; `exchange/OWNER_REMINDERS.md`, R-044); a self-contained
realisation of the catalogued lead E_56 (R2 v0.5, "Adaptive Temporal Method Mixtures"). Built from
`a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`. (v0.3 authorised no
code; the build GO came with the ratification above.) The
standing rule (entry 1119) holds: nothing existing changes; the family carries its own code; template impact none.
Judged on its own by the existing measures, rankings and workbook (entry 1121); full history (entry 1120).

**What changed from v0.2** (v0.2 stays in `exchange/`; the reviewer had not yet rechecked it): the fourth
variant, wherever it is named: sections 0, 0A (items 1 and 4), 1, 2.4, 2.5, 2.6, 3 (the new 3B), 5, 6 (A and G), 7,
8 and 9. Its formula is the reviewer's own (E56-B01), unchanged from v0.2's scratch.

**What changed from v0.1** (v0.1 stays in `exchange/` as reviewed):

- **E56-B01, what the full-memory variant is** (sections 0, 0A item 4, 1, 2.4, 2.6, 6 G, 8, 9). It is the same
  second-order mechanism with a tally that never fades: a **non-fading comparator**, not a pure first-order
  reference, as v0.1 called it. Its fitted sign can turn its own running totals round (the reviewer's toy, known
  answer G). A **direct first-order comparator** is added (each rule weighted by its mean earlier success, nothing
  fitted on top), run beside the three memories on the same invented histories (2.4): in v0.2 in the scratch only;
  in v0.3 as the fourth variant.
- **C01, wording** (0, 0A item 2, 2, 2.1, 2.3, 2.4, 2.5, 8): what independence of the rules does and does not
  mean; two rules can still coincide by accident; what the fair law says about a rule's success; G is a sum of
  lag products, not a centred autocovariance; "can" and "may" where v0.1 said more.
- **C02, the leaning ratio** (2.5): of the unit-root type, not the Dickey-Fuller statistic itself; an observation
  at these lengths, confirmed independently by the reviewer, not a theorem.
- **C03, precision** (3, 5, 7, 8): one stated convention for the identity's tolerance; an identity test that
  cannot be passed by accident; V = 0 named for what it is; "nothing was tuned" said accurately.

What both AIs agreed about the form is in `exchange/Claude_R040_Turn_1_Ideas_20261216.md` (idea 3),
`exchange/ChatGPT_R040_Turn_2_Challenge_20261216.md` (C3.1 to C3.3) and the joint list (entry 3 of
`exchange/Claude_R040_Turn_3_Joint_List_Draft_20261216.md`, agreed by the reviewer). This paper settles the four
points the joint list left for the specification: the panel, the memory, the first-order reference, the scale.

Every figure below comes from invented draws only: the scratch
`exchange/CLAUDE_WEB_TOOLS/e56/scratch_e56_fortunes_v0_3.py` and everything it printed,
`exchange/CLAUDE_WEB_TOOLS/e56/scratch_e56_outputs_v0_3_20261216.txt` (every line of v0.1's and v0.2's output is
printed again unchanged, timings and one heading apart; new in v0.2 were known answer G and the section "direct";
new in v0.3 are the direct variant's own two routes, its known answers and its fair-draw rows). No real draw was
read in writing this.

## 0. In short, for the owner

- **The idea.** Take three plain rules of thumb a punter might use: *back the numbers of the last draw*; *back the
  numbers that came up most in the dozen draws before that*; *back the numbers that came up most over the long
  run*. Against fair draws none of them works, and, which is the point here, **how well a rule has just been
  doing gives no way to foretell whether it will do better or worse than chance next.** The hypothesis is that
  it does: a rule that has been working keeps working for a while (follow it), or a rule that has been working
  is about to fail (fade it). A method with one fixed direction is not built to follow an effect that favours
  the last draw's numbers for a while and then shuns them; this one is.
- **What it does.** It keeps a running tally of each rule's luck (its "fortune"), leans on each rule in proportion
  to its tally, and lets the earlier draws decide, by one strength of either sign, whether to follow the tallies
  or to bet against them.
- **Four variants.** Three by how long the tally remembers: only how each rule did at the last draw; about a
  quarter of a year (13 draws); everything (a tally that never fades). **And a fourth, by your decision: the
  plain first-order control,** which weights each rule by its average success so far and nothing more.
- **The honest catch, raised by ChatGPT and agreed.** A plain fixed bias (hot numbers, say) can also make a rule
  keep working. So a strength found here is **not** proof of runs of luck. Two comparisons help, and neither is a
  proof. *The full-memory variant:* the same method with a tally that never fades. v0.1 called it a first-order
  reference; ChatGPT showed that it is not one (its fitted direction can turn its own tallies round), so it is now
  called what it is, a non-fading comparator. *The direct first-order variant* (in v0.2 a scratch calculation only;
  now installed, by your decision): each rule weighted by its average success so far, and nothing more. On the real
  draws it is the matched control: if a short memory did well and this did not, that would point to runs of luck
  rather than a fixed bias (an indication, not a proof). On invented draws (Powerball main sizes, 1.40 hits a draw
  by chance; the same histories for all four): fixed hot numbers gave the direct variant 1.53 and the three memories
  1.43, 1.46 and 1.51; a world that repeats the last draw's numbers for 26 draws and then avoids them for 26 gave
  the direct variant 1.42 and the memories 1.50, 1.48 and 1.43.
- **Fair draws:** hits at chance in all three barrels, for all four variants (as any list made beforehand
  must be, on average).
- **What it could see** (invented draws; section 8). Second-hand effects are small. In the main barrels the
  turning worlds showed plainly where they moved a number's chance by about a sixth, and faintly or not at all at
  about a twelfth; the one-ball barrel showed only strong worlds. In the main barrels, in the settings tried, only the
  shortest memory saw a rule that turns about at every draw (the one-ball barrel answered otherwise: section 8).
- **Not whole numbers this time.** The scaling needs square roots, so the arithmetic is floating point (as E_73 and
  E_40 are); the two routes agreed to about 13 significant figures.
- **Cost.** Next to nothing: under a hundredth of a second a forecast here; a first fill of well under a minute
  of summed calculation for the four variants.
- **Ratified** (RAT-182) with the five differences of section 0A.

## 0A. Differences from what the owner decided or was shown before (entry 1036)

What the owner decided: RAT-179 (the joint list; this idea as its entry 3) and his GO of 16 December. Where this
paper differs from the joint list, or from Claude's turn 1 form that it carried forward, or settles what it left
open. Claude's recommendation is to accept each as written. **Item 4 was changed from v0.1** (E56-B01) and item 2
reworded (C01); the reviewer agreed items 1, 2, 3 and 5 at v0.1. **Items 1 and 4 are changed again in v0.3** for the
fourth variant, which the reviewer has not yet seen.

1. **The identity proposed: family `E_056` (the engine's ID `E_56`), four variants, `FORTUNES_MEMORY1_V1`,
   `FORTUNES_MEMORY13_V1`, `FORTUNES_FULL_MEMORY_V1` and `FORTUNES_DIRECT_V1`;** minimum 104 earlier draws in both
   games. As the joint list said, it is a self-contained realisation of E_56: the catalogue's E_56 mixes other
   methods' stored forecasts; this reads none (so the engine and entry 1119 are untouched) and carries its own three
   rules.
2. **The panel is three rules on spans that share no draw, not turn 1's four.** Turn 1 named four rules (recency by
   age, the count in the last 13 draws, the count in all earlier draws, in the last draw or not); the reviewer
   showed that they overlap (C3.1). Here: the last draw; the 12 draws before it; every draw earlier than those.
   Under fair draws the three rankings are then independent of one another at any one origin, and the built-in
   doubling of turn 1's panel is gone (its last-13 and all-history counts are the same rule until the fourteenth
   draw). Two rules can still coincide by accident (known answer A), and nothing is done about that. The rule by age
   is left out (kept for later). **Options: (a) the three spans (recommended); (b) turn 1's four, frozen and
   disclosed as correlated.** Section 8 has the comparison: much the same sight of the invented worlds, without the
   overlap.
3. **The memories are 1 draw, 13 draws and everything, not turn 1's 13, 26 or 52.** A memory of one draw is added:
   it was the only one that saw a rule turning about at every draw. 26 and 52 are not proposed: in every invented
   world tried, 52 behaved much like full memory, and 26 lay between 13 and 52 (section 8).
4. **The reference: two comparators, both installed** (the owner's decision of 16 December, 17:11, option (b); on
   Claude's changed recommendation). The joint list said the family "carries a first-order reference beside it".
   **`FORTUNES_FULL_MEMORY_V1` is kept as a non-fading comparator** (the same mechanism with a tally that never
   fades; not a first-order method: the reviewer's E56-B01). **`FORTUNES_DIRECT_V1` is the first-order control:**
   the reviewer's direct comparator, with its formula unchanged, as a fourth variant, so that the real draws too
   have a matched first-order yardstick on the same three rules. It is one more method in every ranking. **The
   reviewer recommended no fourth production variant** (scope; it called installing one "an optional separate
   variant decision" for the owner) **and has not yet seen this:** its recheck of v0.3 is where it agrees or
   objects, and an objection of substance would come back to the owner. The form in which each success is taken
   less the rule's own running mean stays kept for later (section 8).
5. **One shared strength for the three rules in the three fortune variants** (as the joint list agreed); a
   strength for each rule there is kept for later. (The direct variant has no shared strength: each rule's weight
   is its own.)

## 1. Identity

| Family | Variant | Memory of the fortunes | Arithmetic | Needs |
|---|---|---|---|---|
| E_056 | `FORTUNES_MEMORY1_V1` | 1 draw (lambda = 0): how each rule did at the last draw | floating point | 104 |
| E_056 | `FORTUNES_MEMORY13_V1` | about 13 draws (lambda = 12/13) | floating point | 104 |
| E_056 | `FORTUNES_FULL_MEMORY_V1` | everything (lambda = 1): the non-fading comparator | floating point | 104 |
| E_056 | `FORTUNES_DIRECT_V1` | no fortune tally: each rule by its mean earlier success | floating point | 104 |

Games POWERBALL and OZLOTTO; every barrel; view UNORDERED_SET, no dates. Scores only, higher is better; no
probability. Each barrel on its own; nothing is read across barrels or games. No arithmetic on the numbers' labels
is used: renaming the numbers renames the scores.

## 2. The question and the idea

**The hypothesis.** Second order. Each of a few fixed rules of thumb has, against fair draws, a success at each
draw whose mean, given everything earlier, is nought whatever its earlier successes were. The hypothesis is that
the earlier successes do foretell it: **momentum** (a rule that
has been succeeding goes on succeeding: the process has spells) or **reversion** (a rule that has been succeeding
is about to fail). **What the method is:** a predictor that leans on each rule in proportion to its recent
success, with one fitted strength of either sign. Its evidence against fair draws is fairly measured; such evidence
would not by itself show that the hypothesis, and not a plain fixed bias, is its cause (2.4).

**Sources** (the origin of the picture only; named in R-040 turn 1 and not checked again for this paper):
prediction with expert advice and games against Nature (Hannan 1957; Blackwell 1956; Cesa-Bianchi and Lugosi,
"Prediction, Learning, and Games", 2006); volatility clustering (Engle 1982). The owner's leads "anti-prediction"
and "adverse timing". An analogy only; nothing says a draw machine, or anything else, keeps such books.

### 2.1 The three rules

Draws are `D_1 .. D_T`, oldest first; the target is draw T+1. An **origin** t forecasts draw t from draws 1 to
t-1 only. At origin t each rule gives every number j a raw value:

    LAST    r_1(j) = 1 if j is in D_(t-1), else 0
    RECENT  r_2(j) = how many of D_(t-13) .. D_(t-2) hold j      (the 12 draws before the last; those that exist)
    LONG    r_3(j) = how many of D_1 .. D_(t-14) hold j          (every draw earlier than those)

The three spans share no draw, so under fair draws the three rules' rankings at any one origin are independent of
one another as random things. **That is all the independence claimed** (the reviewer's C01). It does not make their
values uncorrelated across the numbers in a given history (a chance correlation of about 0.14 in size at Powerball
main sizes), nor their successes at the same draw independent given the past (their covariance is `c (s_m . s_l)`),
nor their fortunes independent, nor one origin independent of the next (the spans move on together). The variance V
of 2.3 therefore keeps every cross-product. And two rules can coincide outright by accident: in known answer A, LAST
and RECENT are the same ranking at origin 3. Each rule is an axis, not a direction: "back the numbers of the last
draw" and "avoid them" are the same rule with fortunes of opposite sign.

### 2.2 Scale, success and fortune

**Scale** (unit fair variance; the reviewer's C3.1). At an origin, for one rule: `R` the sum of its raw values,
`d(j) = n r(j) - R`, `Q` the sum of the `d(j)^2`. If `Q = 0` (every number has the same value: an empty span, or
equal counts) the rule is **silent** there: `s(j) = 0` for every j. Otherwise

    s(j) = d(j) / sqrt( k (n-k) Q / (n (n-1)) )

The `s(j)` sum to nought. No special case is needed for a number never yet drawn: its counts are nought.

**Success.** `a_m(t) = sum of s_m(j, t) over j in D_t`. Under fair draws, given everything before draw t, a rule
that is not silent has success of mean exactly 0 and variance exactly 1 (checked by enumerating every possible
next draw, known answer B); a silent rule's success is 0. LAST's success is the overlap of two consecutive draws,
less its fair mean `k^2 / n`, in units of its fair standard deviation.

**Fortune.** `L_m(1) = 0` and, **only after draw t has been scored,**

    L_m(t+1) = lambda L_m(t) + a_m(t)        that is   L_m(t) = sum over u < t of lambda^(t-1-u) a_m(u)

with `lambda = 0` (then `L_m(t) = a_m(t-1)`: how the rule did at the last draw), `12/13`, or `1` (the running
total). The successes are fair-game steps (mean nought given the past); the fortune itself is not one unless
lambda is 1. No warm-up is left out: every origin counts from the first, and a rule simply stays silent until its
span holds a draw (LAST from origin 2, RECENT from 3, LONG from 15).

### 2.3 The feature, the law and what is fitted

    f_t(j) = sum over the three rules m of L_m(t) s_m(j, t)

lean on each rule in proportion to its fortune. It is fixed before draw t and sums to nought over the barrel. It
is the feature of the project's product-weight law: a set S has weight `exp(kappa * sum over j in S of f_t(j))`;
`kappa = 0` is the fair draw. One Newton step from the fair law, over every earlier origin:

    G = sum over t = 1 .. T of the sum of f_t(j) over j in D_t        ( = sum over t and m of L_m(t) a_m(t) )
    V = c * sum over t = 1 .. T of the sum over all j of f_t(j)^2      c = k (n-k) / (n (n-1))
    kappa = G / V                    score(j) = kappa * f_(T+1)(j)

`kappa > 0`: follow the fortunes. `kappa < 0`: fade them. Not a test statistic; nothing is selected.

**What G is.** For each rule, the sum of its success at each draw times its discounted earlier successes: a
discounted sum of lag products of the rule's standardised successes, summed over the three rules. (Lag products,
not a centred autocovariance: under a law that gives a rule a steady mean success, each product holds that
mean's square as well as any covariance.) With memory 1 it is the plain
lag-one product `a_m(t-1) a_m(t)`. With full memory it is half of what the running totals' squares exceed the sum
of the squared steps by (2.5): positive when a rule's total has wandered further than a fair walk's would.

### 2.4 What a strength would, and would not, mean (the reviewer's C3.2 and E56-B01)

A plain fixed bias can give a rule a success with a mean that is not nought; its fortune then tends to stand off
nought and G tends to be positive. So **a positive strength is not, by itself, evidence of momentum,** and a
negative one is not proof of an adversary: the method can exploit a fixed first-order bias as well, taking each
rule's sign from its record. Nor is every changing world second order: where the hot numbers are replaced by a
new set every 52 draws, the RECENT rule has a steady positive success, which a plain recent-count method with a
fixed sign would also find.

**The non-fading comparator.** `FORTUNES_FULL_MEMORY_V1` is the same mechanism with lambda 1: its fortunes are
the rules' running totals. **It is not a first-order method** (v0.1 called it the first-order reference; the
reviewer's E56-B01). Its direction is still set by G, which for lambda 1 is half of what the squared running
totals exceed the sum of the squared steps by, and that can be negative while every total is positive: the fitted
sign then turns the totals' own direction round (known answer G: the totals favour number 0, the strength is
-2/5, and number 0 is scored worst). Under lasting effects and a long history a rule's total over the number of
draws settles toward its mean success, which is why this variant often behaves like a first-order one; that is
an account of the invented worlds below, not a theorem.

**The first-order control, `FORTUNES_DIRECT_V1`** (the reviewer's direct comparator, its formula as it wrote it;
a scratch calculation in v0.2, the fourth variant from v0.3). On the same three rules, with `N_m(t)` the number of
earlier origins at which rule m spoke:

    b_m(t) = ( sum over u < t of a_m(u) ) / N_m(t)   (0 if N_m(t) = 0)         h_t(j) = sum over m of b_m(t) s_m(j, t)

and `score(j) = h_(T+1)(j)`, as it stands. Each `b_m` is the project's ordinary one-step strength for rule m taken
alone (its summed successes over its fair variance, which is one for each origin at which it spoke). There are no
fortunes, no success-of-success multiplier and no second strength fitted on top, so nothing can turn a rule's
direction round but its own record. It is a marginal fit (rule by rule, not a joint one); its weights are fixed
before each draw and move as the earlier evidence moves. Beside the three memories on invented draws (Powerball
main sizes; chance 1.400 hits a draw; 40 histories a world, the same histories for all four):

| Invented world | direct | memory 1 | memory 13 | full memory |
|---|---|---|---|---|
| fair | 1.395 | 1.407 | 1.397 | 1.404 |
| hot numbers, fixed (chances moved 10%) | 1.532 | 1.429 | 1.459 | 1.509 |
| repeat the last draw, always (10%) | 1.690 | 1.506 | 1.612 | 1.688 |
| repeat, then avoid, the last draw: turns of 26 draws (16%) | 1.424 | 1.501 | 1.484 | 1.429 |
| repeat, then avoid: turn about at each draw (16%) | 1.408 | 1.460, fading | 1.406 | 1.419 |

(Top-list hits a draw; standard error about 0.009; ties broken at random.) In these settings the fixed effects
showed most in the direct variant and the full memory, and least in memory 1; the spells of 26 draws showed in
memories 1 and 13 and hardly in the other two; the turn-about at every draw showed only in memory 1, with a negative
strength. **That describes the settings tried; it is not a rule for separating causes,** it does not isolate a
physical cause, and a real effect could mix both kinds. No claim is made that every momentum or adversary effect is
invisible to fixed-sign methods.

### 2.5 Properties

- **Under fair draws** every addition to G has mean nought given the whole past (the feature is fixed before the
  draw), so G has expectation exactly nought at every prefix; and the expected hits of any list fixed before a
  draw are exactly `k^2 / n` for a list of k numbers, given the past (a finite sample still varies about it).
    This is about the mean of a rule's success; other things about its distribution, and whether it speaks at all,
  do depend on the history. The same holds for the direct variant: its feature too is fixed before the draw.
- **The ratio G / sqrt(V) is not a standard score** (the reviewer's C02). It is descriptive only. That G has
  mean nought does not make the ratio's mean nought, nor the strength positive half the time: V is random too.
  For the full-memory variant the identity below gives `2 G = sum over m of L_m(T+1)^2 - sum over m and t of
  a_m(t)^2`, the algebraic form met in unit-root regression (of the Dickey-Fuller type; not that statistic
  itself, and none of its tables apply: V here is the panel's own variance, cross-products and silent rules
  included). On invented fair histories at the real lengths its mean was -0.23 to -0.31 and the strength was
  above nought at about 40% of origins, where memory 13 gave -0.02 to -0.06 and memory 1 about nought. **The
  reviewer confirmed the leaning independently** (400 fair histories a barrel of its own: -0.28, -0.26 and
  -0.17; and by enumerating every history of a toy barrel: 0 at three draws, -0.015 at four, -0.046 at five). It
  is an observation at these lengths, not a theorem for every length, and not a defect. Nothing is selected by
  the ratio, so nothing depends on it.
- **The identity of the squares** (the reviewer's, R-040 turn 2, C3.3). For one rule,
  `2 lambda L(t) a(t) = L(t+1)^2 - lambda^2 L(t)^2 - a(t)^2`, so, summed,

      2 lambda G = sum over m of [ L_m(T+1)^2 + (1 - lambda^2) * sum over t = 2 .. T of L_m(t)^2
                                   - sum over t = 1 .. T of a_m(t)^2 ]

  It checks G only: not V, not the feature at the target, not the scores; and at `lambda = 0` it says nothing.
  The second route is still needed. It is not a significance test.
- **Renaming.** Any renaming of the numbers renames the scores; no label arithmetic anywhere.
- **Ties.** Two numbers with the same three raw values at the target have exactly the same score, by either
  route (the same arithmetic on the same inputs). In an invented full-length forecast 3 to 7 numbers of a barrel
  shared a score with another. The engine's tie rule (TIE_SHA256_V1) orders any tie, as for every method.

### 2.6 Relationships (disclosed; novelty not overstated)

- **E_56** (catalogued, not built: "Adaptive Temporal Method Mixtures", a time-varying mixture of the installed
  methods from their frozen forecasts): this is a concrete, self-contained member of that idea, with three rules
  of its own in place of the installed methods. It does not close E_56: a mixture of the installed methods'
  stored forecasts remains a separate, later possibility that would need the engine's help.
- **E_55** (complementarity-aware combination; catalogued): kin; not this.
- **The installed first-order families on the same raw material** (counts over all history, over recent windows and
  contrasts of them, the last draw): each has one fixed form and direction. `FORTUNES_DIRECT_V1` (2.4) is their kin:
  the three rules with a weight learned for each. None of the three fortune variants is: each sets its direction
  through the fortunes, the full-memory one included, though under lasting effects that one often behaves like them.
  No line-by-line comparison with those families is made here.
- **E_11 and E_12** (change points; regimes) look for change in the numbers' rates, not in the rules' success.
- What is not claimed: that a strength proves spells or an adversary (2.4); anything physical.

## 3. The calculation (one barrel, one target)

### 3A. The three fortune variants

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, `T >= 104`, k numbers each from `low .. high`,
`n = high - low + 1`, with `n >= 2` and `1 <= k < n`; the variant's lambda.

1. **The start.** `L_1 = L_2 = L_3 = 0`; `G = 0`, `V = 0`; RECENT's and LONG's counts all nought.
2. **For each origin t = 1 .. T+1 in order:**
   - the three rules' scaled values `s_m(j, t)` by 2.1 and 2.2, from draws 1 to t-1;
   - the feature `f_t(j) = L_1 s_1(j, t) + L_2 s_2(j, t) + L_3 s_3(j, t)`;
   - if t = T+1 this is the target's feature: stop;
   - otherwise the successes `a_m(t)`; `G = G +` the sum of `f_t(j)` over j in `D_t`; `V = V + c *` the sum of
     `f_t(j)^2` over all j; then, and only then, `L_m = lambda L_m + a_m(t)` for each rule.
3. **The evidence must exist:** if `V = 0`, MethodFailed (section 7).
4. **The scores:** `score(j) = (G / V) * f_(T+1)(j)`, a float for every number; a nought is +0.0. Higher is better.
   If `G = 0`, or the target's feature is nought everywhere, every score is exactly 0.0 (a neutral forecast).

### 3B. `FORTUNES_DIRECT_V1`

**Given:** as 3A, without a lambda.

1. **The start.** For each rule a running total of its successes, 0, and a count of the origins at which it has
   spoken, 0; RECENT's and LONG's counts all nought.
2. **For each origin t = 1 .. T+1 in order:** the three rules' scaled values, as in 3A; the weights
   `b_m = total_m / count_m` (0 where the count is 0); the feature `h_t(j) = b_1 s_1(j, t) + b_2 s_2(j, t) +
   b_3 s_3(j, t)`; if t = T+1, stop; otherwise, for each rule that speaks at this origin, and only after the
   feature has been formed, add its success `a_m(t)` to its total and one to its count. A silent rule adds
   nothing and is not counted.
3. **Something must have spoken:** if no rule spoke at any earlier origin, MethodFailed (section 7).
4. **The scores:** `score(j) = h_(T+1)(j)`, a float for every number; a nought is +0.0. Higher is better.

**What was chosen, and how** (the reviewer's C03). The three spans (1 draw, 12 draws, the rest) and the three
memories were frozen before any real draw was looked at. They were informed by design comparisons on invented
draws (section 8; the reason for adding memory 1 among them), not picked for the best invented figure, and
nothing is selected again at a forecast. What is fitted from the draws is, in the three fortune variants, the
one shared strength, and, in the direct variant, the three rules' weights, as stated.

## 4. Earlier draws only, and determinism

- Only draws before the target are read (the engine gives nothing else); everything is built again from the first
  draw at every target; nothing is kept between calls. At every earlier origin the rules, the fortunes and the
  feature use only draws before that origin's own draw; a fortune takes in a success only after that draw.
- No randomness, no seed, no dates, no clock of the PC.
- **Floating point.** The scores are reproducible within the tolerance of section 5. Route 1 is plain Python
  arithmetic in a fixed order (whole-number centring, one square root a rule an origin), which is expected to
  give the same bits on any PC, though only the tolerance is promised.
- Each barrel separately; games never pooled; one ranking gives TOP and WORST.
- The template's interface unchanged (template impact: none): `compute` and `verify`; fewer than 104 earlier
  draws gives `MethodOutput(barrels={})`; scores only, `{'kind': 'NONE'}`.

## 5. The second, independent check

The two routes share the constants (the span of 12 and the variant's lambda) and the input checks, and no part of
the calculation: **each writes its own rules, scaling, fortunes, sums and final score arithmetic** (the lesson of
E_075's code review, E75-B01).

- **Route 1 (compute): carried draw to draw.** Rolling counts for RECENT and LONG (the old last draw joins RECENT;
  the draw twelve before it moves to LONG); the centring in whole numbers (`n r - R`, `Q`); the fortune by its
  recursion; G as the sum of the feature over the numbers drawn; V from the feature's squares; plain Python.
- **Route 2 (verify): from the definition, written apart, with numpy.** The cumulative incidence of the draws;
  each rule recounted from it at every origin as a difference of cumulative counts; centred by its mean and
  scaled by its own formula; the fortunes as the explicit discounted sums (a matrix of the powers of lambda, with
  `0^0 = 1`); G as the quadratic form of each rule's successes in that matrix; V from the rules' cross-products
  (`sum over m and m' of L_m L_m' (s_m . s_m')`); its own strength and scores. **Where lambda is not nought it
  also requires the identity of the squares (2.5):** with `G_sq` the identity's right-hand side over `2 lambda`,
  `|G_sq - G| <= 1e-9 * max(1, sum over m and t of a_m(t)^2)`, else MethodFailed. One convention, used in the
  specification, the build and the tests. The identity checks G only, and not every broken state (section 8).
- **The direct variant** has its own two routes in the same two styles. Route 1: the running totals and counts
  carried draw to draw in plain Python. Route 2: from the cumulative incidence with numpy: each rule's table at
  every origin, its mean success as one sum over the whole table divided by the number of origins at which the
  table is not nought, and its own final arithmetic. No identity applies (there is no fortune).
- **verify()** refuses unless the record has the right status, every stored score is a finite float, and each
  agrees with route 2's within `max(1e-9 * |wanted|, 1e-12)` (the tolerance of E_13, E_35, E_37, E_40 and E_72 to
  E_75). Route 2's MethodFailed becomes ValueError.
- **What agreed in the scratch** (invented fair histories of the three barrels, lengths 104 to full, all three
  variants, 72 runs): the routes' scores within `1.5e-13` of the largest score, their G and V within `1.5e-13`
  (relative); and at every prefix of 3 to 130 draws of one history, within `7e-14`. The direct variant's two
  routes (24 runs over the three barrels): within `8e-15` of the largest score.

## 6. Known answers

- **A. A whole forecast by hand.** Five numbers (0 to 4), one a draw; draws 0, 0, 0, 1. With `n = 5`, `k = 1`, a
  rule that marks one number scores it 2 and each other number -1/2. Origin 2: LAST marks 0; draw 2 is 0, so its
  success is 2; no fortune yet, so no evidence. Origin 3: LAST marks 0 and RECENT (draw 1) marks 0; draw 3 is 0:
  both succeed by 2; the feature is `L_1 (2, -1/2, ..)` with `L_1 = 2`, that is (4, -1, -1, -1, -1); G gains 4, V
  gains `(1/5)(16 + 4) = 4`. Origin 4: both rules mark 0; draw 4 is 1: both successes are -1/2; the feature is
  `(L_1 + L_2)(2, -1/2, ..)` with `L_1 = 2 lambda + 2`, `L_2 = 2`; G gains `-(lambda + 2)`, V gains
  `(2 lambda + 4)^2`. So `G = 2 - lambda`, `V = 4 + (2 lambda + 4)^2`. At the target LAST marks 1 and RECENT
  (draws 1 to 3) marks 0, with fortunes `L_1 = lambda (2 lambda + 2) - 1/2` and `L_2 = 2 lambda - 1/2`:
  - full memory (`lambda = 1`): fortunes 7/2 and 3/2; `G = 1`, `V = 40`; feature (5/4, 25/4, -5/2, -5/2, -5/2);
    **scores 1/32, 5/32, -1/16, -1/16, -1/16;**
  - memory 13 (`lambda = 12/13`): fortunes 1031/338 and 35/26; `G = 14/13`, `V = 6452/169`; **scores
    5523/167752, 25683/167752, -5201/83876 (three times);**
  - memory 1 (`lambda = 0`): fortunes -1/2 and -1/2; `G = 2`, `V = 20`; **scores -3/40, -3/40, 1/20, 1/20, 1/20.**
    Both routes gave these within `6e-17`. (At origin 3 LAST and RECENT are the same ranking: two rules coinciding
  by accident.) **The direct variant on the same draws:** LAST spoke at origins 2, 3 and 4 with successes 2, 2
  and -1/2, mean 7/6; RECENT at origins 3 and 4 with 2 and -1/2, mean 3/4; at the target
  `h = (7/6)(-1/2, 2, -1/2, -1/2, -1/2) + (3/4)(2, -1/2, -1/2, -1/2, -1/2)`: **scores 11/12, 47/24, -23/24, -23/24,
  -23/24.** Both routes within `7e-16`.
- **B. Unit fair variance.** Toy barrels (6 numbers, 2 a draw; 7 and 3; 9 and 1), invented histories: at five
  origins each, every rule that was not silent had, over every possible next draw, success of mean 0 (within
  `6e-16`) and variance 1 (within `5e-16`): 39 rule-origins.
- **C. The same draw every time.** 110 identical draws of seven from 35 (memory 13): all three fortunes stand
  near +75.8, G is far above nought (follow), and the seven best-scored numbers are the seven always drawn.
- **D. Two balls taking turns.** One ball from twenty, balls 0 and 1 alternately, 110 and 111 draws (memory 13):
  LAST's fortune is negative (the last ball never repeats), RECENT's and LONG's positive; G is above nought; the
  uniquely best-scored ball is the one not drawn last, at either length.
- **E. The reviewer's toy of the identity** (successes 0.5, -1, 2, 0, -0.3; lambda 0.9): the sum of `L a` is
  -2.00635 directly and from the squares alone.
- **G. The full memory is not a first-order method (the reviewer's toy, E56-B01).** Five numbers, one a draw;
  draws 0, 0, 1, 0; full memory. The running totals at the target are 1 (LAST), 3/2 (RECENT) and 0 (LONG);
  `G = -11/4`, `V = 55/8`, so the strength is -2/5; the feature is (37/8, 1/4, -13/8, -13/8, -13/8) and the
  **scores are -37/20, -1/10, 13/20, 13/20, 13/20:** number 0 is uniquely worst though both totals favour it. **The
  direct variant** has mean successes 1/3 and 3/4 and **scores 95/48, 5/24, -35/48, -35/48, -35/48:** number 0
  is best. Both routes of each gave these within `7e-16`; the reviewer's figures, reproduced exactly.
- **F. Too little to fit.** Two draws: every fortune is still nought at every origin: V = 0: the three fortune
  variants refuse. The direct variant answers from two draws (LAST has spoken once) and refuses one draw alone.
  Which rules speak at the first origins: LAST from origin 2, RECENT from 3, LONG from 15.

## 7. Refusals and neutral forecasts

1. **Too little history:** fewer than 104 earlier draws: `MethodOutput(barrels={})`, each barrel by its own count.
2. **No scale to fit against, a refusal:** `V = 0`: at no earlier origin did the feature have any variance (it
   was nought everywhere each time). MethodFailed. This is not "evidence of nought", which is case 3.
   For a real barrel it cannot happen with three or more legal earlier draws: LAST's first success is the overlap
   of draws 1 and 2 less `k^2 / n`, which is not a whole number in any real barrel (49/35, 1/20, 49/47), so its
   fortune is not nought at origin 3, where LAST speaks.
3. **Evidence of nought, neutral:** `G = 0` with `V > 0`: every score exactly +0.0. (In floating point an exact
   nought of G is not to be expected of real draws; the rule is fixed for the arithmetic and tested there.)
4. **Nothing to say at the target, neutral:** the target's feature nought everywhere: every score exactly +0.0.
5. **A broken calculation:** in route 2, the identity of the squares not holding: MethodFailed.

**The direct variant** has case 1 as it stands; a refusal only if no rule spoke at any earlier origin (it cannot
happen with two or more legal draws: LAST speaks from origin 2); and a neutral forecast, every score exactly +0.0,
where every weight is nought or the feature at the target is nought everywhere. It has no cases 3 and 5.

## 8. Tests, what the invented draws showed, cost and limits

**Tests (the build).**

- The known answers A to G by both routes; A's four variants and G's two against the exact fractions.
- **The routes** at every prefix of invented histories of the three barrels and of toy barrels, all three fortune
  variants:
  scores within the tolerance; G and V compared as well (G against an absolute floor where it is near nought, not
  relative to a tiny G). Floating comparisons use the tolerance, never equality of bits; **exact** are only the ties
  of numbers with equal raw values and the noughts of silent rules.
- Every rule's success has mean 0 and variance 1 over every possible next draw (toy barrels); a silent rule's
  values and success are exactly nought; the spans share no draw (a change in one span's draws moves only that
  rule's raw values).
- **No leakage:** changing a later draw leaves every earlier origin's rules, successes, fortunes and sums alone;
  a fortune first shows a success at the next origin.
- The identity of the squares at every prefix for the two variants with lambda above nought, by the convention
  of section 5. **A fault the identity itself must catch** (the reviewer's C03): at lambda 1 the identity
  telescopes to the final fortunes, so a fault that leaves them unchanged would pass it. The controlled wrong
  state therefore changes the final fortune inside route 2's own calculation; for each of the two variants the
  clean record is accepted, the fault is refused by the identity (MethodFailed naming it, not a score mismatch),
  verify turns that into ValueError, and the clean record is accepted again. For lambda 0 there is no identity:
  known answer A by hand, the matrix against the recursion, and a planted wrong origin.
- **Independent final arithmetic** (E75-B01): with route 1's final scoring made wrong in scale or sign and held
  so through compute and verify, verify refuses, for each variant; and the planted fault "route 2 uses route 1's
  scoring" makes that test fail.
- **Neutral and refusal fixtures at the arithmetic** (E75-C01): evidence 0.0 and -0.0 with a scale above nought
  and an unequal feature give every score +0.0 by each route's own scoring; a scale of nought is refused by each.
- Renaming the numbers renames the scores (within the tolerance; exactly for the ties). Both signs of strength
  occur on invented histories, for each variant.
- **The direct variant:** its two routes at every prefix; a silent origin adds nothing to a rule's total and is
  not counted; a rule's weight at an origin holds no success of that origin or later (changing a later draw
  leaves it alone); its scores are the feature as it stands (no strength multiplied on); renaming; its refusal
  and neutral cases; the held wrong-scoring test and the "route 2 uses route 1's scoring" plant, as for the
  others.
- The five cases of section 7; the public minimum (103 and 104) in both games, for each variant.
- Planted faults, each caught by a test, **and each checked to plant what it says** (the lesson of E_075): a
  fortune updated before its draw is scored; a span one draw too long or too short; RECENT and LONG sharing a
  draw; the scale without the factor c; a silent rule dividing by nought; the discount applied to the new success;
  lambda of one variant used for another; the sign of the strength lost; V = 0 not refused; the identity not
  required; the tolerance widened; the minimum read as 103; and for the direct variant: a silent origin counted;
  the current success taken into the weight before the feature is formed; the total not divided by the count; a
  fitted strength multiplied on.
- The template's generic tests.

**Fair draws** (200 invented histories a barrel and variant; hits a draw of the top and worst lists):

| Barrel | Variant | Top | Worst | Chance (standard error) | G / sqrt(V): mean, spread |
|---|---|---|---|---|---|
| Powerball main | memory 1 | 1.4043 | 1.3977 | 1.4000 (0.0039) | +0.14, 1.11 |
| Powerball main | memory 13 | 1.3989 | 1.3995 | 1.4000 (0.0036) | -0.06, 0.96 |
| Powerball main | full memory | 1.4051 | 1.3985 | 1.4000 (0.0040) | -0.23, 1.04 |
| the ball | memory 1 | 0.0504 | 0.0490 | 0.0500 (0.0009) | +0.00, 1.01 |
| the ball | memory 13 | 0.0509 | 0.0487 | 0.0500 (0.0009) | -0.05, 1.00 |
| the ball | full memory | 0.0508 | 0.0497 | 0.0500 (0.0009) | -0.31, 1.09 |
| Oz Lotto main | memory 1 | 1.0532 | 1.0403 | 1.0426 (0.0054) | +0.03, 1.05 |
| Oz Lotto main | memory 13 | 1.0418 | 1.0408 | 1.0426 (0.0053) | -0.02, 1.02 |
| Oz Lotto main | full memory | 1.0418 | 1.0389 | 1.0426 (0.0054) | -0.27, 1.01 |

| Powerball main | direct | 1.3967 | 1.4003 | 1.4000 (0.0036) | not applicable |
| the ball | direct | 0.0502 | 0.0519 | 0.0500 (0.0008) | not applicable |
| Oz Lotto main | direct | 1.0389 | 1.0425 | 1.0426 (0.0055) | not applicable |

One row stood two standard errors high (Oz Lotto, memory 1, top list). Run again with 1,500 histories: Oz Lotto
1.0409 and 1.0419 against 1.0426 (standard error 0.0020), Powerball main 1.4001 and 1.3991 against 1.4000 (0.0013);
the ratio's mean +0.006 and +0.002. Chance. Another stood more than two off (the ball, direct, worst list); with
1,500 histories 0.0501 and 0.0498 against 0.0500 (0.0003). Chance. The full-memory rows' negative means are the
leaning of 2.5, not a fault.

**Invented worlds** (40 histories each; every draw drawn from the product-weight law named, by exact sequential
probabilities computed in floating point; "moved" is the standard deviation across numbers of the true chance of
being drawn, relative to fair; each cell is top list / worst list hits a draw, and in brackets the share of
scored origins at which the strength was above nought; standard errors about 0.009, 0.002 and 0.013 in the three
barrels; chance is 1.400 hits a draw for Powerball main, 0.050 for the ball, 1.043 for Oz Lotto main). *Hot
numbers:* a fifth of the numbers carry the weight (fixed, or a new fifth every 52 draws). *Repeat last:* the
weight on the numbers of the last draw; *repeat/avoid:* that weight, then its inverse, the sign turning every 26
draws ("26s"), at random (a turn after 20 draws on average) or at each draw. *Follow/shun recent:* the weight on a
number's standardised count in the last 13 draws, its sign turning every 26 draws. The Powerball main rows show
both strengths tried; the other barrels the stronger (the output has all).

| World | Barrel | moved | memory 1 | memory 13 | full memory |
|---|---|---|---|---|---|
| hot numbers, fixed | PB main | 5.1% | 1.408 / 1.407 (58%) | 1.413 / 1.405 (57%) | 1.402 / 1.402 (55%) |
| hot numbers, fixed | PB main | 10.4% | 1.430 / 1.428 (65%) | 1.462 / 1.397 (77%) | 1.515 / 1.364 (82%) |
| hot numbers, new set per 52 | PB main | 10.4% | 1.408 / 1.412 (36%) | 1.406 / 1.412 (43%) | 1.407 / 1.403 (47%) |
| hot numbers, new set per 52 | PB main | 21.8% | 1.428 / 1.418 (76%) | 1.488 / 1.354 (95%) | 1.539 / 1.315 (98%) |
| repeat last, always | PB main | 5.1% | 1.438 / 1.425 (65%) | 1.447 / 1.406 (72%) | 1.500 / 1.395 (84%) |
| repeat last, always | PB main | 10.4% | 1.499 / 1.414 (96%) | 1.596 / 1.336 (100%) | 1.688 / 1.326 (100%) |
| repeat/avoid last: 26s | PB main | 8.2% | 1.407 / 1.407 (63%) | 1.409 / 1.392 (76%) | 1.415 / 1.396 (32%) |
| repeat/avoid last: 26s | PB main | 16.4% | 1.481 / 1.354 (98%) | 1.502 / 1.345 (98%) | 1.424 / 1.409 (63%) |
| repeat/avoid last: random | PB main | 8.2% | 1.425 / 1.399 (69%) | 1.445 / 1.386 (73%) | 1.421 / 1.402 (53%) |
| repeat/avoid last: random | PB main | 16.4% | 1.479 / 1.351 (94%) | 1.521 / 1.294 (98%) | 1.428 / 1.390 (61%) |
| repeat/avoid last: each draw | PB main | 8.2% | 1.402 / 1.390 (32%) | 1.409 / 1.403 (45%) | 1.408 / 1.400 (45%) |
| repeat/avoid last: each draw | PB main | 16.4% | 1.461 / 1.340 (5%) | 1.404 / 1.402 (40%) | 1.405 / 1.411 (54%) |
| follow/shun recent: 26s | PB main | 4.9% | 1.409 / 1.408 (57%) | 1.402 / 1.406 (61%) | 1.412 / 1.399 (40%) |
| follow/shun recent: 26s | PB main | 9.9% | 1.419 / 1.390 (71%) | 1.413 / 1.387 (80%) | 1.403 / 1.401 (35%) |
| hot numbers, fixed | PB ball | 41.7% | 0.064 / 0.063 (81%) | 0.078 / 0.044 (97%) | 0.087 / 0.042 (98%) |
| hot numbers, new set per 52 | PB ball | 93.2% | 0.080 / 0.066 (100%) | 0.109 / 0.037 (100%) | 0.117 / 0.032 (100%) |
| repeat last, always | PB ball | 26.9% | 0.053 / 0.053 (80%) | 0.083 / 0.055 (95%) | 0.103 / 0.050 (97%) |
| repeat/avoid last: 26s | PB ball | 37.4% | 0.059 / 0.048 (91%) | 0.083 / 0.057 (94%) | 0.094 / 0.048 (95%) |
| repeat/avoid last: random | PB ball | 35.8% | 0.059 / 0.050 (88%) | 0.087 / 0.047 (96%) | 0.084 / 0.051 (84%) |
| repeat/avoid last: each draw | PB ball | 37.4% | 0.048 / 0.053 (45%) | 0.075 / 0.055 (85%) | 0.092 / 0.053 (91%) |
| follow/shun recent: 26s | PB ball | 36.2% | 0.062 / 0.054 (83%) | 0.063 / 0.051 (96%) | 0.059 / 0.057 (62%) |
| hot numbers, fixed | Oz main | 10.9% | 1.061 / 1.075 (64%) | 1.082 / 1.028 (62%) | 1.103 / 1.038 (63%) |
| hot numbers, new set per 52 | Oz main | 23.1% | 1.085 / 1.064 (80%) | 1.109 / 1.043 (85%) | 1.124 / 1.002 (91%) |
| repeat last, always | Oz main | 10.0% | 1.114 / 1.057 (82%) | 1.202 / 1.016 (94%) | 1.275 / 1.025 (99%) |
| repeat/avoid last: 26s | Oz main | 15.9% | 1.126 / 1.012 (97%) | 1.113 / 1.018 (99%) | 1.064 / 1.051 (47%) |
| repeat/avoid last: random | Oz main | 15.5% | 1.110 / 1.036 (90%) | 1.130 / 0.999 (97%) | 1.072 / 1.046 (68%) |
| repeat/avoid last: each draw | Oz main | 15.1% | 1.080 / 1.010 (13%) | 1.040 / 1.042 (37%) | 1.067 / 1.051 (45%) |
| follow/shun recent: 26s | Oz main | 10.5% | 1.053 / 1.041 (75%) | 1.045 / 1.029 (76%) | 1.071 / 1.050 (40%) |

Read plainly, **for the settings tried only.** Of the three fortune variants, fixed effects showed most in the full
memory and least in memory 1; spells of 26 draws and random spells showed in memories 1 and 13 and hardly in the
full memory; a turn-about at every draw showed only in memory 1, as a negative strength; at the weaker setting of
each world little showed, but for the fixed repeat of the last draw (in the full memory) and, faintly, the random
turns (in memory 13); the one-ball barrel showed only strong worlds, and there even a turn-about read as a fixed
effect in the longer memories (a strong weight on one ball in twenty is not undone by its inverse). No threshold is
claimed and no comparison with any other family's invented worlds is meant. The scratch broke ties at random, scored
lists of k numbers (one in the ball barrel) and used its own walk-forward; the project's evaluator orders ties by
TIE_SHA256_V1 and has measures of its own. These tables inform and never gate.

**The panel** (difference 2; Powerball main sizes). The mean size of the correlation between two rules' values
across the numbers, at origins 104 on: the three spans 0.13 to 0.14 between every pair (what independent rules
give by chance); turn 1's four: recency with the last-13 count 0.59, recency with the last draw 0.47, the last-13
count with the all-history count 0.25, the others 0.15 to 0.28; and at the ninth origin the last-13 and
all-history counts are the same rule (1.00). In four invented worlds (memory 13) the two panels saw much the same:
top-list hits 1.490 and 1.494 (repeat then avoid, turns of 26), 1.428 and 1.410 (follow then shun the recently
drawn), 1.467 and 1.458 (fixed hot numbers), 1.395 and 1.402 (fair).

**The memory** (difference 3; Powerball main sizes; top-list hits; chance 1.40):

| World | 1 | 2 | 4 | 13 | 26 | 52 | full |
|---|---|---|---|---|---|---|---|
| repeat, then avoid, the last draw: turn about each draw | 1.467 | 1.428 | 1.411 | 1.416 | 1.413 | 1.404 | 1.423 |
| repeat, then avoid, the last draw: turns of 26 | 1.507 | 1.547 | 1.557 | 1.500 | 1.442 | 1.427 | 1.437 |
| repeat or avoid the last draw: random turns | 1.482 | 1.523 | 1.539 | 1.530 | 1.505 | 1.477 | 1.434 |
| hot numbers, fixed | 1.426 | 1.448 | 1.445 | 1.466 | 1.483 | 1.507 | 1.511 |
| repeat the last draw, always | 1.501 | 1.535 | 1.554 | 1.619 | 1.655 | 1.680 | 1.696 |

Memory 1 alone saw the turn-about (its strength was below nought at 97% of origins); 52 was close to full memory
in every row; memories of 2 and 4 draws did best in the spells of these particular worlds. The three proposed (1,
13, all) were chosen to stand for three kinds of time (the last draw, a quarter of a year, everything), not for
their figures here: the worlds are mine, and picking memories by them would be tuning to invented draws.

**The direct variant** (difference 4): its formula and its table beside the three memories are in 2.4; its
fair-draw rows are in the table above. It was not run in the large table of invented worlds above (those rows
are v0.1's, kept unchanged); the paired run of 2.4 is what there is.

**The form with each success less its own running mean** (memory 13; Powerball main sizes): fixed
hot numbers 1.437 against 1.467 as specified (the ratio +0.61 against +1.68), and the two worlds of turns
unchanged (1.485 against 1.490; 1.429 against 1.428). It takes a fixed bias partly out, as intended; it adds a
rule and a running mean; kept for later.

**Cost** (the cloud; one forecast of one barrel at full length): route 1 0.004 to 0.008 second, route 2 0.003 to
0.006; the direct variant route 1 0.004 to 0.007, route 2 0.001. A first fill (349 targets in each Powerball barrel,
136 in Oz Lotto, four variants, both routes) is well under a minute of summed calculation here. E_075's numpy route
ran two to three times slower on the owner's 3900X than estimated in the cloud; ten times this estimate would still
be a few minutes. Whether that is acceptable is the owner's to say.

**Limits, stated plainly.**

- **Second order, so weak.** In the main barrels the turning worlds showed plainly where they moved a number's
  chance by about a sixth, and faintly or not at all at about a twelfth, at these lengths; and no first-order
  effect has been established in the real draws.
- **A strength is not proof of spells** (2.4): a fixed bias can raise fortunes too. The comparisons (between the
  memories; with the direct variant) are indications only, on invented and on real draws alike, and the
  full-memory variant is not a first-order method.
- **The direct variant is a marginal fit:** rule by rule, not jointly; where two rules agree by chance their
  weights add; its early weights rest on few origins. It is a control, not a claim to the best first-order
  method on these rules.
- **One shared strength:** a rule with momentum and a rule with reversion may cancel.
- **Three rules only, on counts:** a spell in some other rule's success (age, sums, patterns) is not seen.
- Memory 13 is nearly blind to a turn-about at every draw; memory 1 sees one lag only.
- The ratio G / sqrt(V) is descriptive and, for the full memory, leans below nought under fair draws (2.5).
- Floating point: the tolerance of section 5; scores closer than rounding could be ordered differently on two
  PCs, as for every installed method that uses floating point.

## 9. Kept for later (named, not built now), dependencies and output

**Kept for later:** a jointly fitted or residualised reference; a strength for each rule; memories of 2, 4, 26 and
52 draws; a rule by age (recency) and turn 1's panel of four; fortunes of each success less the rule's own running
mean; a panel of other rules of thumb; the catalogue's own E_56 (a time-varying mixture of the installed methods'
stored forecasts), which would need the engine's help and a decision of its own.

**Files** (the build, on its own GO): `a_p_r_i_r_DEV/src/methods/E_056/` (`__init__.py`, `core_v1.py`,
`variants.py`, the four variant folders each with `method.py` and `VARIANT.json`), made from the template;
`a_p_r_i_r_DEV/tests/test_research_method_E_056.py`. numpy (route 2 only) and the standard library, as other
installed families; **no new dependency**; no shared helper; nothing existing changed (entry 1119); no engine,
updater, reporting, installer or root file touched, so no tree recalculates anything but the four new variants.
A forecast holds a float score for every number of each barrel that has 104 earlier draws; no probabilities; no
diagnostics. The trees would then hold 97 methods in 36 families.

END.
