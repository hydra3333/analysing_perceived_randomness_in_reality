# Method specification v0.2, RATIFIED (RAT-178): E_40 - Nonlinear Phase and Periodicity Maps (pulse-coupled clocks)

**RATIFIED by the project owner, RAT-178, 15 December 2026, 18:28 (decision log entry 1197)**, with its seventeen
differences (section 0A), the family number E_040, the variants `PCO_OWN_CLOCK_V1`,
`PCO_COUPLED_IDENTICAL_RESET_V1` and `PCO_COUPLED_HALF_RESET_V1` and the minimum 104 in both games; with the GO to
build: "once those small corrections are incorporated then E_40 is ratified to proceed to the build". The
reviewer's PASS of v0.2 (relayed 18:28) asked for two corrections of wording and one of a fixture, made here and
nowhere else: (1) section 2.2 item 2: across the bottom of the dial the reset sends two nearly identical clocks
**nearly half a turn** apart (v0.2 said a quarter); (2) answer H: the two clocks do not come to rest; **they run
round one exact cycle of five appearances, the second history two appearances behind the first, for ever**, and
the fixture is extended to the 105th appearance. No change to the algorithm. Otherwise unchanged from the candidate
`exchange/Claude_E40_Method_Specification_v0_2_20261215.md` (SHA-256
`e9596356d191eecdf60453c99e07a074b377df9ad22c180073c7a1e41a6fdb77`). **The owner's direction of the same time:**
repulsive pulse-coupled clocks are retained explicitly as a future variation to develop (the reviewer's priorities
section 0.13, `0f0a8a6`; R-042); the three variants here are unchanged.

Version v0.2, 15 December 2026: v0.1 (blob `30880351`, entry 1195) with the reviewer's CONDITIONAL PASS taken in
(relayed by the owner at 18:00; its five findings C01 to C05) and the owner's word of 18:00: "I agree with ChatGPT's
recommendations, including retaining all three variants and adopting symmetric integer rounding. GO for
specification v0.2". **One rule of the calculation changes (C02): the tug and the reset round symmetrically.** One
claim of v0.1 was false and is withdrawn (C01: an own clock does not always forget its past). Every figure was run
again under the new rule. Section 10 lists every change.

v0.1's header, kept: Version v0.1, 15 December 2026. Written by the Claude web chat **on Fable (High)**, on the
owner's GO for the specification (17:24, decision log entry 1194). Second in the owner's sequence of 15 December
(entry 1179), after E_73. Built from `a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md` and from
`exchange/Claude_E73_E40_Selection_Notes_20261215.md` (section 3: what the two AIs agreed for E_40). **It authorises
no code:** the build needs the reviewer's review, the owner's ratification with the differences of section 0A, and
then a separate build GO. The standing rule (entry 1119) holds: nothing existing changes; the family carries its own
code; template impact none. Judged on its own by the existing measures, rankings and workbook (entry 1121); full
history (entry 1120).

Every figure below comes from invented draws only: the scratch
`exchange/CLAUDE_WEB_TOOLS/e40/scratch_e40_pulse_coupled_clocks_v0_2.py` and everything it printed,
`exchange/CLAUDE_WEB_TOOLS/e40/scratch_e40_outputs_v0_2_20261215.txt` (v0.1's files are kept beside them). No real
draw was read in writing this.

## 0. In short, for the owner

- **The idea.** Every number of a barrel carries its own clock: a hand going round a dial. Every clock ticks on by
  the same amount at each draw. Being drawn pulls a number's own clock back toward the top of the dial (its "firing"
  point). And each drawn number tugs every undrawn number's clock toward where its own clock stood. Clocks coupled
  like this are known to fall into step by themselves (fireflies flashing together; Mirollo and Strogatz; Kuramoto).
  The next draw is read from the dial: numbers whose hands stand near one favoured position are favoured, and both
  that position and how strongly it counts are learned from the earlier draws. Nothing depends on the numbers'
  labels or their order: there is no ring of the numbers here. An analogy only; nothing says a draw machine does this.
- **Three variants,** two of them references that say what the third adds:
  1. **Own clock:** no tugging; each number's clock answers only to its own appearances. The reference for "does
     tugging between numbers add anything?" (E_21's question).
  2. **Coupled, identical reset:** tugging, and a drawn clock is sent right back to the top. The reference for
     "synchrony imposed by the reset": it turns out that every number then scores by its age alone (section 2.2).
  3. **Coupled, half reset:** tugging, and a drawn clock is pulled only half-way back. The model proper: clocks keep
     their individuality and any falling into step is their own doing.
- **Few unknowns, all learned from earlier draws only:** the clock's period (half, once or twice the average wait
  between a number's appearances), the strength of the tug (an eighth, a quarter or a half), and two strengths that
  together give the favoured dial position and how much it counts.
- **The reproducibility question is settled by exact arithmetic.** A dial has 1,048,576 whole steps and every clock
  moves in whole steps by whole-number rules, so the clocks' state is exactly the same on every PC and by both
  routes. Only the last reading of the dial uses floating point.
- **What it could see** (invented draws; section 8): where the clocks moved a number's true chance of being drawn
  by about 5 to 6 per cent, the right variant averaged 1.47 to 1.50 hits against chance's 1.40 on the Powerball
  main barrel and named the true settings in 60 to 75 invented worlds of 80; at 2.5 to 4 per cent it was barely
  above chance. The one-ball Powerball barrel needs far larger effects (about 19 per cent for 0.073 against
  0.050). Sensitivity to weaker effects has not been established.
