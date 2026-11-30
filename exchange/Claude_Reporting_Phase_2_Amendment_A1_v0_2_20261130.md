# Reporting phase 2 - amendment A1: a simpler end to phase 2 (v0.2, for ratification)

Written by the Claude web chat (primary designer and coder), 30 November 2026. **Status: the three-way consensus
of decision log entry 496, written down for the owner's ratification as an amendment of RAT-92
(`doc/Predictive_Randomness_Reporting_Phase_2_Addition_v0_3.md`). It is not another design round: everything in
it is agreed (the owner, entry 495; the reviewer, entry 496).** Nothing here is built yet. On ratification it
is installed in `doc/` beside RAT-92, and RAT-92 is read with it. Ratification is no install or run go.

**What changed from v0.1** (`6f02c3a`, kept unchanged beside this file): the reviewer's one editorial
correction (entry 498). Section 6C's general sentence on what a positive and a negative figure would mean is
replaced by the reviewer's wording, which sends the reader to each measure's definition (section 2.5): the
general sentence did not hold for MR10.BOTTOM or MR11. Nothing else is changed.

What it rests on: Claude's reply to the three proposals (`03c02cc`;
`exchange/Claude_Reply_To_The_Three_Proposals_Phase_2_Simplification_v0_1_20261130.md`), decisions D1 to D5,
and the reviewer's clarifications S4-C01 to S4-C03 and its conditions on D5 and stage 9 (entry 496).

## 0. In short

- **One fixed rule shades each Z of the Methods, Rankings and At a glance sheets** by how far it stands from
  luck: pale tan from 2, tan from 2.5, deep tan and bold from 3. **Blue and bold** marks a valid crossing of the
  game's yardstick, and nothing else. Approximate figures are in italics and are never blue. Nothing is forced:
  a sheet where nothing stands out has no shading.
- **Under each of those tables,** a few plain lines: the key, the shaded figures seen beside a reference count
  for scale, and each bold or blue figure in words.
- **The At a glance sheet keeps fixed columns** and gains two counts a track.
- **P2-S3's Draw detail gains a running total of hits above luck** for each track, so that any track can be
  charted in Excel.
- **Postponed, kept as optional on the roadmap:** the charts (P2-S5), the Worth inspecting sheet and its text
  file, the five tan pointers, blue's second condition, and the counts of standing in the first 5, 10 and 15.
- **Unchanged:** the measures, their statistics, the tables, the files, the yardsticks (RAT-92 sections 1 to 3,
  4.2 and 7), and the rule that no engine file changes.

## 1. What this replaces in RAT-92

| RAT-92 | Now |
|---|---|
| 0, the colours and the descriptions | read with sections 2 and 6 below |
| 4, the table of sheets | the rows "Worth inspecting", "Charts" and "Chart data" are postponed; "Rankings" and "Methods" gain the shading of section 2; "Draw detail" gains the columns of section 4 |
| 4.1, At a glance | replaced by section 3 |
| 5.1 to 5.6, Worth inspecting, tan, blue | replaced by section 2; what is not carried over is postponed (section 5) |
| 5.7, the plain-English words | replaced by section 6 |
| 6, the charts | postponed (section 5) |
| 9, the slices | as section 7 |
| 10, the ledger | continued by section 8 |

## 2. The shading of a Z

### 2.1 Which figures are shaded

Every defined signed Z of a tested measure, wherever the three sheets show one:

- **the Methods sheet:** MR5, MR5.FROZEN, MR10, MR10.BOTTOM and MR11, each barrel, each method;
- **the Rankings sheet:** every tested measure of the track table, each track (MR1, MR4, MR7, MR16, MR17);
- **the At a glance sheet:** the Z beside each rank it shows (section 3).

A figure whose Z is shown in two cells (its lower and upper bound) is **one figure**: both cells take its one
shade, and it is counted once (S4-C03). An alias of a measure (MR4.C.1 as MR16.PD1, say) is the same figure,
counted once. Sorts, ranks and their tags are not shaded: one test has one figure, however many sorts order it.

**Not shaded:** an undefined Z ("-"); an approximate figure of a method tagged LOW_N (fewer than 30 scored
draws), which is not to be trusted even as a description (S4-C01).

### 2.2 The rule

The figure's **magnitude** is how far it stands from nought, taken conservatively (S4-C03): for an exact figure,
its absolute value; for a bracket or a bound, the end nearer nought; for an interval that straddles nought,
nought (it has no established direction). Every comparison is made on the unrounded figure, never on the shown
one (S4-C02).

| Magnitude | Shown as |
|---|---|
| less than 2 | plain |
| 2 or more, less than 2.5 | pale tan |
| 2.5 or more, less than 3 | tan |
| 3 or more | deep tan and **bold** |
| a valid crossing (2.3) | **blue and bold**, in place of the tan |

