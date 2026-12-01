# Method specification: family E_45 - Delay-Embedded Nearest-Analogue Forecast (candidate v0.2)

1 December 2026, the Claude web chat (v0.1 on Fable, High; v0.2 on Opus), on the owner's GO for the specification
(decision log entry 561). **Status: CANDIDATE for the reviewer's focused reading and the owner's ratification. No code
is written or authorised.** v0.2 takes in the reviewer's CONDITIONAL PASS of v0.1 (`e0ee1e1`) and its focused
corrections E45-C01 to E45-C03 (its turn 5,
`exchange/ChatGPT_Stage6_Turn5_E45_Review_and_Pilot_Wave_Comparison_v0_1_20261201.md` section A): section 4 (the
prefix and the contract), section 6 (answers E to H), sections 8 to 10 (the original scope kept, the wording of the
limits and of Q3). The calculation is unchanged. It follows
`a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md` (RAT-102). Its source is the owner's Method B
(`doc/GASI_thought_experiments/Proposal_Methods_A_and_B_FROM_GAIS_v0.1.md` section 4; the operations manual's Appendix
D.3), mapped to R2's E_45 (reminder R-001).

## 1. Identity

- **Family:** E_45, Delay-Embedded Nearest-Analogue Forecast. Folder `src/methods/E_045/`; `METHOD_ID = 'E_45'`.
- **Variants (names proposed, for the owner to give):**

| Variant | Draws in a situation (E) | Nearest wanted (k = E + 1) | Needs earlier draws |
|---|---|---|---|
| `ANALOG_E2_K3_V1` (primary, declared in advance) | 2 | 3 | 52 |
| `ANALOG_E3_K4_V1` (secondary) | 3 | 4 | 52 |

- Both games; every barrel of the game, each on its own. The unordered view, no dates. Scores only.
- **Not in this family:** a situation of one draw (that is E_27, a separate identity); weights over the whole
  library (that is E_46's ground, the S-map). E = 4 is left for a later variant if wanted.

## 2. The question and the idea

**The question.** Do the draws carry any memory of whole situations: when the last few draws resemble the last
few draws of some earlier time, does the next draw tend to resemble what came next then?

**Established mathematics.** If a series is produced by a deterministic system of low dimension, its state can be
rebuilt from delayed copies of what is observed (Packard and others 1980; Takens 1981), and the future can be
forecast from the futures of the nearest past states: Lorenz's method of analogues (1969), and simplex projection
with E + 1 neighbours (Sugihara and May 1990), designed for short series.

**The speculative hypothesis.** That a lottery draw has such a component at all. Under fair draws the next draw is
independent of the past, every score here is noise, and the method has no edge: its TOP ticket has the fair mean
number of hits whatever the history (checked on invented fair histories, section 8).

**Relation to what is built.** All 40 installed variants score a number from that number's own history. This is
the first method in which the whole of one draw bears on every number's score for the next: it opens coupling
between numbers across draws. It overlaps no installed method.

**A known weakness, said in advance** (as the owner's proposal did). Two fair draws share few numbers (1.4 of 7
in Powerball, 1.04 in Oz Lotto), so the nearest past situations are only a little nearer than the rest. On
invented fair Powerball histories of 450 draws the nearest situations share about 6 of a possible 14 numbers
(E = 2). A null result is therefore weak evidence against whole-draw memory, and should be read so.

## 3. The calculation

Everything below is for **one barrel of one game at one target**, in whole numbers only.

**What is read.** The barrel's numbers at each earlier draw, oldest first: D_1, ..., D_T (T earlier draws; each
D_t a set: seven numbers for a main barrel, one for the Powerball barrel). Nothing else. D_1 to D_T are the
engine's permitted view: the game's accepted draws from its first draw up to the one before the target, at
consecutive draw numbers (section 4). Indices count draws, never dates.

**Step 1, enough history.** If T < 52 the method answers "too little history" (section 7).

