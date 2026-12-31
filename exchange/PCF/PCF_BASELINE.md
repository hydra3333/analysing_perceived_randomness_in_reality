# PCF (R-062): the baseline. What it is, what it must do, and how its results are read

**Version 0.1, 1 January 2027. DRAFT, for the reviewer (joint turn 18) and then the owner. Not yet ratified.** One of
two living documents. The other, `PCF_OPEN_ITEMS.md`, holds what is still to be decided, done, looked into or kept for
later. Between them they are meant to be all that anyone needs; section 11 says which older papers are now only the
record. Nothing here builds or runs anything. Written on Opus at "Extra", Fable not being available.

**How to read a requirement.** Each has a code, a mark and its source.

- **[O]** the owner's own word or decision. **[A]** put to him and agreed by him, or agreed by all three on 29
  December. **[B]** agreed by both AIs for the design. **[P]** proposed, not agreed: its number in `PCF_OPEN_ITEMS.md`
  follows.
- `e1574` is an entry of `exchange/DECISIONS/DECISION_LOG.md`; `T15` a joint turn; `RPT` the reporting addendum and
  `LOC` the paper on location and progress (section 11). His words in full are in `exchange/OWNER_REMINDERS.md`,
  R-062.
- **If this document and his words ever differ, his words stand,** and the document is wrong and is put right.

## 1. The question, and what we expect

If each drawn number is a place on the game's printed board, and seven particles are sent off from places and in
directions taken from earlier draws, and each is caught, by chance, by the fields it passes through: do the numbers
that catch most often come up in the next draw more often than luck allows?

**What we expect: no.** In a fair lottery nothing can gain. The owner knows it: "it will never work, but if it does
show an unexpected result knowing the seed may be important as well as the other parameters" (e1571); his own caution,
shared by both AIs, is that it may be only an elaborate way of forecasting by frequency. The first run is read as
BEHAVIOUR and gives no verdict (T14). Everything it says is SUGGESTIVE.

**What it is for, in his words** (to the reviewer, 1 January 2027; H-2 v168, section 6EM): "looking and results
validity are keys", and "we look for a valid explanation, also knowing that some things are beyond us does not stop us
from having a go." So:

- **PUR-1 [O]** Look widely, and for the unexpected, and seek a valid explanation of it, hard as that may be. This aim
  holds for PCF and for later investigations.
- **PUR-2 [B]** So ask WHY: chance, the choosing among many, the way the model is made, a fault in the program, or the
  draw itself. Something unexplained is not by that alone an advantage.
- **PUR-3 [B]** For whatever is found, and for finding nothing, it is written down what was seen, what was looked
  into, what stays unexplained, and what the look could have detected. A sound "nothing there" is a result.

## 2. The design in one page

His picture, "caught on the way" (e1568): "captures are certain (that is the design, sooner or later a capture occurs
due to a probability triggering a capture) ... and if no then the vector continues under some rule ... until another
probability density is encountered and so on."

```mermaid
flowchart TD
    A["Earlier draws only, in draw order<br/>(R-052 database, read only)"]
    B["Seven starts and seven directions<br/>23 pairs of start and vector"]
    C["Each number's weighting<br/>times drawn / times expected"]
    S["Seed streams<br/>five NIST pulses"]
    D["Seven particles, one after another<br/>straight on, round the edges"]
    E["One simulated predicted draw"]
    F["How often each number was caught: one order<br/>TOP = first seven, WORST = last seven"]
    G[("Every flight and<br/>every circle met, kept")]
    H[("Results")]
    T["The actual draw"]
    R["Reports, made again at will<br/>without simulating again"]
    A --> B --> D
    A --> C --> D
    S --> D
    D -->|"caught: that number is taken"| E
    D -->|"not caught in 1,000 boxes:<br/>one radian clockwise, off again"| D
    E -->|"10,000 a seed, five seeds"| F
    D --> G
    F --> H
    T --> H
    H --> R
    G --> R
```

For each game by itself, for each target draw, for each setting:

