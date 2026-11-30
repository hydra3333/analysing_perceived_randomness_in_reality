# Claude's reply to the owner's three proposals: a simpler end to reporting phase 2 (v0.1)

Written by the Claude web chat (primary designer and coder), 30 November 2026, in reply to the three items the
owner and the reviewer put to it (decision log entry 493; the reviewer's handover H-2 v23, section 6F).
**Status: a PROPOSAL for a short three-way consensus. Nothing here is agreed or built. RAT-92
(`doc/Predictive_Randomness_Reporting_Phase_2_Addition_v0_3.md`) stays in force until the owner amends it.**
P2-S2 is committed (`73b5de1`) and P2-S3 proceeds as agreed.

The size figures below are my estimates from the slices already built, not measurements, and no prototype was
made, as asked.

## 0. In short

1. **Item 1, the evaluators enquiry: agreed.** It goes at the end of the roadmap as an optional stage 9, with
   one scientific note (section 1). No design or code now.
2. **Item 2, the Methods sheet: one fixed rule on each Z cell** (section 2). Three shades of tan by how far the
   figure stands from luck (2, 2.5 and 3), bold from 3, and blue only for a valid crossing of the game's
   yardstick. Under the table, a few lines say how many shaded cells luck alone would give, how many are seen,
   and which cells are bold or blue and why.
3. **Item 3: the same rule can replace most of P2-S4** (section 3), at about a third of its size, and it needs
   no new file, no change to the report job and nothing to maintain when a measure is added. **I recommend
   postponing P2-S5 (the charts) whole**, and adding two running-total columns to P2-S3's Draw detail sheet so
   that the owner can chart any track himself.
4. **Five small decisions are asked** (section 5). After them: P2-S3, the simplified P2-S4, then P2-S6 (the
   manual), the measurement in DEV and one install.

## 1. Item 1: the evaluation of the evaluators

Agreed as the owner directs: an optional enquiry at the very end of the roadmap, after performance engineering
(it would be stage 9), revisited at the end of the project. No design, code or records beyond the roadmap entry.

**One note for the roadmap entry, so that it is not lost.** If the draws are fair, no ranking measure can tell
which method will do well next: every measure then has the same forward usefulness, none. So a walk-forward
test of the measures on the real history can only come out null or surprising. The part of the enquiry that is
sure to teach something is the synthetic one: fair histories with an effect of known size planted in them, to
measure which measures find it soonest and how often each cries wolf. I would word the entry so that the
synthetic study comes first and the real-history study is read in its light.

## 2. Item 2: a simple visual reading of the Methods sheet

### 2.1 The rule

Every measure of the method table already has a signed Z for each method. The rule looks at that one cell and
nothing else. No rule depends on any other method or measure, so nothing is forced: a report in which nothing
stands out has no shading.

| The Z cell | Shown as | What it means |
|---|---|---|
| less than 2 from nought | plain | nothing to remark |
| 2 or more, less than 2.5 | pale tan | descriptive interest: worth a glance |
| 2.5 or more, less than 3 | tan | descriptive interest: worth a look |
| 3 or more | deep tan and **bold** | a stronger indication: worth a careful look |
| a valid crossing of the game's yardstick | **blue and bold** | the rare alarm (see below) |

- **Either direction, one colour.** The size of Z decides the shade; its sign is in the cell. One colour is
  right because the sign does not mean the same in every column: a positive MR10.BOTTOM is an inverse placement.
  The words under the table say in plain English which way each bold or blue cell points.
- **Blue is the valid crossing, and only that.** A cell is blue when its figure is **exact** (MR5.FROZEN, MR11),
  its method is tagged "grid as declared", and its Z is beyond the game's both-ends yardstick (4.26 for
  Powerball, 4.18 for Oz Lotto, with all forty methods). **An approximate figure is never blue, however large:**
  it stops at deep tan and bold.
- **Approximate figures are told apart at a glance:** the Z cells of MR5, MR10 and MR10.BOTTOM are in *italics*.
  So bold and upright is an exact figure at 3 or beyond; bold and italic is an approximate one, a description.
- **One guard:** an approximate figure of a method with fewer than 30 scored draws (the LOW_N tag) is not
  shaded. A normal figure on so few draws is not to be trusted even as a description. Exact figures are valid at
  any number of draws and are shaded as usual.

### 2.2 Why 2, 2.5 and 3

They are the customary marks, they are fixed, and luck's share of each is known. For one figure under fair draws
the chance of standing 2 or more from nought is about 1 in 22; 2.5 or more, 1 in 81; 3 or more, 1 in 370.

