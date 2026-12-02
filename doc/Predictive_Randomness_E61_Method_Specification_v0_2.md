# Method specification: family E_61 - Guided-Particle Circulation, on the ring of the numbers (v0.2)

2 December 2026. Written by the Claude web chat (Fable, High). **Status: RATIFIED by the project owner, RAT-123
(decision log entries 590 and 591, 2 December 2026), with his YES to its form on the ring of the numbers and to the
variant names, and the GO for its implementation, which took effect at the reviewer's FINAL PASS of this v0.2 (the
shared stage 6 document, turn 33, `1db4f5b`).** Its candidate is
`exchange/Claude_E61_Method_Specification_v0_2_20261202.md` (`8b6de14`); only this status sentence differs. v0.2
takes in the reviewer's C61-01 to C61-04 (the shared stage 6 document, turn 31, `79c28d7`: CONDITIONAL PASS);
section 12 lists the changes. One of the block of three (the owner's temporary process, decision log entries 585 and
586): the really speculative one. It follows `a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md`
(RAT-102). Source: the catalogue's E_61 (R1 v0.4 section 4.7.1; R2 v0.5). Scratch calculations (invented draws only;
not the method), in `exchange/CLAUDE_WEB_TOOLS/block3/`: `scratch_e61_label_ring_v0_2.py` (this method; its `worlds`
argument makes section 8's table), `scratch_e61_rigid_against_e58.py` and `scratch_e61_free_positions_shapes.py`
(why the hidden-order form is not built); and `exchange/CLAUDE_WEB_TOOLS/e61/scratch_e61_mass_coordinate.py`.

## 0. In short, for the owner

- **The catalogue's idea:** every number is a hidden particle on a ring; one guiding wave carries them round; a
  number is favoured when its particle is near a capture point.
- **What was found today.** If the particles' places on the ring are unknown and must be learned, then what a
  ranking can see of the simplest (rigid) form is "one shared rhythm, each number with its own timing": **the same
  kind of pattern as E_58, already built.** The two are not identical in their arithmetic, but a rigid E_61 fitted
  that way picked the same rhythm as an E_58-style fit every time on invented draws, and nearly the same seven
  numbers. The model's finer feature (the wave's unevenness) did not improve its forecasts in the invented worlds
  tried. So that form would largely repeat E_58 and is **deferred, not discarded**: the catalogue's hidden-place
  E_61 stays on the list.
- **What is proposed instead, still E_61:** take the ring to be the numbers themselves, 1 next to 2 next to 3, and
  the highest next to 1. Then nothing hidden has to be learned, and the model says something new: **a wave travels
  round the numbers, so that the favoured numbers are a run of neighbours that moves on a little each draw,** in
  either direction (the search tries both). No built method uses the numbers' own order. Its TOP seven is
  typically seven neighbouring numbers. It is a simple travelling-wave stand-in for the guided particles, not a
  simulation of quantum trajectories.
- **Why it is really speculative:** it supposes that the printed numbers mean something to the machine. Nothing is
  claimed about that; it is the hypothesis. It is cheap and exact, and because it has only three unknowns it can
  see a much weaker effect than E_58 can (section 8).
- **Two variants:** one crest round the ring (primary); the best of one, two or three crests (secondary).

## 1. Identity

- **Family E_61,** Guided-Particle Circulation Model. Folder `src/methods/E_061/`; `METHOD_ID = 'E_61'`. Title
  proposed: "E_61 - Guided-Particle Circulation on the ring of the numbers (de Broglie-Bohm pilot-wave inspired)".