The approximate figures (MR5, MR10, MR10.BOTTOM) are in *italics*, whatever their shade. The sign is in the
cell; one colour serves both directions, because a positive figure does not mean the same in every column
(section 2.5).

### 2.3 Blue: the valid crossing

A figure is blue when **all** of these hold (D2; S4-C02):

1. **its law is exact:** an exact figure (MR4, MR7, MR16, MR17, MR5.FROZEN, MR11), a valid
   conservative bound of an exact law (a tail below the reporting limit, MR5.FROZEN's included), or MR1's
   bracket;
2. **the whole of it is beyond the game's both-ends yardstick, in one direction:** for an exact figure the figure
   itself; for a bound or a bracket the whole interval, never its provisional key;
3. **its track, or its method, is tagged "grid as declared".**

Never blue: an approximate figure, however large (it stops at deep tan and bold); a figure of a track or method
tagged "selection unverified" (it is shaded, as a description); an undefined figure. Blue needs no agreement of
another measure: the eye sees agreement as several shaded figures in one row, and At a glance counts them
(section 3).

### 2.4 The lines under each table

Below the Methods table, and below the Rankings and At a glance tables for the track table, from the same
figures:

1. **The key** (fixed words): the rule of 2.2 and 2.3, and that italics mark approximate figures.
2. **This report, against a reference for scale:** the figures eligible for shading (2.1), and of them how many
   are shaded, tan or stronger, bold, and blue; beside each, the count an ideal standard-normal figure would give
   for that many eligible figures (about 1 in 22 at 2, 1 in 81 at 2.5, 1 in 370 at 3). **That reference is an
   illustration for scale, not a calibrated expectation** for this collection of exact discrete, approximate and
   selection-unverified figures, which depend on one another (S4-C01). No chance is put on a count.
3. **The bold and blue figures, strongest first** (up to ten, then "and n more"), one line each: the track or
   method; the measure in plain words; which way it points (2.5); its Z; whether it is exact, a bound, a bracket
   or approximate; its scored draws; and, for scale, its list's yardstick and the game's.
4. **What a shaded figure might mean** (fixed words; section 6).

### 2.5 Which way a figure points, in words

The words follow each measure's own direction, from the definitions already in the reports (S4-C03):

| Measure | Positive | Negative |
|---|---|---|
| MR7, MR16, MR17, MR4 (a track) | more hits, or prizes, than luck gives | fewer |
| MR1 (a track) | rarer prizes than luck gives | commoner |
| MR5, MR5.FROZEN (a method) | the numbers drawn stood nearer the top of its ranking | nearer the foot |
| MR10 (a method) | the numbers drawn stood nearer the very top | further from it |
| MR10.BOTTOM (a method) | the numbers drawn stood nearer the very foot: **an inverse placement** | further from the foot |
| MR11 (a method) | its TOP ticket won more of the paired draws than its WORST ticket | its WORST ticket won more |

## 3. The At a glance sheet

The first sheet of the workbook: every track, one row each, in the Rankings sheet's opening order, as an Excel
table with filters, from the same shared column definitions; no value of its own (RAT-92 4.1's C2 stands).

**Its columns, fixed** (the same in every report): line, readout, scored; main hits and luck's expectation;
Powerball hits and luck's expectation (Powerball); prizes and luck's expectation; the wins of each division; the
best division; MR1-T's rank (yellow; it has no Z); each agreed sort's rank (orange; MR17.EQ.Z pink in Powerball)
with its signed Z beside it (MR1's with both ends of its bracket); and two counts:

- **tests at +2 or beyond, tests at -2 or beyond:** of the track's distinct tests of the track table, how many
  stand at that magnitude in that direction, by the rule of 2.2 (each test once; a bounded figure by its
  conservative end; an interval straddling nought in neither).

The Z cells are shaded by the rule of section 2. Under the table, once: the game, the draw, the tree, the tracks
and the tracks with scores, and the lines of 2.4, **which concern the whole track table** behind the sheet, not
only the columns shown (S4-C03). No notes on headings.

## 4. The Draw detail's running totals (D5)

P2-S3 as RAT-92 4.2 has it, with two more columns on the Draw detail sheet of tracks:

- **main hits above luck, so far:** the track's total main hits less luck's expectation, over its own scored
  draws up to and including the row's draw;
- **Powerball hits above luck, so far** (Powerball): the same for the Powerball barrel, apart from the main.

Each is worked at the track's own scored draws alone, in draw-number order; a draw at which the track was not
scored has no row and nothing is filled in for it. Filtering one track and inserting a line chart in Excel shows
whether its excess grew steadily or came in one streak. The Legends say how.

## 5. Postponed, kept as optional work

On the roadmap (stage 1's list, entry 496), taken up only if the owner asks after he has used the simpler scheme:

- the charts drawn by the program (RAT-92 section 6; P2-S5) and the Chart data sheet;
- the Worth inspecting sheet and its text file (RAT-92 5.5);
- the five tan pointer sorts (5.2) and the precedence of colours (5.4);
- blue's second condition, another category agreeing (5.3);
- the counts of standing in the first and last 5, 10 and 15 (5.5 E);
- a reference for agreement from fair draws replayed against the stored tickets (5.6).

## 6. The plain-English words the workbook carries

These replace RAT-92 5.7. Counts are filled in from the report; the owner may change any wording at any time.

**A. The key, under each shaded table:**

> **What the shading means.** Each Z says how far a figure stands from what luck gives: 0 is exactly luck.
> Pale tan: 2 or more from nought, either way. Tan: 2.5 or more. Deep tan and bold: 3 or more. Blue and bold:
> beyond the game's yardstick (about 4.3 for Powerball), the strictest line in these reports, on an exact or
> safely bounded figure of a method or track whose draws were fixed in advance. *Italics* mark an approximate
> figure (MR5, MR10, MR10.BOTTOM): a description, never blue.

**B. Under the counts:**

> **How busy should this be?** Even if every method were pure luck, some figures would be shaded: the reference
> beside each count is what that many ideal, independent figures would give, for scale. These figures are not
> independent (a method's measures are views of one ranking; a track's are worked from the same hits), so the
> count seen can swing well away from the reference without meaning anything. No chance is put on a count.

**C. What a shaded figure might mean:**

> Most shaded figures are luck. The direction of a shaded figure depends on the measure concerned. If the relationship
> were genuine, it might reveal predictive or inverse-predictive information. Read the figure according to its measure's
> definition. Before reading anything into one, ask: is it exact? Does the method's other barrel, or its TOP against
> WORST, point the same way? On the Draw detail sheet, did it build steadily or come in one streak? These reports look
> back over the same history at every draw, and the methods were designed with that history in view: a shade is a place
> to look, not a finding.

**D. At the top of the At a glance sheet:**

> **What this sheet is.** The short view of the Rankings sheet: every track (each method's TOP ticket and its
> WORST ticket), one row each, with the columns most worth a first look; every figure is copied from the Rankings
> sheet. Rank 1 is first in that list. Yellow is your own top-division score (it has no Z); orange and pink are
> the agreed sorts. The shading of the Z columns is explained under the table. The two counts say in how many of
> the track's tests it stands 2 or more from luck, above and below, out of all its tests, not only those shown.
> Sort by any column with its drop-down. It is a descriptive order. It selects nothing.

## 7. The slices

| Slice | What |
|---|---|
| P2-S1 | MR16 (passed, entry 491) |
| P2-S2 | the method table (passed, entry 496) |
| P2-S3 | the two Draw detail sheets and the block column (RAT-92 4.2), with the running totals of section 4 |
| P2-S4 | the shading of section 2 on the Methods and Rankings sheets, the At a glance sheet of section 3, the lines under the tables and the words of section 6, the Legends |
| P2-S6 | the manual's section 2 and the READMEs |

P2-S5 is postponed. As RAT-92 section 9 has it: each slice one commit for the reviewer; a look in DEV optional;
ALL and the measurement once, in DEV, when phase 2 is complete; then PROD and QA installed once. Each needs the
owner's go. P2-S4 touches the workbook alone: no new file, no change to the report job, the inventory or the
settings.

## 8. The ledger, continued

| No | Point | Agreed by |
|---|---|---|
| 15 | D1: the marks 2, 2.5 and 3; bold from 3 (2.2) | the owner (495); the reviewer (496) |
| 16 | D2: blue for a valid crossing alone (2.3) | the owner (495); the reviewer (496) |
| 17 | D3: italics for approximate figures (2.2) | the owner (495); the reviewer (496) |
| 18 | D4: the shading on the Methods, Rankings and At a glance sheets, in place of most of P2-S4 (2, 3) | the owner (495, knowingly for all three sheets); the reviewer (496) |
| 19 | D5: the charts postponed; the running totals on the Draw detail (4, 5) | the owner (495); the reviewer (496) |
| 20 | S4-C01: the reference counts an illustration; eligible figures only (2.1, 2.4) | the reviewer (496); taken in here |
| 21 | S4-C02: blue's valid crossings, bounds and brackets whole; grid as declared; unrounded (2.2, 2.3) | the reviewer (496); taken in here |
| 22 | S4-C03: each observation once; conservative magnitude; directions by measure; At a glance's scope (2, 3) | the reviewer (496); taken in here |
| 23 | The running totals at each track's own scored draws, barrels apart, nothing at gaps (4) | the reviewer (496); taken in here |
| 24 | Stage 9 of the roadmap, the evaluation of the evaluators; synthetic studies first (`doc/ROADMAP.md`) | the owner's direction; the reviewer and Claude (496) |

END.
