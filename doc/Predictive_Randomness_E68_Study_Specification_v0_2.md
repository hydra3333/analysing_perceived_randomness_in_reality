# Study specification: E_68 - the collective two-wave law on the ring of the numbers; evidence in bits (v0.2)

2 December 2026. Written by the Claude web chat (Fable). **Status: RATIFIED by the project owner, RAT-127 (decision
log entry 610, 2 December 2026). No GO to build yet: E_68 pauses for the owner's PC session, and the build's GO is
separate.** Its candidate is `exchange/Claude_E68_Study_Specification_v0_2_20261202.md` (`c5f1588`), which had
the reviewer's FINAL PASS (the shared stage 6 document, turn 63, `0b010b6`); it differs only in this status
sentence and in section 15, settled at ratification (the forward test's first draws, confirmed by the owner, and
the reviewer's three implementation clarifications). It follows the design note
`exchange/Claude_E68_Design_Note_v0_1_20261202.md` (decision log entry 606) as corrected by the reviewer's turn 58
(E68-C01 to C04, all accepted, turn 59, entry 607), the two AIs' consensus on the middle way, and the owner's four
yeses to the scope (20:30, entry 608). **v0.2** takes in the reviewer's CONDITIONAL PASS of v0.1 (the shared stage
6 document, turn 61, `d90a879`: R1 to R7 agreed; S68-C01 to S68-C04) and the owner's answers of 21:06 (entry 609):
the last draws on file, his word that the past reading can be indicative, and YES to Q2 and Q3. Section 14 lists
the changes. It is the specification of a **study**, not of a method, so it follows the method template (RAT-102)
only where that fits. Scratch calculation (invented draws only; not the study's code):
`exchange/CLAUDE_WEB_TOOLS/e68/scratch_e68_study_law.py` (`worlds 40` as arguments makes section 9's tables).

## 0. In short, for the owner

- **What it looks for.** A pattern carried by a draw as a whole, which no ranking of numbers is built to see. Count
  the numbers of a barrel round a ring. Add up the places of the seven numbers of a draw: that is the draw's
  **total place** on the ring. The study asks: does the total place move round the ring in a steady rhythm from
  draw to draw (or sit at a favoured spot), more than fair draws would?
- **How it is measured: a bet against fair draws, in bits.** Before each draw the study names, from the earlier
  draws only, the chance of every possible draw. After the draw, its chance for what came up is compared with the
  fair chance, and the comparisons multiply up. If draws are fair, the chance that this running product ever
  reaches 20 bits (about a million to one) is under one in a million, whenever one looks. Fair draws make it lose
  slowly.
- **Two readings, kept apart.** Over the draws that already exist the reading is **exploratory**: indicative, as
  you said, but not a calibrated test, because the study was designed after those draws existed. Only draws drawn
  after the study is frozen make the **forward test**, which is a true test but a slow one: one draw a week a game.
- **What it can find.** On invented draws: a strong pattern is found decisively in either game; a medium one
  usually in Powerball's length of history and seldom in Oz Lotto's; a weak one seldom in either (section 9). Fair
  draws never reached the noting band in those examples.
- **What it is.** A separate study with its own program, its own output folder, its own record and findings
  assessment. No TOP, no WORST, no place in the ranking reports. Nothing of the engine, the updater, the reports
  or the installed commands changes; no fingerprint moves; no tree is rebuilt. Only you run it.
- **Honest expectation.** Chance. We look in case something is hidden there, not expecting it.

## 1. Identity and scope

- **E_68, a study:** "E_68 - Collective two-wave law on the ring of the numbers (a set-law study; pilot-wave
  inspired)". Study ID `E68_RING_TOTAL_PHASE_STUDY_V1`. In the catalogue it is listed as **a study, not a TOP/WORST
  method**: it is not installed in any tree, has no variant folder, no `VARIANT.json` and no forecast records.
- **The owner's scope (entry 608):** (1) a separate study with its own log and findings assessment; (2) the main
  barrels only, each game on its own (Powerball 7 of 35, Oz Lotto 7 of 47), the Powerball ball left out; (3) its
  own folder in DEV, changing no fingerprint and no installed command, never writing to `source_data` or to any
  method's records; (4) run only by the owner on his go, the past and the forward readings reported apart.
- **What it is, said exactly (C01, S68-C01).** The continuous family of 2.2 is the squared amplitude of two
  product waves interfering: with any modulation it is generally not a product law, and no determinantal
  restriction is claimed; with none it is the fair law (a product law and a determinantal one as well). The law the
  study computes (2.3, 3) is an exact probability law in whole numbers that approximates that coherent wave; it is
  not exactly the squared amplitude of two unit-modulus components. It is one restricted family, not a general
  wave on configuration space and not a Hamiltonian. Its strength and phase are moment estimates, not a
  likelihood fit. No physical entanglement of balls is asserted.
- **What the design note said too strongly (C01, corrected here).** Not every collective wave is invisible to
  number rankings: the reviewer's parity example, inside this same two-wave family, moves two numbers' chances
  from far below fair to far above. What is true: **this ring law** hardly moves a number's chance (the continuous
  law at full strength: by at most 7.4e-07 of itself for 7 of 35, a proved bound; the declared law of section 3:
  at most 6.7e-07 of itself and, for 7 of 47, 9.6e-08, the greatest relative distances seen over 30 invented
  histories and three crests in the scratch, not a proved bound; all relative) and its best-aligned ticket has
  three or more hits with chance 0.12525853 against 0.12482973 fair, so number rankings have next to no power for
  it; and no number ranking can identify a joint law or tell it from another law with the same number chances.
  E_22, E_58, E_59 and E_57 are restricted special cases of number-level content, not the whole of it. The direct
  measure of a law on whole draws is its likelihood.
