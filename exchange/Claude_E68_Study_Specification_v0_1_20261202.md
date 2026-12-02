# Study specification: E_68 - the collective two-wave law on the ring of the numbers; evidence in bits (v0.1)

2 December 2026. Written by the Claude web chat (Fable). **Status: a candidate for the reviewer (ChatGPT) and then
the project owner. It ratifies nothing and authorises no code and no run.** It follows the design note
`exchange/Claude_E68_Design_Note_v0_1_20261202.md` (decision log entry 606) as corrected by the reviewer's turn 58
(E68-C01 to C04, all accepted, turn 59, entry 607), the two AIs' consensus on the middle way, and the owner's four
yeses to the scope (20:30, entry 608). It is the specification of a **study**, not of a method, so it follows the
method template (RAT-102) only where that fits. Scratch calculation (invented draws only; not the study's code):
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
- **Two readings, kept apart.** Over the draws that already exist the reading is **exploratory** (the study was
  designed after them, though without looking at them). Only draws drawn after the study is frozen make the
  **forward test**, which is a true test but a slow one: one draw a week a game.
- **What it can find.** On invented draws: a strong pattern is found decisively in either game; a medium one in
  Powerball's length of history but not in Oz Lotto's; a weak one in neither (section 9). Fair draws never looked
  like evidence.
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
- **What it is, said exactly (C01).** The law is the squared amplitude of two product waves interfering: a real,
  normalised law on seven-sets that is neither a product law nor a determinant. It is one restricted coherent
  family, not a general wave on configuration space and not a Hamiltonian. Its strength and phase are moment
  estimates, not a likelihood fit. No physical entanglement of balls is asserted.
- **What the design note said too strongly (C01, corrected here).** Not every collective wave is invisible to
  number rankings: the reviewer's parity example, inside this same two-wave family, moves two numbers' chances
  from far below fair to far above. What is true: **this ring law** hardly moves a number's chance (the continuous
  law at full strength: by at most 7.4e-07 of itself for 7 of 35; the declared law of section 3: within 6.7e-07 and,
  for 7 of 47, 9.6e-08 in the scratch) and its best-aligned ticket has three or more hits with chance 0.12525853
  against 0.12482973 fair, so number rankings have next to no power for it; and no number ranking can identify a
  joint law or tell it from another law with the same number chances. E_22, E_58, E_59 and E_57 are restricted
  special cases of number-level content, not the whole of it. The direct measure of a law on whole draws is its
  likelihood.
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

Everything is whole numbers and exact fractions, from the frozen cosine table `COSINE` of
`src/methods/_shared/wave_fit_v1.py` (512 steps round the circle, each entry 1,000,000 times the cosine, SHA-256
`8f4425a9...c58ba3f0`, pinned again in the study's own module). A ring position a is read at the table's nearest
step, E_61's rule: `ring_place(a) = ((1024 a + n) // (2 n)) mod 512`. The declared law (section 3) is exact for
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
floor is raised so that the strength is exactly 9/10 at the peak: the most favoured sets are 19 times as likely as
the least, never more, so no set's chance is nought and one unlucky draw can cost at most log2(10) = 3.33 bits
(nearly). The cap needs no square root.

## 4. The evidence

### 4.1 Factors, the three bets and their fixed mixture

At a target whose main draw has total place s_obs, crest h's **factor** is the law's chance for the set drawn over
the fair chance:

    R_h = W((h * s_obs) mod n) * C(n, 7) / Z_h          an exact fraction.

Each crest count is one bet: its **wealth** M_h starts at 1 and is multiplied by its factor at every target. The
study's one declared test is their **fixed equal mixture**

    M = (M_1 + M_2 + M_3) / 3,        evidence in bits = log2(M),

one third of the stake on each crest count at the start, never rebalanced (C03: a mixture of wealth, not an average
of the three laws at each draw, and not the best of the three chosen afterwards). The three M_h are reported as
description only. Wealths are kept as exact fractions. Bits are shown to three decimal places from the exact
fraction; whether a threshold 2^b was reached is decided on the exact fraction, never on the rounded bits.

### 4.2 What is tested, and the guarantee

**The null:** given everything before a target, the game's main draw at the target is equally likely to be any of
the C(n, 7) sets. Each law is fixed from the earlier draws only, is positive and sums to 1; so under the null each
factor has mean exactly 1 whatever the earlier draws were, each M_h and M is a test martingale, and by Ville's
inequality

    the chance, under fair draws, that M ever reaches 2^b is at most 2^-b            (20 bits: 9.54e-07).

It holds for every moment of looking at once: no yardstick for many looks is needed for this one declared bet. The
search over steps at every target costs nothing in validity (it is part of the fixed strategy); it costs wealth,
which is why fair draws lose slowly.

**What it does not say (C03).** Reaching a threshold is evidence against that fair null at that bound. It does not
show that the pattern is a wave, that the model is true, or that any ticket is better. A negative reading is the
bet's loss: it is not evidence that draws are fair and not evidence of an opposite pattern.

### 4.3 The past reading and the forward test

- **The past reading (exploratory).** Targets from the game's first target (its 105th draw) to the last draw before
  the forward test begins. The arithmetic is the same and each law saw earlier draws only, but the study was
  designed after these draws existed, by people who have seen the project's reports on them (though the design
  used invented draws only: Claude has computed no total place of any real draw). So the bound of 4.2 is quoted
  for the past reading as an indication, never as a calibrated error rate.