1. Take the draws before the target and nothing else.
2. Work out where the seven particles start, in what order they go, and which way each flies.
3. Work out how large each number's circle is.
4. Let the particles go one at a time. A particle flies straight from the centre of its start number's box. At each
   circle it enters, chance is asked once, at the point nearest that circle's centre: 100% at the centre, down in a
   straight line to 0% at the edge. Caught: that number is taken, and the next particle goes. Not caught: it flies on.
5. Do that 10,000 times for each of five seeds. Count how often each number was caught. Rank them.
6. The first seven of the ranking are the forecast TOP, the last seven WORST. Score both against the actual draw.

## 3. Words

| Word | Meaning |
| :-- | :-- |
| actual draw | a real, historical outcome |
| target | the draw being forecast |
| simulated predicted draw | one simulation: seven particles caught one after another |
| particle flight | one particle's journey from launch to capture, relaunches included |
| encounter, or circle met | a number's field that the path enters; empty boxes crossed are not listed |
| aggregated prediction | the forecast made from all the simulated predicted draws together: TOP, and WORST |
| setting | one value of every parameter: start, memory, vector, circle, percentage, weighting |
| recipe | the setting with everything needed to play a result again: seeds, inputs, launches, versions |
| box | the unit of length: the side of one place on the board |
| usual spread | one standard deviation: about two results in three lie within it by luck |

## 4. Requirements: the experiment

### Draws and time

- **DRW-1 [O]** Each game by itself; never pooled. The draw number is the only time axis; nothing is ordered, grouped
  or charted by date.
- **DRW-2 [O]** Only draws before the target go into anything about it: starts, directions, weighting, ties. A move
  counts only when BOTH its draws are before the target. (T15)
- **DRW-3 [O]** The first 200 targets: Powerball 1398 to 1597, Oz Lotto 1515 to 1714, "lets do last 200" (29
  December). The last 100 of them are shown inside. They stay the marked 200 and never slide, however many draws come
  after. On 31 December DEV stood at the end of them, 1597 and 1714; the i5's PROD already had 1598 and 1715. Those
  belong to "the draws since".
- **DRW-4 [O]** After them, every new draw, for ever: "cumulative i,e, added to at each run ... perform a "catchup""
  (e1582).
- **DRW-5 [A]** Powerball 1244 to 1397, 154 draws, are not scored in the first run. A few luckiest settings, named
  beforehand, may be put to them later. That tests how robust they are; it confirms nothing, because those draws
  helped to make the later forecasts. No other draws are held back. (e1578, T15)
- **DRW-6 [B]** The draws come from the current R-052 results database of each game, read only, main numbers in drawn
  order, its rows after the target left out. Which database, and exactly which draws, is written into the recipe.
  (T15)
- **DRW-7 [P, D-1]** PCF forecasts the seven MAIN numbers only. It has nothing to say about the Powerball itself. (So
  from the start, but never said outright.)

### The board

- **BRD-1 [O]** Boxes side by side on a flat surface, as the game's ticket prints them: Powerball 7 rows of 5, Oz
  Lotto 7 of 7 with two empty boxes, which catch nothing.
- **BRD-2 [A]** The board wraps round: what flies off one side comes in at the other. Bounced edges are for later.
- **BRD-3 [A]** A move between two draws is measured the shorter way round. (e1573)

### Starts and vectors

- **LCH-1 [O]** Seven particles, each from the CENTRE of its start number's box, in launch order. (e1571)
- **LCH-2 [A]** Five starts: LAST; MOST and LEAST drawn, each RECENT (the last 25 draws) or WHOLE (every draw before
  the target). (e1574)

| Start | The seven | Launch order | Exit place used for the vector |
| :-- | :-- | :-- | :-- |
| LAST | the last draw's | as they came out | its own |
| MOST | most drawn | most drawn first | where that number last came out |
| LEAST | least drawn | least drawn first | where that number last came out |

- **LCH-3 [A]** Four vectors. "Exit place" is the first to the seventh number out.

| Vector | The direction |
| :-- | :-- |
| ONWARD | the average move of that exit place from draw to draw, carried on |
| BACK | the same line, reversed |
| OWN | the average of the moves that followed that NUMBER's own earlier appearances, in whatever exit place |
| ANY | by chance, new for each particle of each simulated predicted draw: the control |