**Step 2, the present situation and the library.** The present situation is the last E draws,
(D_T, D_(T-1), ..., D_(T-E+1)). The library is every earlier position s with E <= s <= T - 1: its situation is
(D_s, D_(s-1), ..., D_(s-E+1)) and **its successor, D_(s+1), is already known.** There are T - E of them.

**Step 3, likeness.** The likeness of library position s to the present is the total number of shared numbers,
draw against draw at the same lag:

    O(s) = sum over j = 0 .. E-1 of | D_(T-j) intersect D_(s-j) |

a whole number from 0 to E times the barrel's draw size. (For sets of equal size this is the Hamming distance of
the owner's proposal turned round: distance = 2 * (E * size - O(s)). Largest likeness is smallest distance.)

**Step 4, the nearest set, ties included.** Let theta be the k-th largest of the values O(s) over the library
(counting repeats). The nearest set is **every** position with O(s) >= theta. It has at least k members, and more
whenever positions tie at the boundary. No tie is broken and nothing is random.

**Step 5, the votes.** A position in the nearest set has weight w(s) = 2 ^ (O(s) - theta): 1 at the boundary,
doubled for each further shared number. Each number's score is the weight of the positions whose successor holds it:

    score(i) = sum over s in the nearest set of w(s) * [ i is in D_(s+1) ]      for every number i of the barrel

**What a score means.** A whole number, 0 or more; **higher is better** (more, or closer, past analogues were
followed by a draw holding that number). It is not a probability, and none is returned.

**Ties.** Equal scores are common (most numbers score 0) and are returned exactly as they are; the engine's
ratified tie rule orders them, and TOP and WORST come from that one ranking.

**Numerical treatment.** Python whole numbers throughout: no floating point, no rounding, no iteration.

**Why these choices** (each is a question for the reviewer and the owner, section 10):

- *Ties included, not broken.* The proposal offered "equal fractional weight, or seeded random selection". With
  whole-number likenesses ties at the boundary are the rule, not the exception; including them all is exact,
  needs no seed, and is the template's deterministic interface.
- *Doubling weights.* The proposal's weight exp(-d / d_min) needs floating point, whose last digit can decide a
  tie, and here it is nearly flat (about 1.15 times per shared number when d_min is 14). Doubling keeps "closer
  counts more" in exact arithmetic.
- *The Powerball barrel by equality of the number.* The proposal used the numerical difference of the Powerball
  values. A ball's number is a label; treating 7 as closer to 8 than to 20 assumes an order the machine does not
  know. The set likeness above, applied to a set of one, is "the same number or not", the same rule as the main
  barrel. (The numerical order is what the forbidden ordinal patterns question is about; section 9.)
- *Barrels separate.* The main barrel's situations use main numbers only, the Powerball's its own.

## 4. Earlier draws only, determinism, and the contract

**The prefix (E45-C03).** The engine's reader builds the permitted view from the game's accepted results file and
refuses a prefix with a missing or nonconsecutive draw (`research/reader.py`, `_parse_prefix`: "missing or
nonconsecutive prefix draw"). So D_1 to D_T are consecutive draw numbers ending at the one before the target, and a
position's successor D_(s+1) is the next draw in that sense. Position T - 1 may use D_T, the newest earlier draw,
as its successor, and neighbouring situations may share draws: both are allowed by Method B and by N-1, and are no
look-ahead. A variant that keeps situations apart would be a different hypothesis, not a safeguard.

**The contract, unchanged from the template.** The template's `_config(task, view)` checks are kept as they are
(this family, a known variant, the unordered view without dates, a view built for this task). Every valid forecast
gives every number of the barrel's full range (Powerball main 1 to 35 and its barrel 1 to 20; Oz Lotto main 1 to
47) a genuine Python whole-number score, and no probability vector. verify() keeps the template's contract: the
record's exact scores, no probability, and the short-history record when there is too little history. No
validation code beyond the template's and the engine's.

**Size of a score.** At most (T - E) times 2 ^ (E times the draw size): for E = 3, seven numbers and 450 earlier
draws, below 10 ^ 9, far inside the engine's 64-bit whole-number limit.

