# Method specification: family E_61 - Guided-Particle Circulation, on the ring of the numbers (v0.1)

2 December 2026. Written by the Claude web chat (Fable, High). **Status: CANDIDATE for the reviewer's independent
reading. Not ratified. No code is written and none is authorised by this paper.** One of the block of three (the
owner's temporary process, decision log entries 585 and 586): the really speculative one. It follows
`a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md` (RAT-102). Source: the catalogue's E_61 (R1 v0.4
section 4.7.1; R2 v0.5). Scratch calculations (invented draws only; not the method), in
`exchange/CLAUDE_WEB_TOOLS/block3/`: `scratch_e61_label_ring.py` (this method), `scratch_e61_rigid_against_e58.py`
and `scratch_e61_free_positions_shapes.py` (why the hidden-order form is not built); and
`exchange/CLAUDE_WEB_TOOLS/e61/scratch_e61_mass_coordinate.py`.

## 0. In short, for the owner

- **The catalogue's idea:** every number is a hidden particle on a ring; one guiding wave carries them round; a
  number is favoured when its particle is near a capture point.
- **What the mathematics showed today.** If the particles' places on the ring are unknown and must be learned, then
  all that a ranking can see of this model is "one shared rhythm, each number with its own timing": **that is E_58,
  already built.** A rigid version of E_61 built that way picked the same rhythm as E_58 every time on invented
  draws and nearly the same seven numbers. The model's finer features (the wave's unevenness) did not improve its
  own forecasts on its own invented worlds. So that form would be E_58 again under another name, and is not
  proposed.
- **What is proposed instead, still E_61:** take the ring to be the numbers themselves, 1 next to 2 next to 3, and
  the highest next to 1. Then nothing hidden has to be learned, and the model says something new: **a wave travels
  round the numbers, so that the favoured numbers are a run of neighbours that moves on a little each draw.**
  No built method uses the numbers' own order. Its TOP seven is typically seven neighbouring numbers.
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

### 2.1 Why the catalogue's form with hidden places is not built (a finding, for the record)

The reference model: `psi(theta, t) = sum over k of c_k exp(i (k theta - alpha k^2 t))`; particles move with
`v = 2 alpha Im(conj(psi) dpsi/dtheta) / |psi|^2`; weight `exp(kappa cos theta_j)`; places `theta_j` hidden.

- **Its flow is simpler than it looks** (turn 29; checked numerically). It carries `|psi|^2`, so the wave's mass
  between two particles never changes: in that mass coordinate every particle advances by one shared amount. For
  the two modes 0 and +1, with the particle's lap rate `w` and the pattern's rate `alpha` (`w / alpha = 2 |c_1|^2`),
  the angle `chi` of a particle in the frame turning with the pattern solves **Kepler's equation**,
  `chi + e sin chi = M_j - (alpha - w) t`, with `e = sqrt(1 - (1 - w/alpha)^2)`: a uniformly advancing phase, read
  through a fixed warp. A single mode is a rigid rotation (e = 0).
- **Rigid, with hidden places, it is E_58.** The weight of number j is `exp(kappa cos(w t + phase_j))`: one shared
  frequency, a phase a number, the same swing for all. Fitted to first order it ranks by the phase alone. On
  invented worlds (300 each) it chose the same frequency as E_58's form in 300 of 300 wave worlds, its TOP seven
  shared 5.0 to 5.3 numbers with E_58's, and its hits were the same within error (1.59 against 1.62; 2.01 against
  1.91; 2.02 against 2.07).
- **The unevenness adds nothing that a forecast can use at this length.** With three declared uneven shapes added
  (120 worlds each, made by the uneven model itself), the right shape was picked in 117 worlds of one shape and in
  41 of another, but the hits were no better than the rigid fit's (1.98 against 2.05; 2.22 against 2.24).
- **Tracking the shared phase freely is below what 450 draws can show.** A phase that advances with no declared
  law leaves a rank-two pattern in the draws-by-numbers table (450 by 35) whose two singular values are about
  10 kappa each for a swing kappa, against a detection threshold of about 4.5 (the noise 0.4 times the fourth root
  of 450 * 35): nothing below kappa of about 0.45 can be seen at all, and 35 places need well more; the coherent
  fit already works at 0.35.

**So the hidden-place form is recorded and kept (section 9), not built: its testable content is E_58's.**

### 2.2 The ring of the numbers