- **Not in this study:** the Powerball ball (one ball cannot be collective; E_61 covers its ring wave); phases
  fitted per number; marked groups of numbers (the parity example); an interacting Hamiltonian; an update that
  conditions on the last draw; a comparison with a product law or with E_57's law (section 11).

## 2. The law

### 2.1 The ring and a draw's total place

A barrel has n numbers, low to high (35 or 47), and k = 7 are drawn. Number j sits at ring position `j - low`
(0 to n - 1), the highest next to the lowest (E_61's ring, the owner's approval of entry 590). A draw's **total
place** is

    s = (the sum of (j - low) over the draw's numbers) mod n          a whole number from 0 to n - 1.

Exactly how many seven-sets have each total place is known in closed form (section 6): for 7 of 35, 192,130 sets at
each of the total places 0, 7, 14, 21, 28 and 192,129 at each of the other thirty; for 7 of 47, 1,338,117 at every
total place.

### 2.2 The wave family

Give number j the phase of its ring position. The product of the seven phases of a draw is the phase of its total
place. Two product waves, the constant one and that one taken to the power h (h crests round the ring), interfere,
and the second turns by a fixed step each draw:

    P_t(S) proportional to 1 + kappa * cos( 2 pi h s(S) / n - the favoured phase at draw t ),   0 <= kappa < 1.

The favoured phase advances by a fixed step a draw: forward, backward, or not at all (a standing favoured total
place). With kappa = 0 the law is the fair one. This is the design note's law with the ring's own places as phases.

### 2.3 The declared discrete law

Everything is whole numbers and exact fractions, from a frozen cosine table of 512 steps round the circle, each
entry 1,000,000 times the cosine. **The study's module holds its own copy** of the table and of the band's lowest
step, `lowest_step(T) = ceiling(1024 / T)`, as constants of this study's version (S68-C03), pinned by the full
SHA-256 of the table written as the 512 values in ASCII decimals joined by commas, no spaces, no newline:
`8f4425a979028a1030991445770e04b1d342f714e7ccbc3f2ba3f161c58ba3f0`. It does not import them from E_58's helper
`src/methods/_shared/wave_fit_v1.py`, which is not changed; the tests check that both are equal to the helper's,
so that a later change to a method cannot silently change this frozen study. A ring position a is read at the
table's nearest step, E_61's rule: `ring_place(a) = ((1024 a + n) // (2 n)) mod 512` (tested equal to E_61's
`place` on both real barrels). The declared law (section 3) is exact for
this table. It is an approximation to the continuous wave of 2.2, and nothing here claims that the rounded phases
are an exact unitary evolution (C02).

## 3. The calculation (one game's main barrel, one target, the T earlier draws)

T is at least 104 (as E_57, E_58, E_59 and E_61). The earlier draws are D_1 .. D_T, oldest first; the target has
lag 0 and D_i has lag T + 1 - i (the newest earlier draw has lag 1). For each crest count h = 1, 2, 3 separately:

1. **Each earlier draw's wave position.** Its total place s (2.1), then `a = (h * s) mod n`, then its table step
   `p = ring_place(a)`.
2. **The candidate steps m.** 0 (a standing wave); every m and -m with `lowest_step(T) <= m <= 255`; and 256 once.
   `lowest_step(T) = ceiling(1024 / T)` as in E_58 and E_61: at least two full turns must fit the history. A
   positive m means the favoured total place moves forward round the ring by m of the table's 512 steps a draw.
3. **The arrow sum for a candidate.** For each earlier draw, `x = (p + m * lag) mod 512`: its wave position turned
   on to the target's time. Then `zc = the sum of COSINE[x]` and `zs = the sum of COSINE[(x - 128) mod 512]` over
   the T draws, and `power = zc * zc + zs * zs`.
4. **The choice.** The candidate of greatest power; equal powers go to the smaller |m|, then to the positive m.
5. **The weights.** For each ring position a = 0 .. n - 1:
   `amp(a) = 2 * (zc * COSINE[ring_place(a)] + zs * COSINE[(ring_place(a) - 128) mod 512])`;
   `peak = the greatest |amp(a)|`; `floor = max(9 * T * 10^12, 10 * peak)`; **`W(a) = floor + 9 * amp(a)`**.
   Every W(a) is a whole number above nought.
6. **The law for the target.** A seven-set S of total place s has chance

       P_h(S) = W((h * s) mod n) / Z_h,     Z_h = the sum over s = 0 .. n - 1 of N[s] * W((h * s) mod n),

   where N[s] is the number of seven-sets with total place s. It is positive and sums to exactly 1 over all
   C(n, 7) sets. No set is ever listed.

**Why these weights.** `2 Z / T` is the moment estimate of the wave's strength and phase at the target (for a
law of 2.2 the mean arrow is kappa / 2 times the favoured direction, nearly). When the estimated strength is at
most 9/10, `W(a) = 9 (T 10^12 + amp(a))`: the law is `1 + (estimated strength) cos(...)`. When it is more, the
floor is raised so that the modulation is exactly 9/10 at the peak of amp. Every W lies between 1/10 and 19/10 of
the floor, so no set's chance is nought and **no set is ever more than 19 times as likely as another** (on the
discrete ring the greatest ratio actually reached can be less than 19). The cap needs no square root.