**Earlier draws only.** The engine gives the method the draws before the target and nothing else; the method reads
`view.simple_rows()`, reads no file, clock, network or random source, and keeps nothing between calls. The last draw
used as a successor is D_T, the newest earlier draw. Deterministic: the same view gives the same scores, to the last
digit, anywhere.

**A property the tests use.** The calculation knows numbers only as labels: renaming the numbers of a barrel by
any permutation, in every earlier draw, renames the scores in the same way and changes nothing else.

## 5. The second, independent check

`verify()` works the scores out again by a differently written route and refuses the record if any differs:

- compute: Python sets; likenesses by set intersection; theta by sorting the likenesses; votes position by position.
- verify: each draw packed into one whole number as a bit mask; likeness by counting the bits of the AND; theta by
  counting positions at each likeness value from the top down until k are reached; scores number by number.

## 6. Known answers (worked by hand from section 3; cross-checked by a scratch calculation that is not the method)

**A. A toy barrel 1 to 8, two numbers a draw, E = 2, k = 3.** Earlier draws, oldest first:
{1,2} {3,4} {1,2} {3,5} {1,6} {3,4} {1,2}. The present situation is ({1,2}, {3,4}).

| s | situation (D_s, D_(s-1)) | O(s) | successor |
|---|---|---|---|
| 2 | ({3,4}, {1,2}) | 0 + 0 = 0 | {1,2} |
| 3 | ({1,2}, {3,4}) | 2 + 2 = 4 | {3,5} |
| 4 | ({3,5}, {1,2}) | 0 + 0 = 0 | {1,6} |
| 5 | ({1,6}, {3,5}) | 1 + 1 = 2 | {3,4} |
| 6 | ({3,4}, {1,6}) | 0 + 0 = 0 | {1,2} |

The likenesses in order are 4, 2, 0, 0, 0; the third is 0, so theta = 0 and all five are in the nearest set (three
tie at the boundary). Weights 1, 16, 1, 4, 1. **Scores: 1: 3; 2: 2; 3: 20; 4: 4; 5: 16; 6: 1; 7: 0; 8: 0.**

**B. A change to an earlier draw.** Change the fourth draw from {3,5} to {3,7}. Position 3's successor is now
{3,7}; the likenesses are unchanged (positions 4 and 5 still give 0 and 2). **Scores: 5 falls from 16 to 0, 7 rises
from 0 to 16;** the rest as in A.

**C. A barrel of one number, 1 to 8, E = 2, k = 3.** Earlier draws 3, 5, 3, 7, 3, 5; the present situation (5, 3).
Likenesses of positions 2 to 5: 2, 0, 1, 0, with successors 3, 7, 3, 5. theta = 0; weights 4, 1, 2, 1.
**Scores: 3: 6; 5: 1; 7: 1; the rest 0.**

**D. Three draws in a situation, E = 3, k = 4.** Toy barrel 1 to 8; earlier draws
{1,2} {3,4} {5,6} {1,2} {3,4} {5,7} {1,2} {3,4}; the present situation ({3,4}, {1,2}, {5,7}). Positions 3 to 7 have
likenesses 0, 0, 5, 0, 0 (position 5: 2 + 2 + 1) and successors {1,2} {3,4} {5,7} {1,2} {3,4}. theta = 0;
weights 1, 1, 32, 1, 1. **Scores: 1: 2; 2: 2; 3: 2; 4: 2; 5: 32; 7: 32; 6: 0; 8: 0.**

**E. Through the engine, Powerball, 52 earlier draws that repeat.** Main numbers in five blocks, A = 1 to 7,
B = 8 to 14, C = 15 to 21, D = 22 to 28, E = 29 to 35, drawn in turn A, B, C, D, E, A, ...; the Powerball 1, 2, 3, 4,
1, ... in turn. Draws 51 and 52 are A and B with Powerballs 3 and 4.
- `ANALOG_E2_K3_V1`, main: the ten positions 2, 7, ..., 47 match exactly (likeness 14), each followed by C; every
  other position has likeness 0. theta = 14. **Scores: 15 to 21 score 10 each; every other number 0.**