- **Three honest properties, found while specifying (section 2):** with the identical reset the score is a function
  of a number's age alone; the own clock reads only the number's own gaps (usually as a fading memory, but not
  always: the reviewer showed that a clock's distant past can persist for ever); and **the clocks fall into step
  under perfectly fair draws** once the tug is strong enough, so synchrony is a property of the model and never
  evidence about the draws.
- **Cost:** small. A barrel's forecast takes about 0.04 second by the fast route and up to 0.2 second by the plain
  checking route in the cloud; the first fill of all three variants about three to four minutes of calculation in
  all, shared among the workers (section 8).

## 0A. Differences from what the owner decided or was shown before (entry 1036)

What he was shown is the selection notes' section 3, and v0.1's summary. Each line is new, or departs from the
notes; lines changed since v0.1 say so. Claude's recommendation is to accept each as written.

1. **Family `E_040`, three variants, names proposed:** `PCO_OWN_CLOCK_V1`, `PCO_COUPLED_IDENTICAL_RESET_V1`,
   `PCO_COUPLED_HALF_RESET_V1` (PCO: pulse-coupled oscillators). Minimum 104 earlier draws in both games.
2. **The two reference cases of the notes become variants 1 and 2, with one change:** the notes' first reference was
   "zero coupling with reset (a plain recurrence clock)". With an identical reset that is a sine wave of a number's
   age (a periodic age hazard) and is kept as a test reference only, not a variant; variant 1 is zero coupling with
   the half reset, so that variants 1 and 3 differ in the coupling alone. **Settled since v0.1: three variants,** the
   reviewer's recommendation and the owner's word (18:00); the plain recurrence clock stays a test reference.
3. **Exact whole-number arithmetic** (the notes offered it as one of two ways to settle reproducibility): 2^20
   steps a turn; every rule in whole numbers. **Changed in v0.2 (C02; the owner's word):** the tug is rounded to
   the nearest whole step, an exact half toward nought, and a reset keeps its part rounded toward nought, so that
   a pull forward and the same pull backward are treated alike (v0.1 rounded both downward).
4. **The tug is a triangle wave of the phase difference, not the notes' sine:** the sine with straight sides, which
   whole numbers represent exactly. It has the same sign everywhere and the same zeros.
5. **Attraction only, at three strengths (1/8, 1/4, 1/2), for this first family.** Repulsion was examined (no
   synchrony at any strength; when strong, the state carries single draws of the far past forward: section 2.4)
   and is **deferred, not dismissed** (changed in v0.2, C05): it is a meaningful hypothesis of its own, left out
   now to keep this family's grid small. Agreed by the reviewer and the owner.
6. **The reset is one fixed fraction, a half,** toward phase 0; a drawn clock is not tugged by the other drawn
   clocks in that draw.
7. **The favoured dial position is learned:** two strengths (for the cosine and the sine of the phase), one
   first-order step with a 2 by 2 matrix; E_73 fitted one strength and its sign.
8. **The periods are tied to the barrel:** 1/2, 1 and 2 times its mean wait n / k (Powerball main 2.5, 5 and 10
   draws; Powerball ball 10, 20, 40; Oz Lotto 3.36, 6.71, 13.43).
9. **Found: the identical reset makes the score a function of age alone** at every target, whatever the coupling
   (exact; section 2.2; the reviewer has proved it independently). Variant 2 is therefore an age method whose
   age-to-score map is made by the clocks' collective state (E_17's is a hazard refitted from the gaps: 2.6). This
   sharpens the notes' reason for the partial reset.
10. **Found: the own clock depends only on the number's own gaps** (kin to E_2 and E_72), usually the latest
    weighing most (line 12).
11. **Found: synchrony arises under fair draws.** No synchrony measure is computed in production or put out; the
    scratch's measures inform and never gate.
12. **The start is every clock at phase 0. Corrected in v0.2 (C01; v0.1 was wrong):** v0.1 said that with the half
    reset the start and any early draw are forgotten after about 20 of a number's appearances. That is false in
    general. The half reset halves the difference between two pasts of a clock only while both phases lie on the same
    side of the bottom of the dial; across the bottom it sends them apart, and a difference can then last for ever
    (the reviewer's counterexample, reproduced: answer H). On invented fair histories an early change had gone from
    every own clock of the Powerball main barrel in 200 histories of 200, but one remained in 22 of 200 for Oz Lotto
    and 153 of 200 for the ball (where a number appears only about 22 times in 452 draws, so some of those are "not
    yet" rather than "never"). Nothing is claimed to be forgotten. This is part of the model's nonlinearity (the
    reviewer: of scientific interest, not a defect to engineer away), not a fault of arithmetic.
13. **A setting whose 2 by 2 matrix is singular is passed over** (it happens only in toy barrels where every clock
    sits at 0 or half a turn); a barrel with no usable setting gets no forecast.
14. **The checking route is the plain definition in Python whole numbers,** slower than the fast route (up to 0.2
    second a forecast) but as different from it as can be.
15. **The one-ball Powerball barrel** runs unchanged but is strongly synchronised at every strength (one tug a draw
    moves every clock toward the same place), and every number there has its own age, so age comparisons say
    nothing. Disclosed; nothing special is done.
16. **The first draw of a history changes nothing:** every clock is still at 0, where the reset and the tug are
    both nought. A quirk of the start, disclosed; the clocks begin to differ at the second draw.
17. **New in v0.2: the convention at the bottom of the dial.** A clock exactly at the bottom (half a turn) is
    reset as if it stood just before the top on the far side (its distance counted as minus half a turn). Any
    rule must choose; this one is stated in section 3 and tested.

## 1. Identity

| Family | Variant (proposed) | Coupling | Reset | Grid points | Needs |
|---|---|---|---|---|---|
| E_040 | `PCO_OWN_CLOCK_V1` | none | half | 3 | 104 |
| E_040 | `PCO_COUPLED_IDENTICAL_RESET_V1` | 1/8, 1/4, 1/2 | whole | 9 | 104 |
| E_040 | `PCO_COUPLED_HALF_RESET_V1` | 1/8, 1/4, 1/2 | half | 9 | 104 |

Both games, each barrel separately (Powerball: MAIN and POWERBALL; Oz Lotto: MAIN), never pooled; the unordered
view; a float score for every number; no probability vector. The engine's ID is `E_40`.

## 2. The question and the idea

**The question.** Does each number keep time, and do the numbers' clocks pull on one another, so that which numbers
are "due" depends on the collective state of all the clocks and not on each number's own record alone?

**Established mathematics:** pulse-coupled and phase-coupled oscillators synchronise, cluster and lock (Mirollo
and Strogatz 1990; Kuramoto 1975; mode locking in circle maps); clocks driven by a common irregular input fall into
step with each other (synchronisation by common noise). **The speculative hypothesis:** that lottery numbers carry
clocks at all. The expected outcome is a null.

### 2.1 The clocks

A barrel has n numbers and k are drawn each time. Number j carries a phase `phi(j)`, a position on a dial of
`L = 2^20` steps (0 is the top; L/2 is the bottom). All clocks start at 0. At draw t, with drawn set `D_t`, every
change is worked from the phases as the draw met them (the draw is unordered: everything happens at once):

- **an undrawn clock j is tugged** by each drawn clock i by `eps * tri(phi(i) - phi(j)) / k`, where `tri` is the
  triangle wave: equal to the difference itself up to a quarter turn either way, falling back to nought at half a
  turn. A clock a little behind a drawn clock is moved forward, one a little ahead is moved back: attraction
  toward the phases at which the drawn numbers stood when they were drawn. Dividing by k makes `eps` the fraction
  of the way a clock moves toward k drawn clocks that all stand at one place;
- **a drawn clock is reset** part of the way to 0 by the shorter way round: by a half (it keeps half its distance
  from 0), or wholly (the identical reset). "The shorter way round" jumps at the bottom of the dial: two clocks a
  step apart on either side of it are sent to opposite sides. That jump is the model's own (2.2, item 2);
- **then every clock advances by the rate** `omega` (the same for all), one draw's tick.

The source's phase and the recipient's phase both matter (the reviewer's condition, agreed in the notes): a drawn
number that was "on time" (near 0) tugs the others toward 0; one drawn "early" tugs them elsewhere.

### 2.2 The trap, and what reduces to what

The notes recorded the trap: identical kicks make another recurrence-age clock. Three further results:

1. **The identical reset collapses the score to age** (exact). After a draw every drawn clock stands at 0 and every
   undrawn clock has been moved by one common map of its own phase (the map depends on the drawn clocks' phases,
   which are the same for all). So a clock's phase is the composition of the maps since it was last drawn, applied
   to 0: a function of its age and of the history, the same for every number of that age. Checked: in 20 of 20
   invented histories of each main barrel every number of one age had the same phase at all nine settings (about
   12 age classes among Powerball's 35 numbers, 16 among Oz Lotto's 47); the reviewer has proved the argument
   independently. The installed E_17 also scores by age, through a hazard refitted from the gaps at each target;
   here the map from age to score is made by the clocks' collective state instead (2.6). That is variant 2's
   whole content.
2. **The own clock (no coupling, half reset) reads only the number's own gaps.** Between appearances its phase grows
   by `omega` a draw; at each appearance its distance from 0, by the shorter way round, is halved. While the hand
   keeps to one side of the bottom of the dial the phase is `omega` times (the age, plus half the last gap, plus a
   quarter of the one before, and so on): a fading memory. **But the map is not a contraction as a whole (corrected in
   v0.2, C01).** At the bottom the shorter way round changes sides, so two clocks a step apart on either side of it
   are sent **nearly half a turn** apart (one keeps about a quarter turn, the other about minus a quarter; corrected
   at RAT-178), and the difference can be kept for ever: with Powerball main's period 1, a number in draw 2 or not,
   and then in every second draw alike, has its two clocks running round one exact cycle of five appearances, the
   second history two appearances behind the first, without end (answer H). A clock's distant past can therefore
   persist. It still reads nothing of any other number. Kin to E_2 (recurrence-interval alignment) and E_72 (the
   gap-sequence spline), with a different, circular and nonlinear reading.
3. **With the half reset the score is no longer a function of age:** nearly every number has its own phase (34.7
   to 35 distinct of Powerball's 35; fewer only when the clocks are locked hard), and on invented fair histories of
   the main barrels only about 0.31 to 0.60 of the readout's variance lay between age classes after allowing for
   their number (0.36 to 0.43 for the own clock). The rest is what the clocks' individual and collective past adds.

**The fair null nests in the scoring law, not at zero coupling** (the notes, agreed): with no tug at all the clocks
still make a forecast (variant 1).

### 2.3 The law, and what is fitted

Write `x_t(j) = cos(2 pi phi_t(j) / L)` and `y_t(j) = sin(2 pi phi_t(j) / L)`, each less its mean over the barrel,
for the clocks as draw t meets them. The legal reading is the product-weight law (as E_58 and E_73):
`P(S) is proportional to exp( sum over j in S of ( kx * x_t(j) + ky * y_t(j) ) )` over the sets S of k numbers.
**`kx = ky = 0` is fair draws, whatever the clocks do.** The pair `(kx, ky)` says that numbers whose hands stand near
the dial position `atan2(ky, kx)` are favoured, by the amount `sqrt(kx^2 + ky^2)`: the favoured position is learned,
so nothing is assumed about whether a clock near the top, the bottom or anywhere else marks a number as due.

At the fair law the slope of the log-likelihood is the pair `G = sum over t of ( sum over j in D_t of x_t(j),
sum over j in D_t of y_t(j) )`; its fair mean is nought because the readouts sum to nought over the barrel; and
given the earlier draws its fair covariance at draw t is `c` times the 2 by 2 matrix of the sums over all j of
`x^2`, `x y`, `y^2`, with `c = k (n - k) / (n (n - 1))` (sampling k of n without replacement). `V` is the sum of
those matrices. Then:

- `(kx, ky) = V^-1 G` is the first-order estimate (one Newton step from the fair law, not a full fit);
- `z^2 = G . V^-1 G` is the first-order evidence for one setting. **It is a criterion for choosing a setting, not a
  significance test.** For one setting fixed in advance its fair mean is about 2; the greatest of a variant's
  settings averaged 3.3 to 3.7 (three settings) and 4.4 to 5.3 (nine) on invented fair histories.

**Each draw's part of `G` uses clocks moved only by the draws before it,** so the evidence is forward-looking inside
the history. The setting with the greatest `z^2` is chosen and the score is the estimated log-weight
`kx * x(j) + ky * y(j)` at the target. No probability is put out.

### 2.4 Synchrony arises under fair draws; repulsion was examined

**Under fair draws the clocks fall into step by themselves when the tug is strong enough.** The order parameter
`R = | mean over the numbers of exp(i phase) |` (0: hands all round the dial; 1: all together), averaged over
invented fair histories, with the half reset:

| Tug | Powerball main | Oz Lotto main | Powerball ball |
|---|---|---|---|
| 0 (own clock) | 0.12 to 0.23 | 0.10 to 0.22 | 0.15 to 0.23 |
| 1/8 | 0.23 to 0.28 | 0.50 to 0.54 | 0.90 to 0.91 |
| 1/4 | 0.69 to 0.71 | 0.79 to 0.82 | 0.95 |
| 1/2 | 0.85 to 0.88 | 0.90 to 0.91 | 0.97 |

The reason is the established one: every undrawn clock is driven by the same drawn clocks, and a common drive pulls
clocks together; the resets throw them apart again; the balance tips as the tug grows. So **a synchronised state is
what this model does with any input, and is never evidence about the draws.** Only the forecast's evaluation is.
With the identical reset the same strengths give 0.12 to 0.37 (Powerball main), 0.11 to 0.51 (Oz Lotto), 0.47 to
0.84 (the ball). When locked hard, clocks merge exactly on the lattice (about 13 distinct phases among the ball's 20
numbers at tug 1/2): their numbers then tie exactly, and the ties are kept.

By reasoning, not measured: in the locked state the herd's phase is close to a clock of the draw number itself, and a
clock just thrown out by a reset sits at a distance set by where the herd stood when it was drawn, so the ranking
there is mostly between the recently drawn and the herd. The three strengths span the unlocked, the partly locked and
the locked state on the main barrels; which, if any, describes the draws is for the evidence to choose.

**Repulsion** (a negative tug: -1/8, -1/4, -1/2) gave no synchrony at any strength (R 0.11 to 0.29, the level of
unrelated clocks) and, when strong, a present state that carries single draws of the far past forward: changing
one number of the tenth draw of a history moved the clocks at the end by a mean of 0.21 to 0.23 turn in the ball
barrel at -1/2 (0.25 would be unrelated clocks), against 0.00 to 0.04 turn for every attracting setting of every
barrel. **That is a description, not a verdict (v0.2, C05):** dependence on the far past is not in itself a fault
(the own clock can show it too: 2.2), and repelling clocks are a meaningful hypothesis of their own. Repulsion is
left out of this first family to keep its grid small, as the reviewer and the owner agreed, and is kept for later.

### 2.5 Reproducibility: whole numbers

The notes asked that this be settled before anything else: a coupled nonlinear map can amplify last-digit differences
over hundreds of draws. **It is settled by making the clocks exact.** Phases are whole numbers from 0 to L - 1; the
triangle wave, the tug (rounded to the nearest whole step by a whole-number rule), the reset and the tick are
whole-number rules; so the state after any history is one definite list of whole numbers, the same by both routes and
on every PC, with no floating-point rounding to amplify. (The model itself can still carry a small difference of the
draws a long way: 2.2 and 2.4. That is its mathematics, the same on every PC.) Floating point enters only in the
readout (a cosine and a sine of each phase, sums of them, one 2 by 2 solution), which feeds nothing back. The cosine
and sine at the target are worked once for each distinct phase, so **numbers whose clocks stand at the same phase have
exactly equal scores.** Last digits of the scores may still differ between routes and PCs, as for every floating-point
method; the state behind them cannot. The tolerance, the tie band and the test of `V` (section 3) are safeguards, not
guarantees (v0.2, C05): a choice between two settings whose evidence differs by less than rounding could still fall
differently by two routes, and would then be refused by verify.

### 2.6 Relationships (disclosed; novelty not overstated)

- **E_17 (recurrence hazard by age; corrected in v0.2, C04):** E_17 scores a number by a hazard read at its age,
  and refits that hazard from the pooled record of gaps at every target (seven age bins, or the sign of a trend in
  log age). Variant 2 also gives one score to each age at each target, but its map from age to score is made by
  the clocks' collective state, not fitted to the gaps: the same kind of ranking, a different and distinct map.
- **E_19 (periodic recurrence peaks; corrected in v0.2, C04):** E_17's hazard times a factor of each number's own,
  by its age modulo a fixed cycle of 2, 3 or 4 draws. It is not a function of age alone, and its per-number
  periodic factor makes it kin to "each number keeps time", so to variant 1 more than to variant 2. The plain
  clock (no tug, identical reset: a sine wave of age, one for all numbers) is neither E_17 nor E_19; it stays a
  test reference.
- **E_2, E_72 (a number's own gaps):** variant 1 (2.2).
- **E_21 (cross-number recurrence synchrony):** taken in. Variants 2 and 3 ask whether one number's timing tells
  of another's appearance, through the phases.
- **E_22 (lagged triggers):** learns a rate for each ordered pair of numbers by their labels. E_40's tug has no
  labels: any renaming of the numbers renames the scores and changes nothing else (checked: the states permute
  exactly, the scores to the last digit of rounding).
- **E_58, E_59 (a shared rhythm with each number's own timing):** fitted waves; nothing there is moved by the draws
  themselves. E_33 (each number's own rhythm): a fitted harmonic, no state.
- **E_73 (the path-memory field):** a linear field on the ring of the numbers, in their order. E_40 has no ring and
  is nonlinear in the state.
- **Measured** (Powerball main, invented worlds; section 8): on worlds steered by E_40's clocks, ranking by age
  scored 1.41 to 1.43 hits and by a fading count 1.38 to 1.41, against variant 3's 1.48 (chance 1.40); on a world
  steered by a fading count the fading count itself scored 1.52 and E_40's variants 1.40 to 1.43. Each is nearly
  blind to the other's kind of effect.

## 3. The calculation (one barrel, one target)

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, `T >= 104`, k numbers each from `low .. high`,
`n = high - low + 1`. `L = 1048576`, `Q = L / 4`, `H = L / 2`. `floor( a / b )` is used only on whole numbers that
are not negative. Phases and every quantity of steps 1 to 3 are whole numbers.

1. **The variant's grid, in this order** (the order settles ties, step 6): for each tug in turn (own clock: 0
   only; coupled: 1/8, then 1/4, then 1/2), the periods 1/2, 1 and 2 in turn. A period factor `p / q` gives the
   rate `omega = floor( (2 L k q + n p) / (2 n p) )`: `L k q / (n p)` rounded half up. (Powerball main 419430,
   209715, 104858; Powerball ball 104858, 52429, 26214; Oz Lotto 312342, 156171, 78085.) The reset fraction
   `rn / rd` is 1/2 (variants 1 and 3) or 1/1 (variant 2).
2. **The start.** `phi_1(j) = 0` for every number. (So the first draw moves every clock by `omega` alike, whatever
   it holds: at 0 the reset and the tug are nought.)
3. **One draw** (from `phi_t` to `phi_(t+1)`, for t = 1 .. T), every right-hand side using `phi_t`:
   - `tri(d)`, for d from 0 to L - 1: `d` if `d <= Q`; `H - d` if `Q < d < 3 Q`; `d - L` if `d >= 3 Q`;
   - for j not in `D_t`, with tug `a / b`: `m = a * (sum over i in D_t of tri( (phi_t(i) - phi_t(j)) mod L ))`;
     the tug is `m / (b k)` rounded to the nearest whole number, an exact half toward nought:
     `r = floor( (2 |m| + b k - 1) / (2 b k) )`, and `new(j) = phi_t(j) + r` if `m >= 0`, `phi_t(j) - r` if not;
   - for j in `D_t`: `w = phi_t(j)` if `phi_t(j) < H`, otherwise `phi_t(j) - L` (so a clock exactly at the bottom,
     H, has `w = -H`); the part kept is `|w| (rd - rn) / rd` rounded toward nought:
     `q = floor( |w| (rd - rn) / rd )`, and `new(j) = q` if `w >= 0`, `-q` if not (nought for the identical reset);
   - `phi_(t+1)(j) = ( new(j) + omega ) mod L`.

   (v0.1 rounded both downward. With these rules a tug of +m and a tug of -m move a clock by equal and opposite
   amounts, and a reset treats the two sides of the top alike; the bottom's convention is as stated.)
4. **The readout,** float64: `x_t(j) = cos(2 pi phi_t(j) / L) - (mean over the barrel)`, `y_t(j)` likewise with the
   sine.
5. **The evidence,** for each grid point: `G` and `V` of 2.3, summed over t = 1 .. T (the first draw adds nothing:
   every readout is nought at the start).
6. **The choice.** A grid point is **passed over** when `V` cannot be inverted safely: `trace(V) <= 1e-12`, or `det(V)
   <= 1e-9 * (trace(V) / 2)^2`. (In the scratch's runs on invented histories of the real barrels `det / (trace / 2)^2`
   was never below 0.69; it is nought to rounding when every clock sits at 0 or at half a turn: answer F. The
   threshold is a safeguard: no claim is made that every legal history stays clear of it.) For the rest, `(kx, ky) =
   V^-1 G` by the explicit 2 by 2 formulas and `z^2 = kx Gx + ky Gy`. Let `Zmax` be the greatest. Every grid point
   with `z^2 >= Zmax * (1 - 1e-9)` is tied; **the first of them in the grid's order is chosen.**
7. **The scores.** With the chosen point's `(kx, ky)` and its clocks at the target, `score(j) = kx * x_(T+1)(j) +
   ky * y_(T+1)(j)`, the cosine and sine worked once for each distinct phase. Higher is better; exact ties are kept;
   a barrel's scores sum to nought up to rounding.

The settings were fixed without sight of any real draw, from the scan of invented fair histories in 2.4 (the
strengths to span the unlocked and the locked state on the main barrels) and from the barrels' own mean waits.

## 4. Earlier draws only, and determinism

- Only draws before the target are read (the engine gives nothing else); every clock is run again from the start
  at every target; nothing is kept between calls.
- No randomness, no seed, no dates, no clock of the PC. The grid, its order and the tie band are fixed.
- Each barrel separately; games never pooled; one ranking gives TOP and WORST.
- The template's interface unchanged (template impact: none): `compute` and `verify`; fewer than 104 earlier draws
  gives `MethodOutput(barrels={})`; scores only, `{'kind': 'NONE'}`.

## 5. The second, independent check

- **Route 1 (compute): arrays.** All of a variant's grid points at once as numpy whole-number arrays (one row a
  grid point): the differences between the drawn clocks and all clocks as one array, the triangle wave by its
  closed form `Q - | ((d + Q) mod L) - H |` (the reviewer checked the two forms equal at all 1,048,576 positions),
  the rounding by the formulas of step 3 on magnitudes with the sign restored, the readout and its sums by array
  arithmetic, its own fit and choice.
- **Route 2 (verify): the definition, written apart.** One grid point at a time, one clock at a time, Python's own
  whole numbers, the triangle wave by its three cases, the nearest whole step by quotient and remainder (one more
  when twice the remainder exceeds the divisor), the sums of floats by `math.fsum`, **its own 2 by 2 solution and
  its own code for the choice of step 6** (v0.2, C05: the two routes share constants only), and its own scores.
- **verify()** refuses unless the record has the right status, every stored score is a float, and each agrees with
  route 2's within `max(1e-9 * |wanted|, 1e-12)` (the tolerance of E_13, E_35, E_37, E_72 and E_73). Route 2's
  MethodFailed becomes ValueError. It compares scores only; the tests also require the two routes' whole-number
  states to be equal **at every grid point** (v0.2, C05), and their choices to be equal.
- **What agreed in the scratch** (where, since v0.2, the definition makes its own fit and choice): on invented
  histories of the three barrels and two toy barrels, for every variant, the plain clock and the repelling
  settings, the states of every grid point were equal exactly and the choices equal in every case, and the scores
  differed by at most 8.4e-5 of the tolerance; the best two `z^2` were never closer than 3.0e-3 of each other,
  against a band of 1e-9. As for E_73, the band cannot guarantee that two routes choose alike at its
  very edge; a choice that differed would show as scores that differ, and be refused.
- **Ties.** Clocks at one phase score exactly alike by either route (2.5). Two different phases that happen to
  score within rounding of each other (mirror images about the favoured position) are not expected on a real
  history; where one arose its order could differ in the last digit, as for every floating-point method.

## 6. Known answers

A toy barrel: numbers 1 to 8, two a draw (`n = 8`, `k = 2`), so the rates for the periods 1/2, 1 and 2 are exactly
1/2, 1/4 and 1/8 of a turn. Phases below are fractions of a turn, for numbers 1 .. 8 in order. A, B, C, E and the
first steps of H are worked by hand from section 3; D, F, G and the rest of H by the scratch's plain definition (to
be worked again by the test file's own). The reviewer reproduced v0.1's answer D independently; under v0.2's
rounding A, B, C, E, F and the own clock's D are unchanged, and the coupled variants' D changes in its sixth
figure.

- **A. The plain clock** (no tug, identical reset), after the draws {1,2}, {3,4}, {1,5}, {6,7}: the phase is the
  rate times the age (the never-drawn 8 counts from the start). Period 1/2: `0 0 1/2 1/2 0 1/2 1/2 0`. Period 1:
  `1/2 0 3/4 3/4 1/2 1/4 1/4 0`. Period 2: `1/4 1/2 3/8 3/8 1/4 1/8 1/8 1/2`.
- **B. The first two draws never tug** (period 1, tug 1/2), draws {1,2}, {3,4}: all clocks start together, so every
  difference is nought. After draw 1 every phase is 1/4. After draw 2, identical reset: `1/2 1/2 1/4 1/4 1/2 1/2
  1/2 1/2`; half reset: `1/2 1/2 3/8 3/8 1/2 1/2 1/2 1/2` (a drawn clock at 1/4 goes to 1/8, then ticks 1/4).
- **C. The tug and the half reset together** (period 2, tug 1/2, half reset), draws {1,2}, {3,4}, {1,3}. After
  draw 1: all 1/8. After draw 2: `1/4 1/4 3/16 3/16 1/4 1/4 1/4 1/4`. At draw 3 the drawn clocks stand at 1/4
  (number 1) and 3/16 (number 3). Number 1: 1/4 halves to 1/8, ticks to 1/4. Number 3: 3/16 halves to 3/32, ticks
  to 7/32. Number 2 (at 1/4): differences 0 and -1/16; tug (1/2)(-1/16)/2 = -1/64; 15/64, ticks to 23/64. Number
  4 (at 3/16): differences 1/16 and 0; tug +1/64; 13/64, ticks to 21/64. Numbers 5 to 8 as number 2. Result:
  `1/4 23/64 7/32 21/64 23/64 23/64 23/64 23/64`.
- **D. Evidence, choice and scores** on ten draws {1,2}, {3,4}, {1,3}, {2,5}, {6,7}, {1,8}, {3,6}, {4,7}, {2,3},
  {5,8}:
  - own clock: the third grid point chosen (period 2); `(kx, ky) = (-0.208865928106, -1.016375736793)`;
    `z^2 = 3.202516224863`; scores `0.072066492 -0.318063078 -0.331665853 -0.313036487 -0.095271623 0.851928082
    0.447078954 -0.313036487`;
  - identical reset: the three points of period 1/2 passed over (F); the third point chosen (tug 1/8, period 2);
    `(-0.447433419243, -1.326836175473)`; `z^2 = 9.811536112039`; scores `1.885456573 -0.822920015 -0.822920015
    0.036796996 -0.740014004 1.166817473 0.036796996 -0.740014004` (numbers 2 and 3, 4 and 7, 5 and 8 have the same
    age and tie exactly);
  - half reset: the third point chosen (tug 1/8, period 2); `(-1.123947238186, -1.573568334802)`;
    `z^2 = 8.652755654450`; scores `0.590370054 -0.312083385 0.164911768 0.145515616 -0.306252081 -0.070451075
    -0.230836239 0.018825341`.
- **E. Exact ties:** after the first four draws of D the never-drawn numbers 6, 7 and 8 stand at one phase (127/256
  of a turn at the chosen setting) and have exactly equal scores by both routes.
- **F. A setting passed over:** in the toy barrel the period 1/2 is half a turn a draw; with the identical reset
  every clock sits at 0 or at 1/2, where the triangle wave is nought, so the tug never acts and every sine is
  nought: `V` is singular (trace 11.357143, determinant 2.6e-46) and the setting is passed over at every tug.
- **G. A change to an earlier draw:** replacing D's second draw {3,4} by {3,6} changes the scores of every variant
  (the greatest change of a score: 4.225761, 0.336223, 0.610556 for the own clock, the identical and the half
  reset). Replacing D's first draw {1,2} by {1,6} changes nothing at all (0A line 16).
- **H. A past that is never forgotten (the reviewer's counterexample, C01).** One own clock of the Powerball main
  barrel, period 1 (`omega = 209715`), half reset. Its number is in draw 2 in one history and not in the other;
  from draw 3 both are the same: absent, present, absent, present, for ever (present at draws 4, 6, 8, ...).
  - As draw 3 meets it: in draw 2, the clock stood at 209715, keeps 104857, ticks to **314572**; not in draw 2, it
    ticked to **419430**.
  - Draw 3 (absent): 524287 and 629145. Draw 4 (present): 524287 is just short of the bottom (H = 524288), keeps
    262143 and ticks to **471858**; 629145 is past the bottom, counts as -419431, keeps -209715 and ticks to
    **0**. The two pasts have been sent to opposite sides.
  - Immediately after each later appearance, from the 20th on, each history runs round **one exact cycle of five
    appearances: 290895, 460020, 20295, 324720, 1001221**, and the second history is two appearances behind the
    first (corrected at RAT-178: v0.2 called the values at the 20th, 40th and 100th "resting states"; they are the
    same point of the cycle, 20, 40 and 100 being equal modulo 5). So at the 100th: 290895 and 324720; 101st:
    460020 and 1001221; 102nd: 20295 and 290895; 103rd: 324720 and 460020; 104th: 1001221 and 20295; 105th: 290895
    and 324720 (the reviewer's figures). The historical difference persists for ever.
  - (Under v0.1's downward rounding the same fixture gives 324720 and 460020, the reviewer's figures exactly.)
  The test asserts these whole numbers, to the 105th appearance, by both routes.

## 7. Refusals

- Fewer than 104 earlier draws: `MethodOutput(barrels={})` (too little history), each barrel by its own count.
- No grid point with a usable `V`, or a figure that is not finite: MethodFailed, saying which. No legal history of
  a real barrel is known that does this.
- Any view but the unordered set; a draw whose numbers are not k distinct numbers of the barrel: refused as the
  template's generic cases require.

## 8. Tests, invented worlds, cost and limits

**Tests planned** (`a_p_r_i_r_DEV/tests/test_research_method_E_040.py`), each with its planted fault:

1. The rates of step 1 for the three real barrels and the toy barrel (fault: rounding down).
2. The triangle wave at 0, Q, Q + 1, H, 3Q - 1, 3Q, L - 1 by both forms (fault: a boundary moved).
3. Answers A, B, C, G and H as exact whole-number states by both routes (faults: the tug taken from the phases
   after the reset; a drawn clock also tugged; the division by k left out; the reset not taken the shorter way
   round; the start not at 0; the tug's sign reversed; **the tug rounded downward, or an exact half rounded away
   from nought; the kept part of a reset rounded away from nought; the bottom of the dial taken as +H**). The
   rounding rule itself at -3/2, -1/2, 1/2, 3/2 and at one step either side of each.
4. Answer D by both routes: choice, `(kx, ky)`, `z^2`, scores (faults: the evidence read after the draw has moved
   the clocks; the mean not taken off; `c` wrong; the off-diagonal of `V` dropped).
5. Answers E and F; the choice rule itself: the band, the grid's order, the passing-over (faults: each left out).
6. Both routes against each other on invented histories at 452 and 239 draws for every variant: **the states of
   every grid point** equal, the choices equal, scores within the tolerance.
7. **The identical reset gives one phase to each age** (a property test of 2.2); **renaming the numbers renames
   the scores** (states exactly, scores within the tolerance); an earlier change changes the scores.
8. The public minimum 103 / 104 for each variant and game; verify's refusals; the variants' constants and the
   template's interface check.

**Invented worlds** (the clocks really steer the draws: each draw by the product-weight law itself, sampled
exactly, then the clocks moved by it; 80 worlds a line; mean hits of the top k over every target from the 105th
draw). **"Moved" is one standard deviation, across the numbers, of a number's true chance of being drawn relative
to fair** (the marginal inclusion probability of the law, worked exactly: corrected in v0.2, C03; v0.1 printed the
spread of the weights, which overstates it by about a quarter where seven are drawn). "Named" is in how many of
the 80 worlds the matching variant's last forecast chose the true setting. **Hits are counted with scores tied at
the cut sharing the places left evenly** (an expectation; the engine's own tie order is fixed), and a target with
no usable setting would count as chance: there was none in any run here.

| Barrel, world (period 1) | Moved | Own | Identical | Half | Named |
|---|---|---|---|---|---|
| PB main, tug 1/2, half reset | 2.5% | 1.397 | 1.405 | 1.412 | 34 |
| PB main, tug 1/2, half reset | 5.0% | 1.419 | 1.412 | **1.479** | 66 |
| PB main, tug 1/2, half reset | 7.6% | 1.426 | 1.427 | **1.526** | 78 |
| PB main, tug 1/4, half reset | 3.9% | 1.414 | 1.411 | 1.420 | 44 |
| PB main, tug 1/4, half reset | 5.9% | 1.423 | 1.431 | **1.472** | 67 |
| PB main, tug 1/8, half reset (period 2) | 5.6% | 1.463 | 1.429 | **1.469** | 64 |
| PB main, no tug, half reset | 5.8% | **1.496** | 1.438 | 1.460 | 75 |
| PB main, tug 1/2, identical reset | 5.1% | 1.425 | **1.467** | 1.428 | 60 |
| PB main, tug 1/2, identical reset | 7.7% | 1.440 | **1.514** | 1.438 | 74 |
| PB main, the plain clock | 5.4% | 1.436 | 1.475 | 1.430 | - |
| Oz main, tug 1/4, half reset | 5.1% | 1.051 | 1.057 | 1.073 | 39 |
| Oz main, tug 1/4, half reset | 8.5% | 1.078 | 1.071 | **1.156** | 69 |
| Oz main, tug 1/2, identical reset | 9.9% | 1.070 | **1.168** | 1.108 | 70 |
| PB ball, tug 1/8, half reset | 19.1% | 0.055 | 0.063 | **0.073** | 65 |
| PB ball, tug 1/8, half reset | 35.5% | 0.056 | 0.084 | **0.103** | 77 |
| PB ball, no tug, half reset | 34.0% | **0.077** | 0.061 | 0.064 | 80 |

Chance is 1.400 (PB main), 1.043 (Oz main), 0.050 (PB ball). Reading: each variant sees its own kind of world best;
a strongly coupled world is seen by the matching coupled variant and hardly by the others; a weakly coupled world
(tug 1/8) is seen as well by the own clock, as it should be; the plain clock's world is seen by the identical-reset
variant (an age effect). These tables inform and never gate.

**Fair draws** (200 invented histories a barrel): hits were at chance for every variant and barrel (Powerball main
1.401, 1.404, 1.400 with standard errors 0.003 to 0.004; Oz Lotto 1.041, 1.045, 1.037 with 0.005; the ball 0.0491,
0.0501, 0.0497 with 0.0009), and the chosen settings were spread over the grid. No synthetic result gates anything.

**Cost** (the cloud; one forecast of one barrel at full length): route 1 0.01 to 0.04 second; route 2 0.02 to 0.21
second (Powerball main, nine settings). The first fill of all three variants in both games: about three to four
minutes of summed calculation (E_073's was about a minute and a half on the 3900X), then under a second a draw.

**Limits, said plainly.**

- The strengths, the reset fraction, the triangle wave, the start and the periods are choices, fixed before any
  real draw was seen, guided by invented fair histories. Other reset fractions move the point at which the clocks
  lock (on the Powerball main barrel a quarter reset is locked already at a tug of 1/16, a three-quarter reset only
  near 1/2): one fraction is proposed.
- The evidence is first order (one Newton step), and the greatest `z^2` of a grid is not calibrated evidence.
- Under fair draws nothing a method is scored on depends on any of this: its hits are at chance.
- Sensitivity to effects weaker than the tables' has not been established; the one-ball barrel sees only large ones.
- A synchronised state is not a finding (2.4).
- Variant 2 ties every number of one age (about 12 classes among Powerball's 35 numbers): the engine's tie order
  settles TOP and WORST within a class, as for E_17.
- The own clock, and the coupled clocks with it, can keep a trace of a draw long past (2.2): a forecast may depend
  on more of the history than its recent part. That is the model, and is the same on every PC.
- The tolerance, the tie band and the test of `V` are safeguards, not guarantees (2.5).

## 9. Kept for later (named, not built now), dependencies and output

**Kept for later:** repulsion, as a hypothesis in its own right (2.4); the sine tug in floating point; other reset
fractions, or one learned; a drawn clock tugged by its fellow drawn clocks; phase-response curves of the Mirollo and
Strogatz kind (a pulse that advances every clock toward firing); a rate of its own for each number (a clock that
learns its number's rhythm); a clock that fires by itself on reaching the top; a readout of the second harmonic (two
opposed clusters); the plain clock as a variant; coupling between the two Powerball barrels.

**Files** (the build, on its own GO): `a_p_r_i_r_DEV/src/methods/E_040/` (`__init__.py`, `core_v1.py`,
`variants.py`, the three variant folders each with `method.py` and `VARIANT.json`), made from the template;
`a_p_r_i_r_DEV/tests/test_research_method_E_040.py`. numpy and the standard library only; no shared helper; nothing
existing changed (entry 1119); no engine, updater, reporting, installer or root file touched, so no tree
recalculates anything but the three new variants. A forecast holds a float score for every number of each barrel
that has 104 earlier draws; no probabilities; no diagnostics.

## 10. Changes from v0.1 (the reviewer's CONDITIONAL PASS and the owner's word, 15 December 2026, 18:00)

The reviewer's independent checks passed: the fair covariance by derivation and exact enumeration; both forms of
the triangle wave at all 1,048,576 positions; answer D reproduced independently (v0.1's figures); the age-class
argument proved. It recommended all three variants, the plain clock as a test reference, the exact lattice, the
triangle wave, three attracting strengths, the half reset, the two-strength readout and the plain-Python verifier.
The owner agreed with its recommendations and gave the GO for v0.2. Claude accepts all five findings.

- **C01** (v0.1: the own clock always forgets; 0A line 12, 2.2). False, withdrawn. The counterexample reproduced
  exactly under v0.1's rule and kept as answer H under v0.2's; 0A lines 10 and 12, 2.1, 2.2, sections 6 and 8.
- **C02** (v0.1: floor division in the tug and the reset). Now the nearest whole step, a half toward nought; a
  reset's kept part toward nought; the bottom's convention explicit (0A lines 3 and 17; section 3 step 3; the
  routes; the tests). **Every figure was run again.**
- **C03** (v0.1: "moved" was the spread of the normalised weights). Now the spread of the true chances of being
  drawn, worked exactly (sections 0 and 8).
- **C04** (v0.1: E_17 and E_19 "use a fixed map from age"). Corrected: E_17 refits a hazard by age; E_19 adds a
  per-number periodic factor (2.2, 2.6, 0A lines 2 and 9).
- **C05** (v0.1: states compared at the chosen point; one shared choice in the scratch; repulsion written as if
  dismissed). Now the states at every grid point; the definition's own fit and choice; the tie averaging and the
  chance substitution disclosed; safeguards, not guarantees; repulsion deferred, not dismissed.

**What the new rounding changed in the results:** nothing of substance. Answers A, B, C, E, F and the own clock's D
are identical; the coupled variants' D differs in its sixth figure; the order parameters, the fair-draw hits and
the worlds' hits moved by a unit or two in the last figure printed, and the counts of worlds named by up to six of
80. The "moved" column is lower than v0.1's
because it now measures what it says (C03), not because the worlds changed.

**Not changed:** the model, the three variants and their names, the grid, the periods, the half reset, the start,
the readout, the evidence and the choice rule, the minimum 104, the tolerance, the files to be built.

END.