**What one draw can cost (S68-C01).** A factor (4.1) is W over the law's mean weight, which need not be the floor,
so the general bound is `1/19 <= factor <= 19`: one draw can cost at most log2(19) = 4.248 bits, for each crest and
for the mixture. On the real barrels the mean weight is very nearly the floor, so the worst loss is close to
log2(10) = 3.32 bits; that is a description, not the guarantee. (With the rounded table even fair draws' mean arrow
is not exactly nought: about -0.00027 of a unit for 7 of 35 and -0.00014 for 7 of 47, every crest. It changes
nothing in the normalisation or the guarantee.)

## 4. The evidence

### 4.1 Factors, the three bets and their fixed mixture

At a target whose main draw has total place s_obs, crest h's **factor** is the law's chance for the set drawn over
the fair chance:

    R_h = W((h * s_obs) mod n) * C(n, 7) / Z_h          an exact fraction.

Each crest count is one bet: its **wealth** M_h starts at 1 and is multiplied by its factor at every target. The
study's one declared test is their **fixed equal mixture**

    M = (M_1 + M_2 + M_3) / 3,        evidence in bits = log2(M),

one third of the stake on each crest count at the start, never rebalanced (C03: a mixture of wealth, not an average
of the three laws at each draw, and not the best of the three chosen afterwards; M's own factor at a draw is the
three factors averaged with the three wealths as weights). The three M_h are reported as description only. Wealths
are kept as exact fractions. Bits are shown to three decimal places, worked from the numerator's and denominator's
own base-2 logarithms (Python whole numbers of any size), never by turning the fraction into a float; whether a
threshold 2^b was reached, equality included, is decided on the exact fraction (`M >= 2^b`), never on the rounded
bits. The evidence starts at 0 bits (M = 1); the peak is the greatest value reached, 0 if M never exceeds 1, with
the draw at which it was first reached ("the start" if never); the lowest point and the final value likewise.

### 4.2 What is tested, and the guarantee

**The null:** given everything before a target, the game's main draw at the target is equally likely to be any of
the C(n, 7) sets. Each law is fixed from the earlier draws only, is positive and sums to 1; so under the null each
factor's mean, given the earlier draws, is exactly 1, each M_h and M is a test martingale, and by Ville's
inequality, **for the declared forward trajectory of one game,**

    the chance, under fair draws, that M ever reaches 2^b is at most 2^-b            (20 bits: 9.54e-07).

It holds for every moment of looking at once: no yardstick for many looks is needed for this one declared bet. It
does not cover other studies or strategies chosen later. The search over steps at every target costs nothing in
validity (it is part of the fixed strategy); it costs wealth. Under fair draws the expected change of the
evidence in bits at each draw is at most nought (Jensen); a particular fair run need not fall steadily, and none
of this is a probability that the null is true.

**What it does not say (C03).** Reaching a threshold is evidence against that fair null at that bound. It does not
show that the pattern is a wave, that the model is true, or that any ticket is better. A negative reading is the
bet's loss: it is not evidence that draws are fair and not evidence of an opposite pattern.

### 4.3 The past reading and the forward test

- **The past reading (exploratory; indicative).** Targets from the game's first target (its 105th draw) to the
  draw before the forward test's first draw. The arithmetic is the same and each law saw earlier draws only, but
  the study was designed after these draws existed, by people who have seen the project's reports on them (though
  the design used invented draws only: Claude has computed no total place of any real draw). So it is indicative,
  in the owner's word (21:06), and no error bound is claimed for it.
- **The forward test.** Targets from the declared first draw of each game (section 12, Q1, constants fixed at
  ratification, never on a command line). All three wealths start again there at 1 (the evidence and its peak at 0
  bits); the laws are still fitted from the whole earlier history. For this trajectory the bound of 4.2 holds. No other
  restart, ever; no window chosen afterwards. While no forward draw is on file, the forward reading is reported as
  EMPTY.
