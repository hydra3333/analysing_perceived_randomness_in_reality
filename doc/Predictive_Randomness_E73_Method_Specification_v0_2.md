# Method specification v0.2, RATIFIED (RAT-177): family E_73 - Outcome-Conditioned Pilot-Wave Path-Memory Field

**RATIFIED by the project owner, RAT-177, 15 December 2026, 15:20 (decision log entry 1185)**, with its ten
differences, the family number E_073, the variants `DBB_PATH_MEMORY_STANDING_V1`, `DBB_PATH_MEMORY_WAVE_AMP_V1` and
`DBB_PATH_MEMORY_WAVE_INT_V1`, the two-way dispersion and the whole grid; with the separate build GO. The reviewer's
FINAL PASS (relayed 15:07). Unchanged from the candidate
`exchange/Claude_E73_Method_Specification_v0_2_20261215.md` (SHA-256
`055057ccb20935bb0da25ca05bb865817336a60355cae8e2bf75621e1abcfde9`) except this heading and the reviewer's two
clarifications, agreed by the owner: section 0's "anything weaker would be missed" and difference 10's last
sentence (each marked "(RAT-177)"), with a fixture added to answer D.

Version v0.2, 15 December 2026, on Fable (High): v0.1 (blob `dd1b0f5`, decision log entry 1182) with the reviewer's
CONDITIONAL PASS taken in (E73-C01 to E73-C05, relayed by the owner at 14:41; section 10 lists every change). **No
variant, setting or formula of v0.1 changes, but for one added rule (a field made of rounding alone is refused:
difference 10).** The reviewer recommends all three variants, the two-way wave and the grid as proposed, and
reproduced answers A, B and C for all three variants by an independent direct calculation.

v0.1's header, kept: 15 December 2026. Written by the Claude web chat **on Fable (High)**, on the owner's GO to specify
(13:57), from `a_p_r_i_r_DEV/method_template/METHOD_SPECIFICATION_TEMPLATE.md` (RAT-102). First in the owner's sequence
of 15 December (decision log entry 1179). It takes in `exchange/Claude_E73_E40_Selection_Notes_20261215.md` (everything
agreed in the selection discussion), entry 1181's two points and the reviewer's four (H-2 v97, section 6BT.3).
**Status: a candidate for the reviewer's review. It authorises no code, install or run:** the build needs the
owner's ratification and then a separate build GO. The standing rule (entry 1119) holds: nothing existing changes
and nothing shared is imported; the family carries its own code. Judged on its own by the existing measures,
rankings and workbook (entry 1121); the whole history is used (entry 1120). A null is the expected, valid result.