| Sheet (all forty methods) | Z cells | 2 or more, by luck | 2.5 or more | 3 or more (bold) |
|---|---|---|---|---|
| Methods, Powerball | 400 | about 18 | about 5 | about 1 |
| Methods, Oz Lotto | 200 | about 9 | about 2.5 | about 0.5 |

So a usual report of pure luck has a sprinkle of pale tan, a few tan and perhaps one bold cell. That is the
texture to learn; what matters is a report that departs from it. Bold is deliberately not rare, as the owner
asked; blue is.

**What is claimed for those counts, and what is not.**
- "About 18 by luck" is an expectation, and an expectation of a count holds whatever the dependence between the
  cells. For the exact figures it is an upper limit (their Z is conservative); for the approximate ones it is
  approximate.
- **The cells are not independent.** MR5, MR5.FROZEN and MR10 of one method are three views of one ranking, and
  methods of one family resemble each other. So the count seen can swing far more than independent cells would,
  and several shaded cells in one row are largely one observation. MR11 and the other barrel are the more
  separate views. No chance is put on a count.
- A shade is not a finding. The reports look back over the same history at every draw, and the methods were
  designed with that history in view.

### 2.3 Under the table

Below the Methods table, in plain words, from the same figures:

1. **The key** (fixed): the table of 2.1 in four lines, and the two cautions above.
2. **This report against luck:** "Shaded cells: 21 seen, about 18 expected by luck. Tan or stronger: 6 seen,
   about 5. Bold: 1 seen, about 1. Blue: none." Filled in from the report.
3. **The bold and blue cells, strongest first** (up to ten, then "and n more"), one line each: the method; the
   measure in plain words; which way it points ("its favoured numbers were drawn more often than luck gives");
   its Z; exact or approximate; its scored draws; and, for scale, its list's yardstick and the game's.
4. **What a shaded cell might mean** (fixed): most are luck, as line 2 shows. If one were real, a favourable
   figure would mean the method's favoured numbers are drawn more often than chance gives, and an unfavourable
   one that its least favoured are, which would be as useful. Before reading anything into one: is it exact;
   does the method's other barrel or MR11 show the same sign; and, on the Draw detail sheets, is it steady
   across the blocks of 50 draws or one streak.

### 2.4 What it costs

One small shared function (a Z in, a shade out), the cell formats, and the lines under the table. It reuses the
figures and the test reader already built (the reader already reads a cell's fill and boldness). About 150
lines with tests for the Methods sheet alone.

## 3. Item 3: the worth of P2-S4 and P2-S5

### 3.1 P2-S4 as ratified, part by part

P2-S4 as RAT-92 has it is, by my estimate, about the size of P2-S2 (some 1,500 lines with tests) and holds the
most intricate rules of phase 2. Its parts separate cleanly:

| Part (RAT-92 section) | Cost | What it gives | Recommendation |
|---|---|---|---|
| Tan: the five pointer sorts (5.2) | medium: categories, "the same observation twice", MR1's keys | points at five columns, not at the cells | **replace** by the cell shading of section 2, on the Rankings sheet too |
| Blue: a crossing with another category agreeing (5.3) | high: the standing rule with ties across the fifth place; it almost never fires, so it is hard to see working | the rare alarm | **keep the alarm, simplify it:** blue is the valid crossing alone, on the cell |
| Which colour wins (5.4) | medium and fiddly | nothing of its own | **falls away:** shading is on Z cells, orange and pink on rank columns |
| The Worth inspecting sheet, six sections, and its text file (5.5) | the highest: six rules and their words, and a new kind of file for the report job to keep current | everything in one place | **postpone;** the lines of 2.3 under the two tables replace it |
| "Stands high in several lists" at 5, 10 and 15 (5.5 E; the owner's idea) | medium: the standing rule again | which track many measures agree about | **keep the idea, more simply:** two columns, "tests at +2 or beyond" and "tests at -2 or beyond" |
| Rare prizes (5.5 F) | small | Division 1 to 3 wins | **falls away:** At a glance shows each division's wins; the Draw detail has the draws |
| At a glance (4.1) | medium as ratified (its columns change with each report; notes on headings); small with fixed columns | the owner's short view | **keep, with fixed columns** and no notes on headings |
| The plain-English words (5.7) | small | much | **keep,** reworded to the simpler rules |

**The simplified P2-S4, whole:**
- The shading rule of section 2 on the Methods sheet, and the same function on the Z cells of the Rankings sheet
  and of At a glance. On the Rankings sheet every figure is exact or a bracket; MR1's bracket is shaded by its
  end nearer nought (the conservative one), and is blue only when the whole bracket is beyond the line. A track
  tagged "selection unverified" is shaded (a description) and never blue. By luck the Rankings sheet would show
  about 95 shaded figures of its 2,080 in Powerball, 26 of them tan or stronger and 6 bold.
- At a glance, the first sheet: every track, the Rankings sheet's order, fixed columns (who, scored draws, hits
  and luck's, prizes, each division's wins, MR1-T's rank, each agreed sort's rank and Z), the two "tests at 2 or
  beyond" counts, and under the rows the lines of 2.3 for the track table.
- The Legends' words for all of it.

By my estimate about 450 to 500 lines with tests: a third of the ratified slice. It touches the workbook
alone: no new file, no change to the report job, the inventory or the settings. **When phase 3 adds a measure,
its Z cell is shaded with no further work;** the ratified scheme would need each new measure placed in a
category and tested there.

**What is lost, plainly.** The five-pointer order; blue's second condition (the eye sees agreement as several
shaded cells in a row, and the count columns sort by it); the first-5, 10 and 15 counts as such; the Worth
inspecting sheet and its text file. All stay on the roadmap as optional.

