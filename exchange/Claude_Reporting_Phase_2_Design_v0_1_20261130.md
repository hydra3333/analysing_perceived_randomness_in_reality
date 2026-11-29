# Reporting phase 2 - design (candidate v0.1)

Written by the Claude web chat (primary designer and coder), 30 November 2026, at the owner's go for phase 2
(decision log entry 481). For the owner's reading, then the reviewer's independent reading. **Status: CANDIDATE.
Nothing here is agreed, ratified or built.** Once agreed it would be an addition to the governing reporting
design (RAT-74), as the numbers worksheets were (RAT-80).

What it rests on: RAT-74 (`doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md`),
above all A13 (what phase 2 is), A3, A5 to A8 and Part B; R3 v0.5 section 17 (the definition of every measure);
the reporting part as built and installed (`a_p_r_i_r_DEV/src/reporting/`, reporting fingerprint `ba1594fe6bde`);
the owner's observations of stage 1.5 (entry 470), item 7 above all.

## 0. In short

- **Phase 2 changes the reporting part alone.** No engine file, no rebuild, no forecast or score made again, no
  new stored science. Everything it needs is already stored: each forecast line holds the method's score for
  every number of every barrel and its frozen ranking; each score line holds the numbers drawn and the hits.
- **Five measures arrive:** MR16 (hit rates with exact intervals), MR5 (where the drawn numbers stood in the
  method's whole ranking), MR10 and MR10.BOTTOM (the same, weighted towards the very top, or the very bottom),
  and MR11 (does a method's TOP ticket beat its own WORST ticket).
- **Two new tables beside the track table:** a table of **methods** (40 rows a game: MR5, MR10, MR10.BOTTOM,
  MR11) and a table of **hit rates** (one row for each track and each kind of success: MR16).
- **The workbook gains** a Methods sheet, a Hit rates sheet, two Draw detail sheets, a "Worth inspecting" sheet
  and a Charts sheet. The Rankings sheet gains three tests and, each draw, up to five rank columns in blue: the
  owner's item 7.
- **The statistics, in one line each** (section 2 gives the reasons, section 8 the checks):
  - MR16 and MR11 have **exact** luck figures.
  - MR5 has an **approximate** luck figure, good to about 0.01 in Z; I propose an **exact** companion beside it.
  - MR10's luck figure is **approximate and lopsided**: at Z = 3 it is out by about 0.05 to 0.1 today, and by
    about 0.2 to 0.3 for a method with 30 draws. I propose to show it as R3 defines it, and to say so plainly.
- **Item 7 needs no simulation.** I propose a fixed rule that shades the five tests in which a track stands
  furthest from luck's centre, marks apart anything beyond a yardstick (most draws: nothing), and lists the
  tracks that stand high in several lists as a description, with no chance attached.
- **Ten points need a decision** (section 10): four for the owner, six for the owner and the reviewer together.

## 1. What phase 2 is, and is not

From RAT-74 A13: "MR16 first (all its R3 events, intervals, the detectable-rate line and the power examples;
counted once with the MR4 and MR7.PB tests it repeats) and MR5; then MR10, MR10.BOTTOM, MR11; the workbook's
draw-detail sheet (long form, keyed by draw number, with examples of grouping by draw-number ranges), the
'observations worth inspecting' sheet (fixed stated rules, by category, both directions, never forced to a
number) and Excel's own charts (draw number on the axis; title, units, window and caption)."

It keeps every rule of RAT-74 A1: the draw number is the only time axis; everything reported is exploratory and
descriptive ("A descriptive order. It selects nothing."); the science is untouched; no report's figure is an
input to anything; games are never pooled.

**Not in phase 2:** phase 3's measures (MR2, MR3, MR6, MR8, MR9, MR12 to MR15); the in-sample mode; R3's
simulation of fair draws (N1), which RAT-74 left unscheduled; any change to a forecast, a score or the engine.

## 2. The measures and their statistics

### 2.1 Which figures are exact, and why

The rule behind every exact figure of phase 1 is this: **if what is counted at a draw has the same chances
whatever numbers the ticket holds, then the draws are independent repeats of one known law, however the method
chose its numbers from earlier draws.** The total then has an exact law (R3 17.5A calls this the hit-sequence
class). It needs the track's draws to be fixed without regard to the outcomes, which the grid tag reports (A3).

| Measure | Of what | Luck figure | Why |
|---|---|---|---|
| MR16.M2, MR16.M3, MR16.M4 | a track | **exact** (binomial) | "at least 2, 3 or 4 main hits at a draw" has the same chance for every ticket |
| MR16, its other events | a track | the figure of MR4 or MR7.PB: **the same test, counted once** | the event is the same event |
| MR11.MAIN, MR11.PB | a method's TOP and WORST pair | **exact** (sign test) | TOP and WORST never share a number and are the same size, so by symmetry neither is likelier to win a draw |
| MR5.MAIN, MR5.PB | a method's whole ranking | **approximate** (normal) | numbers the method scored equally share a place (a mid-rank), and how many are tied can depend on earlier draws, so the draws are not repeats of one law |
| MR5.FROZEN.MAIN, MR5.FROZEN.PB (proposed) | a method's whole ranking | **exact** | on the frozen order (ties already broken before the draw by the ratified tie rule) the places of the drawn numbers are a fair draw of places, the same law every draw |
| MR10, MR10.BOTTOM (MAIN, PB) | a method's whole ranking | **approximate and lopsided** | as MR5, and the weights are far from evenly spread (place 1 counts five times place 35) |

R3 17.5A says the same of MR5 and MR10: single-track measures scored with forecast-dependent weights are not
in the exact class, and their Z is `APPROX_UNCALIBRATED`. RAT-74 B5 replaced R3's labels by plain words; here
the words are "exact" and "approximate (a normal figure; not an exact chance)".

**R3 asks for a simulation reference (N1) beside the approximate figures of MR5 and MR10. It is not built:**
RAT-74 A13 left that simulation unscheduled and asked that the limitation be labelled. The Legends will say so.
Section 8 measures how far the approximate figures are from the truth, so the label can give a size.

### 2.2 MR16 - hit rates with exact intervals (a track)

- **Events** (R3): any prize (ANYDIV); each division exactly; at least 2, 3 and 4 main hits (M2, M3, M4); the
  Powerball picked (PB, Powerball only). Fourteen events for Powerball, eleven for Oz Lotto.
- **For each track and event:** k (draws with the event), n, the rate k / n, the fair rate p, the expectation
  n x p, the **Clopper-Pearson 95 per cent interval** for the rate, both tails and the signed Z (exact,
  binomial), **k_3** (the least k that reaches 3 sigma), the **threshold ratio** k_3 / (n x p), and the **power**
  at a true rate of 1.5 and 2 times p. R3's words stay with the interval: it is a constant-rate reference
  interval and claims no coverage for varying, selected or adaptive rates.
- **Counted once:** ANYDIV is MR4.ANY, each division is MR4.X.d and PB is MR7.PB. Those are aliases: the same
  figures, no new test. **M2, M3 and M4 are three new tests a track.** They join the registry like any other
  tested measure, so they are in the track table, the Rankings sheet and the Legends with a rank each
  (`MR16.M2.Z`, `MR16.M3.Z`, `MR16.M4.Z`).
- **Where it all shows:** the new Hit rates table (section 3), one row for each track and event, with two ranks
  within the event: by signed Z, and by the interval's lower bound (R3's descriptive sort: "the rate the data
  most surely supports").
- **Why the owner will want it:** it shows how wide the intervals still are. With 449 Powerball draws a track
  needs 79 draws with 3 or more main hits (luck gives 56) to reach 3 sigma, and a method truly 1.5 times better
  than luck would get there 3 times in 4. For "any prize" the same method would get there 6 times in 100.

### 2.3 MR5 - where the drawn numbers stood in the method's ranking (a method)

- **Definition (R3, unchanged):** at each scored draw, the mean mid-rank of the seven main numbers drawn in the
  method's ranking of all 35 (or 47), 1 being the method's favourite; and the mid-rank of the Powerball drawn
  among 20. Numbers the method scored exactly equally share the middle of the places they occupy. MR5.MAIN and
  MR5.PB are the means over the method's scored draws. Luck gives 18 (Powerball main), 10.5 (the Powerball) and
  24 (Oz Lotto). Lower is better.
- **It belongs to the method, not to a ticket:** TOP and WORST come from the one ranking. One row a method.
- **The luck figure (R3):** Z = (total expected - total observed) / sqrt(total of the draws' fair variances), each
  draw's variance worked from that draw's own mid-ranks. Positive Z: the drawn numbers stood nearer the top than
  luck gives. **Approximate.** The mid-ranks are worked from the stored scores with the engine's own grouping of
  equal scores, in exact halves; ties in the method table are decided on exact figures.
- **Proposed beside it: MR5.FROZEN.** The same question asked of the frozen ranking as stored, in which the tie
  rule has already put tied numbers in an order before the draw. The total of the drawn numbers' places then has
  an exact law (the n-th power of the rank-sum law of 7 from 35, or 47; for the Powerball, of one place from 20).
  Where a method has no ties the two measures are the same number; where it has many, MR5.FROZEN carries the
  tie rule's arbitrary order as extra noise, which is why MR5 itself stays as R3 defined it. **MR5 says it
  best; MR5.FROZEN says it exactly.** It costs under a second a game (section 8).

### 2.4 MR10 and MR10.BOTTOM - the same, weighted to the top or the bottom (a method)

- **Definition (R3, unchanged):** each place r has the weight 1 / log2(1 + r); a draw's gain is the total weight
  of the main numbers drawn; MR10.BOTTOM counts places from the bottom instead (r becomes N + 1 - r). The
  Powerball channel is the weight at the Powerball drawn. Z = total (gain - fair expectation) / sqrt(total fair
  variance), each draw's expectation and variance from its own mid-ranks.
- **Approximate, and lopsided.** A number at place 1 counts 1.0 and one at place 35 counts 0.19, so a draw's gain
  has a long upper tail (skewness +0.84 for 35 numbers, +1.06 for 47). The normal figure therefore **overstates
  the top end and understates the foot.** Measured by simulation with the order held fixed (section 8): a shown
  Z of +3.00 is truly about +2.95 with 449 Powerball draws and +2.92 with 236 Oz Lotto draws; a shown -3.00 is
  truly about -3.07 and -3.11. With 30 draws: +2.83 and -3.28.
- **My recommendation:** show Z as R3 defines it, labelled approximate, and put the direction and size of its
  error in the Legends in those plain terms. The order of the list is hardly touched (the error is small beside
  a Z's own spread of 1, and alike for methods of like history); only a reading against a yardstick is, and the
  Legends will say to read MR10 against a yardstick with that in mind. **The alternative** is a second,
  adjusted figure beside it (one more term of the same approximation, which removes most of the error). It is a
  departure from R3's formula and one more column to explain; I do not recommend it now.
- **One reading I ask to be agreed:** R3's descriptive sort is "the mean gain, descending". With mid-ranks the
  fair expectation of the gain itself depends on how many numbers a method ties (all tied: 1.65 a draw; none
  tied: 2.03, for Powerball), so the raw mean gain would rank methods by their ties. I propose the descriptive
  sort by **gain a draw above luck**, as MR7.MAIN.RATE is. (MR5 needs no such change: luck's mean rank is 18
  whatever the ties.)
- **An edge:** a method whose scores are all equal at every scored draw has no variance; its Z is "-", with
  the words "no variance: every number was scored equally" (R3's `NULL_VARIANCE_ZERO`).

### 2.5 MR11 - TOP against WORST (a method's pair)

- **Definition (R3, unchanged):** at each scored draw D = TOP's main hits less WORST's. Count the draws TOP won
  (D above 0) and those WORST won; ties are left out. Under fair draws neither is likelier (37.2 per cent each
  for Powerball, 35.4 for Oz Lotto; the rest ties), so the count of TOP's wins among the untied draws is
  binomial with a half: **an exact sign test.** MR11.PB: the same for the Powerball (one draw in ten is untied).
- **Shown:** TOP's wins, WORST's wins, ties, the mean of D, both tails, the signed Z. Positive: the method's
  favoured numbers beat its least favoured more often than luck gives. Negative: the reverse, an inverse signal.
  R3's separate list of "inverse-signal candidates" is the foot of the one signed list (as RAT-74 B5 did for
  every other measure).
- **It is each method's built-in control:** the same model, the same draws, its two ends against each other.
- **A check the code makes:** TOP and WORST share no number at any scored draw. Under the living system they
  cannot (both are read from the two ends of one ranking of many more numbers than the two tickets hold); if
  the records ever showed otherwise the reporting part would refuse and say so.
- **Considered and not proposed:** an exact figure for the total of D (TOP's total hits less WORST's). It is
  cheap and a little more sensitive than the sign test, but it is not R3's MR11 and it adds two tests a method.
  Say if it is wanted.

### 2.6 The sorts, and which have a text file by default

Every sort is always ranked; the settings file only chooses which have a text file (A9).

| Table | Sort | Ordered by | Text file by default (proposed) |
|---|---|---|---|
| tracks | MR16.M2.Z, MR16.M4.Z | signed Z | off |
| tracks | MR16.M3.Z | signed Z | on |
| methods | MR5.MAIN.RAW | mean mid-rank, least first | off |
| methods | MR5.MAIN.Z | signed Z (approximate) | on |
| methods | MR5.FROZEN.MAIN.Z | signed Z (exact) | on |
| methods | MR5.PB.RAW, MR5.PB.Z, MR5.FROZEN.PB.Z | the same for the Powerball | MR5.FROZEN.PB.Z on (Powerball); the rest off |
| methods | MR10.MAIN.RATE, MR10.BOTTOM.MAIN.RATE | gain a draw above luck | off |
| methods | MR10.MAIN.Z, MR10.BOTTOM.MAIN.Z | signed Z (approximate) | on |
| methods | MR10.PB.RATE, MR10.PB.Z, MR10.BOTTOM.PB.RATE, MR10.BOTTOM.PB.Z | the same for the Powerball | off |
| methods | MR11.MAIN.RAW | mean of D | off |
| methods | MR11.MAIN.Z | signed Z (exact) | on |
| methods | MR11.PB.Z | signed Z (exact) | on (Powerball) |

Ranks follow A6 as they stand: competition ranks; a shared rank only for a true tie; signed Z, then the raw
figure above luck. For the approximate measures a true tie is two methods whose figures are the same number,
each worked in one fixed order of summation so that equal inputs give equal results.

## 3. The tables and the files

- **The track table** (now): one row a track. It gains MR16.M2, M3 and M4 (their figures, tails and ranks:
  57 columns, so 517 becomes 574 for Powerball).
- **The method table** (new): one row a method that has a target at or before the report's draw. Core columns:
  the method, its scored draws, first and last scored draw, missing targets, tags (as its tracks'), TOP's and
  WORST's main hits for context. Then each measure's columns together with its sorts' rank and tags, built from
  shared column definitions exactly as the track table's are since the presentation slice.
- **The hit-rate table** (new): one row for each track and event, in track order and then event order.
- **Files, for each draw's folder** `rankings/d<draw>/`:

      rank_<GAME>_d<draw>_methods.csv                     the method table, every column
      rank_<GAME>_d<draw>_hit_rates.csv                   the hit-rate table
      rank_<GAME>_d<draw>_<sort>_<short title>.txt        one for each sort switched on, of either table
      rank_<GAME>_d<draw>_worth_inspecting.txt            section 5, as text

  and beside the game's `rank_<GAME>_csv_columns.txt`, one companion text for each new CSV. A text report of a
  method sort has the method's core columns, the columns of its criterion, a rank column for every method sort
  switched on, and the same introduction, yardstick and legend with a worked example as every text report (A8.4).
- **Each method is measured over its own scored draws** through the report's draw, as each track is (A3).
- **Size.** Every draw's folder gains two CSVs and some text files. I expect a tree's reports (579 MB now) to
  grow by something like a half; it is measured in DEV before PROD and QA are installed (section 9).

## 4. The workbook

| Sheet | What it holds | New |
|---|---|---|
| Rankings | the track table, as now, with MR16.M2 to M4 and the blue of section 5 | changed |
| Methods | the method table: an Excel table with filters, groups shaded, numbers shown by kind, as Rankings is | new |
| Hit rates | the hit-rate table, with filters: choose an event and sort by its lower bound or its Z | new |
| Worth inspecting | section 5 | new |
| Charts | section 6 | new |
| `<GAME>` Numbers | as now | - |
| Legends | as now, with every column of the new tables by its own heading, and the plain words on "approximate" | changed |
| Fair reference | as now, with the fair rates of MR16's events and luck's expectations of MR5 and MR11 | changed |
| Draw detail | one row for each scored draw and track: draw, block, method, readout, made before or after the result, main hits, Powerball hit (or supplementary matches), division | new |
| Draw detail (methods) | one row for each scored draw and method: mean mid-rank and frozen place of the main numbers drawn, of the Powerball drawn, the MR10 and MR10.BOTTOM gains and their expectations, D for each barrel | new |
| Chart data | the cells the charts are drawn from | new |

- **Two detail sheets, not one,** so that a figure of a method is never doubled into its two tracks' rows.
- **Grouping by draw-number ranges:** each detail row has a **block** column: the block of 50 draws its draw
  number falls in, named by its range (`1550-1599`), anchored at draw numbers that divide by 50, so a draw's
  block never changes from one report to the next. The Legends give three worked examples of use (filter one
  block; a pivot of block by readout with the sum of main hits; why never to average a Z, a rank or a chance).
  No pivot table is built by the program (agreed, the discussion's row 6.2). No date appears anywhere.
- **Size and time.** The detail sheets hold about 30,000 and 15,000 rows for Powerball today. I expect the
  latest draw's workbook to take some seconds more and to be several megabytes; **`ALL --workbooks` would become
  slow and large**, since every draw's workbook would carry its history. Both are measured in DEV before anything
  else is installed (section 9), as phase 1's were. No time is promised before the measurement.
- The detail sheets are in the workbook only. There is no CSV of them: the stored lists are the record.

## 5. "Worth inspecting", and the blue columns (the owner's item 7)

### 5.1 The owner's idea, and what stands in its way

His idea (entry 470, item 7): each draw, highlight in blue the most interesting sorts, taken as those whose
top-ranked tracks agree, widening from the first 5 to 10 and 15 as needed.

Two facts shape the design:

1. **The sorts are not independent witnesses.** Main hits, "3 or more main hits", whole-ticket hits, prizes and
   prize rarity are all worked from the same hits of the same track. A track that has simply been lucky stands
   high in several of them at once. Agreement between such lists is built in; it is what luck looks like too.
2. **To put a chance on "this much agreement" needs a simulation** of fair draws replayed against every stored
   ticket (R3's N1). For methods that learn from earlier draws that replay is only a reference, not a
   calibrated chance (R3 17.5.3: the reviewer's counterexample), and it would be the largest new piece of code
   in phase 2. At entry 470 I said the rule would need "a fair-draw reference that keeps the dependencies". On
   working it through, **the yardsticks already in every report do that without simulation:** a share of 0.05
   spread over the tracks of a list holds whatever the dependence between them. Where tracks overlap they are
   on the strict side, which is the safe side. I have not measured by how much; for scale, if 80 overlapping
   tracks behaved as 40 independent ones the line would move by 0.2 in Z.

So I propose three things, each a fixed rule stated in the workbook, none needing simulation.

### 5.2 Blue: the five tests in which a track stands furthest out (Rankings sheet)

1. Take the Z sort of every distinct test of the track table (26 for Powerball, 19 for Oz Lotto).
2. For each, find its **furthest place**: the ranked track with the greatest signed Z without regard to sign,
   whether it is first or last in the list. (MR1 by the key its place already uses; an unresolved order is left
   out and said.)
3. Order the tests by that figure, greatest first; equal figures in the registry's order.
4. Go down the order. Pass over a test if one already chosen is **of the same category and has the same track
   at the same end** (it is the same observation seen through a neighbouring criterion). Stop at five.
   The categories: main-barrel hits (MR7.MAIN, MR16.M2 to M4); the Powerball barrel (MR7.PB); the whole
   ticket (MR17.SUM, MR17.EQ); prizes (MR1 and every MR4 event).
5. Shade those sorts in **five blues, the strongest first.**

**It always shades up to five.** That is deliberate: it is a descriptive order of the tests, as each list is a
descriptive order of the tracks. Its label in the Legends: "FURTHEST OUT THIS DRAW - pointers to where to look.
Among 80 tracks the first is typically near +2.4 by luck alone. It selects nothing."

**Blue and the agreed sorts.** Orange and pink mark the agreed sorts and never change; blue changes each draw.
Where a blue test is an agreed sort, I propose the rank column keeps its orange or pink and the blue goes on
its heading and on the tags column beside it; elsewhere blue fills the rank and the tags columns. (The other
way, blue over orange for that draw, loses the agreed sorts just when they are of most interest.)

### 5.3 The Worth inspecting sheet (and the same lines as a text file)

- **A. Furthest out, by category, both ends.** For each category of 5.2, and for two more of the method table
  (ranking position: MR5, MR5.FROZEN, MR10, MR10.BOTTOM; TOP against WORST: MR11): the furthest place at the
  top end and at the foot. Each line: the sort, the track or method, n, the raw figure and luck's, the signed Z
  with its word (exact, bracket, approximate), the list's yardsticks, and that track's rank in each agreed sort.
  A category with nothing ranked says so.
- **B. Beyond a yardstick.** Every place of any list beyond its list's both-ends yardstick, and every place
  beyond the game's yardstick. **Most draws this section reads "None this draw."** This is the part of item 7
  that can, and usually will, highlight nothing. A place beyond its list's yardstick is also marked in the
  Rankings or Methods sheet by a bold figure in its Z columns.
- **C. Tracks that stand high, or low, in several lists** (the owner's idea, as a description). For each track:
  in how many of the distinct tests it stands in the first 5, the first 10 and the first 15; and likewise the
  last. Listed: up to five tracks with the most first-5 standings and up to five with the most last-5 standings,
  only those standing in at least two. **No chance is attached,** and the words say why: "these lists share the
  same hits, so a lucky track stands high in several; this is a description of where to look, not a count of
  independent signs."
- **D. Rare prizes.** Every Division 1, 2 or 3 won by any track in the history through the draw: the track,
  the draw number, the division. Today: "None."
- Every section states its rule above its lines, and the sheet opens with: "One more look at the same data,
  chosen after the results were known. A descriptive order. It selects nothing."

### 5.4 If a reference by simulation is wanted after all

It can be added later without disturbing any of this: a replay of fair draws against the stored tickets would
give, for each list, how often its first place goes at least as far, and how many lists a track typically stands
high in. Its figures would be labelled "a reference with the forecasts held fixed; not a calibrated chance". I
recommend deciding that only after seeing 5.2 and 5.3 on real reports.

## 6. Charts

Excel's own charts, drawn from cells of the Chart data sheet, each with a title naming the game and the draw the
report runs to, both axes titled with units, and a plain caption beneath: what is shown, the window (the first
and last draw number shown) and n, the rule that chose what is shown, and that it selects nothing. Every
horizontal axis that shows time is the draw number.

| Chart | What | Rule for what is shown |
|---|---|---|
| 1 | Signed Z of every track, as bars in the order of MR7.MAIN.Z, with the list's two yardsticks as lines | all tracks |
| 2 | Running total of main hits above luck against draw number, with a line at nought | the first and the last track of MR7.MAIN.Z, and the other readout of each one's method (up to four lines) |
| 3 | Powerball only: the same for the Powerball barrel | the first and the last track of MR7.PB.Z, and their other readouts |
| 4 | Signed Z of every method's TOP against WORST (MR11.MAIN), as bars | all methods |

- Chart 2's caption says that its lines are the luckiest and the unluckiest of 80, and that a line which
  wanders that far is what the first and last of 80 do. **No band of "expected spread" is drawn** round a line
  chosen for being extreme (the discussion's row 6.3: no unsupported confidence bands).
- Four charts for Powerball and three for Oz Lotto. More are easy to add; I would rather start with few.

## 7. The yardsticks after phase 2

A7's rule does not change: every reference line is worked out from what is in scope. What is in scope grows.

| | Now | After phase 2 |
|---|---|---|
| Tests a track | 23 (Powerball), 16 (Oz Lotto) | 26, 19 (MR16.M2 to M4) |
| Tests a method | none | 10 (Powerball), 5 (Oz Lotto): MR5, MR5.FROZEN, MR10, MR10.BOTTOM and MR11, each barrel |
| Tests in the game (80 tracks, 40 methods) | 1,840 and 1,280 | 2,480 and 1,720 |
| The game's yardstick, both ends | +4.20 and +4.11 | +4.26 and +4.18 |
| A list of 80 tracks | typical first +2.38; one end +3.23; both ends +3.42 | the same |
| A list of 40 methods | - | typical first +2.12; one end +3.02; both ends +3.23 |

The approximate tests are counted with the exact ones: they are looked at, so they count. The yardstick's words
gain one sentence: "N of these tests have approximate figures."

## 8. The checks made for this paper

All are fair-draw arithmetic or simulation; none uses a draw result. The script that made them is beside this
paper: `exchange/Claude_Reporting_Phase_2_Design_Checks_v0_1_20261130.py` (its header says how to run it).

1. **MR16:** R3's reference table reproduced exactly (Powerball 291 draws: any prize k_3 = 16, ratio 2.42, power
   0.04 and 0.25; 3 or more main: 55, 1.51, 0.49 and 0.99; Powerball hit: 28, 1.92, 0.11 and 0.61. Oz Lotto 220
   draws: any prize 13, 2.97, 0.02 and 0.10; 3 or more main: 25, 2.01, 0.08 and 0.52). For 449 Powerball draws:
   3 or more main 79 (1.41 times luck), power 0.75 and 1.00; any prize 22 (2.16), 0.06 and 0.39; Powerball hit
   38 (1.69), 0.24 and 0.88. For 236 Oz Lotto draws: 3 or more main 26 (1.95), 0.10 and 0.59.
2. **MR5's variance formula** agrees with full enumeration on a small case with ties (mean 24, variance 54).
3. **MR5.FROZEN's exact law:** the rank-sum law of 7 from 35 has mean rank 18 and spread 3.4641 (R3 4.3's
   sqrt(12)); its 449th power took 0.9 seconds, and Oz Lotto's 236th power 0.5 seconds.
4. **How good MR5's normal figure is** (forecasts held fixed, a heavy and uneven pattern of ties: groups of 3,
   12 and 20): the true tail is within 3 per cent of the normal tail at Z = 3 with 449 draws (about 0.01 in Z)
   and within 15 per cent with 30 draws (about 0.05 in Z).
5. **MR10's moments formula** agrees with 3 million simulated draws; **its lopsidedness** is as section 2.4
   says, by simulation of 600,000 whole histories: with 449 Powerball draws the chance of a shown Z of 3 or more
   is 1.17 times the normal chance and of -3 or less 0.80 times; with 236 Oz Lotto draws 1.30 and 0.68; with 30
   draws 1.71 and 0.38.
6. **MR11:** the chances of section 2.5 from the exact one-draw law, equal for TOP and WORST as symmetry says.
7. **The stored records hold what is needed:** on an invented tree a forecast line holds `scores` and `ranking`
   for every barrel, and a score line the numbers `drawn`.

What these do not show: how MR5's and MR10's approximate figures behave when a method's ties follow its luck.
That is the reason for the word "approximate", and for MR5.FROZEN.

## 9. The order of work, and installing

Code only after this design is agreed. Then slices, each one commit for the reviewer, with planted faults, the
whole suite, pyflakes and the file-form check, and "coding practices met". No engine file in any of them.

| Slice | What |
|---|---|
| P2-S1 | MR16: M2 to M4 in the registry; the hit-rate table, its CSV, sheet and Legends; the yardstick counts |
| P2-S2 | Reading the stored scores; the method table: MR5, MR5.FROZEN, MR10, MR10.BOTTOM, MR11; its CSV, text sorts, sheet and Legends |
| P2-S3 | The two Draw detail sheets and the block column |
| P2-S4 | Worth inspecting (sheet and text) and the blue columns |
| P2-S5 | The Charts and Chart data sheets |
| P2-S6 | The manual's section 2 and the READMEs |

**Installing, proposed:** neither AI sees a workbook on screen, so after each slice passes the owner may pull
in DEV, run `Run_Reports.bat ALL` (about 3 minutes) and look in Excel before the next slice builds on it. PROD
and QA are installed once, after P2-S6, with the measurement (times and sizes of LAST, ALL and the workbook)
taken in DEV first. Each needs his go as always.

## 10. What needs a decision

Status words as before: OWNER (his choice), BOTH (the owner and the reviewer; a question of the science).

| No | Question | My recommendation | Status |
|---|---|---|---|
| 1 | MR5.FROZEN, an exact companion to MR5 (2.3) | Yes: the only exact test of a whole ranking, and cheap | BOTH |
| 2 | MR10's Z: as R3 defines it with its error stated, or with an adjusted figure beside it (2.4) | As R3 defines it, error stated | BOTH |
| 3 | MR10's descriptive sort by gain a draw above luck, not the raw mean gain (2.4) | Yes | BOTH |
| 4 | The approximate tests counted in the yardsticks (7) | Yes | BOTH |
| 5 | Item 7 without simulation: blue for the five furthest-out tests; yardstick marks apart; "stands high in several lists" as a description with no chance (5) | Yes; decide on a simulation only after seeing it | BOTH |
| 6 | The blue always shades up to five, as a descriptive order (5.2), although entry 470 said the rule should be able to highlight nothing | Yes: section B of the sheet is the part that can show nothing | BOTH |
| 7 | Blue on an agreed sort: orange or pink stays on the rank column, blue on its heading and tags column (5.2) | Yes | OWNER |
| 8 | The text files on by default (2.6) | As the table | OWNER |
| 9 | The four charts (6) | As the table, to begin with | OWNER |
| 10 | A look in DEV after each slice; PROD and QA once at the end (9) | Yes | OWNER |

**For the reviewer in particular, please check:** the exactness claimed for MR16's M events, MR11 and
MR5.FROZEN, and the reason given for MR5's and MR10's approximation (2.1); that MR16 is counted once (2.2); the
measured errors (8); that a share of 0.05 over a list holds under any dependence and so serves item 7 (5.1);
and anything of RAT-74 or R3 that this paper has read wrongly or left out.

END.