Take the places as given: number j of a barrel of n numbers sits at angle `2 pi (j - low) / n`, the highest number
next to the lowest. Both readings of the model then say the same thing to first order: particles carried rigidly
past a fixed capture point, or (the catalogue's Born-style weight) a wave of `|psi|^2` travelling past particles
that barely move. With h crests round the ring and a turn of `omega` a draw,

    log-weight of number j at draw t  =  kappa * cos( h * 2 pi (j - low) / n  -  omega * t  -  phase )

Three unknowns (omega, the phase, kappa) for one h, against E_58's seventy. h = 1 favours one run of neighbours
moving round; h = 2 two opposite runs; a ring of an even size at h = n/2 would be "odd against even", which is
beyond h = 3 and not searched. The free-particle law of the catalogue ties the crests' rates together
(`omega_h = alpha h^2`); it is not imposed here: one (h, omega) is chosen.

**The numbering as geometry is the hypothesis, not a fact about the machine.** Unlike every built method, this one
is deliberately not blind to the numbers' values.

### 2.3 The fit, to first order

Under the product-weight law the first-order evidence for the wave is the size of

    Z(h, omega) = sum over the earlier draws, and over the numbers i drawn in each, of exp( i (h x_i + omega * lag) )

(`x_i` the place of i; lag 1 the newest draw, the target lag 0): the draws' places, turned back by their lag, all
pointing one way if the wave is real. The fair mean of a draw's sum round the ring is nought for exact places, so
nothing is taken off (with places rounded to the 512-step ring the sum of all places is under 0.03 of one ball's
term for rings of 20, 35 and 47). The fitted wave at the target is `Re( conj(Z) * exp(i h x_j) )`.

## 3. The calculation (one barrel, one target)

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, T >= 104, k numbers each from `low..high`,
`n = high - low + 1`; the variant's greatest number of crests H (1 or 3). Whole numbers only, with the frozen
table `COSINE` of `_shared/wave_fit_v1.py` (`c[j]` = 1,000,000 cos(pi j / 256), rounded; its SHA-256 is pinned
there).

1. **Places.** `pos(j) = floor( (1024 * (j - low) + n) / (2n) ) mod 512`: the nearest of the 512 ring steps to
   `512 * (j - low) / n`.
2. **Lag.** `D_s` has lag `T + 1 - s`.
3. **For each step m from `ceiling(1024 / T)` to 256** (the band of E_58: two full periods in the history; the
   turn is `pi * m / 256` a draw) **and each h from 1 to H:**

       Zc(h, m) = sum over draws and their numbers i of  c[ (h * pos(i)) mod 512 ] * c[ (m * lag) mod 512 ]
                                                       - c[ (h * pos(i) - 128) mod 512 ] * c[ (m * lag - 128) mod 512 ]
       Zs(h, m) = sum of  c[ (h * pos(i)) mod 512 ] * c[ (m * lag - 128) mod 512 ]
                        + c[ (h * pos(i) - 128) mod 512 ] * c[ (m * lag) mod 512 ]
       power(h, m) = Zc^2 + Zs^2

   (the real and imaginary parts of Z, with cosines and sines from the table; products of two table entries, so
   that both routes can reach the same whole numbers).
4. **The choice.** The greatest `power`; equal values go to the lowest step m, then to the fewest crests h.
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
- **Renaming the numbers changes the forecast, on purpose.** What holds instead: turning every number round the
  ring by a shift whose places are whole ring steps turns the scores with it.

## 5. The second, independent check

Route 1 goes number by number: each number's sums of the time cosines and sines over its own lags (as
`wave_fit_v1` forms them), then combined with that number's place; all h come from the same sums. Route 2 goes
draw by draw: each draw's sum of place cosines and sines for the given h, then turned by its lag and added. The
two are the same whole numbers by the distributive law; exact equality of the choice and of every score is
required.

## 6. Known answers

**Answer Q (by hand; the Powerball barrel, a ring of 20; the ball goes 1, 6, 11, 16, 1, ... for 104 draws, the
newest 16).** The places are 0, 128, 256, 384: a quarter turn a draw. At h = 1, m = 128 every term has the index
`pos + 128 * lag` = a multiple of 512, so `Zc = 104 * 10^12`, `Zs = 0`: no other choice can be larger. Both
variants choose (h, m) = (1, 128). Scores: `c[pos(j)] / 10^6`: **1 scores 1, 6 scores 0, 11 scores -1, 16 scores
0**, and for example 2 (place 26) scores `c[26] / 10^6` = 118691/125000. The ball due next, 1, is at the top.