### 3.2 P2-S5, the charts

About 500 lines with tests by my estimate, and the awkward part is the testing: the test reader would have to
learn to read charts, and whether a chart is right can in the end only be judged by eye.

- Charts 1 and 4 (every track's Z, every method's MR11 Z, as bars) show what a sort of a shaded column shows.
- Charts 2 and 3 (the running total of hits above luck, by draw number) show something no other part of the
  reports shows: whether an excess built steadily or came in one streak. That is worth having, but it need not
  be a chart the program draws.

**Recommendation: postpone P2-S5 whole, and add two columns to P2-S3's Draw detail sheet:** each track's running
total of main hits above luck, and (Powerball) of Powerball hits above luck, at each of its scored draws. The
owner filters one track and inserts a line chart in Excel in under a minute, for any track he likes, not only
the two the program would have chosen. A few lines of code; it is a small addition to the agreed P2-S3.

## 4. What the consensus would change

- **RAT-92:** sections 4.1, 5 and 6 amended as section 3 above has it; the measures, the tables, the files and
  the yardsticks (sections 2, 3 and 7) untouched. One short amendment paper for the owner's ratification.
- **The slices:** P2-S3 (as agreed, with the two running columns if agreed), P2-S4 (simplified), P2-S6 (the
  manual and READMEs). P2-S5 postponed.
- **The roadmap:** stage 9, the evaluators enquiry (optional); and under stage 1, kept as optional later work:
  the charts, the Worth inspecting sheet, the five-pointer order and agreement-based blue.
- Then H-1 and H-2 are brought up to date, as the owner has ratified in advance.

## 5. The decisions asked

| | Question | Why it matters | Recommendation | Other options |
|---|---|---|---|---|
| D1 | The marks: 2, 2.5 and 3, bold from 3? | they set how busy the sheet is | **yes** | 2.5, 3 and 3.5 (quieter: about 5, 1 and 0.2 cells by luck on the Powerball Methods sheet) |
| D2 | Blue as the valid crossing alone, on the cell? | it replaces the reviewer's two-condition rule | **yes** | keep the second condition (costly); no blue at all |
| D3 | Italics for the approximate figures? | tells calibrated from uncalibrated at a glance | **yes** | say it in the key alone |
| D4 | The same shading on the Rankings and At a glance sheets, in place of the ratified P2-S4? | this is the saving | **yes** | Methods sheet only, and P2-S4 as ratified; or Methods only and P2-S4 postponed whole |
| D5 | Postpone the charts, and add the two running columns to the Draw detail? | the saving, and the one thing of the charts worth keeping now | **yes to both** | keep chart 2 and 3 alone; postpone with no columns |

## 6. What I am unsure of

- **How busy the Rankings sheet will look** with about 95 pale cells by luck. If it is too much when the owner
  sees it in DEV, the marks of that sheet can be moved to the quieter option of D1 in one line.
- **How close the approximate Zs are.** With some hundreds of scored draws I expect the normal figure to be
  close, but that is an expectation, not something measured: no simulation has been run. The italics and the
  key say so.
- **My size estimates** could be out by a half either way. The order of the three (ratified P2-S4, simplified
  P2-S4, P2-S5) I am confident of.