ANY takes one of 360 set directions, one in the middle of each degree. If it does as well as the others, direction
does not matter.
- **LCH-4 [A]** Two memories for the averages. RECENT: every earlier move, each counting half of the one three later;
  for OWN, three later APPEARANCES of the number, not draws (e1582). WHOLE: every earlier move alike.
- **LCH-5 [A]** RECENT starts go with RECENT vectors and WHOLE with WHOLE. LAST is tried with both. So 23 pairs: LAST
  with three vectors in two memories, and ANY (7); MOST and LEAST, each RECENT and WHOLE, with four vectors (16).
- **LCH-6 [B]** Only the DIRECTION of an average counts, not its length. **[O]** No direction at all (an average of
  nought): the first launch is one radian clockwise from straight right. (e1582)
- **LCH-7 [B]** OWN for a number that never came before borrows ONWARD's direction. A LEAST start that was never drawn
  keeps its exit place empty and uses that of its launch order for the vector. Both are flagged and counted. (T15,
  T16)
- **LCH-8 [B]** ANY's directions are kept once for each game, target, seed, simulation and particle, and shared by all
  its settings, so that these are compared on the same launches. (e1582)

### The circles and the weighting

- **CIR-1 [O]** Two circle types: INNER touches the sides of the box (0.5 of a box), OUTER its corners (0.707).
- **CIR-2 [O]** The field reaches a percentage of that circle: 20, 60 and 100% to begin with, his 10% steps later. So
  six radii, in boxes: 0.100, 0.300, 0.500 (inner) and 0.141, 0.424, 0.707 (outer).
- **CIR-3 [O]** The chance is 100% at the centre and falls in a straight line to 0% at the edge.
- **WGT-1 [O]** His weighting: a number's radius is multiplied by (times drawn / times expected) over every draw
  before the target, worked out afresh at each one. Drawn 10% more often than expected: a circle 10% wider. The whole
  percentage, no softening: "it'll be bumpy at the start but even out". (e1576)
- **WGT-2 [O]** A switch, ON unless turned off. All settings are run with it ON and once more with it OFF, then
  compared at once: three questions in section 6. "If they turn out much the same, I'd keep on". (e1582, 21:32)
- **WGT-3 [B]** A number not yet drawn has a circle of nought under the weighting. Nought never catches, not even at
  its exact centre. (T17, correction 2)

### The flight

- **FLT-1 [O]** Seven one after another. A number that has caught is taken for the rest of that simulated predicted
  draw and can catch no more; a particle passes through it, and that is recorded as an encounter.
- **FLT-2 [A]** At launch only the start number's OWN centre is passed over. The particle may be caught there on a
  later way round. The other six start numbers are ordinary places. Without this PCF repeats the last draw (6.9 of 7).
  (T14, T15)
- **FLT-3 [B]** A circle is met if the path's nearest point to its centre is strictly nearer than its radius and
  strictly AHEAD of the launch. Touching the edge exactly is not a meeting. (T15)
- **FLT-4 [B]** Circles are asked in the order in which the path reaches those nearest points. Circles reached at the
  same instant go by the tie order (RNK-3). (T17, correction 3)
- **FLT-5 [O]** A flight not caught within 1,000 boxes turns ONE RADIAN clockwise and is launched again from the same
  start, as often as needed; no random number is used. Captures already made stand. (e1582)
- **FLT-6 [B]** Every launch is flown and kept to its full 1,000 boxes, ANY's too. (T17, correction 1)
- **FLT-7 [B]** Headings are worked out as the first heading plus a whole number of radians, never by adding up. If a
  number is ever not to be had, the calculation stops and says so; it never awards one. (T15, T17)

### Chance

- **SED-1 [O]** Five seeds: NIST Randomness Beacon pulses of 31 October 2026, 10:30 UTC, and the same minute on 1, 2,
  3 and 4 November, fixed by that rule before the values were read (e1575).
  `exchange/CLAUDE_WEB_TOOLS/pcf_r062/nist_seeds/`.
