# Reporting phase 2 - design (v0.3, ratified)

Written by the Claude web chat (primary designer and coder), 30 November 2026, at the owner's go for phase 2
(decision log entry 481). **Status: RATIFIED by the project owner as RAT-92 (decision log entry 488), an
addition to the governing reporting design (RAT-74), as the numbers worksheets were (RAT-80).** Agreed by the
reviewer (v0.2 "AGREED", entry 487) and by the owner in each row asked of him (entries 483, 485, 486). This file
is `exchange/Claude_Reporting_Phase_2_Design_v0_3_20261130.md` (`83af9a9`) with this heading alone changed.
Ratification is no install or run go; the code is built in the slices of section 9, each read by the reviewer.

**What changed from v0.2** (`exchange/Claude_Reporting_Phase_2_Design_v0_2_20261130.md`, kept unchanged; v0.1
beside it):

- **The reviewer's four clarifications of entry 487, "not another design-review round",** each marked "(C1)" to
  "(C4)" where it lands: a track tagged "selection unverified" cannot light the blue (5.3); the At a glance
  sheet gives MR1-T no Z and keeps MR1's bracket (4.1); a "typical first" figure is everywhere said to be for
  ideal independent tests, and the chart captions drop it (5.2, 6); the zero-variance case is kept for MR5 as
  for MR10 (2.3).
- **The owner's plain-English descriptions** (entry 486) of the "stands high in several lists" section, the
  blue alarm and the At a glance sheet: section 5.7, the words as the workbook will carry them.
- Section 10's ledger is complete: every row is agreed.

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
- **The workbook gains** an "At a glance" sheet (the owner's short view), a Methods sheet, a Hit rates sheet, two
  Draw detail sheets, a "Worth inspecting" sheet and a Charts sheet. The Rankings sheet gains three tests.
- **The statistics, in one line each** (section 2 gives the reasons, section 8 the checks):
  - MR16 and MR11 have **exact** luck figures.
  - MR5 has an **approximate** luck figure; an **exact** companion, MR5.FROZEN, stands beside it.
  - MR10's luck figure is **approximate**. In the one case tested it was lopsided (section 8); it is shown as R3
    defines it, labelled approximate, and R3's simulation reference stays deferred and is said to be.
- **The colours of the Rankings sheet after phase 2:** yellow, the owner's MR1-T; orange and pink, the agreed
  sorts; **light tan, each report's pointers** (the five tests in which a track stands furthest from luck's
  centre: a guide to where to look, in every report); **blue, a rare alarm** (a track beyond the game's
  yardstick, with another category agreeing: most reports show none).
- **Each of those, and the At a glance sheet, is explained in the workbook in plain English** (section 5.7).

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
| MR5.MAIN, MR5.PB | a method's whole ranking | **approximate** (a normal figure, not calibrated) | numbers the method scored equally share a place (a mid-rank), and how many are tied can depend on earlier draws, so the draws are not repeats of one law |
| MR5.FROZEN.MAIN, MR5.FROZEN.PB | a method's whole ranking | **exact**, on a grid fixed without regard to the outcomes | on the frozen order (ties already broken before the draw by the ratified tie rule) the places of the drawn numbers are a fair draw of places, the same law every draw |
| MR10, MR10.BOTTOM (MAIN, PB) | a method's whole ranking | **approximate** (a normal figure, not calibrated) | as MR5; and the weights are far from evenly spread (place 1 counts five times place 35), so a normal figure fits less well |

R3 17.5A says the same of MR5 and MR10: single-track measures scored with forecast-dependent weights are not
in the exact class, and their Z is `APPROX_UNCALIBRATED`. RAT-74 B5 replaced R3's labels by plain words; here
the words are "exact" and "approximate (a normal figure; not an exact chance)".

**R3 asks for a simulation reference (N1) beside the approximate figures of MR5 and MR10. It is not built:**
RAT-74 A13 left that simulation unscheduled and asked that the limitation be labelled. The Legends will say so.
Section 8 gives illustrations of how far a normal figure was from the truth in the cases tested. **They are
illustrations of those cases, not error bounds** (P2-D03): no general direction or size is claimed.

### 2.2 MR16 - hit rates with exact intervals (a track)