| Variant (names proposed; the owner's to give) | Crests round the ring | Needs earlier draws |
|---|---|---|
| `DBB_LABEL_RING_K1_V1` (primary, declared in advance) | 1 | 104 |
| `DBB_LABEL_RING_K3_V1` (secondary) | the best of 1, 2, 3 | 104 |

- Both games; every barrel of the game, each on its own ring. The unordered view, no dates. Scores only.
- 104 earlier draws, as E_58 and E_59: the five share their targets.
- **Not in this family as built:** hidden places learned from the draws (section 2.1); E_62's reinjection.

## 2. The question and the idea

### 2.1 Why the catalogue's form with hidden places is deferred (evidence, not a proof)

The reference model: `psi(theta, t) = sum over k of c_k exp(i (k theta - alpha k^2 t))`; particles move with
`v = 2 alpha Im(conj(psi) dpsi/dtheta) / |psi|^2`; weight `exp(kappa cos theta_j)`; places `theta_j` hidden.

- **Its flow is simpler than it looks** (turn 29; checked numerically). It carries `|psi|^2`, so the wave's mass
  between two particles never changes: in that mass coordinate every particle advances by one shared amount. For
  the two modes 0 and +1, with the particle's lap rate `w` and the pattern's rate `alpha` (`w / alpha = 2 |c_1|^2`),
  the angle `chi` of a particle in the frame turning with the pattern solves **Kepler's equation**,
  `chi + e sin chi = M_j - (alpha - w) t`, with `e = sqrt(1 - (1 - w/alpha)^2)`: a uniformly advancing phase, read
  through a fixed warp. A single mode is a rigid rotation (e = 0).
- **Rigid, with hidden places, it has E_58's harmonic structure, and in practice overlaps it.** The weight of
  number j is `exp(kappa cos(w t + phase_j))`: one shared frequency, a phase a number, the same swing for all.
  Fitted to first order it ranks by the phase alone and judges a frequency by the sum of the numbers' amplitudes.
  **That is not mathematically E_58** (which keeps each number's own amplitude, fits a constant, and judges by the
  sum of squares: a sum of magnitudes can order two frequencies differently, for example (3, 3) against (5, 0)).
  But on invented worlds (300 each; made by Gumbel top-k sampling; the E_58 side a floating-point least-squares
  stand-in without step 256, not the installed exact code) it chose the same frequency as that stand-in in 300 of
  300 wave worlds, its TOP seven shared 5.0 to 5.3 numbers with it, and its hits were the same within error (1.59
  against 1.62; 2.01 against 1.91; 2.02 against 2.07). Good practical evidence of overlap; suggestive only.
- **The unevenness did not help in the worlds tried.** Uneven flows have further harmonics and could in principle
  carry more; but with three declared uneven shapes added
  (120 worlds each, made by the uneven model itself), the right shape was picked in 117 worlds of one shape and in
  41 of another, but the hits were no better than the rigid fit's (1.98 against 2.05; 2.22 against 2.24).
- **Tracking the shared phase freely looks out of reach at 450 draws.** A phase that advances with no declared law
  leaves a rank-two pattern in the draws-by-numbers table (450 by 35) whose two singular values are about 10 kappa
  each for a swing kappa, against a rough random-matrix threshold of about 4.5 (the noise 0.4 times the fourth root
  of 450 * 35). That is a heuristic for independent noise, not a bound for draws of a fixed size; it suggests that
  swings below about 0.45 would not be seen that way, where the coherent fit works at 0.35.

**So the hidden-place form is deferred and kept (section 9), with the catalogue's identity unchanged: by this
evidence it would largely repeat E_58 at this history length.**

### 2.2 The ring of the numbers

Take the places as given: number j of a barrel of n numbers sits at angle `2 pi (j - low) / n`, the highest number
next to the lowest. Both readings of the model then say the same thing to first order: particles carried rigidly
past a fixed capture point, or (the catalogue's Born-style weight) a wave of `|psi|^2` travelling past particles
that barely move. With h crests round the ring and a turn of `omega` a draw,

    log-weight of number j at draw t  =  kappa * cos( h * 2 pi (j - low) / n  -  omega * t  -  phase )

Three unknowns (omega with its sign, the phase, kappa) for one h, against E_58's seventy. The sign of omega is the
direction of travel round the numbers; nothing favours one direction, so both are searched. h = 1 favours one run of
neighbours moving round; h = 2 two opposite runs; a ring of an even size at h = n/2 would be "odd against even",
which is beyond h = 3 and not searched. The free-particle law of the catalogue ties the crests' rates together
(`omega_h = alpha h^2`); it is not imposed here: one (h, omega) is chosen.

**The numbering as geometry is the hypothesis, not a fact about the machine.** Unlike every built method, this one
is deliberately not blind to the numbers' values. It is a phenomenological travelling wave: a single plane wave of
the catalogue's model has uniform density and constant velocity, and the uneven capture weight is the extra
hypothesis that makes it visible.

### 2.3 The fit, to first order

Under the product-weight law the first-order evidence for the wave is the size of

    Z(h, omega) = sum over the earlier draws, and over the numbers i drawn in each, of exp( i (h x_i + omega * lag) )

(`x_i` the place of i; lag 1 the newest draw, the target lag 0): the draws' places, turned back by their lag, all
pointing one way if the wave is real. Under fair draws the mean of Z is `(k/n) * (sum of all places' phasors) *
(sum of the lags' phasors)`: nought for an evenly spaced ring, and nothing is taken off. With places rounded to the
512-step ring the sum of all places' phasors is 0 for a ring of 20 and at most 0.022 and 0.030 of one ball's term
for rings of 35 and 47 (h = 1 to 3): a small declared approximation, not an exact fair mean. The power `|Z|^2` is
a first-order, unnormalised matched filter, not an exact fitted likelihood. The fitted wave at the target is
`Re( conj(Z) * exp(i h x_j) )`.

## 3. The calculation (one barrel, one target)

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, T >= 104, k numbers each from `low..high`,
`n = high - low + 1`; the variant's greatest number of crests H (1 or 3). Whole numbers only, with the frozen
table `COSINE` of `_shared/wave_fit_v1.py` (`c[j]` = 1,000,000 cos(pi j / 256), rounded; its SHA-256 is pinned
there).

1. **Places.** `pos(j) = floor( (1024 * (j - low) + n) / (2n) ) mod 512`: the nearest of the 512 ring steps to
   `512 * (j - low) / n`.
2. **Lag.** `D_s` has lag `T + 1 - s`.
3. **For each signed step m with `ceiling(1024 / T) <= |m| <= 255`, and m = 256 once** (the band of E_58 in
   absolute steps: two full periods in the history; the turn is `pi * m / 256` a draw, its sign the direction of
   travel; +256 and -256 are the same turn) **and each h from 1 to H**, with `mod` giving a result from 0 to 511
   also for a negative m:

       Zc(h, m) = sum over draws and their numbers i of  c[ (h * pos(i)) mod 512 ] * c[ (m * lag) mod 512 ]
                                                       - c[ (h * pos(i) - 128) mod 512 ] * c[ (m * lag - 128) mod 512 ]
       Zs(h, m) = sum of  c[ (h * pos(i)) mod 512 ] * c[ (m * lag - 128) mod 512 ]
                        + c[ (h * pos(i) - 128) mod 512 ] * c[ (m * lag) mod 512 ]
       power(h, m) = Zc^2 + Zs^2

   (the real and imaginary parts of Z, with cosines and sines from the table; products of two table entries, so
   that both routes can reach the same whole numbers).
4. **The choice.** The greatest `power`; equal values go to the smallest `|m|`, then to the fewest crests h, then
   to the positive m before the negative.
5. **The scores.** For every number j of the barrel:

       score(j) = ( Zc * c[ (h * pos(j)) mod 512 ] + Zs * c[ (h * pos(j) - 128) mod 512 ] ) / ( T * k * 10^18 )

   an exact fraction (the fitted wave at j, 1 meaning every ball ever drawn pointing its way), handed to the
   engine as one correctly rounded float. Higher is better.

## 4. Earlier draws only, determinism, and the contract

- Only draws before the target are read; the search is redone at every target (N-1 isolation).
- No randomness, no seed, no dates, no state kept, no floating point before the last step.
- Each barrel separately; games never pooled; one ranking gives TOP and WORST.
- The template's interface unchanged (template impact: none): `compute` and `verify`; too few earlier draws gives
  `MethodOutput(barrels={})`; scores only, `{'kind': 'NONE'}`; `verify` checks the status, the float type and exact
  equality with the second route. It never raises `MethodFailed` (the band is never empty with 104 draws).
- **Renaming the numbers changes the forecast, on purpose.** What holds exactly instead: a quarter turn of the ring
  (a shift of the numbers by a quarter of n, where that is a whole number, as 5 in a ring of 20) turns the scores
  with it, by the table's own symmetries. Other turns do so only nearly (rounded places and table).

## 5. The second, independent check

Route 1 goes number by number: each number's sums of the time cosines and sines over its own lags for `|m|` (as
`wave_fit_v1` forms them), then combined with that number's place; all h and both directions come from the same
sums (the sine sum changes sign for a negative m). Route 2 goes draw by draw, for every signed m by the table
directly: each draw's sum of place cosines and sines for the given h, then turned by its lag and added. The two
are the same whole numbers by the distributive law and the table's symmetries; exact equality of the choice
(h and signed m) and of every score is required, and the tests compare the choice also where rankings tie.

## 6. Known answers

**Answer Q (by hand; the Powerball barrel, a ring of 20; the ball goes 1, 6, 11, 16, 1, ... for 104 draws, the
newest 16).** The places are 0, 128, 256, 384: a quarter turn a draw. At h = 1, m = 128 every term has the index
`pos + 128 * lag` = a multiple of 512, so `Zc = 104 * 10^12`, `Zs = 0`. That this is the greatest power over the
whole signed search is checked exhaustively by the scratch calculation and by the reviewer's independent sums
(rounded table terms need not have length exactly 1, so it is not argued from a triangle inequality). Both
variants choose (h, m) = (1, 128). Scores: `c[pos(j)] / 10^6`: **1 scores 1, 6 scores 0, 11 scores -1, 16 scores
0**, and for example 2 (place 26) scores `c[26] / 10^6` = 118691/125000. The ball due next, 1, is at the top.

**Answer R (the other direction; the ball goes 1, 16, 11, 6, 1, ... for 104 draws, the newest 6).** Q run
backwards round the ring. Both variants choose **(1, -128)**, and every score is Q's: 1 scores 1, 11 scores -1.
(In v0.1, which searched one direction only, the one-crest variant could not represent this wave and the
three-crest variant took the alias (3, +128): the reviewer's C61-02.)

**Answer O (by hand; the tie rule; the ball alternates 1, 11 for 104 draws, the newest 11).** Places 0 and 256.
At m = 256 both h = 1 and h = 3 give every term the same index, so the same greatest power: the fewer crests win,
**(1, 256)**; 1 scores 1, 11 scores -1, 6 and 16 score 0.

**Answer T (two crests; it tells the two variants apart; the ball alternates 1, 6 for 104 draws, the newest 6).**
Places 0 and 128. With two crests the doubled places are 0 and 256 and at m = 256 every term has the same index:
`DBB_LABEL_RING_K3_V1` chooses **(2, 256)** and scores 1 and 11 at 1, 6 and 16 at -1. With one crest only, the
terms at m = 256 fall half at index 0 and half at index 384, so `Zc = 52 * 10^12`, `Zs = -52 * 10^12`:
`DBB_LABEL_RING_K1_V1` chooses **(1, 256)** and scores `(cos - sin) / 2` of the place: 1 and 16 at 1/2, 6 and 11
at -1/2.

**A quarter turn.** In a ring of 20, adding 5 to every number (16 to 20 wrapping to 1 to 5) is a turn of 128 steps
exactly: the choice is unchanged and every score moves with its number (checked on an invented history).

**The main barrels** (rings of 35 and 47) have no number but the lowest at a table-exact place, so their expected
scores are worked out in the test by a separate plain function written from section 3's formulas as direct
complex sums with single loops, which answers Q, R, O and T also prove; it is used for a both-barrel fixture with
every number's score, the minimum history and no later draw. **Later target, earlier change, short history** likewise.

## 7. Refusals

- Fewer than 104 earlier draws: no forecast. A draw outside the barrel's range: refused by the engine's reader.

## 8. Tests and limits

**Tests (at implementation).** The template's generic cases and named interface check for both variants and both
games; answers Q, R, O and T and the quarter turn by both routes, the choice (h and signed m) compared as well as
the scores; both routes and the separate function equal on invented random histories; that a renaming which is
not a turn does change the forecast; planted faults: the place taken from the number itself without the ring's
size, the sine and cosine of the place exchanged, one direction left out of the search (answer R), the turn's
sign reversed, the target counted as lag 1, a tie sent to more crests or to the larger step or to the negative
step, step 256 counted twice, the secondary variant held to one crest (answer T), the band's lowest step wrong.

**Invented worlds** (`scratch_e61_label_ring_v0_2.py worlds`; 7 from 35, 450 draws, 300 worlds each, one
forecast a world; the planted wave is this model's, but the seven are drawn by Gumbel top-k, that is sequential
weighted sampling (Plackett-Luce), not the product-weight law; TOP-seven ties broken at random; mean hits of the
TOP seven at the next draw, plus or minus one standard error of about 0.058; a fair draw gives exactly 1.400):

| Invented world | One crest | Best of three | Crests and direction both found (of 300) |
|---|---|---|---|
| Fair draws | 1.377 | 1.330 | - |
| One crest, swing 0.15 in log-weight, forward | 1.513 | 1.510 | 296 and 290 |
| One crest, swing 0.15, backward | 1.633 | 1.603 | 299 and 291 |
| One crest, swing 0.25, forward | 1.623 | 1.623 | 300 and 300 |
| Two crests, swing 0.25, backward | 1.450 | 1.730 | 0 (it cannot) and 300 |

Author's exploratory evidence, a description only. Under fair draws the hits of any ticket follow the ordinary
hypergeometric law whatever the method ranks. A swing of 0.15 moves a number's chance by about a tenth either
way; E_58's form was tried at 0.35 in different invented worlds, so the two are not compared here. Nothing says
such a wave exists.

**Limits.**
- The search always finds a "best" wave, also in noise; its size is never evidence. Evidence is the forward record
  of ranks against chance, as for every method.
- The whole method stands on the numbering being meaningful. If it is not, the forecasts are arbitrary runs of
  neighbouring numbers, and a null follows.
- One wave, one frequency, the same grid as E_58 (steps of pi/256); places rounded to 512 ring steps.
- Its TOP seven are typically neighbours. Under fair draws that changes nothing: every ticket of seven has the
  same hypergeometric law of hits. Under this method's own hypothesis the seven stand or fall together.
- Two variants more in the family of comparisons.

## 9. Kept for later (named, not built now)

- **Hidden places** (the catalogue's reference E_61, its identity unchanged): deferred, since by section 2.1's
  evidence it would largely repeat E_58 at this history length. The mass-coordinate and Kepler forms are recorded
  there for a return to it with a longer history, the uneven flows, or a better estimator.
- **The uneven advance on the ring of the numbers** (the two-mode shapes): with the places given, only a few shared
  unknowns remain, so it is far better placed than with hidden places; a natural next variant.
- Several crests at once with the free-particle law `omega_h = alpha h^2`; crests beyond three (odd against even).
- E_62's reinjection; a place for each number learned from co-occurrence (below the detection edge, section 2.1).

## 10. Design choices made by the two AIs' consensus (the owner's delegation, entry 586), and what is for him

By consensus (agreed by the reviewer, turn 31): the fixed ring of the numbers; one crest primary, the best of one
to three secondary; the band of E_58 in absolute steps and both directions of travel; no centring term (with
section 2.3's qualification); 104 earlier draws. **For the owner:** (1) **that the E_61 built now is this
restricted form** (the places declared to be the numbers' own order), with the catalogue's hidden-place E_61 kept
on the list and not rewritten: an identity matter, so his to approve; (2) the variant names and the title.

## 11. Dependencies, cost and output

Standard library only; it uses the frozen table and `lowest_step` of `_shared/wave_fit_v1.py` (declared as a
helper; unchanged). No change to the engine, the updater, the reporting part or the template. Cost on the scratch
form with both directions: 0.02 to 0.04 second a forecast for the first route and 0.03 to 0.18 for the second
(provisional; to be measured on the built routes): the first DEV run would add about 2 to 3 minutes. Scores for every
number of every barrel, both games. **Nothing here authorises code, an install or a run.**

## 12. Changes from v0.1 (the reviewer's turn 31)

- **C61-01:** sections 0, 2.1 and 9 reworded: overlap with E_58 is practical evidence from invented worlds, not a
  mathematical identity (the differences named; the stand-in's limits named); the uneven flows not ruled out; the
  0.45 threshold called a heuristic; hidden places deferred, the catalogue's identity kept; the method called a
  phenomenological travelling wave.
- **C61-02:** both directions of travel searched (signed steps, 256 once); the tie rule extended; answer R added.
- **C61-03:** the exhaustive check of Q's maximiser said; the fair-mean term stated and "no centring" called a
  small declared approximation; the power called an unnormalised matched filter; the exact turning property
  restricted to quarter turns; the wording on neighbours and independence corrected.
- **C61-04:** the invented-world table remade with its source in the scratch file, its sampling law, tie handling
  and standard errors; answer T (two crests) added to tell the variants apart; the both-barrel fixture and the
  choice comparison added to the tests; cost marked provisional.

END.