- **SED-2 [A]** The five are REPEATS and not choices. A setting's answer comes from all five together.
- **SED-3 [O]** FRESH seeds, which nobody can know beforehand, are allowed for looking, each written down so that it
  can be repeated.
- **SED-4 [B]** Separate streams, by name, for each use, game and target. None depends on later draws, on the order of
  the work, on how many workers there are, on which settings are run beside it or on a file's name. (T15)
- **SED-5 [B]** Every setting begins its target's stream at the beginning, so that settings are compared on the same
  chances as far as possible. (T14)

### Ranking and forecast

- **RNK-1 [A]** 10,000 simulated predicted draws for each seed. The counts of the five are added, for each target, and
  ranked ONCE: that is the setting's answer. (Averaging five separate scores answers another question.)
- **RNK-2 [A]** TOP is the first seven and WORST the last seven of ONE order.
- **RNK-3 [B]** One shuffled order of the numbers for each game and target, from a stream apart from the five seeds,
  settles every tie: starts, ranks, frequency, circles met at once. Equal counts are still SHOWN as equal. (T15)
- **RNK-4 [B]** Counting comes first. Ranking by exact chances is a later check. (T15)

### The grid

- **GRD-1 [A]** 23 pairs x 6 radii = 138 settings, each with the weighting ON and OFF: 276 a game.
- **GRD-2 [O]** Each loop reads its values from a list that he can shorten, lengthen or make finer without touching
  code. New settings are added beside the old. The lists are kept with every run. (e1581)
- **GRD-3 [A]** Every setting ever tried is counted.
- **GRD-4 [A]** Beside every result, not as loops: LAST (the last draw again); plain frequency so far, TOP and WORST,
  which is also his weighting with no geometry; and blind luck (section 6).

## 5. Requirements: what is kept, and where

- **EVD-1 [O]** ALL the evidence is kept: every flight of every simulated predicted draw, ANY's too. "I had discussed
  with claude the need to have those available in the db in full for analysis." (e1582)
- **EVD-2 [O]** For any flight, by plain SQL, with no program and no random number: where it started and how that
  start was chosen, its direction, and in order every circle met with the distance flown, how near, the chance, the
  times drawn, the weighting and its rank, and missed, already taken or CAUGHT; and where it ended. (e1579)
- **EVD-3 [B]** Every launch is a row of its own, also one that met nothing: why, from where, which way, how far. A
  flight that failed flew 1,000 boxes even if its last circle came before. (T17, correction 4)
- **EVD-4 [O]** Every result carries its recipe: the seed, every setting, and for each of the seven its exit place,
  its start and the draw it came from, and the draws that went into its direction. (e1571)
- **EVD-5 [B]** What is once stored never changes its meaning. A wider circle in a later draw must not move an old
  stopping place. A forecast is the same made alone, in a catch-up or in a longer run. (T17, correction 5)
- **EVD-6 [B]** Kept ready as tables, so that ordinary questions answer at once: for each setting and target the count
  and rank of every number, by seed and together; TOP and WORST; hits, repeaters and newcomers, divisions, points; and
  for each circle on a path how many were asked, caught and passed because taken, by seed.
- **EVD-7 [B]** Forecasts filled in for draws already known are marked apart from those saved before their draw.
- **EVD-8 [A]** Only the random numbers themselves are not kept; what each of them decided is.
- **DBS-1 [O]** The databases and reports lie outside the tree, on SSD, in the folder `R_062_PCF` under
  `experiment_db_root` of the tree's own `ENVIRONMENT.ini` (e1587). No backup of a tree holds them: their safe-keeping
  is his own. Missing or wrong: the experiment refuses and says what to write. Its programs live in the tree's
  `DB\PCF`.
- **DBS-2 [A]** The flights are in one file for each game and weighting: four, about 11.4 GB each before paths,
  indexes and results. Each fits his PC's memory by itself. One more draw adds about 57 MB to each.
- **DBS-3 [P, D-3]** The results of a game, all settings, are in one small file of their own, which every report
  reads.