- `ANALOG_E2_K3_V1`, Powerball: the twelve positions 4, 8, ..., 48 match (likeness 2), each followed by 1. **Score:
  1 scores 12; every other number 0.**
- `ANALOG_E3_K4_V1`, main: position 2 has no third draw behind it, so nine positions, 7, 12, ..., 47, match
  (likeness 21). **Scores: 15 to 21 score 9 each; every other number 0.**
- `ANALOG_E3_K4_V1`, Powerball (E45-C01): the same twelve positions 4, 8, ..., 48 match (likeness 3), each followed
  by 1. **Score: 1 scores 12; every other number 0.**

**F. Through the engine, Oz Lotto, 52 earlier draws that repeat** (E45-C01; the reviewer's fixture). Main numbers
in six blocks, A = 1 to 7, B = 8 to 14, C = 15 to 21, D = 22 to 28, E = 29 to 35, F = 36 to 42, drawn in turn A to F;
43 to 47 are legal numbers never drawn. Draws 50, 51 and 52 are B, C and D. The method sees no supplementary number.
- Both variants: the eight positions 4, 10, ..., 46 match exactly (likeness 14 for E = 2, 21 for E = 3), each
  followed by E; every other position has likeness 0. **Scores: 29 to 35 score 8 each; every other number, 43 to 47
  among them, 0.**

**G. Too little history.** With 51 earlier draws both variants answer "too little history", in both games.

**H. A further exact check, for the tests if useful.** In every barrel the scores add up to the draw size times the
sum of the weights of the nearest set (each successor gives each of its numbers the same weight): in A, 2 x 23 = 46.

## 7. Refusals

- Fewer than 52 earlier draws: `MethodOutput(barrels={})`, recorded by the engine as NO_FORECAST,
  INSUFFICIENT_HISTORY. With 52 the library has at least 49 positions, more than k.
- The mathematics always gives an answer once there is enough history; the method never raises MethodFailed.
- Any view but the unordered one without dates, a task of another family, an unknown variant, or a view not built
  for the task: refused as the template's `_config` refuses them.

## 8. Tests and limits

**Tests.** The template's generic cases with this family's invented draws (answers E and F), and the family's own
known answers A to D on the calculation. Each rule with its planted fault:

| Rule | The fault planted |
|---|---|
| likeness compares draw against draw at the same lag | the lags crossed, or only the newest draw compared |
| the library stops at T - 1 (a successor must exist) and starts at E | position T, or position E - 1, included |
| the successor is D_(s+1) | the position's own draw D_s votes |
| ties at the boundary are all included | the nearest set cut at exactly k |
| each further shared number doubles the weight | equal weights; a weight of O(s) |
| every number of the barrel gets a score | numbers with no vote left out |
| barrels are separate | the Powerball barrel reads the main numbers |
| renaming the numbers renames the scores | a rule that uses a number's value |
| a change before the target changes a score; one at or after it changes nothing | (answer B; the generic case) |
| the two routes agree | each route altered in turn, so that verify() refuses |

**Checked on invented histories (a scratch calculation; a sanity check, never a gate):**
- fair draws, 450 earlier draws, 3,000 histories: the TOP ticket's mean main hits 1.382 +/- 0.018 (fair 1.400);
  the Powerball 0.052 +/- 0.004 (fair 0.050). No built-in edge.
- a planted memory (with chance q the next draw repeats the successor of the most similar earlier situation):
  mean TOP hits 1.61 at q = 0.1 and 2.57 at q = 0.3 (fair 1.40). The method finds such memory if it is there.
- typical sizes at 450 Powerball draws: the nearest set has about 9 positions (3 to 17) and about 6 distinct score
  values a barrel; in the Powerball barrel about 43 positions, because "the same number at the same lag" ties often.

**Computing.** One target costs about T set comparisons a variant: a full history of 450 targets is some 200,000
comparisons, seconds. A new method needs only its own forecasts and scores; **no engine file changes, so no rebuild of
the 40 installed variants.** The reports are remade for every draw, since two variants add four tracks a game (about
ten minutes on the owner's PC, as at entry 546); the tests in scope and the yardstick lines of the reports move with
the number of tracks.

**The fair law (the reviewer's point).** Whatever the history, under fair draws the next draw is independent of the
TOP ticket chosen, so its main hits follow the usual hypergeometric law and its Powerball hit is 1 in 20 exactly,
however large the tie groups. The invented-history figures above are a sanity check, not the null.

**Limits.** The weakness of section 2. The settings (E = 2 and 3, k = E + 1, doubling, 52) were chosen with the
history in view, as were all methods' here: the owner's proposal fixed E = 2 as primary in October 2026; the exact
arithmetic, the tie-inclusive set and the doubling are choices of this specification, made without looking at how
any setting scores. **Its walk-forward history is scored in the ordinary way and is exploratory evidence; draws
after the method is installed, never seen by anyone when it was specified, give the confirmatory evidence.**

## 9. Kept for later: the original Method B scope not built now (E45-C02)

Nothing below is rejected, and nothing is authorised by this specification. Each is a separate later decision.

- **The forbidden ordinal patterns question (B2)**: orders 3, 4 and 5 of the draw sum and of the Powerball value
  (and of a drawn-order series, if one is ever adopted); the tie rule and its sensitivity version; the nesting check;
  the counts compared with simulated fair histories. A diagnostic, not a forecast, never mixed into the predictor.
  Its p-values would be estimated by simulation, not exact, even though the simulated law is exact.
- **The scalar skill curves (B1 on S1 and S2)**: forecast skill against E and against horizons of 1 to 3 draws, the
  Sugihara-May test of determinism. A diagnostic.
- **Variants of this family not built now**: E = 4; the proposal's weight exp(-d / d_min); the Powerball barrel by
  numerical difference; equal fractional weights at the boundary. Each a possible later variant at the owner's
  preference, with its own name.
- **Other identities**: a situation of one draw is E_27; whole-library local weighting is E_46 (the S-map).
- **The overlap-of-successors precursor**: a research idea in its own right, never a gate.

## 10. Questions for the owner (the reviewer recommends YES to all six, turn 5)

| # | Question | Claude recommends | The other choice |
|---|---|---|---|
| Q1 | The weights | doubling, exact: a declared reference choice, not the canonical simplex weighting | equal weights; or the proposal's exp(-d / d_min) in floating point (a later variant) |
| Q2 | The Powerball barrel's likeness | the same number or not (labels): a departure from the proposal, the owner's choice | the proposal's numerical difference (a later variant) |
| Q3 | Ties at the boundary | all included, each at the boundary weight 1: a declared choice of this variant, not the same as the proposal's equal fractional weights | equal fractional weights (a later variant); or a seeded draw (needs the seed facility, not built) |
| Q4 | Variants now | E = 2 (primary) and E = 3 | add E = 4; or E = 2 alone |
| Q5 | The minimum history | 52 for both, as the proposal | E + k (forecasts from the earliest draw possible) |
| Q6 | The variant names | `ANALOG_E2_K3_V1`, `ANALOG_E3_K4_V1` | the owner's own |

## 11. Dependencies and output

`src/methods/E_045/`: `__init__.py`; `core_v1.py` (compute and verify); `variants.py` (E, k, the minimum);
`ANALOG_E2_K3_V1/` and `ANALOG_E3_K4_V1/`, each a `method.py` and a `VARIANT.json`; no helper beyond the template's
`_common` modules. `tests/test_research_method_E_045.py`. A forecast holds, for each barrel, a whole-number score for
every number, the ranking, TOP and WORST, and no probability vector. Method template impact: none (the checked
view, deterministic, scores for every number, both games). No other registry, form or release step.

END.