Scratch calculations (invented draws only; not the method; "suggestive" only):
`exchange/CLAUDE_WEB_TOOLS/e73/scratch_e73_path_memory_field_v0_2.py`, and everything it printed for this paper,
`exchange/CLAUDE_WEB_TOOLS/e73/scratch_e73_outputs_v0_2_20261215.txt` (v0.1's two files are kept beside them). No
real draw was read in writing this.

## 0. In short, for the owner

- **The idea.** Put a barrel's numbers round a ring in their own order, the highest next to the lowest (as E_61).
  Every drawn number drops a ripple into a field on that ring. The ripples fade with a memory, may spread round the
  ring, and add up. The next draw is read from the field: numbers where it is high are favoured, or disfavoured:
  which of the two is learned from the earlier draws. It is the "path memory" of walking droplets (a droplet
  steered by the waves its own earlier bounces left). An analogy only; nothing says a draw machine does this.
- **Three variants,** from the simplest to the most adventurous:
  1. **Standing:** each ripple stays where it fell and fades (the walking droplet's own kind of wave). The reference.
  2. **Wave, amplitude:** each ripple also spreads both ways round the ring as a free wave and re-forms later, on
     the far side of the ring and then at its own place ("revivals"). The field's height is read.
  3. **Wave, intensity:** the same field, but its squared size is read (its intensity), so that ripples from
     different draws reinforce or cancel each other.
- **Few unknowns, all learned from earlier draws only:** how long the field remembers (4, 16 or 64 draws), the
  ripple's shape or its revival time, and the strength with its sign.
- **What it could see** (invented draws, one barrel and one setting of each kind; section 8): where the field moved
  the numbers' chances by about 6 to 9 per cent either way, the right variant averaged 1.45 to 1.6 hits against
  chance's 1.4, and named the true settings in two invented worlds in three or more. The weakest of these is barely
  above chance; sensitivity to weaker effects has not been established (RAT-177). The intensity variant and the
  two amplitude variants are nearly blind to each other's kind of effect: the reason for having both.
- **A property worth knowing (section 2.4):** if a draw really fed its own field, there would be a tipping point.
  Below it the field's ups and downs are larger and last longer than its memory. Beyond it the simple analysis
  stops holding; an effect that strong would be expected to show in the plain frequency methods too.
- **Honest relations (section 2.5):** the standing variant is a ring-smoothed cousin of E_9 (fading counts); and
  E_61's fitted travelling wave turns out to be, in its arithmetic, a ripple field that never forgets. What E_73
  adds is forgetting, ripples that stand or spread both ways, the intensity reading, and a fitted sign.
- **Cost:** small (a barrel's forecast, both routes, takes under 0.06 second in the cloud; section 8).

## 0A. Differences from what the owner decided or was shown before (entry 1036)

1. E_73 becomes one family of **three variants** (the notes left the choice to this paper); family number E_073 and
   the variant names of section 1 are proposed for the owner.
2. **Every setting is fixed here and is new to the owner:** exact ring places (no rounding to E_61's 512 steps);
   ripples made of the first three modes; memories of 4, 16 and 64 draws; 13 revival times from 2 to 128 draws and
   "no spreading"; at least 104 earlier draws.
3. **The wave spreads both ways** (the true free wave on a ring). The formula written in the selection notes
   drifts one way round instead: a different hypothesis (entry 1181). The one-way form is kept as a later lead and
   is not built. *(Recommended. The alternative: build the one-way form instead, or as a fourth variant.)*
4. **The intensity variant leaves the field's constant background out.** Kept in, it would repeat the amplitude
   variant (rank correlation 0.997 on invented draws; left out, about 0).
5. **A correction to the notes.** They call E_61's wave "fitted and not outcome-driven". In its arithmetic E_61's
   score is exactly an undamped one-way ripple field, at E_61's own rounded places (section 2.5). So the
   relationship to E_61 is closer than was said, and is disclosed.
6. **The strength's sign is fitted.** When the earlier draws' evidence is negative the method forecasts against
   the field: its TOP are then the numbers where the field is lowest.
7. **Floating point, with the tolerance agreed for E_13, E_35, E_37 and E_72,** not E_61's exact whole numbers; a
   declared tie band for the choice of settings (section 3, step 6).
8. **The second route is not the notes' "direct double sum"** (about three thousand million kernel terms a
   target). It moves the field on in position space; the direct double sum is the definition and is used in the
   tests (section 5).
9. Scores only, no probabilities; its own code, numpy alone; no shared helper imported.
10. **(New in v0.2.) A field made of rounding alone is refused:** a setting whose evidence figure V is at most 1e-12
    is passed over, and a barrel with no setting left gets no forecast (section 3, step 6; section 7). It can
    matter only in Powerball's main barrel, for a history whose every draw but perhaps the last is one of the five
    sets of seven evenly spaced numbers: V uses the fields met by draws 2 to T, which the last draw does not feed
    (RAT-177; the reviewer's clarification).

## 1. Identity

Family **E_73**, Outcome-Conditioned Pilot-Wave Path-Memory Field. Folder `src/methods/E_073/`; `METHOD_ID = 'E_73'`.
Title proposed: "E_73 - Outcome-Conditioned Pilot-Wave Path-Memory Field (walking-droplet inspired)".

| Variant (names proposed; the owner's to give) | Modes | Spreading | Readout | Grid points | Needs |
|---|---|---|---|---|---|
| `DBB_PATH_MEMORY_STANDING_V1` (the reference) | one of 1, 2, 3 | none | amplitude | 9 | 104 |
| `DBB_PATH_MEMORY_WAVE_AMP_V1` | 1, 2 and 3 together | none, or a revival time | amplitude | 42 | 104 |
| `DBB_PATH_MEMORY_WAVE_INT_V1` | 1, 2 and 3 together | none, or a revival time | intensity | 42 | 104 |

Both games; every barrel of the game, each on its own ring (Powerball: MAIN and POWERBALL; Oz Lotto: MAIN), never
pooled. The unordered view, no dates. A float score for every number; no probability vector. 104 earlier draws, as
E_58, E_59 and E_61: the families share their targets.

## 2. The question and the idea

**The question.** Does each draw leave a fading, possibly spreading, mark on the ring of the numbers that changes
the chances at the draws that follow?

**Established mathematics:** waves with quadratic (Schrodinger-type) dispersion on a ring and their revivals; the
product-weight law for a set of fixed size and its first-order evidence (2.3); the local, linear stability
analysis of 2.4. **Speculative hypothesis:** that the numbers' printed
order means anything (as E_61), and that draws feed back on later draws at all. Inspiration: Couder and Fort's
walking droplets, steered by the standing waves left by their own earlier bounces, and the free wave on a ring of
the catalogue's E_61 (R1 v0.4 section 4.7.1). An analogy is never evidence of a mechanism.

### 2.1 The field

Number j of a barrel of n numbers `low .. high` sits at the angle `x_j = 2 pi (j - low) / n`. The draws before the
target are `D_1 .. D_T`, oldest first. The field as draw t meets it is a complex number at every number:

    psi_t(j) = sum over the draws s = 1 .. t-1, and over the numbers i drawn at s, of
               rho^(t-s) * sum over the modes m of  cos( m (x_j - x_i) ) * exp( -i * alpha * m^2 * (t-s) )

with `psi_1 = 0` (an empty field before the first draw; the declared starting state). `rho` is the memory (a
ripple keeps `rho` of its size a draw; `rho = 1 - 1/M` for a memory of M draws). The modes give the ripple its
shape. `alpha` is the spreading: mode m turns by `alpha m^2` a draw. That is the quadratic dispersion of a free
Schrodinger wave on a ring (E_61's own reference dispersion), **not the ordinary wave equation,** whose ripples
would keep their shape and travel at one speed (kept as a later lead, section 9). A ripple one draw old has
already faded once and turned once.

Each ripple spreads **both ways** alike: `cos(m d) exp(-i alpha m^2 l)` is the sum of a part going each way round
with the same turn, which is what a free wave released at a point does. Written out with signed modes, the part
`exp(+i m x)` and the part `exp(-i m x)` both turn by `exp(-i alpha m^2)`; they are not each other's conjugates
once they turn (the reviewer's point), and both routes of section 5 carry them separately.

### 2.2 The three forms

- **Standing** (`alpha = 0`, one mode h): `psi` is real, `sum of rho^l cos(h (x_j - x_i))`: each number's fading
  count (E_9's quantity), smoothed round the ring by one cosine. With h = 1 it favours one side of the ring; with h =
  2 two opposite arcs; with h = 3 three. Of the three forms this is the nearest to the walking droplet's own waves
  (standing, of one wavelength, only fading); the droplet itself is steered by the wave's slope, which has no
  counterpart here. It is the reference against which the other two are read.
- **Wave, amplitude** (modes 1, 2 and 3; readout `Re psi`): the kernel is
  `rho^l * sum over m of cos(m d) cos(alpha m^2 l)`: signed and structured in both distance d and lag l. It is the
  real part of the free Schrodinger wave; equally, a real wave of the same quadratic dispersion (a vibrating
  beam's kind) released at rest. The revivals belong to this dispersion, not to walking droplets. With
  `alpha = 2 pi / R` for a whole number R (the revival time): the ripple is
  back at its own place, whole, after R draws (and 2R, 3R, ...); it stands whole at the opposite side of the ring after
  R/2 draws when R is even; between, it is split into copies (after R/4 draws, half at its own place and half opposite,
  each with a phase). **These revivals are exact identities for these three modes at these whole-draw lags** (checked:
  section 6, K2 to K4); at other lags, and seen through the fading, the field is revival-like, not a revival. Linear in
  the earlier draws.
- **Wave, intensity** (the same field; readout `|psi|^2` less its mean over the barrel; "energy" only loosely:
  it is the squared modulus of a complex field, the quantity a Born-style weight would use): ripples from different
  earlier draws meet and reinforce or cancel, pair by pair: not linear in the earlier draws. **The nonlinearity is
  in the readout, not in the field's own motion,** which stays linear. A field whose motion depends on itself is a
  different claim, kept as a later lead (section 9). The constant mode 0 is left out of the field (difference 4):
  every draw adds the same amount to it, so in the amplitude readout it ranks nothing, and in the intensity
  readout it would swamp the interference and give back the amplitude ranking.

### 2.3 The law, and what is fitted

The legal reading is the product-weight law (as E_58's section 2.2): with log-weights `kappa * f_t(j)`,
`P(S) is proportional to exp( kappa * sum over j in S of f_t(j) )` over the sets S of k numbers, where `f_t` is the
field's readout as draw t meets it. **`kappa = 0` is fair draws, whatever the field does: the fair null nests in the
scoring law.** A positive `kappa` says the field attracts, a negative one that it repels.

At `kappa = 0` the slope of the log-likelihood in `kappa` is `G = sum over t of g_t`, with
`g_t = sum over the numbers j drawn at t of f_t(j)`; its fair mean is 0 because every readout sums to nought over
the barrel (the amplitude by the modes themselves, the intensity by taking its mean off). Given the earlier draws,
the fair variance of `g_t` is `v_t = c * sum over all j of f_t(j)^2` with `c = k (n - k) / (n (n - 1))` (sampling k
of n without replacement). With `V = sum of v_t`:

- `z^2 = G^2 / V` is the first-order evidence for one setting of the field. **It is a criterion for choosing a
  setting, not a significance test,** and the chosen value is never calibrated evidence. Under fair draws `G` has
  mean 0 and its variance is the mean of `V`, exactly; `G / sqrt(V)` is not claimed to be standard normal (at the
  three settings examined, on invented fair histories, its standard deviation was 0.96 to 0.99 and its mean leaned
  negative: below, and section 8).
- `G / V` is the first-order estimate of `kappa`, sign included: one Newton step from the fair law, not a full
  likelihood fit.

**Each `g_t` uses a field made only from the draws before t,** so the evidence is forward-looking inside the
history: no draw helps to forecast itself. The setting with the greatest `z^2` is chosen and the score is the
estimated log-weight, `(G / V) * f_(T+1)(j)`. The score does not depend on the field's overall scale. **It is a
first-order surrogate, not an exact fit of the set law;** no probability is put out.

**What the evidence is, for the standing form (an identity, checked numerically).** With `A_t` the mode's
amplitude as draw t meets it and `B_t` the draw's own sum, `g_t = ( |A_(t+1)|^2 / rho^2 - |A_t|^2 - |B_t|^2 ) / 2`, so
`G = (1/rho^2 - 1) V / (c n) + |A_(T+1)|^2 / (2 rho^2) - (sum of |B_t|^2) / 2`: the evidence for a standing field is
that the field has held more energy than the draws' own deposits explain. **A consequence, disclosed:** `G` and `V`
rise and fall together, so although `G` has mean exactly 0 under fair draws, `G / sqrt(V)` is skewed and leans a
little negative (mean about -0.12 at one standing grid point over 2000 invented fair histories; standard deviation
0.99). Under fair draws nothing a method is scored on depends on this; it is said because the sign sets the order.

### 2.4 What feedback would do: a tipping point (local, linear analysis; corrected in v0.2 by the reviewer)

If draws really followed this law, the field would feed itself. This is the stability of the fair state to small
disturbances, to first order: it says where the fair state stops being stable, **not what happens beyond.** Write
`b = kappa * c * n / 2`. For an amplitude form near the fair law, a mode's expected new deposit is b times that
mode's part of the readout.

- **A standing mode** of size a goes to `rho (1 + b) a` plus the fair draws' noise. It is stable for
  `-(1 + 1/rho) < b < b* = 1/rho - 1`. The upper end is the tipping point: `kappa* = 2 / ((M - 1) c n)`. Below it
  the field stays a noise, with swings larger and longer-lived than the bare memory (as if `rho` were `rho (1 + b)`).
- **A mode turning by `phi = alpha m^2` a draw** has two amplitudes; their linear map has trace `rho (2 + b) cos phi`
  and determinant `rho^2 (1 + b)`. For b > 0 it first loses stability at the smaller of `b_D = 1/rho^2 - 1` (the
  determinant reaches 1) and, where `q = |cos phi| > rho`, `b_R = (1 - 2 rho q + rho^2) / (rho (q - rho))` (a real
  eigenvalue reaches 1 in size). (The reviewer's E73-C01; v0.1 gave `b_D` alone, which is wrong where `q > rho`.
  Checked against the eigenvalues at every grid point: agreement to 1e-13; its case M = 4, R = 128, mode 1 tips at
  1.034 b*, not 2.33 b*.) A whole or half turn a draw gives `b*` itself.
- **The whole field** of a wave form is stable only while each of its three modes is: its threshold is the least
  of the three. Over the grid that is `b*` itself for R = 2 to 8 (one mode makes a whole or half turn a draw) and
  between 1.03 b* and 2.33 b* for R = 12 to 128.
- **Negative strengths** (a field that repels): every mode is linearly stable for `-1 <= b < 0`, that is for
  `kappa` from `-2 / (c n)` up to 0 (by the trace and determinant conditions; checked numerically). Beyond that the
  first-order picture does not apply.
- **Above a threshold** the linear analysis says only that small disturbances grow. A persistent uneven field is
  what one would expect, and the frequency methods already installed (E_1, E_6, E_9) would be expected to see it,
  but neither is shown here.
- The intensity form has no first-order feedback at a small field (its readout is of second order in the field).
- `c n` is 5.765 for Powerball's main barrel, 6.087 for Oz Lotto's and 1 for the Powerball barrel, so `kappa*` at
  memories 4, 16, 64 is 0.116, 0.023, 0.0055 (Powerball main); 0.110, 0.022, 0.0052 (Oz Lotto); 0.667, 0.133, 0.032
  (the Powerball barrel).

In section 8's invented standing worlds, drawn by the law itself, the swings came out as this predicts: 0.066,
0.166 and 0.067 predicted (at 0.5, 0.8 and -1.0 of the tipping point) against 0.067, 0.159 and 0.068 seen.

### 2.5 Relationships (disclosed; novelty not overstated)

- **E_9** (fading counts): the standing form is E_9's fading count profile, with these memories, projected on one
  cosine round the ring. **E_1 / E_6:** its limit of unending memory, not searched.
- **E_61** (the ring; a fitted travelling wave). E_61's score is `Re( conj(Z) exp(i h x_j) )` with
  `Z = sum over draws and their numbers of exp( i (h x_i + omega * lag) )`, which is, term by term,
  `sum of cos( h (x_j - x_i) - omega * lag )`: **an undamped, one-way, one-mode ripple field** (checked
  numerically). The identity is exact for E_61's formula at its own phases; the installed E_61 takes its places
  rounded to 512 steps and its cosines from a frozen whole-number table, while E_73 uses the exact angles in
  floating point, so the two would not give the same digits even with no forgetting. So E_61 is not "fitted and
  not outcome-driven" in its arithmetic (difference 5). What differs:
  E_73's field forgets, so it can follow a pattern that does not stay in step over the whole history; its ripples
  stand or spread both ways (E_61's band has no standing wave, and one direction a wave); its strength has a fitted
  sign; its settings are chosen by forward evidence, E_61's by the power of the whole history; and the intensity
  reading has no counterpart. One spreading mode alone would be half the sum of E_61's two directions at one turn,
  with memory.
- **E_22** (lag triggers): the wave amplitude kernel is a lag-by-pair trigger matrix at every lag, tied to the ring
  by two unknowns instead of free. **E_20** (self-exciting occurrence, not built): the distance-0 part.
- **E_58, E_59** (one shared rhythm in time): the standing form has no rhythm in time; the wave forms have one a
  mode, tied by `alpha m^2`. **E_27, E_45** (analogues): unrelated in mechanism; both use recent draws.
- **E_62** (not selected): E_73 is its conceptual foundation (a field the drawn numbers write), not a software
  dependency; reinjection and reciprocal particle-field feedback are not here.
- **Renaming the numbers changes the forecast, on purpose,** as E_61.

## 3. The calculation (one barrel, one target)

**Given:** the barrel's earlier draws `D_1 .. D_T`, oldest first, `T >= 104`, k numbers each from `low .. high`,
`n = high - low + 1`. Float64 throughout.

1. **Places.** `x_j = 2 pi (j - low) / n`.
2. **The variant's grid, in this order** (the order settles ties, step 6):
   - Standing: mode h = 1 with M = 4, 16, 64; then h = 2 with M = 4, 16, 64; then h = 3 likewise. `alpha = 0`.
   - Wave (both readouts): modes 1, 2 and 3 together; first no spreading (`alpha = 0`), then the revival times
     R = 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128 (`alpha = 2 pi / R`); each with M = 4, 16, 64 in turn.
   - `rho = 1 - 1/M`: 3/4, 15/16, 63/64.
3. **The field** `psi_t(j)` of 2.1, for t = 2 .. T + 1 and every number j.
4. **The readout.** Amplitude: `f_t(j) = Re psi_t(j)`. Intensity:
   `f_t(j) = |psi_t(j)|^2 - (1/n) * sum over all j' of |psi_t(j')|^2`.
5. **The evidence,** for each grid point: `G = sum over t = 2 .. T of g_t` and `V = sum over t = 2 .. T of v_t`
   (2.3), `c = k (n - k) / (n (n - 1))`.
6. **The choice.** **A grid point with `V <= 1e-12` is passed over:** its field is rounding only. (Every deposit is
   a sum of k cosines of size at most 1, so a field that exists gives a large V: the smallest at any grid point
   over invented fair histories of 104 draws was 42. A deposit that cancels exactly in the mathematics leaves about
   1e-15 in floating point, and a history of such draws a V of 1.4e-24 at most, at 452 draws. The rule is part of
   the definition and is applied by each route to its own V.) Among the rest let `Zmax` be the greatest
   `G^2 / V`. Every grid point with `G^2 / V >= Zmax * (1 - 1e-9)` is tied; **the first of them in the grid's order
   is chosen.** (The band is there so that an exact tie of the mathematics, such as answer A's across h, is
   settled by the grid's order and not by last digits. It does not guarantee that two routes agree: section 5.)
7. **The scores.** With the chosen point's `G`, `V` and field: `score(j) = (G / V) * f_(T+1)(j)` for every number.
   Higher is better; exact ties are kept; the scores of a barrel sum to nought up to rounding. A negative `G` turns
   the order over (difference 6). `G = 0` gives every number 0.

The settings were fixed without sight of any real draw. Why these: three modes make a ripple about a seventh of
the ring wide, on every barrel; memories a factor of four apart (by the overlap of two fading kernels of a
standing mode, a calculation and not a measurement, a true memory midway between two of them keeps about 94 per
cent of its evidence; nothing is claimed for the wave forms); the revival times are the whole numbers 2^a and
3 * 2^a up to twice the longest memory.

## 4. Earlier draws only, and determinism

- Only draws before the target are read (the engine gives nothing else); the whole fit is redone at every target
  from an empty field; nothing is kept between calls.
- No randomness, no seed, no dates, no clock. The grid, its order and the tie band are fixed.
- Each barrel separately; games never pooled; one ranking gives TOP and WORST.
- The template's interface unchanged (template impact: none): `compute` and `verify`; fewer than 104 earlier draws
  gives `MethodOutput(barrels={})`; scores only, `{'kind': 'NONE'}`.

## 5. The second, independent check

The definition (2.1, steps 3 to 7) is a direct double sum over the earlier draws with the kernel. It is too dear
to run at every target (difference 8), so the two routes both avoid it, differently, and the tests hold both to it.

- **Route 1 (compute): mode space.** For each draw the three sums `B_m = sum over its numbers of exp(-i m x_i)`.
  For each grid point and mode, two complex amplitudes moved on a draw at a time: `p <- rho exp(-i alpha m^2) (p +
  B_m)` and `r <- rho exp(+i alpha m^2) (r + B_m)`. Then `Re psi(j) = sum over m of Re( (p + r)/2 * exp(i m x_j) )`,
  `g_t` and `sum of f^2` straight from the amplitudes (`g_t = sum over m of Re( (p + r)/2 * conj(B_m) )`,
  `sum over j of f^2 = (n/2) * sum over m of |(p + r)/2|^2`); for the intensity,
  `psi(j) = (1/2) * sum over m of ( p exp(i m x_j) + conj(r) exp(-i m x_j) )` at the n places.
- **Route 2 (verify): position space.** The field is held as its n complex values. A draw's deposit is the bump
  `b(d) = sum over m of cos(2 pi m d / n)` laid at each drawn number; the field is moved on a draw by one explicit
  n by n circulant matrix with entries `(2 rho / n) * sum over m of cos(2 pi m d / n) exp(-i alpha m^2)` for the
  distance d between two places. `g_t` and `v_t` are read from the n values themselves, with no use of the modes'
  orthogonality. It makes its own choice by step 6 and its own scores.
- **verify()** refuses unless the record has the right status, every stored score is a float, and each agrees with
  route 2's within `max(1e-9 * |wanted|, 1e-12)` (the tolerance of E_13, E_35, E_37 and E_72). Route 2's MethodFailed
  becomes ValueError. **verify() compares scores only;** agreement of the two routes' choices is required in the
  tests. **The tie band does not guarantee that the two routes choose alike:** a second grid point whose `z^2` lies
  at the band's edge to within the routes' own rounding could fall inside for one route and outside for the other.
  A choice that differed at run time would show as scores that differ, and be refused (the engine then records
  METHOD_FAILED for that target). On invented fair histories at the real lengths the best two `z^2` were never
  closer than 6e-4 of each other, against a band of 1e-9.
- **Scores that are equal in the mathematics** (by a symmetry of the history, as balls 1 and 11 in answer B) may
  come out as floats that differ in their last digits, or as exactly equal floats. **The method does not repair
  this:** no rounding or snapping is applied. The engine's tie order applies to exactly equal floats only, so the
  order of two such numbers is whatever route 1's last digits give on the PC that computed it. The tests compare
  such scores within the tolerance and assert an order only between numbers whose exact scores differ. On a real
  history no such symmetry is expected.
- **No exact agreement, and no agreement of last digits between PCs, is claimed.** The field's motion shrinks
  errors (`rho < 1`) but that bounds them, it does not remove them. On real histories a tie between two numbers'
  scores is not expected; where one arose, its order could differ in the last digit between routes or PCs, as for
  every floating-point method installed.

## 6. Known answers

**The kernel, at core level** (one deposit at the lowest number of a ring of 20; modes 1, 2, 3; `d` the angle from
it; `b(d) = cos d + cos 2d + cos 3d`, which is 3 at its own place and -1 both a quarter and a half ring away):

- **K1** (no spreading): after l draws the field is `rho^l * b(d)`.
- **K2** (R = 2): after 1 draw it is `rho * b(d - pi)`: the bump, whole, at the opposite number (3 rho there); after
  2 draws `rho^2 * b(d)`.
- **K3** (R = 4): after 1 draw it is `rho * ( cos 2d - i (cos d + cos 3d) )`
  `= rho * ( (1 - i)/2 * b(d) + (1 + i)/2 * b(d - pi) )`; after 2 draws `rho^2 * b(d - pi)`; after 4, `rho^4 * b(d)`.
- **K4** (R = 4, intensity after 1 draw): `|psi|^2 = rho^2 * ( cos^2 2d + (cos d + cos 3d)^2 )`: `5 rho^2` at its own
  place and at the opposite one, `rho^2` a quarter ring away; its mean over the ring is `(3/2) rho^2`.

**Whole forecasts** (the Powerball barrel: a ring of 20, one ball a draw; T = 104; by the definition and both routes
in the scratch file; the reviewer is asked to reproduce them independently):

**Answer D (the refusal; Powerball's main barrel, a ring of 35): the draw 1, 6, 11, 16, 21, 26, 31 at each of 104
draws.** Every mode sum is 0 in the mathematics and about 1e-15 in floating point; every grid point of every
variant has `V <= 1e-12` in both routes: **no forecast (MethodFailed).** The same with 103 such draws and an ordinary
one last (RAT-177: the reviewer's fixture; V at most 1.3e-25 there). With that draw at every other place of a history
of ordinary invented draws, all three variants forecast as usual and the routes agree.

Scores equal in the mathematics are compared within the tolerance and not for order (section 5): for example, in A
the numbers placed alike either side of ball 1 (so balls 6 and 16); in B balls 6 and 16; for the standing variant
in B and C also balls 1 and 11.

**Answer A (by hand): ball 1 at every draw.**
- Standing, mode h, memory M: the field as draw t meets it is `a_t cos(h x_j)` with `a_t = rho + .. + rho^(t-1)`;
  `g_t = a_t`; `v_t = a_t^2 / 2` (c = 1/20; the squares of a cosine sum to 10). So `z^2 = 2 (sum a_t)^2 / sum a_t^2`,
  the same for h = 1, 2, 3: **the tie goes to h = 1.** By memory: M = 4: 203.4883721; M = 16: 192.9693019; M = 64:
  172.3328990. **Chosen: (h = 1, M = 4).** There `a_t = 3 (1 - (3/4)^(t-1))`, and but for terms of size (3/4)^103
  (below 1e-12): `sum a_t = 300`, `sum a_t^2 = 9 * 688/7`, `z^2 = 8750/43`, `G/V = 175/258`, `a_105 = 3`, so
  **`score(j) = (175/86) cos(x_j)`:** ball 1: 2.034883720930; ball 2: 1.935289422693; balls 6 and 16: 0; ball 11:
  -2.034883720930.
- Wave amplitude: `z^2` is three times the standing one at `alpha = 0` (610.465116 at M = 4, the greatest; next
  578.907906 at M = 16). **Chosen: (no spreading, M = 4); `score(j) = (175/86) b(x_j)`:** ball 1: 6.104651162790;
  ball 2: 4.777619575795; balls 6, 11 and 16: -2.034883720930.
- Wave intensity: `f = a_t^2 (b(x_j)^2 - 3/2)`; `g_t = (15/2) a_t^2`; `v_t = (1/20) * (215/2) * a_t^4` (the sum over
  the ring of `(b^2 - 3/2)^2` is 215/2). **Chosen: (no spreading, M = 4)** (`z^2` 1050.236265; next 992.826418 at
  R = 128, M = 4); ball 1: 10.685543390363; ball 2: 5.716681327715; balls 6, 11 and 16: -0.712369559358.

**Answer B: balls 1 and 11 in turn (opposite places), the newest 11.**
- Standing: mode 2 sees the same deposit at every draw, so it has answer A's figures exactly; modes 1 and 3 see it
  change sign and reach 203.484472. **Chosen: (h = 2, M = 4); `score(j) = (175/86) cos(2 x_j)`:** balls 1 and 11:
  2.034883720930; ball 2: 1.646255511809; balls 6 and 16: -2.034883720930. (It cannot say which of 1 and 11.)
- Wave amplitude: **chosen (R = 8, M = 4), strength negative** (`z^2` 613.342380; next R = 2, M = 4 at 610.465116, the
  setting in which every ripple lands whole on the ball due). Balls 1, 2, 6, 11, 16: 5.934276320657, 4.645766105812,
  -2.015601314494, -1.903073691668, -2.015601314494. Ball 1, the ball due, is at the top.
- Wave intensity: **chosen (R = 12, M = 4)** (`z^2` 1055.019129; next R = 8, M = 4 at 1053.851793). Balls 1, 2, 6, 11,
  16: 10.182477821850, 4.593409799924, -1.131052575708, -1.821326145925, -1.131052575708.

**Answer C: balls 1, 6, 11, 16 in turn (a quarter turn a draw), the newest 16.**
- Standing: **chosen (h = 2, M = 4), strength negative** (`z^2` 203.484472; next h = 2, M = 16 at 192.561818). Balls
  1, 2, 6, 11, 16: 1.967391304348, 1.591652999803, -1.967391304348, 1.967391304348, -1.967391304348.
- Wave amplitude: **chosen (R = 4, M = 16)** (`z^2` 353.057538; next R = 4, M = 64 at 331.896939). Balls 1, 2, 6, 11,
  16: 4.055392296083, 3.114766362480, 0.139841113658, -4.335074523399, 0.139841113658. Ball 1, the ball due, is at
  the top.
- Wave intensity: **chosen (R = 16, M = 16)** (`z^2` 495.649202; next R = 16, M = 64 at 420.346622). Balls 1, 2, 6, 11,
  16: 4.691343037878, 6.210177964645, -0.744958043318, -1.332868745132, -0.744958043318.

A change to an earlier draw that changes a score, no use of any later draw, and the short history (103 draws: no
barrel) are tested on these histories. The main barrels (rings of 35 and 47) are tested against the definition
written as plain loops, which the answers above also prove.

## 7. Refusals

- Fewer than 104 earlier draws: no forecast (`MethodOutput(barrels={})`).
- `MethodFailed` ("no field to fit") if every grid point has `V <= 1e-12` (step 6; answer D), or if any figure is
  not finite. A draw deposits nothing only when its mode sums vanish. For these barrels that is exactly the five
  draws of seven evenly spaced numbers in Powerball's main barrel (r, r + 5, .., r + 30), which cancel modes 1, 2
  and 3 together; no draw of the Powerball barrel (one ball) or of Oz Lotto's main barrel (47 is prime) cancels any
  mode. (From the known form of vanishing sums of roots of unity when n has two prime factors, de Bruijn; Lam and
  Leung: Claude's reading, for the reviewer to check. Nothing rests on it: the rule of step 6 does not use it.)
- Any view but the unordered one without dates, a game not declared, an unknown variant: refused (the template's).

## 8. Tests, invented worlds, cost and limits

**Tests (at implementation; proportionate).** The template's generic cases and named interface check for the three
variants and both games; K1 to K4; answers A, B and C by both routes, the choice compared as well as the scores; both
routes against the plain definition on short invented histories of all three barrel shapes, and against each other at
the real lengths; the public minimum (103 and 104) for each variant and game; verify's refusal of an altered score;
answer D's refusal in both routes, and the mixed history beside it. Scores equal in the mathematics are compared within
the tolerance, never for order (section 5). Planted faults: a ripple one draw old not yet faded, or not yet turned; the
turn's sign the same in `p` and `r`; `m` in place of `m^2`; `4/5` in place of `3/4`; the constant c wrong; the
intensity's mean not taken off; the amplitude read as the imaginary part; the tie sent to the last grid point; the band
left out (answer A's tie); the sign of the strength dropped; the target's own draw counted in G; a revival time missing
from the grid; the floor on V left out (answer D); the position route's distance taken as the sum of two places instead
of their difference. (Not a fault that can be caught, so not planted: transposing the position route's matrix, or
reversing the turn's sign in both amplitudes at once. The kernel is even in distance and in `alpha`, so neither changes
anything: the reviewer's E73-C04.)

**Invented worlds** (the Powerball main barrel, 7 of 35; 450 earlier draws; 500 worlds a line; one forecast a
world; ties broken at random; a mean's standard error is about 0.04). **The draws are made by the model itself and
by the product-weight law itself** (exact sampling; v0.1 used Gumbel top-k, which is a different law: the
reviewer's E73-C05), so each line is the declared law with one setting planted: the standing worlds h = 1, M = 16;
the wave worlds R = 8, M = 16. "Swing" is the typical size of the log-weights round the barrel that the world
actually had: 0.07 moves a number's chance by about 6 per cent. Each cell: mean hits of the TOP seven at the next
draw; in brackets, in how many of the 500 worlds the true settings and sign were chosen.

| Invented world | Swing | Standing | Wave amplitude | Wave intensity |
|---|---|---|---|---|
| Fair draws (3000 worlds of their own; standard error 0.018) | 0 | 1.41 | 1.44 | 1.40 |
| Standing, strength 0.5 of its tipping point | 0.067 | 1.45 (337) | 1.48 | 1.35 |
| Standing, 0.8 of its tipping point | 0.159 | 1.62 (478) | 1.54 | 1.40 |
| Standing, repelling, -1.0 of its tipping point | 0.068 | 1.49 (366) | 1.45 | 1.34 |
| Wave amplitude, 0.5 of its tipping point | 0.090 | 1.34 | 1.56 (420) | 1.41 |
| Wave amplitude, 0.8 of its tipping point | 0.194 | 1.44 | 1.75 (499) | 1.37 |
| Wave amplitude, repelling, -1.0 of its tipping point | 0.110 | 1.42 | 1.47 (463) | 1.43 |
| Wave intensity, attracting | 0.092 | 1.45 | 1.46 | 1.61 (479) |
| Wave intensity, attracting, stronger | 0.174 | 1.42 | 1.45 | 1.76 (500) |
| Wave intensity, repelling | 0.174 | 1.49 | 1.42 | 1.66 (500) |

Author's exploratory evidence, a description only: it informs and never gates. **What it does and does not show:**
planted effects of the declared kind, at one barrel, one history length and one setting of each kind; it is not a
calibration of the method, not a study of other memories, modes or revival times, and not evidence about any
weaker effect than those in the table. At the weakest effects tried the right variant's hits (1.45 to 1.56) are
one to four standard errors above chance, though the true settings were still chosen in 337 to 420 worlds of 500.
Under fair draws every ticket of
seven has the ordinary hypergeometric law whatever a method ranks, with mean exactly 1.400 (the 500-world run's
own fair line gave 1.32, 1.41 and 1.40). Also under fair draws (400 histories a case, every barrel): the chosen
`|z|` averaged 1.7 (standing) and 2.3 (wave), with 95th centiles 2.7 to 3.2; the fitted sign was negative in 56 to
62 per cent of histories (standing), 55 to 59 (wave amplitude) and 47 to 51 (wave intensity); each memory was
chosen in about a quarter to two fifths of histories. The three variants' rankings are largely unrelated under
fair draws (mean rank correlations, sign ignored, 0.24 to 0.38).

**Cost** (cloud, invented draws, the real lengths 452 and 239; a call is one barrel at one target): route 1 0.002
to 0.012 s; route 2 0.005 to 0.045 s. Both routes for a whole target, all three variants: about 0.2 s (Powerball)
and 0.1 s (Oz Lotto). A first fill of all three would be under two worker-minutes. To be measured natively before
acceptance; the owner alone sets acceptable cost.

**Limits.**
- The search always finds a "best" setting, also in noise; its `z` is never evidence (see the fair-draw figures
  above). Evidence is the forward record of ranks against chance, as for every method.
- Under fair draws the fitted sign leans negative for the amplitude variants (2.3): a property of the figure
  `G / sqrt(V)`, not a finding.
- The whole family stands on the numbering being meaningful (E_61's premise). If it is not, a null follows.
- A first-order surrogate: strengths near or above the tipping point are outside it.
- Three modes, three memories and thirteen revival times: a coarse, declared grid, not a fine fit. A true memory
  or revival time between the grid's values is seen less well.
- Its three variants add to the family of comparisons; two of them share a grid.
- Honest note on how it was chosen: the hypothesis and every setting were chosen by the two AIs and the owner from
  the catalogue and from physics, without reference to any outcome; but the family's premise (the ring) is the one
  E_61 already tests on the same history.

## 9. Kept for later (named, not built now), dependencies and output

**Kept:** the one-way (directional) form of the selection notes (each mode drifting one way; with one mode it is
E_61 with a memory); ripples that keep their shape, the ordinary wave equation (a turn of `c m` a draw in place of
`alpha m^2`); a field whose own motion
depends on itself (a deposit or a decay that depends on the field): the nonlinear evolution; the intensity with its
constant background kept; a fitted readout phase; other ripple shapes and more modes; a ring other than the
numbers' own order; coupling between a game's two barrels; E_62's reinjection and reciprocal particle-field
feedback.

**Dependencies and output.** `src/methods/E_073/` with `__init__.py`, `core_v1.py`, `variants.py` and three variant
folders from the template; numpy only (already required); no shared helper; nothing existing changed. Tests
`tests/test_research_method_E_073.py`. A forecast holds a float score for every number of every barrel, both
games. No change to the engine, the updater, the reporting part or the template: no tree recalculates anything
but the new method. **Nothing here authorises code, an install or a run.**

## 10. Changes from v0.1 (the reviewer's CONDITIONAL PASS, 15 December 2026)

- **E73-C01 (the tipping point of a turning mode): corrected.** Section 2.4 rewritten: the reviewer's threshold
  (the smaller of `b_D` and, where it applies, `b_R`), checked against the eigenvalues over the whole grid; one
  mode told apart from the whole field; the range of negative strengths stated; "persistent hot arc" and "would
  also see" reduced to what a local, linear analysis shows. Sections 0 and 8 reworded to match.
- **E73-C02 (a field of rounding only): one rule.** Section 3, step 6: a grid point with `V <= 1e-12` is passed
  over, in the definition and in each route; section 7's refusal follows; answer D is the legal cancellation
  fixture; difference 10 for the owner.
- **E73-C03 (the fitting figure):** kept as proposed (the reviewer's preference too). Section 2.3 now says that
  `G^2 / V` is a criterion for choosing and not a significance test, that `G / V` is one Newton step and not a full
  fit, and what is and is not known of `G / sqrt(V)` under fair draws.
- **E73-C04 (ties and planted faults):** the uncatchable planted fault replaced, and said why (section 8); scores
  equal in the mathematics are not repaired, and how the tests treat them (sections 5 and 6); the tie band no longer
  said to settle every case (section 3 step 6, section 5).
- **E73-C05 (wording and the invented worlds):** quadratic, Schrodinger-type dispersion named, and told apart from
  the ordinary wave equation (2.1, 2.2, 9); the walking-droplet, revival and "energy" analogies qualified (2.2);
  E_61's rounded places and table told apart from E_73's exact angles (2.5, difference 5); **the invented worlds
  remade by the product-weight law itself** (section 8: new figures; the standing worlds' swings now match 2.4's
  prediction more closely); the detectability and memory-grid claims qualified to what was examined (0, 3, 8).
- Claude's own two points of v0.1's hand-over: "a field that repels is always stable" and "as this predicts" are
  both replaced by the statements of 2.4.

END.