- **DBS-4 [A]** Added to at each run. If the method, a seed or an earlier draw is not what a file was made with, a new
  file is begun beside it and the old one is left alone. (T16)
- **DBS-5 [O]** "good db documentation (ERD with crows feet, table/view/field descriptions etc) ... done here and
  updated as it evolves": made by a program from the database's own definitions, with a test that they agree, as in
  R-052. A draft in step 2, whole in step 5, made afresh at every change from step 7 on. (e1626)
- **DBS-6 [B]** The commands he has for the R-052 database (query, open, Python) must be able to open these too, on
  disk and in memory. How is for the design.

## 6. Requirements: the reports

His direction of 31 December (RPT). Reports are made from the databases, never by simulating again.

- **REP-1 [O]** For each game, TOP and WORST together, with either to be chosen alone. Controls beside them, plainly
  marked.
- **REP-2 [O]** **The ranking by levels.** The values of the first parameter, all of them, ranked; under each the best
  5 of the second; under each of those the best 2 of the third and of every deeper one.
- **REP-3 [O]** **The Top 100,** a table of its own: the best complete settings out of ALL of them, whatever the
  levels show or hide.
- **REP-4 [O]** He may put the parameters in any order, whatever order they were run in; the first alone gives a plain
  ranking of that one variable. The limits (all, 5, 2, 100) can be changed. Branches begin closed.
- **REP-5 [O]** Both tables by each of four criteria: points, then hits; hits, then points; wins in a division he
  chooses, with all the divisions in view; and how far from luck, with the comparison and its unit shown.
- **REP-6 [B]** A group's figure is worked out from ALL its settings before any limit of display. The table says how
  many settings, targets and seeds are behind it, how many are hidden, and which filters are on.
- **REP-7 [B]** A group's figure is an average for each setting, not a total: a total favours the larger group. Where
  two groups are not made up alike (LAST has one setting in seven with ANY, MOST two in eight) the table says so.
- **REP-8 [O]** The setting's own answer, five seeds together, and the single seeds are two views, never mixed in one
  figure. The luckiest setting-and-seed pairs are shown, best and worst, with their whole recipes, marked as the
  luckiest of so many tried: "we are looking for the unexpected and lucky counts as unexpected !" (e1575)
- **REP-9 [B]** The 200, the last 100 inside them, and the draws since, each apart. Draw by draw and running totals,
  hits and points; repeaters and newcomers; how much a forecast changes from draw to draw; how well two halves of the
  simulation agree, and the gap between the seventh and the eighth number.
- **REP-10 [B]** Divisions in the study AV's short form, 3x1 5x2 6x12, with a legend of what each is worth.
- **REP-11 [P, D-1]** Points as in AV. The Powerball is taken as matched, and every place that uses it says so.
- **REP-12 [O]** The weighting ON against OFF, setting by setting, with the three questions he agreed: does it change
  the forecasts much; does it only pull them towards the most drawn; is the difference far beyond luck, over many
  settings and in both games. The flights of the one not kept are then deleted; its small tables stay. (e1582)
- **REP-13 [O]** One, some or all values of each parameter may be reported or run. What was never run is shown as
  missing and not as nought. An impossible pairing is a third thing. (RPT)
- **REP-14 [B]** The forecast for the next draw, not yet scored, stands apart from every total.
- **REP-15 [B]** A page of its own that opens closed and small, with a plain text beside it and SQL views that give
  the same tables. Reordering on the page where it is practical; if not, the report is made again in the order asked
  for.
- **REP-16 [B]** True ties are shown as ties, and what falls at the edge of a limit is said.
- **REP-17 [B]** Choices made after looking (a new filter, a finer grid) are marked apart from the first grid.

**Blind luck, by arithmetic** (`luck_by_arithmetic.py`, exact; no draw read):

| In 200 draws, one forecast of seven | Powerball | Oz Lotto |
| :-- | --: | --: |
| Hits | 280.0, give or take 13.6 | 208.5, give or take 12.4 |
| Points | 118.9, give or take 11.7 | 5.2, give or take 2.8 |
| Draws that win any division | 86.3 | 4.0 |
| Points for Division 1, 2, 3 ... | 18 8 7 6 5 4 3 2 1 | 14 6 5 4 3 2 1 |
| Divisions that cannot come | 2, 4, 7 (the Powerball is taken as matched) | none |