- **Events** (R3): any prize (ANYDIV); each division exactly; at least 2, 3 and 4 main hits (M2, M3, M4); the
  Powerball picked (PB, Powerball only). Fourteen events for Powerball, eleven for Oz Lotto.
- **For each track and event:** k (draws with the event), n, the rate k / n, the fair rate p, the expectation
  n x p, the **Clopper-Pearson 95 per cent interval** for the rate, both tails and the signed Z (exact,
  binomial), **k_3** (the least k that reaches 3 sigma), **the required observed rate k_3 / n**, the **threshold
  ratio** k_3 / (n x p), and the **power** if the true rate were constantly 1.5 times p, and 2 times p. R3's
  words stay with the interval: it is a constant-rate reference interval and claims no coverage for varying,
  selected or adaptive rates; the power figures hold only for those two constant rates (P2-D01).
- **The edges (P2-D01; R3's cases kept):** a track with no scored draw has no figure ("-", "no scored draw").
  With k = 0 the interval's lower bound is nought and the excess sigma is nought; with k = n its upper bound
  is 1. **Where even k = n does not reach 3 sigma, k_3, the required rate, the ratio and the power read "not
  attainable at this n".**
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
  draw's variance worked from that draw's own mid-ranks. **Lower rank is better, so positive Z means the drawn
  numbers stood nearer the top than luck gives** (P2-D07). **Approximate.** The mid-ranks are worked from the
  stored scores with the engine's own grouping of equal scores, in exact halves; ties in the method table are
  decided on exact figures.
- **Beside it: MR5.FROZEN** (the reviewer: "strong support").
  The same question asked of the frozen ranking as stored, in which the tie
  rule has already put tied numbers in an order before the draw. The total of the drawn numbers' places then has
  an exact law (the n-th power of the rank-sum law of 7 from 35, or 47; for the Powerball, of one place from 20).
  Where a method has no ties the two measures are the same number; where it has many, MR5.FROZEN carries the
  tie rule's arbitrary order as extra noise, which is why MR5 itself stays as R3 defined it. **MR5 says it
  best; MR5.FROZEN says it exactly.** It costs under a second a game (section 8).
- **An edge (C4):** a method whose scores are all equal at every scored draw has a mean mid-rank of exactly
  luck's and no variance; MR5's Z is then "-", with the words "no variance: every number was scored equally"
  (R3's `NULL_VARIANCE_ZERO`), as for MR10. MR5.FROZEN always has a variance.
- **How MR5.FROZEN is built (P2-D02):** by the practice phase 1 established for MR7.MAIN's exact total: both
  tails include the observed value; each is summed from its far end, in logarithms, never as one minus
  something; a tail below the reporting limit is shown as a bound; the law is tested against exact fractions,
  far tails included. Section 8's floating-point run shows the cost, not the far-tail accuracy. Its exactness
  holds on a grid fixed without regard to the outcomes, which the method's grid tag reports.

### 2.4 MR10 and MR10.BOTTOM - the same, weighted to the top or the bottom (a method)

- **Definition (R3, unchanged):** each place r has the weight 1 / log2(1 + r); a draw's gain is the total weight
  of the main numbers drawn; MR10.BOTTOM counts places from the bottom instead (r becomes N + 1 - r). The
  Powerball channel is the weight at the Powerball drawn. Z = total (gain - fair expectation) / sqrt(total fair
  variance), each draw's expectation and variance from its own mid-ranks.
- **Approximate; not calibrated** (R3's `APPROX_UNCALIBRATED`). **Positive Z for MR10 means the drawn numbers
  stood nearer the very top than luck gives; positive Z for MR10.BOTTOM means nearer the very bottom, an inverse
  placement** (P2-D07).
- **One illustration, and only that (P2-D03).** A number at place 1 counts 1.0 and one at place 35 counts 0.19,
  so with no ties a draw's gain has a long upper tail. In the one case simulated (a main ranking with no ties,
  the order held fixed) a shown Z of +3.00 was truly about +2.95 with 449 Powerball draws, +2.92 with 236 Oz
  Lotto draws and +2.83 with 30 draws; a shown -3.00 about -3.07, -3.11 and -3.28. Rankings with ties, ties that
  follow a method's luck, and the Powerball channel were not simulated; **no direction or size of error is
  claimed for them, nor that the order of the list is unaffected.**
- **Agreed (the reviewer, entry 484; the owner, entry 486):** Z as R3 defines it, labelled approximate; no
  adjusted figure; no further simulation now. The Legends give the illustration as an illustration.
- **Agreed with the reviewer:** R3's descriptive sort is "the mean gain, descending". With mid-ranks the
  fair expectation of the gain itself depends on how many numbers a method ties (all tied: 1.65 a draw; none
  tied: 2.03, for Powerball), so the raw mean gain would rank methods by their ties. The descriptive sort
  is therefore by **gain a draw above luck**, as MR7.MAIN.RATE is. (MR5 needs no such change: luck's mean rank is 18
  whatever the ties.)
- **An edge:** a method whose scores are all equal at every scored draw has no variance; its Z is "-", with
  the words "no variance: every number was scored equally" (R3's `NULL_VARIANCE_ZERO`).

### 2.5 MR11 - TOP against WORST (a method's pair)

- **Definition (R3, unchanged):** at each scored draw D = TOP's main hits less WORST's. Count the draws TOP won
  (D above 0) and those WORST won; ties are left out. Under fair draws neither is likelier (37.2 per cent each
  for Powerball, 35.4 for Oz Lotto; the rest ties), so the count of TOP's wins among the untied draws is
  binomial with a half: **an exact sign test.** MR11.PB: the same for the Powerball (one draw in ten is untied).
- **On paired scored draws only (P2-D04):** a draw counts when both readouts are scored at it. Under the
  living system a score line always holds both, and the reporting part checks that. The method's scored
  draws, missing targets and grid tag are those of that paired set. **A method with no paired scored draw has
  no figure ("-", unranked). A method whose paired draws are all ties has Z = 0, with both sigmas nought, and
  is ranked** (R3's edge case).
- **Shown:** TOP's wins, WORST's wins, ties, the mean of D, both tails, the signed Z. Positive: the method's
  favoured numbers beat its least favoured more often than luck gives. Negative: the reverse, an inverse signal.
  R3's separate list of "inverse-signal candidates" is the foot of the one signed list (as RAT-74 B5 did for
  every other measure).
- **It is each method's built-in control:** the same model, the same draws, its two ends against each other.
- **A check the code makes:** TOP and WORST share no number at any scored draw. Under the living system they
  cannot (both are read from the two ends of one ranking of many more numbers than the two tickets hold); if
  the records ever showed otherwise the reporting part would refuse and say so.
- **Not now (the reviewer agrees):** an exact figure for the total of D (TOP's total hits less WORST's).

### 2.6 The sorts, and which have a text file by default

Every sort is always ranked; the settings file only chooses which have a text file (A9).

| Table | Sort | Ordered by | Text file by default (the owner's choice, entry 486) |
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

**The ranking rules of phase 2, stated in full (P2-D07).** Competition ranks; a shared rank only for a true tie
on the sort's keys; a method or track for which a sort is undefined is listed last, unranked (A6).

| Sort | First key (greatest first unless said) | Second key (greatest first) |
|---|---|---|
| MR16.M2.Z, .M3.Z, .M4.Z | signed Z | draws with the event, less luck's expectation |
| Hit rates, by lower bound (within an event) | the interval's lower bound | signed Z |
| MR5.MAIN.RAW, MR5.PB.RAW | mean mid-rank, **least first** | - |
| MR5.MAIN.Z, MR5.PB.Z | signed Z (positive: nearer the top) | total expected rank less total observed rank |
| MR5.FROZEN.MAIN.Z, MR5.FROZEN.PB.Z | signed Z (positive: nearer the top) | total expected place less total observed place |
| MR10 and MR10.BOTTOM, .RATE | gain a draw above luck | - |
| MR10 and MR10.BOTTOM, .Z | signed Z | total gain above luck |
| MR11.MAIN.RAW | mean of D | - |
| MR11.MAIN.Z, MR11.PB.Z | signed Z (positive: TOP beat WORST) | TOP's wins less WORST's wins |

These amend A6 for the phase 2 measures only. For the approximate measures a true tie is two methods whose
keys are the same numbers, each worked in one fixed order of summation so that equal inputs give equal results.

**Standing in the first or last k of a list (used in section 5).** A track stands in the first k of a sort only
if it is ranked, its signed Z is above nought, and it and every track that shares its rank fit within the first
k places; in the last k likewise, with its Z below nought, counted among the ranked tracks from the foot. **A
tie group that straddles the k-th place stands in for no one,** so the order in which tied tracks are listed
can never make an agreement (P2-D07).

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
| At a glance | the owner's short view of the Rankings (section 4.1); the first sheet | new |
| Rankings | the track table, as now, with MR16.M2 to M4 and the tan and blue of section 5 | changed |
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

### 4.1 "At a glance": the owner's short view (entry 483)

- **One workbook, not a second file:** the first sheet, every track, in the Rankings sheet's opening order, as
  an Excel table with filters. Built from the same shared column definitions; no value of its own.
- **Columns:** line, readout, scored; main hits and luck's expectation; Powerball hits and luck's expectation
  (Powerball); prizes and luck's expectation; divisions; the wins of each division (MR0.W1 to W9, or W7); the
  best division; **MR1-T's rank (yellow); each agreed sort's rank (orange; MR17.EQ.Z pink in Powerball); each
  pointer sort's rank (light tan); any blue sort's rank** - each rank with its signed Z beside it. A sort that
  is both agreed and a pointer appears once.
- **No new figure (C2).** MR1-T is a preference score and has no Z: its rank stands beside its own value.
  MR1's Z is shown as the Rankings sheet holds it, with both ends of its bracket and its tags, so a bracket is
  never shown as one definite figure.
- **Under the table, once:** the game, the draw the report runs to, the tree, the tracks and the tracks with
  scores (they are the same on every row).
- **Why each column is there:** a note on each heading (it shows when the pointer rests on the heading) and a
  key under the rows, from the Legends' definitions. Three kinds of reason: the owner's own MR1-T; an agreed
  sort ("independent initial choices, followed by agreement through discussion"); a pointer or a blue of this
  report, with the track, its Z and the list's yardsticks. The key carries the Worth inspecting
  sheet's words: pointers, not findings; it selects nothing.

### 4.2 The other new sheets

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

## 5. "Worth inspecting", the tan pointers and the blue alarm (the owner's item 7)

### 5.1 The owner's idea, and what was decided

His idea (entry 470, item 7): each draw, highlight in blue the most interesting sorts, taken as those whose
top-ranked tracks agree, widening from the first 5 to 10 and 15 as needed.

Two facts shape the design:

1. **The sorts are not independent witnesses.** Main hits, "3 or more main hits", whole-ticket hits, prizes and
   prize rarity are all worked from the same hits of the same track. A track with unusually many hits stands
   high in several of them at once. Agreement between such lists is largely built in. Under fair draws only the
   two barrels of Powerball are independent of each other.
2. **No chance can be put on "this much agreement" without a simulation** of fair draws replayed against every
   stored ticket (R3's N1), which is unscheduled, and which for methods that learn from earlier draws is a
   reference only. The yardsticks hold under any dependence between valid tests, but they are a reference for
   how far a place stands out, **not for agreement** (the reviewer, P2-D06).

**Decided by the owner (entry 485), on the reviewer's suggestion:** three separate things, each a fixed rule
stated in the workbook, none claiming a chance of agreement.

| Mark | What it means | How often |
|---|---|---|
| **Light tan** | a pointer: one of the five tests in which a track stands furthest from luck's centre in this report | every report |
| **Blue** | an alarm: a track beyond the game's yardstick in one test, with a test of another category agreeing | rarely; most reports none |
| the Worth inspecting sheet | the lines behind both, and the owner's "stands high in several lists" at 5, 10 and 15 | every report |

### 5.2 Light tan: the pointers

**What "furthest out" means.** Every test (main hits against luck, say) gives each of the 80 tracks a signed
Z: how far its total stands from what luck gives over its own scored draws, above or below. In that test's
list one track stands furthest from nought, at the top or at the foot: that is the test's **furthest place**.
The pointers are the five tests whose furthest place is furthest of all. They answer "in which lists does
some track stand unusually far from the pack, as things stand at this draw?" - a guide to which columns to
sort by first. They are cumulative, like every figure in the report: "this report" means the history through
its draw, not that draw's result alone.

The rule:

1. Take the Z sort of every distinct test of the track table (26 for Powerball, 19 for Oz Lotto).
2. For each, its furthest place: the ranked track with the greatest signed Z without regard to sign, first or
   last in the list. MR1 by the key its place already uses; an unresolved order is left out and said.
3. Order the tests by that figure, greatest first; equal figures in the registry's order.
4. Go down the order. Pass over a test if one already chosen is of the same category and has the same track at
   the same end (the same observation seen through a neighbouring criterion). Stop at five.
   The categories: main-barrel hits (MR7.MAIN, MR16.M2 to M4); the Powerball barrel (MR7.PB); the whole
   ticket (MR17.SUM, MR17.EQ); prizes (MR1 and every MR4 event).
5. Shade those five sorts **light tan** (one shade; their order is given on the At a glance and Worth
   inspecting sheets).

Its label: "POINTERS - where a track stands furthest from luck's centre in this report. For scale: among 80
ideal independent tests the first is typically near +2.4; these tracks are not independent, so that is an
illustration, not an estimate for them. A descriptive order of the tests. It selects nothing." (C3: the
illustrative figure is given for ideal independent tests wherever it appears, as RAT-74 A7 has it.)

A pointer may be any ranked track, a "selection unverified" one included: it is a description.

### 5.3 Blue: the alarm (the reviewer's rule; cut-offs agreed, entry 487)

Blue is shown only when **all** of these hold for one track at one end (top or foot):

1. **A valid crossing:** in the Z sort of some test of the track table, the track's signed Z is beyond the
   game's both-ends yardstick in that direction (+4.26 or -4.26 for Powerball after phase 2), by an **exact**
   figure; for MR1 by its **conservative bound** (the whole bracket beyond the line), never by a provisional
   key. Every test of the track table is exact or bracketed, so no approximate figure can light the blue.
   **The track's grid tag must be "grid as declared" (C1):** a track tagged "selection unverified" has figures
   that are shown but not calibrated (A3), so it cannot supply the crossing. It stays in the pointers and in
   every descriptive section. No direction is claimed from a bracket whose order is unresolved.
2. **Agreement of another category:** the same track stands in the **first 5** (for the top; the last 5 for the
   foot) of the Z sort of at least one test of a **different category**, by section 2.6's rule for standing
   (same sign; a tie group that straddles the fifth place stands in for no one).

Then the crossing sort and the agreeing sorts are shaded blue: the crossing sorts first, then the agreeing
sorts by the size of the track's Z in each, **up to five. If no track meets both conditions, nothing is blue.**

- **What blue is and is not:** an extremity reference (the crossing) plus a descriptive agreement. **It is not
  a calibrated chance of agreement.** In Oz Lotto, which has one barrel, the categories that can agree share the
  same hits, so the crossing carries the weight. The game's yardstick is the strictest line the reports state,
  and the reports look back over a history at every draw: the Legends keep those words beside the blue.
- **Widening to 10 and 15** (the owner's idea) is shown on the Worth inspecting sheet as description. It does not
  light the blue.

### 5.4 Which colour a column shows

Orange and pink mark the agreed sorts and never change; tan and blue change with each report. On a sort that is
not an agreed sort, tan or blue fills its rank column and the tags column beside it. **On an agreed sort the
rank column keeps its orange or pink, and the tan or blue goes on its heading and its tags column.** A sort
that is both a pointer and blue shows blue.

### 5.5 The Worth inspecting sheet (and the same lines as a text file)

- **A. The pointers,** in order: the sort, the track, the end, n, the raw figure and luck's, the signed Z with
  its word (exact, bracket), the list's yardsticks (with the illustrative first of that many ideal independent
  tests, said to be so), the track's grid tag, and that track's rank in each agreed sort.
- **B. Furthest places of the method table,** by category (ranking position: MR5, MR5.FROZEN, MR10,
  MR10.BOTTOM; TOP against WORST: MR11), top and foot, with each figure's word. No colour.
- **C. Beyond a yardstick (P2-D05).** Every place of any list, of either table, beyond its list's both-ends
  yardstick, and every place beyond the game's. Three kinds are kept apart: **exact** figures; **MR1**, counted
  only where its conservative bound is beyond the line (a bracket that merely reaches the line is listed as
  "bracket reaches the line", not as a crossing); and **approximate** figures (MR5, MR10, MR10.BOTTOM), under
  the heading "approximate figures beyond a line: a description, not a crossing". A place of a track or
  method tagged "selection unverified" is listed under "selection unverified: a description" (C1). The counts
  in scope and the
  words on a look back over history stay with them. **Most reports this section reads "None in this report."**
- **D. The blue,** if any: the track, the end, the crossing and the agreeing sorts, with their figures; or
  "No blue in this report."
- **E. Tracks that stand high, or low, in several lists** (the owner's idea, as a description). For each track:
  in how many of the distinct tests it stands in the first 5, the first 10 and the first 15, and likewise the
  last, by section 2.6's rule for standing. Listed: up to five tracks with the most first-5 standings and up to
  five with the most last-5 standings, only those standing in at least two. **No chance is attached,** and the
  words say why: "these lists share the same hits, so a track with many hits stands high in several; this is a
  description of where to look, not a count of independent signs."
- **F. Rare prizes.** Every Division 1, 2 or 3 won by any track in the history through the draw: the track,
  the draw number, the division. Today: "None."
- Every section states its rule above its lines, and the sheet opens with: "One more look at the same data,
  chosen after the results were known. A descriptive order. It selects nothing."

### 5.6 If a reference for agreement is wanted later

A replay of fair draws against the stored tickets (R3's N1) could give one, labelled "a reference with the
forecasts held fixed; not a calibrated chance". It would not disturb anything here. Not proposed now.

### 5.7 The plain-English descriptions the workbook carries (the owner, entry 486)

The owner asked for "a good description in plain english about what is being shown" for his agreement idea,
the blue alarm and the At a glance sheet. These are the words. Counts and yardsticks in them are filled in from
the report (80 tracks and 4.3 are today's Powerball figures). The owner may change any wording at any time; a
change of words that changes no rule needs no new design review.

**A. Above "Tracks that stand high, or low, in several lists" (Worth inspecting, section E):**

> **What this shows.** Every test has its own list of the tracks, best first. This table counts, for each
> track, in how many of those lists it stands near the top: among the first 5, the first 10 and the first 15.
> The right-hand columns count the same at the foot of the lists. A track with a high count is one that many
> of the measures agree about.
>
> **How to read it.** Start with the "first 5" column. If few tracks appear there, look at 10 and 15, which
> widen the net. Then sort the Rankings sheet by the lists that track stands high in.
>
> **What it does not show.** The lists are not independent. Most are worked from the same hits, so a track
> with many hits stands high in several lists at once. A high count is a place to look, not several separate
> signs, and no chance is attached to it. Tracks that share a place across the cut-off are not counted, so a
> large tie cannot swell a count.

**B. The blue alarm (Legends; Worth inspecting, section D; the key of At a glance):**

> **What blue means.** Blue appears only when one track has done two things at once in this report. First, in
> one test it stands beyond the game's yardstick, the strictest line in these reports (about 4.3 for
> Powerball), on a figure that is exact or safely bounded and on draws fixed in advance. Second, the same
> track also stands in the first five, or the last five, of a list from a different kind of measure. The blue
> columns are the tests involved.
>
> **Most reports have no blue.** That is what luck gives, and it is expected.
>
> **What blue is not.** It is not a finding, and it is not the chance that a method works. These reports look
> back over the same history at every draw, and the methods were designed with that history in view. The
> second condition is a description, because the measures share the same hits. Blue says: look here first,
> and look carefully.

**C. At the top of the At a glance sheet (the full key is under the rows):**

> **What this sheet is.** The short view of the Rankings sheet: every track (each method's TOP ticket and its
> WORST ticket), one row each, with only the columns most worth a first look. Nothing here is worked out
> afresh; every figure is copied from the Rankings sheet.
>
> **The columns.** Who the track is; how many draws it has been scored on; its raw results (hits and what luck
> gives, prizes, wins by division); then a few ranks, each with its Z beside it. Rank 1 is first in that
> list. Z says how far the track stands from luck: 0 is exactly what luck gives. For scale, among 80 ideal
> independent tests the first is typically near +2.4; these tracks are not independent, so that is an
> illustration only.
>
> **The colours.** Yellow: your own top-division score (it has no Z). Orange and pink: the agreed sorts, the
> same in every report. Light tan: this report's pointers, the lists in which some track stands furthest out;
> they change from report to report. Blue: the rare alarm.
>
> **How to use it.** Sort by any rank column with its drop-down. For everything else, go to the Rankings
> sheet. It is a descriptive order. It selects nothing.

## 6. Charts

Excel's own charts, drawn from cells of the Chart data sheet, each with a title naming the game and the draw the
report runs to, both axes titled with units, and a plain caption beneath: what is shown, the window (the first
and last draw number shown) and n, the rule that chose what is shown, and that it selects nothing. Every
horizontal axis that shows time is the draw number.

| Chart | What | Rule for what is shown |
|---|---|---|
| 1 | Signed Z of every track, as bars in the order of MR7.MAIN.Z, with the list's two yardsticks as lines | all tracks |
| 2 | Running total of main hits above luck against draw number, at each track's own scored draws, with a line at nought | the tracks with the highest and the lowest signed Z in MR7.MAIN.Z at the report's draw, and the other readout of each one's method (up to four lines) |
| 3 | Powerball only: the same for the Powerball barrel | the tracks with the highest and the lowest signed Z in MR7.PB.Z, and their other readouts |
| 4 | Signed Z of every method's TOP against WORST (MR11.MAIN), as bars | all methods |

- **The captions of charts 2 and 3 (P2-D08; C3):** "the tracks with the highest and the lowest signed Z at the
  report's draw, chosen after the results were known; no cause is established." Each line is drawn at the
  track's own scored draws; nothing is filled in between. **No band of "expected spread" is drawn** round a line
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
| A list of 80 tracks | typical first of 80 ideal independent tests +2.38; one end +3.23; both ends +3.42 | the same |
| A list of 40 methods | - | typical first of 40 ideal independent tests +2.12; one end +3.02; both ends +3.23 |

The approximate tests are counted with the exact ones: they are looked at, so they count (agreed). The counts
are always the actual ones in scope. **What a yardstick can and cannot do (P2-D05):** a share of 0.05 spread
over the tests holds whatever the dependence between them, **for tests whose own figures are valid** (exact, or
a conservative bound). It cannot make an approximate Z into a chance: a place beyond a line by an approximate
figure is a description. The yardstick's words gain: "N of these tests have approximate figures; a line crossed
by one of them is a description." The standing words on a look back over history, repeated at every draw, stay.

## 8. The checks made for this paper

All are fair-draw arithmetic or simulation; none uses a draw result. **Items 4 and 5 are illustrations of the
cases tested, not error bounds (P2-D03).** The reviewer recalculated selected arithmetic and did not rerun the
simulations. The script that made them is beside this
paper: `exchange/Claude_Reporting_Phase_2_Design_Checks_v0_1_20261130.py` (its header says how to run it).

1. **MR16:** R3's reference table reproduced exactly (Powerball 291 draws: any prize k_3 = 16, ratio 2.42, power
   0.04 and 0.25; 3 or more main: 55, 1.51, 0.49 and 0.99; Powerball hit: 28, 1.92, 0.11 and 0.61. Oz Lotto 220
   draws: any prize 13, 2.97, 0.02 and 0.10; 3 or more main: 25, 2.01, 0.08 and 0.52). For 449 Powerball draws:
   3 or more main 79 (1.41 times luck), power 0.75 and 1.00; any prize 22 (2.16), 0.06 and 0.39; Powerball hit
   38 (1.69), 0.24 and 0.88. For 236 Oz Lotto draws: 3 or more main 26 (1.95), 0.10 and 0.59.
2. **MR5's variance formula** agrees with full enumeration on a small case with ties (mean 24, variance 54).
3. **MR5.FROZEN's exact law:** the rank-sum law of 7 from 35 has mean rank 18 and spread 3.4641 (R3 4.3's
   sqrt(12)); its 449th power took 0.9 seconds, and Oz Lotto's 236th power 0.5 seconds.
4. **MR5's normal figure in one case** (forecasts held fixed; one uneven pattern of ties: groups of 3, 12 and
   20): the true tail was within 3 per cent of the normal tail at Z = 3 with 449 draws (about 0.01 in Z) and
   within 15 per cent with 30 draws (about 0.05 in Z).
5. **MR10's moments formula** agrees with 3 million simulated draws. **MR10's normal figure in one case** (the
   main channel, a ranking with no ties, the order held fixed; 600,000 simulated histories): with 449 Powerball
   draws the chance of a shown Z of 3 or more was 1.17 times the normal chance and of -3 or less 0.80 times;
   with 236 Oz Lotto draws 1.30 and 0.68; with 30 draws 1.71 and 0.38. Not simulated: rankings with ties, ties
   that follow a method's luck, the Powerball channel.
6. **MR11:** the chances of section 2.5 from the exact one-draw law, equal for TOP and WORST as symmetry says.
7. **The stored records hold what is needed:** on an invented tree a forecast line holds `scores` and `ranking`
   for every barrel, and a score line the numbers `drawn`.

What these do not show: how MR5's and MR10's approximate figures behave in general, and above all when a
method's ties follow its luck. That is the reason for the words "approximate, not calibrated", and for
MR5.FROZEN.

## 9. The order of work, and installing

Code only after this design is agreed. Then slices, each one commit for the reviewer, with planted faults, the
whole suite, pyflakes and the file-form check, and "coding practices met". No engine file in any of them.

| Slice | What |
|---|---|
| P2-S1 | MR16: M2 to M4 in the registry; the hit-rate table, its CSV, sheet and Legends; the yardstick counts |
| P2-S2 | Reading the stored scores; the method table: MR5, MR5.FROZEN, MR10, MR10.BOTTOM, MR11; its CSV, text sorts, sheet and Legends |
| P2-S3 | The two Draw detail sheets and the block column |
| P2-S4 | Worth inspecting (sheet and text), the tan pointers, the blue alarm, and the At a glance sheet |
| P2-S5 | The Charts and Chart data sheets |
| P2-S6 | The manual's section 2 and the READMEs |

**Installing (the reviewer's reading of row 10, accepted):** neither AI sees a workbook on screen, so a look
in Excel in DEV after a slice passes is useful, and it is optional: the latest draw's workbook is usually
enough while the slices are being written. The full regeneration (`Run_Reports.bat ALL`) and the measurement
(times and sizes of LAST, ALL and the workbook) are done once, in DEV, when phase 2 is complete; then PROD and
QA are installed once. Each needs the owner's go as always.

## 10. The ledger: every row agreed

| No | Point | Agreed by |
|---|---|---|
| 1 | MR5.FROZEN beside MR5, built by the established tail practice (2.3) | the reviewer (484, 487: "strong support"); the owner (486) |
| 2 | MR10's Z as R3 defines it; no adjusted figure; the tested case an illustration only (2.4) | the reviewer (484); the owner (486) |
| 3 | MR10's descriptive sort by gain a draw above luck (2.4) | the reviewer (484); the owner (486) |
| 4 | Approximate tests counted in the yardsticks; a line crossed by one is a description (7) | the reviewer (484); the owner (486) |
| 5 | Blue by the reviewer's rule; pointers in light tan; "stands high in several lists" as a description (5) | the owner (485); the reviewer (487) |
| 6 | The blue's cut-offs, with "grid as declared" required of the crossing (5.3, 2.6) | the reviewer (487) |
| 7 | On an agreed sort the orange or pink stays on the rank column; tan or blue on its heading and tags column (5.4) | the owner (486); the reviewer supports |
| 8 | The text files on by default (2.6) | the owner (486); the reviewer supports |
| 9 | The four charts, with their captions (6) | the owner (486); the reviewer supports |
| 10 | A look in DEV optional; ALL and the measurement once at the end (9) | the reviewer (484, 487); the owner (486) |
| 11 | The At a glance sheet (4.1) | the owner (483); the reviewer (487: "strong support") |
| 12 | P2-D01 to P2-D08 | the reviewer: "all CLOSED" (487) |
| 13 | The reviewer's four clarifications C1 to C4 | taken in here; "not another design-review round" |
| 14 | The plain-English descriptions (5.7) | asked by the owner (486); the words are his to change |

**The reviewer (entry 487):** "Recommend owner ratification and implementation on the owner's authority."

END.