**Answer O (by hand; the tie rule; the ball alternates 1, 11 for 104 draws, the newest 11).** Places 0 and 256.
At m = 256 both h = 1 and h = 3 give every term the same index, so the same greatest power: the fewer crests win,
**(1, 256)**; 1 scores 1, 11 scores -1, 6 and 16 score 0.

**Turning.** In a ring of 20, adding 5 to every number (20 wrapping to 1 to 5) is a turn of 128 steps exactly: the
choice is unchanged and every score moves with its number (checked on an invented history).

**The main barrels** (rings of 35 and 47) have no number but the lowest at a table-exact place, so their expected
scores are worked out in the test by a separate plain function written from section 3's formulas with single
loops, which answers Q and O also prove. **Later target, earlier change, short history** likewise.

## 7. Refusals

- Fewer than 104 earlier draws: no forecast. A draw outside the barrel's range: refused by the engine's reader.

## 8. Tests and limits

**Tests (at implementation).** The template's generic cases and named interface check for both variants and both
games; answers Q and O and the turning property by both routes; both routes and the separate function equal on
invented random histories; that a renaming which is not a turn does change the forecast; planted faults: the
place taken from the number itself without the ring's size, the sine and cosine of the place exchanged, the turn's
sign reversed, the target counted as lag 1, a tie sent to more crests, the secondary variant held to one crest,
the band's lowest step wrong.

**Invented worlds** (the scratch file; 7 from 35, 450 draws, 150 worlds each; the planted wave is exactly this
model; mean hits of the TOP seven at the next draw; a fair draw gives exactly 1.400; plus or minus about 0.08):

| Invented world | One crest | Best of three |
|---|---|---|
| Fair draws | 1.287 | 1.240 |
| One crest, swing 0.15 in log-weight | 1.553 | 1.527 |
| One crest, swing 0.25 | 1.607 | 1.607 |
| Two crests, swing 0.25 | 1.513 | 1.527 |

A description only, on few worlds: the fair rows are within about two standard errors of the exact 1.400. A
swing of 0.15 moves a number's chance by about a tenth either way, less than half the swing E_58's form needed in
its own invented worlds. Nothing here says such a wave exists.

**Limits.**
- The search always finds a "best" wave, also in noise; its size is never evidence. Evidence is the forward record
  of ranks against chance, as for every method.
- The whole method stands on the numbering being meaningful. If it is not, the forecasts are arbitrary runs of
  neighbouring numbers, and a null follows.
- One wave, one frequency, the same grid as E_58 (steps of pi/256); places rounded to 512 ring steps.
- Its TOP seven are neighbours, so its seven hits are far from independent of one another; the reports' fair-draw
  figures hold for any ticket, but a run of neighbours is one bet, not seven.
- Two variants more in the family of comparisons.

## 9. Kept for later (named, not built now)

- **Hidden places** (the catalogue's reference): its ranking content is E_58's (section 2.1). The mass-coordinate
  and Kepler forms are recorded there for anyone who returns to it with a longer history or a stronger reason.
- **The uneven advance on the ring of the numbers** (the two-mode shapes): with the places given, only a few shared
  unknowns remain, so it is far better placed than with hidden places; a natural next variant.
- Several crests at once with the free-particle law `omega_h = alpha h^2`; crests beyond three (odd against even).
- E_62's reinjection; a place for each number learned from co-occurrence (below the detection edge, section 2.1).

## 10. Design choices made by the two AIs' consensus (the owner's delegation, entry 586), and what is for him

By consensus (the reviewer to confirm in its review): to build E_61 on the ring of the numbers and not with hidden
places; one crest primary, up to three secondary; the band and grid of E_58; no centring term; 104 earlier draws.
**For the owner, briefly, because it changes what "E_61" means in the reports:** that the built E_61 is the
ring-of-the-numbers form, with the reason above; and the variant names.

## 11. Dependencies, cost and output

Standard library only; it uses the frozen table and `lowest_step` of `_shared/wave_fit_v1.py` (declared as a
helper; unchanged). No change to the engine, the updater, the reporting part or the template. Cost on the scratch
form: 0.03 to 0.15 second a forecast for both routes; the first DEV run adds about 2 minutes. Scores for every
number of every barrel, both games. **Nothing here authorises code, an install or a run.**

END.