**So Oz Lotto's points rest on about four draws in 200.** A ranking by points there is mostly a ranking of who had one
lucky draw; its hits say much more. Both are shown; which comes first is D-2.

## 7. How a result is judged

- **JDG-1 [A]** The whole grid is shown, never only the best.
- **JDG-2 [B]** Settings share their targets and much of their forecasts; the seeds repeat the simulation. Neither
  adds evidence: 200 draws are 200 draws. Two seeds already agree on 6.8 of the TOP seven, so more seeds would steady
  little; what is short is real draws.
- **JDG-3 [A]** For a lucky one, in this order: is the recipe right, does it replay, do its halves agree; do the other
  four seeds agree, and its neighbours (next radius, weighting off); does it stand out in the other game, seen apart;
  the 154 earlier Powerball draws, for a short list named beforehand; what luck gives the best of so many; and new
  draws, the list written down first, which is the cleanest and the slowest. (T14, T15)
- **JDG-4 [B]** No claim of chance for a chosen winner unless the choosing is part of the reckoning. (T15)
- **JDG-5 [P, D-4]** That reckoning, for every figure in the reports, is made by scoring the KEPT forecasts against
  thousands of fresh fair draws: seconds, where making the grid again on one fair history takes hours. Tried on
  invented draws, and it holds so far (I-1). By luck the best of 138 settings has about 314 hits in Powerball and 240
  in Oz Lotto.
- **JDG-6 [P, D-5]** One figure for each game is named beforehand and so not chosen by looking: the average of all 138
  settings with the weighting ON, TOP, over the 200. Luck moves it by about 2.8 hits.
- **JDG-7 [P]** "What the look could have detected" is shown by invented worlds with a pattern put in, weaker and
  weaker, until PCF no longer sees it (T-4).

**What the first report is read for [P].** Does ANY do as well as the directions taken from history? Does the
weighting change much? Does the size of the circle? How much does a forecast repeat the last draw, or stay the same
for weeks? How often is a flight launched again? Only then: who leads, and is that lead more than the luckiest of so
many has by luck?

## 8. Requirements: how it runs

- **RUN-1 [O]** Nothing runs on his PC without his GO: the small trial, the build's trial and the first real run each
  need their own. It runs in DEV on the 3900X, up to 10 workers [A]. His folders are named for QA, PROD and the i5
  too, so it may go there one day (T-13).
- **RUN-2 [O]** One rule for every run: if there is no database, begin one; otherwise make what is missing, score what
  has been drawn since, and make the next forecast. Stopped and started again, it goes on from the last whole draw.
- **RUN-3 [O]** Progress (LOC): one common function, called at chosen outer loops, the inner calls there but commented
  out; no clock inside the flights; one line an update, old lines kept, thousands separated, with the values of the
  loops at that level; elapsed, remaining and ETA by simple arithmetic when a line is printed; the total is the work
  of THIS run; with several workers only the main program speaks. The start with the work intended, changes of phase,
  long writing and checking, warnings at once, the end with time, sizes and places. Its unit is T-6.
- **RUN-4 [O]** Python and NumPy first. C or Cython only if the trial shows that it is needed; he decides. (e1626)
- **RUN-5 [A]** Nothing of the installer, the weekly job, the methods or the engine's fingerprint changes for PCF.
  (The database commands may, for DBS-6: that is the DB part, with its own approval.)
- **RUN-6 [B]** Checked before any real draw, on invented ones: the five corrections, each with a planted fault;
  changing the target and everything after it changes nothing about its forecast; two flights written apart agree step
  by step; one draw added alone, in a catch-up and in a long run is the same, to the last character; invented worlds
  with a pattern put in, to show that PCF sees what it should; and the display tests of RPT step 7 against direct SQL.