- **The forward test.** Targets from a draw number declared for each game at ratification: the first draw not yet
  drawn then (section 12, Q1). The mixture starts again there at 1, a third on each crest count; the laws are still
  fitted from the whole earlier history. For this trajectory the bound of 4.2 is a true error bound. No other
  restart, ever; no window chosen afterwards.
- **Each game on its own:** one trajectory a game; the games are never pooled or multiplied together. With two
  games, the chance under fair draws that either forward trajectory ever reaches 2^b is at most 2 * 2^-b.

### 4.4 The findings assessment (the bands, declared now)

For each game and each reading, from the greatest value the mixture's evidence has reached (its peak):

| Peak of the evidence | What the assessment says |
|---|---|
| Under 10 bits | No evidence against fair draws by this study. |
| 10 bits, under 20 | Worth noting; not a finding (the bound is 1 in 1,024). The forward test goes on. |
| 20 bits or more | Strong evidence against the fair law by this test (the bound is 1 in 1,048,576), put to the owner. |

The past reading is always labelled exploratory, whatever its band; a high past reading only says where the forward
test may be worth watching. The assessment also gives the final evidence, the lowest point, the draw at which the
peak was reached and the three crests' own figures, all as description. It never names a ticket.

## 5. Earlier draws only, determinism, and what the study reads and writes