- **Frozen before the first forward outcome (S68-C02).** The study's identity, table, fit, mixture, start draws and
  every substantive choice are frozen by the ratified specification (its document and commit, recorded in the study
  record and in every report) before the first forward draw is drawn. Every scored line the study writes is computed
  after its draw, from the frozen specification (the code may well be built after the first forward draw); the reports
  say so and claim no forecast file made before a draw. The one exception is the NEXT line, the laws for the draw not
  yet drawn, which each report prints and the next report's continuity check holds to. A substantive change after the
  freeze is a new, separately named study with its own forward accounting; the record of V1 is kept, and no change ever
  restarts V1 to erase a loss.
- **Each game on its own:** one trajectory a game; the games are never pooled or multiplied together. With two
  games, the chance under fair draws that either forward trajectory ever reaches 2^b is at most 2 * 2^-b (no
  independence needed): 2/1024 for 10 bits, 2/1048576 for 20.

### 4.4 The findings assessment (the bands, declared now)

For each game, from the greatest value the mixture's evidence has reached (its peak). Declared now; the owner's
YES of 21:06 (Q2), to be ratified with this specification.

| Peak | The forward test says | The past reading says |
|---|---|---|
| Under 10 bits | Did not reach the noting band. | Exploratory: did not reach the noting band. |
| 10 bits, under 20 | Worth noting; not a finding (anytime bound 1 in 1,024 for one game). The test goes on. | Exploratory: reached the 10-bit band; warrants attention only. |
| 20 bits or more | Strong evidence against the fair law by this declared test (anytime bound 1 in 1,048,576 for one game), put to the owner. | Exploratory: reached the 20-bit band; warrants attention only; the forward test decides. |

Neither column is a probability that the null is true, a p-value of the wave model or proof of a wave. The
assessment also gives the final evidence, the lowest point, the draw at which the peak was first reached and the
three crests' own figures, all as description. It never names a ticket.

## 5. Earlier draws only, determinism, and what the study reads and writes