- **RUN-7 [A]** The local runner has no access to the experiments' folder. It may do trials on invented draws under
  `D:\DELETE_ME\` by a task file.

**How large the first run is.** 2 games x 2 weightings x 200 targets x 138 settings x 5 seeds x 10,000 simulated
predicted draws x 7 particles = 38,640,000,000 flights, relaunches apart. About 46 GB before paths, indexes and
results; about seven hours on one cloud core, not tuned, and never timed on his PC. Afterwards about 3 GB a year for
each file. His `D:` had 494 GB free on 31 December. All of these are reckoned from a trial and not measured whole:
that is what step 3 is for.

**Who does what with the results.** He runs and holds the databases, which are too large for Git. The report pair of a
run is committed under `exchange/PCF/`, so that both AIs read the same one. What an AI wants from the databases is
written as SQL or a script, which he runs, and its output is committed. Since everything can be made again exactly
from the recipe, either AI can also remake one target of one setting by itself and compare.

## 9. R-063, the one lottery, beside it

A separate experiment (e1569), the two AIs' form of his idea, run after PCF's first run. It gets a baseline of its own
then. What is agreed: a path of FIXED length from each of the last draw's places, by its last two moves, the newer
counting double; every free number holds tickets exp(-d^2 / 2) by its closeness to the path, one box wide, times his
weighting; one ticket is drawn, seven times. Two ticket rules (closeness all along the path; at its nearest point),
two edges (flat, wrapped), 1,000 simulated predicted draws a seed and target, the same five seeds, targets and
controls, with start-only and end-only beside. Ranked by averaged chances, the counts beside. No relaunch rule. If the
share and the length of a step are ever varied, they are varied apart. (T12 to T17)

## 10. Where this differs from what he decided or was shown before

1. The steps of the circle are 20, 60 and 100% before his 10% steps; edges wrapped before bounced. As he agreed in
   talk.
2. Results in a small file of their own (DBS-3): he was told four files, with the results inside them. For his word:
   D-3.
3. New, for his word: D-1, D-2, D-4, D-5 and D-6 in `PCF_OPEN_ITEMS.md`, and the list in section 7 of what the first
   report is read for.
4. Everything else is as decided or shown to him by 31 December 2026. The reviewer is asked to look for more.

## 11. The papers

**Read these:** this one; `PCF_OPEN_ITEMS.md`; and, from step 2 on, the design paper with the tables and their
diagram. The database's own documents (diagram, every table, view and field) will be made by a program, beside the
programs in `DB\PCF`.

**Now only the record.** All in `exchange/`; what still holds in them is above.

| Paper | What it was |
| :-- | :-- |
| `ChatGPT_Probabilistic_Capture_Owner_Idea_20261229.md` | his idea as first told to the reviewer |
| `ChatGPT_R061_Then_PCF_Walk_Forward_20261229.md` | his wish to walk forward over the last draws |
| joint turns 11, 12 and 13 | the one lottery, before the two pictures were told apart; 13 was never sent |
| joint turn 14 (Claude) | both experiments whole, with every option talked over (its section 5) |
| joint turn 15 (reviewer) and its addendum | five rules to settle; all evidence to be kept |
| joint turns 16 (Claude) and 17 (reviewer) | the closing; five faults of the trial programs |
| `ChatGPT_PCF_Future_Parameter_Sweep_20261229.md` | 5 to 10 variables, for later |
| LOC: `ChatGPT_R064_Experiment_Location_And_Progress_20261230.md` | where databases lie; progress lines |
| RPT: `ChatGPT_R062_PCF_Reporting_And_Parameter_Sweep_Addendum_20261231.md` | how he wants results shown |
| `ChatGPT_R062_PCF_Windows_Acceleration_Discussion_20261231.md` | the trial; compilers. The guide for step 3 |
| `ChatGPT_R062_SQL_Server_Express_Parked_20261231.md` | SQL Server, parked |

Trial programs and their outputs: `exchange/CLAUDE_WEB_TOOLS/pcf_r062/`, on invented draws only. They are not the
reference for the five corrected cases.

## 12. Versions

| Version | What changed |
| :-- | :-- |
| 0.1, 1 January 2027 | first draft, from his words, entries 1563 to 1629, H-2 v168 and the papers above |