- **Reading.** The study reads the accepted results of the tree it lies in (DEV; `source_data\`, never changed) once,
  through the engine's own reader (`research.reader.results_on_file`, which checks the file against its ledger and
  that the draws run upward by one: a missing draw is a refusal). For each target it asks that reader for the
  permitted view (`permitted_view`: the draws before the target and nothing else, the unordered view, no dates) and
  fits the three laws from the view's main numbers. Only when the three laws are fixed does it read the target's
  own draw (`research.scoring.read_outcome`) to form the factors. So N-1 isolation is the engine's own, unweakened.
  DEV's accepted results are as current as the owner's last `Copy_From_PROD.bat data DEV`; the report names the
  last draw it read.
- **These three functions are all it uses of the engine,** read-only. The law itself is a pure module that takes
  plain lists of numbers and uses nothing of the engine but the frozen table and `lowest_step`.
- **Deterministic.** No clock, no randomness and no network in the calculation; the same results file gives the
  same output files, byte for byte. The draw number is the only time axis; no date is read.
- **Writing.** Only under `results\studies\E_068\` of the DEV tree (DEV's `results\` is not committed): for each
  game `E68_STUDY_<GAME>_to_<last draw>.csv` (one line a target: the draw number; for each crest its step, zc, zs,
  whether capped and its factor as an exact fraction; the three wealths' and the mixture's bits; the peak so far;
  which reading the target belongs to) and `E68_STUDY_<GAME>_to_<last draw>.txt` (the identity of the run: the
  study ID, the SHA-256 of each of the study's files, the results file's SHA-256, ledger version, first and last
  draw; the summary of each reading; the band of 4.4; a SHA-256 over the factor lines; and the three laws fixed for
  the next draw, not yet drawn, as their steps, zc and zs). If an output file of that name exists with other bytes,
  the study refuses and changes nothing; with the same bytes it leaves it. A line is added to
  `E68_STUDY_LOG.txt` there for every run (with the PC's time of day, read only). It takes no lock: it changes
  nothing that another command uses.
- **Nothing else:** no forecast record, no score, no report of the ranking system, no installable flag.

## 6. The second, independent check

At every target each factor is worked out twice and the two exact fractions must be equal, or the study stops and
writes no output for that game.

| Part | First route | Second route |
|---|---|---|
| N[s] | built up number by number: sets by size and total place | the closed form (below) |
| The arrow sums | draw by draw, candidates in order, the best kept as it goes | by ring position (each position's lags), every candidate's power listed, the choice made over the list |
| The factor | from the table of weights W and Z_h | from `floor * C(n, 7) + 9 * (the sum of N[s] * amp)` and the observed set's amp |

The closed form (the number of k-subsets of a ring of n whose places sum to s; von Sterneck's count):

    N[s] = (1 / n) * the sum over the divisors d of gcd(n, k) of (-1)^(k + k/d) * c_d(s) * C(n / d, k / d),
    c_d(s) = the sum over the divisors e of gcd(d, s) of mu(d / e) * e          (Ramanujan's sum; mu is Moebius's).

Checked in the scratch against listing every set for every k of every ring of 2 to 13 numbers, and against the
first route for 7 of 35 and 7 of 47. Beyond the two routes, the tests compare the whole law with listing every set
on small rings (section 9), which is the truly independent oracle.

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

## 8. Refusals

The pure module refuses (ValueError): a ring of fewer than two numbers; a draw of another size than the first, with
a number twice or outside the barrel; fewer than 104 earlier draws; a crest count outside 1 to 3; an observed set
that is not a legal draw. The program refuses and writes nothing for the game when: the reader refuses the results
(missing, changed outside the updater, a draw missing); the two routes differ at any target; the frozen table's
SHA-256 is not the pinned one; an output file exists with other bytes; a game has fewer than 105 draws. It never
ends another process and never touches the clock's setting. A STOP is a STOP.

## 9. Tests and limits

### 9.1 Tests (in `tests/test_research_study_E_068.py`; part of the suite)

- The counts: both routes against listing every set for small rings; the figures of 2.1.
- The law against listing every set (rings of 9, 11 and 12 numbers; 3 to 5 drawn; each crest): positive, sums to
  exactly 1, the fair mean of the factor exactly 1, the cap's 19 to 1 never passed; the two routes' factors equal.
- The known answers of section 7, and `ring_place` equal to E_61's `place` on both real barrels.
- The tie rule (equal powers to the smaller |m|, then the positive), the band's ends, step 256 counted once, step 0.
- Earlier draws only: on a fixture tree, changing the target's own draw changes its factor and nothing of its laws;
  changing a later draw changes nothing at the target; the laws printed for the next draw equal those a later run
  uses when that draw is on file.
- The program on fixture trees (invented draws): the output files, their determinism byte for byte, the refusal to
  overwrite, every refusal of section 8, the two readings split at the declared draw, the mixture's restart, the
  exact threshold comparison at a boundary, ASCII and Windows line ends, nothing written outside its own folder.
- Planted faults, each of which a test must catch: a lag off by one; the step's sign turned; the cap left out; Z_h
  without the counts; a factor not multiplied by C(n, 7); the target's draw let into the fit.
- Invented worlds with fixed seeds: a planted strong wave passes 20 bits; the same draws in scrambled order do
  not; a fair world stays under 10 bits. (Checks of the code on those seeds, not statistical proofs.)

### 9.2 What it can and cannot find (author's exploratory evidence; invented draws; 40 worlds of each kind)

The specified law and mixture; a wave world has a random crest count (1 to 3), step and phase; "static" is step 0;
"scrambled" is a strength-0.5 wave world with its draws shuffled, which destroys the rhythm.

| Invented world | 7 of 35, 450 draws: final bits (lowest, median, highest) | peak passed 10 / 20 bits | 7 of 47, 238 draws: final bits | peak passed 10 / 20 bits |
|---|---|---|---|---|
| Fair draws | -19.7, -10.5, 3.6 | 0 / 0 of 40 | -11.2, -6.5, 3.0 | 0 / 0 of 40 |
| Wave, strength 0.3 | -17.1, -6.4, 15.2 | 5 / 1 | -13.7, -5.7, 6.9 | 0 / 0 |
| Wave, strength 0.5 | -5.1, 26.7, 49.2 | 36 / 31 | -7.2, 4.3, 17.3 | 12 / 0 |
| Wave, strength 1 | 114.6, 143.4, 165.9 | 40 / 40 | 34.7, 54.8, 66.1 | 40 / 40 |
| Static, strength 0.5 | 0.1, 23.9, 52.1 | 36 / 28 | -8.5, 6.6, 29.5 | 13 / 2 |
| Scrambled wave, 0.5 | -18.5, -12.8, -3.4 | 0 / 0 | -13.3, -5.4, 5.9 | 0 / 0 |

- **Limits, said plainly.** A wave of strength 0.3 or less is beyond this study at these lengths. Oz Lotto's
  shorter history shows only a strong one. The forward test gains about 0.4 bits a draw on a wave of full strength
  and under 0.1 on one of strength 0.5: twenty bits forward needs about a year of draws for a strong wave and
  several years for a medium one. It is a patient test.
- **A wave of strength 1 means** the least favoured total places almost never come up. Real draws that lopsided
  would be astonishing; the table shows what the instrument does, not what is expected.
- The moment estimate is a declared estimator, not the best possible fit (C03); the laws are still exact.
- 40 worlds prove no sensitivity; they show the instrument behaves as designed.

## 10. Files, layout and fingerprints

| File (under `a_p_r_i_r_DEV\`) | What it is |
|---|---|
| `studies\E_068\collective_law_v1.py` | the pure law and evidence module: both routes; reads no file |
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
- **The study's record:** `exchange/E68_STUDY/E68_Study_Record.md`, add-only: for each run the owner chooses to
  record, the report's summary (he commits the two small `.txt` reports or pastes their summary) and the findings
  assessment by the bands of 4.4, written by Claude and read by the reviewer. The decision log notes each entry.

## 11. Kept for later (named, not built now)

Marked groups of numbers with a phase contrast (the reviewer's parity example; the groups would have to be chosen
without the real record). Phases fitted per number (identification, gauge and stability to solve first). An
interacting Hamiltonian; a declared soft update on the last draw. A reference bet from a product law or from
E_57's law, to tell a joint effect from a number-level one. An engine interface for set laws (route B), if a study
earns it. A mixture over steps instead of the best step.

## 12. Decisions

**For the owner, at ratification:**

- **Q1. The forward test's first draws.** For each game, the first draw not yet drawn when you ratify: tell me the
  last draw number on file in PROD for Powerball and for Oz Lotto on that day; the two constants are those plus 1.
- **Q2. The bands of 4.4** (10 bits worth noting, 20 bits strong), declared before any run.
- **Q3. The names** (section 1), the folder `studies\E_068\`, the output folder `results\studies\E_068\` and the
  record `exchange/E68_STUDY/E68_Study_Record.md`.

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

## 13. Dependencies, cost and output

Python's standard library only; no new dependency. Cost (cloud measure, provisional): under a tenth of a second
a target for the three crests by one route, so about a minute a game for both routes. Output: two small files a
game and a log line (section 5). Nothing is installed anywhere.

END.