- **Where it runs.** Only in the real DEV tree: it enters it with the engine's `research.tree_lock.enter_tree(...,
  must_be='DEV')` (the settings file read, the role checked, the working folders checked to be real folders) and
  holds the tree's existing lock (`tree_lock`) for the whole run, so it never overlaps a research job, a copy, a
  restore or another study run; if the lock is held it refuses. No new lock.
- **Reading.** For each game it reads the accepted results once, through the engine's own reader
  (`research.reader.results_on_file`, which checks the file against its ledger and that the draws run upward by
  one: a missing draw is a refusal), and uses that one snapshot for the whole run of that game. For each target from
  the game's first draw + 104 to its last draw, it asks the reader for the permitted view
  (`permitted_view(results, method_id='E_68', variant_id='E68_RING_TOTAL_PHASE_STUDY_V1', target=...,
  observation_view='UNORDERED_SET', include_dates=False)`: the draws before the target and nothing else; these
  identities name the study and register no method) and passes only each row's main numbers to the pure module.
  Only when the three laws are fixed, and the two routes have agreed on them, does it read the target's own draw
  (`research.scoring.read_outcome(...)['MAIN']`) to form the factors. So N-1 isolation is the engine's own,
  unweakened. At last draw + 1 (not yet on file) it fixes the three laws for the next draw and reads no outcome.
  The reader may itself check fields such as dates or the Powerball for the file's integrity; no date and no other
  barrel enters the calculation. DEV's accepted results are as current as the owner's last
  `Copy_From_PROD.bat data DEV`; the report names the last draw it read.
- **These functions are all it uses of the engine,** read-only. The law is a pure module that takes plain lists of
  numbers, uses Python's standard library only, holds its own frozen constants (2.3) and knows nothing of files.
  The program uses no dependency DEV does not already have; nothing new is installed.
- **Deterministic.** No clock, no randomness and no network in the calculation; the same results file and code give
  the same CSV and TXT files, byte for byte (the log, below, holds the time of day and is not). The draw number is
  the only time axis; no date is used.
- **Writing.** Only under `results\studies\E_068\` of the DEV tree (DEV's `results\` is not committed; the folder
  and every part of its path are refused if a link or reparse point, as elsewhere in the project). For each game:
  - `E68_STUDY_<GAME>_to_<last draw>.csv`, one line a target: the draw number; which reading (PAST, FORWARD or NEXT
    for the unscored last draw + 1); T; for each crest its step, zc, zs, floor and whether capped (the frozen law's
    whole description) and its factor as an exact fraction (empty on the NEXT line); the three wealths' and the
    mixture's bits; the peak so far.
  - `E68_STUDY_<GAME>_to_<last draw>.txt`: the study ID; the ratified specification and its commit; the declared
    forward first draw; the SHA-256 of each of the study's files and of the frozen table; the results file's SHA-256,
    ledger version, first and last draw; a SHA-256 over the CSV's lines; each reading's summary (its draws, final,
    peak and the draw it was first reached, lowest; EMPTY if it has no draw) with its band of 4.4; and the three laws
    fixed for the next draw, not yet drawn.
  - **Order of work.** The whole game is computed and both routes agree before anything is written. Then both
    files' names are checked: if either exists with other bytes, the study refuses and changes neither; if both
    exist with the same bytes, it leaves them. Each new file is written under a temporary name ending `.writing` and
    renamed when whole; an unexpected input/output fault can leave one such file or one of the two reports without
    the other, which the next run reports and does not hide. Reports for different last draws are kept side by side,
    never replaced.
  - **Continuity guard (S68-C04).** Before writing, the study finds that game's report with the latest last draw
    that a successful run made earlier. Its study ID, specification and table must be this run's, and every CSV line
    it holds must equal this run's line for the same draw, byte for byte (its NEXT line: the law's part, draw to
    floor, must equal this run's, which now has a factor too). If not, or if the accepted results now end
    before that report's last draw, it writes no report for that game and says CONTINUITY UNCERTAIN, for the owner
    to review; earlier reports are kept. (Not a new ledger: one comparison with the longest earlier report.)
  - `E68_STUDY_LOG.txt` there gets one line for every run, a refused one included: the PC's time of day (read only),
    the games asked for, each game's last draw, and its status (DONE, LEFT AS IS, REFUSED with the reason, CONTINUITY
    UNCERTAIN). A refused game writes no report; the log never says a refused run finished.
- **Kept and backed up.** The tree's backup ZIP (made after every research job and by `Backup.bat`) holds the whole
  tree but its Python, so it holds these reports. `Copy_From_PROD.bat data DEV` replaces `source_data` and
  `results\research` only and leaves `results\studies` alone. The owner may commit the small TXT reports, or
  paste their summary, into the study record (section 10); the CSV and any set are never committed.
- **Nothing else:** no forecast record, no score, no report of the ranking system, no installable flag.

## 6. The second, independent check

At every target (the NEXT one included) each crest's law is worked out twice from the view's main numbers, each
route making its own totals from the numbers, its own candidate list, choice, floor, weights and normaliser; they
share only the frozen constants. **Before the target's draw is read,** the two frozen laws must be equal: the
step, zc, zs, the floor, and the exact chance of every total place s with N[s] > 0. Then the factor of the set
drawn, from each route, must be the same exact fraction. Otherwise the study stops and writes no report for that
game (S68-C03).

| Part | First route | Second route |
|---|---|---|
| A draw's total place | the sum of (j - low), mod n | the numbers' ring positions counted into an n-slot tally, then the weighted sum mod n |
| N[s] | built up number by number: sets by size and total place | the closed form (below) |
| The arrow sums | draw by draw, candidates in order, the best kept as it goes | by total place (each total place's list of lags), every candidate's power listed, the choice made over the list |
| The law and the factor | from the table of weights W and Z_h | from `floor * C(n, 7) + 9 * (the sum of N[s] * amp)` and each total place's amp |

The closed form (the number of k-subsets of a ring of n whose places sum to s; von Sterneck's count):

    N[s] = (1 / n) * the sum over the divisors d of gcd(n, k) of (-1)^(k + k/d) * c_d(s) * C(n / d, k / d),
    c_d(s) = the sum over the divisors e of gcd(d, s) of mu(d / e) * e          (Ramanujan's sum; mu is Moebius's).

It follows from coefficient extraction of the product over j of (1 + x zeta^(l j)) and the finite Fourier
transform (the reviewer derived it independently, turn 61); for 7 of 35 it is `N[s] = (C(35, 7) + 5 c_7(s)) / 35`
with `c_7(s) = 6` when 7 divides s and -1 otherwise. Checked in the scratch against listing every set for every k
of every ring of 2 to 13 numbers, and against the first route for 7 of 35 and 7 of 47. Beyond the two routes, the
tests compare the whole law with listing every set on small rings, the totals made from the label sets
themselves (section 9): the truly independent oracle.

## 7. Known answers (by hand; each confirmed by the scratch)

- **The counts.** Pairs on a ring of four: N = (1, 2, 1, 2). 7 of 35 and 7 of 47: as 2.1.
- **Q, a ball stepping round.** A ring of four, one ball a draw, 104 draws, the ball one place on each draw and at
  position 0 in the newest. Crest 1: step +128, Z = (0, 104,000,000), capped; weights by position (2080, 3952,
  2080, 208) * 10^12; the law (1/4, 19/40, 1/4, 1/40): position 1, where the ball goes next, is favoured 19 to 1
  over position 3. Crest 2: step +256, Z = (-104,000,000, 0). Crest 3: step -128, Z = (0, -104,000,000). If the
  ball does go to position 1, all three factors are 19/10 and the evidence gains log2(19/10) = 0.926 bits. If it
  goes to position 3 instead, crests 1 and 3 have the factor 1/10 and crest 2, which cannot tell positions 1 and 3
  apart, 19/10: the mixture is (1/10 + 19/10 + 1/10) / 3 = 7/10.
- **R, a standing total.** The same ring, the ball always at position 0. Every crest: step 0, Z = (104,000,000, 0);
  crest 1's law (19/40, 1/4, 1/40, 1/4); crest 2's (19/40, 1/40, 19/40, 1/40).
- **U, uncapped.** The same ring, the eight draws 0, 0, 0, 1, 2, 0, 2, 1 thirteen times over. Crest 1: step 0,
  Z = (26,000,000, 26,000,000), estimated strength 0.707, not capped; weights (1404, 1404, 468, 468) * 10^12; the
  law (3/8, 3/8, 1/8, 1/8); factors 3/2, 3/2, 1/2, 1/2.
- **P, pairs.** A ring of four, two numbers a draw, the total place one on each draw and 0 in the newest. Crest 1:
  step +128; the law by total place (1/6, 19/30, 1/6, 1/30), which is N times the weights over Z; factors by total
  place 1, 19/10, 1, 1/10.
- **M, the mixture (the reviewer's fixture; arithmetic of 4.1 only, not a claim about any fit).** From equal
  initial wealth, factors (1/10, 19/10, 1/10) for crests 1, 2, 3 give the mixture 7/10; then factors (19/10, 1/10,
  19/10) give every wealth 19/100 and the mixture 19/100, not 7/10 times 13/10 = 91/100. A restart before the
  second draw gives all wealths 1 and the mixture 13/10.

## 8. Refusals

The pure module refuses (ValueError): a ring of fewer than two numbers; a draw of another size than the first, with
a number twice or outside the barrel; fewer than 104 earlier draws; a crest count outside 1 to 3; an observed set
that is not a legal draw. The program refuses, writes no report for the game and logs the reason when: the tree
is not DEV or its lock is held (then for every game); the reader refuses the results (missing, changed outside the
updater, a draw missing); the two routes differ at any target; the frozen table's SHA-256 is not the pinned one;
an output file exists with other bytes, or a `.writing` file is left from an earlier fault; the continuity guard
fails (CONTINUITY UNCERTAIN); a game has fewer than 105 draws. It never ends another process and never touches the
clock's setting. A STOP is a STOP.

## 9. Tests and limits

### 9.1 Tests (in `tests/test_research_study_E_068.py`; part of the suite)

- The counts: both routes against listing every set for small rings; the figures of 2.1.
- The law against listing every set (rings of 9, 11 and 12 numbers; 3 to 5 drawn; each crest, including crests
  that do not divide evenly into the ring, and rings whose counts are uneven), the totals made by the test from the
  label sets: positive, sums to exactly 1, the fair mean of the factor exactly 1, no weight ratio above 19, every
  factor between 1/19 and 19; the two routes' laws and factors equal.
- The known answers of section 7 (M included); the frozen table's full SHA-256; the table and `lowest_step` equal
  to `_shared/wave_fit_v1.py`'s; `ring_place` equal to E_61's `place` on both real barrels.
- The tie rule (equal powers to the smaller |m|, then the positive), the band's ends, step 256 counted once, step 0,
  a zero arrow sum, a negative step, capped and uncapped laws, a threshold reached exactly.
- Earlier draws only: on a fixture tree, changing the target's own draw changes its factor and nothing of its laws;
  changing a later draw changes nothing at the target; the laws printed for the next draw equal those a later run
  uses when that draw is on file.
- The program on fixture trees (invented draws): the output files, their determinism byte for byte, the refusal to
  overwrite, every refusal of section 8, the two readings split at the declared draw, EMPTY before it, the
  restart of all three wealths and the peak, the NEXT line without an outcome read, the continuity guard (an
  earlier report changed, a shorter results file), a held lock, ASCII and Windows line ends, nothing written outside
  its own folder.
- Planted faults, each of which a test must catch: a lag off by one; the step's sign turned; the cap left out; Z_h
  without the counts; a factor not multiplied by C(n, 7); the target's draw let into the fit; the total made from
  seven rounded places; step 0 dropped; crest h not applied to the total; the mixture as the mean of the factors at
  each draw, or as the best crest; a restart of the mixture alone; the forward start one draw early or late.
- Invented worlds with fixed seeds: a planted strong wave passes 20 bits; the same draws in scrambled order do
  not; a fair world stays under 10 bits. (Checks of the code on those seeds, not statistical proofs.)

### 9.2 What it can and cannot find (author's exploratory evidence; invented draws; 40 worlds of each kind)

The specified law and mixture; a wave world has a random crest count (1 to 3), step and phase; "static" is step 0;
"scrambled" is a strength-0.5 wave world with its draws shuffled, which destroys the rhythm.

| Invented world | 7 of 35, 450 draws: final bits (lowest, median, highest) | peak reached 10 / 20 bits | 7 of 47, 238 draws: final bits | peak reached 10 / 20 bits |
|---|---|---|---|---|
| Fair draws | -19.7, -10.5, 3.6 | 0 / 0 of 40 | -11.2, -6.5, 3.0 | 0 / 0 of 40 |
| Wave, strength 0.3 | -17.1, -6.4, 15.2 | 5 / 1 | -13.7, -5.7, 6.9 | 0 / 0 |
| Wave, strength 0.5 | -5.1, 26.7, 49.2 | 36 / 31 | -7.2, 4.3, 17.3 | 12 / 0 |
| Wave, strength 1 | 114.6, 143.4, 165.9 | 40 / 40 | 34.7, 54.8, 66.1 | 40 / 40 |
| Static, strength 0.5 | 0.1, 23.9, 52.1 | 36 / 28 | -8.5, 6.6, 29.5 | 13 / 2 |
| Scrambled wave, 0.5 | -18.5, -12.8, -3.4 | 0 / 0 | -13.3, -5.4, 5.9 | 0 / 0 |

- **Limits, said plainly.** Sensitivity to a wave of strength 0.3 was low in these examples (Powerball's length: 5
  of 40 reached 10 bits, 1 reached 20; Oz Lotto's: none). At Oz Lotto's shorter length a medium wave reached 10
  bits in 12 of 40 and 20 in none, a static one 20 bits in 2: mostly only a strong one is found. Illustratively,
  the forward test gained about 0.4 bits a draw on a wave of full strength and under 0.1 on one of strength 0.5, so
  twenty forward bits might take about a year of draws for a strong wave and several years for a medium one; that
  is not a guaranteed or expected hitting time. It is a patient test.
- **A wave of strength 1 means** the least favoured total places almost never come up. Real draws that lopsided
  would be astonishing; the table shows what the instrument does, not what is expected.
- The moment estimate is a declared estimator, not the best possible fit (C03); the laws are still exact.
- 40 worlds prove no sensitivity; they show the instrument behaves as designed. Fair worlds' 0 of 40 is a
  description, not a rate.
- The scratch draws its invented worlds from a close planted analogue of the declared law (a shifted table index),
  not from exactly the fitted family; its fast search uses NumPy 64-bit sums, safe at these lengths only. The study
  itself uses Python's whole numbers.

## 10. Files, layout and fingerprints

| File (under `a_p_r_i_r_DEV\`) | What it is |
|---|---|
| `studies\E_068\collective_law_v1.py` | the pure law and evidence module: both routes, its own frozen constants; reads no file |
| `studies\E_068\study_e68.py` | the walk-forward program (section 5) |
| `studies\E_068\Run_Study_E68.bat` | its launcher: DEV's own Python, `-I -B`; `POWERBALL`, `OZLOTTO` or `BOTH` |
| `studies\E_068\README_E68_STUDY.md` | how to run it and how to read its output |
| `tests\test_research_study_E_068.py` | its tests |

- **No fingerprint moves.** The engine's fingerprint covers `src\` (the methods' own folders apart); the updater's
  and the reporting part's cover their folders; the launchers' covers the named root files. `studies\` is a new
  folder beside `src\`, `deploy\` and `tests\`, in none of them, and is not installed by any command. For the same
  reason the operations manual (a root file) is not changed now: its catalogue line for E_68 is corrected at the
  next refresh that changes the manual anyway; until then the study's README is its documentation.
- **The local runner** never runs it: its rulebook lets it run only what a task file names, and no task file will
  name this launcher. A line naming it among the commands never run against a real tree can go into the rulebook's
  next version (the owner's decision then, not now).
- **Written so that the engine could adopt it later** (the middle way): the pure module's functions take a
  barrel's earlier draws and return a frozen law with a method for a set's exact chance. Nothing is built for
  that now.
- **The study's record:** `exchange/E68_STUDY/E68_Study_Record.md`, add-only. It opens with the ratified
  specification and commit, the study ID, the table's SHA-256 and the declared forward first draws. Then, for each
  run the owner chooses to record, the report's summary (he commits the small `.txt` report or pastes its
  summary) and the findings assessment by the bands of 4.4, written by Claude and read by the reviewer. The decision
  log notes each entry. If the record is lost after a restore, the owner checks it against the recorded summaries
  and backups; nothing claims an independent proof.

## 11. Kept for later (named, not built now)

Marked groups of numbers with a phase contrast (the reviewer's parity example; the groups would have to be chosen
without the real record). Phases fitted per number (identification, gauge and stability to solve first). An
interacting Hamiltonian; a declared soft update on the last draw. A reference bet from a product law or from
E_57's law, to tell a joint effect from a number-level one. An engine interface for set laws (route B), if a study
earns it. A mixture over steps instead of the best step.

## 12. Decisions

**For the owner, at ratification:**

- **Q1. The forward test's first draws: the first draw of each game not yet drawn at the freeze** (S68-C02: not
  "the last draw on file plus 1", which can lag). The owner's 21:06: the last on file are Powerball 1593 and Oz Lotto
  1710. By the game profiles' weekly arithmetic (no lottery site consulted), Powerball 1594 falls on Thursday 3
  December and Oz Lotto 1711 fell on Tuesday 1 December, already drawn though not yet on file. **Proposed:
  POWERBALL 1594 and OZLOTTO 1712**, for him to confirm at ratification that neither has been drawn; if he
  ratifies after Powerball 1594 is drawn, the first Powerball draw then still to come. Fixed in the ratified
  document as constants; never inferred from a file and never on a command line.
- **Q2. The bands of 4.4** (10 bits worth noting, 20 bits strong): **YES (21:06)**, to be ratified with the rest.
- **Q3. The names** (section 1), the folder `studies\E_068\`, the output folder `results\studies\E_068\` and the
  record `exchange/E68_STUDY/E68_Study_Record.md`: **YES (21:06)**.

**Choices I made, for the reviewer to test (each could have gone another way):**

- R1. The total place is the exact remainder mod n, read once at the table's nearest step, not the sum of seven
  rounded places: the counts are then the closed form's, almost even, and one rounding replaces seven.
- R2. Step 0 is a candidate (a standing favoured total place is a collective law no built method looks for); steps
  1 to `lowest_step(T) - 1` stay out, as everywhere else.
- R3. The full moment estimate is bet, not half of it. Half loses less on fair draws (median -1.9 against -10.5
  bits, 7 of 35) but reaches 20 bits less often on a real wave (24 against 31 of 40 at strength 0.5; 19 against 28
  static). Losing slowly on fair draws costs nothing in validity; power is what matters.
- R4. The cap at 9/10 by raising the floor: exact, and it bounds one draw's loss.
- R5. One equal mixture over crests 1 to 3; restarted once, at the forward test's first draw.
- R6. The second route of section 6: is the closed form and the regrouped search independent enough, given the
  listing tests?
- R7. The program uses the engine's reader and outcome function, read-only, as its only tie to the engine.

All seven agreed by the reviewer (turn 61), with the qualifications S68-C01 to C04 taken in here.

## 13. Dependencies, cost and output

The pure module: Python's standard library only. The program: DEV's existing environment; no new dependency.
Cost (cloud measure of the scratch's search, provisional): under a tenth of a second a target for the three crests
by one route, so about a minute a game for both routes; to be measured on invented fixtures for both routes and the
whole output before the owner's first run. Output: two small files a game and a log line (section 5). Nothing is
installed anywhere.

## 14. Changes from v0.1

- **S68-C01:** section 1 says exactly what the law is (generally not a product law, no determinantal restriction
  claimed, fair at no modulation; the computed law an exact approximation of the coherent wave) and that 6.7e-07
  and 9.6e-08 are the greatest seen, not proved; section 3: no weight ratio above 19, one draw's loss at most
  log2(19) = 4.248 bits (log2(10) only a description); the rounded table's fair mean arrow noted.
- **S68-C02:** Q1 is the first draw not yet drawn at the freeze, with the owner's figures and a proposal (Powerball
  1594, Oz Lotto 1712); 4.3 the freeze, replayed forecasts labelled, a substantive change a new study; 4.1 the
  mixture's own factor, exact comparisons, the peak's start and draw, EMPTY; 4.2 Ville for the declared forward
  trajectory, Jensen, no probability of the null; 4.3 the two-game bounds; 4.4 the bands for each reading in the
  reviewer's words; 9.2's limits worded as observed.
- **S68-C03:** each route makes its own totals, choice, floor and normaliser; the whole frozen law compared before
  the outcome is read, the NEXT law included; the module's own pinned constants (full SHA-256), tested equal to the
  helper's and to E_61's place; tests and planted faults added; the mixture fixture M.
- **S68-C04:** section 5: DEV only through `enter_tree`, the tree's lock held, one results snapshot a game, the view
  identities, main numbers only, last draw + 1 unscored; the CSV and TXT contents; the order of work, `.writing`
  files, side-by-side reports, the continuity guard, the log's statuses; backups and copies; the dependency wording.
- **The owner (21:06):** the past reading is "indicative"; Q2 and Q3 YES; the last draws on file.

## 15. Settled at ratification (RAT-127)

- **Q1, the forward test's first draws (the owner, 21:12):** "ozlotton next draw next week is 1712, powerball is
  tomorrow night draw 1594." So **POWERBALL 1594 and OZLOTTO 1712**, both still to be drawn at this freeze. These
  are constants of the study; never inferred from a file and never given on a command line.
- **The reviewer's three implementation clarifications (turn 63), binding on the build and its review:**
  1. **NEXT is the next draw not on file,** which need not be a draw not yet drawn (for the reason of Q1). It is an
     unscored law and the continuity anchor; it is called a genuine before-the-draw forecast only when the owner
     establishes that it was made before that draw. In section 0, "before each draw" means the forecast's origin in
     the mathematics, not when the program ran; and fair draws lose in expected log evidence, not on every path.
  2. **The log only after a safe, locked place exists.** A refusal because the tree is not DEV, the lock is held,
     or an output path is unsafe is printed on the console only, with a nonzero exit code, and writes nothing (no
     log line). The study takes the tree's ordinary lock (`records\TREE.lock`, written for the run and removed, the
     one file outside its own folder that it touches) with no held-key bypass. It refuses linked or non-ordinary
     output files as well as folders (the log, `.writing` names, earlier reports) and never follows a link.
  3. **The continuity identity includes the study's file hashes.** An earlier report counts as a successful record
     only when its TXT and CSV are both present and the CSV's recorded digest matches. If the recorded hashes of the
     study's files differ from this run's, the old evidence path is not silently certified: a non-scientific code
     correction is accepted only after the owner has reviewed that the scientific prefix is identical; a
     substantive change to the law is a separately named study with its own forward accounting.

END.
