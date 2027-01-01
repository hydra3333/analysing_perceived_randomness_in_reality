# PCF (R-062): the baseline. What it is, what it must do, and how its results are read

**Version 0.4, 1 January 2027. DRAFT, for the owner's decisions and the reviewer's second reading. Not yet ratified.**
One of two living documents. The other, `PCF_OPEN_ITEMS.md`, holds the roadmap and what is still to be decided, done,
looked into or kept for later. Between them they are meant to be all that anyone needs; section 11 says which older
papers are now only the record. Nothing here builds or runs anything. Written on Opus at "Extra", Fable not being
available.

**How to read a requirement.** Each has a code, a mark and its source.

- **[O]** the owner's own word or decision. **[A]** put to him and agreed by him, or agreed by all three on 29
  December. **[B]** agreed by both AIs for the design. **[P]** proposed, not agreed: its number in `PCF_OPEN_ITEMS.md`
  follows. A mark in the middle of a clause holds from there on.
- `e1574` is an entry of `exchange/DECISIONS/DECISION_LOG.md`; `T15` a joint turn; `RPT` the reporting addendum and
  `LOC` the paper on location and progress (section 11); `REM` his words in `exchange/OWNER_REMINDERS.md`, R-062.
- **If this document and his words ever differ, his words stand,** and the document is wrong and is put right.

## 1. The question, and what we expect

If each number is a place on a flat board, and seven particles are sent off from places and in directions taken from
earlier draws, and each is caught, by chance, by the fields it passes through: do the numbers that catch most often
come up in the next draw more often than luck allows?

**What we expect: no.** In a fair lottery nothing chosen beforehand can gain. The owner knows it: "it will never work,
but if it does show an unexpected result knowing the seed may be important as well as the other parameters" (e1571);
his own caution, shared by both AIs, is that it may be only an elaborate way of forecasting by frequency. The first
run is read as BEHAVIOUR and gives no verdict (T14). Everything it says is SUGGESTIVE. How it behaves can be real and
worth knowing even where nothing is gained.

**What it is for, in his words** (to the reviewer, 1 January 2027; H-2 v168, section 6EM): "looking and results
validity are keys", and "we look for a valid explanation, also knowing that some things are beyond us does not stop us
from having a go." So:

- **PUR-1 [O]** Look widely, and for the unexpected, and seek a valid explanation of it, hard as that may be. A sound
  "nothing there" is a good result. This aim holds for PCF and for later investigations.
- **PUR-2 [A]** Seek the reason too where something we expected does NOT appear. (Reviewer's words, agreed by him;
  T19)
- **PUR-3 [B]** So ask WHY: chance, the choosing among many, the way the model is made, a fault in the program, or the
  draw itself. Something unexplained is not by that alone an advantage, and may stay unexplained after a fair try.
- **PUR-4 [B]** For whatever is found, and for finding nothing, it is written down what was seen, what was looked
  into, what stays unexplained, and what the look could have detected: "no effect that we could detect, under these
  conditions".

## 2. The design in one page

His picture, "caught on the way" (e1568): "captures are certain (that is the design, sooner or later a capture occurs
due to a probability triggering a capture) ... and if no then the vector continues under some rule ... until another
probability density is encountered and so on."

```mermaid
flowchart TD
    A["Earlier draws only, in draw order<br/>(R-052 database, read only)"]
    B["Seven starts, directions and paths<br/>18 combinations, worked out once"]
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
    D -->|"seven caught"| E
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
4. Let the particles go one at a time. A particle flies straight from the centre of its start number's box. For each
   circle it passes through, chance is asked once, at the point nearest that circle's centre: 100% at the centre, down
   in a straight line to 0% at the edge. Caught: that number is taken, and the next particle goes. Not caught: it
   flies on.
5. Do that 10,000 times for each of five seeds, along the same seven paths. Count how often each number was caught.
   Rank them.
6. The first seven of the ranking are the forecast TOP, the last seven WORST. Score both against the actual draw.

**The loops, outermost first** (talked through with him, e1633 and e1634). The names are the ones to be used in the
lists, the database and the reports; a report may shorten a heading.

```
FOR GAME                                    POWERBALL, OZ_LOTTO                                 2
  FOR SEED                                  the five NIST pulses                                5
    FOR TARGET_DRAW (the real one)          the marked 200, then each new draw                200
      FOR STARTING_NUMBERS_TYPE             LAST_DRAW, MOST_DRAWN, LEAST_DRAWN                  3
        FOR PRIOR_HISTORY_LENGTH_CONSIDERED   RECENT, ALL                                       2
          FOR INITIAL_VECTOR_TYPE           EXIT_PLACE_AVERAGE, EXIT_PLACE_AVERAGE_REVERSED,
                                            SAME_NUMBER_AVERAGE                                 3
            FOR CIRCLE                      small_radius_unweighted, small_radius_weighted,
                                            large_radius_unweighted, large_radius_weighted      4
              FOR RADIUS_SHARE              20%, 60%, 100%                                      3
                -- one setting is fixed: its seven starts, directions and paths, the same for every seed --
                FOR REPEAT                  1 to 10,000                                    10,000
                  FOR PARTICLE              1 to 7: follow its path, chance by chance, to a catch
                  IF POWERBALL              one more particle, on the Powerball's own board
                -- this seed's own prediction: add up its 10,000 repeats, rank, score --
-- each setting's answer: add up its five seeds (50,000 repeats), rank once, score once --
```

SEED is at the top, as he first put it: "iterating all that over our chosen NIST seeds" (e1575). So for each game and
target draw there are 1,080 predictions, 216 settings for each of five seeds, and from them the 216 answers of the
five together; over the 200, 216,000 and 43,200 a game. Both are kept and scored, and never mixed in one figure
(SED-2, REP-9). The order of the loops changes no result, so the program may run them in another (the files of DBS-2,
the pieces of RUN-3). **Fixed, and no loop in the first run:** the wrapped edge; RECENT's 25 draws and its half for
every three; the weighting over every earlier draw at its whole percentage; 1,000 boxes and one radian; the tie order.

## 3. Words

| Word | Meaning |
| :-- | :-- |
| actual draw | a real, historical outcome |
| target | the draw being forecast |
| simulated predicted draw | one simulation: seven particles caught one after another |
| particle flight | one particle's journey from launch to capture, relaunches included |
| encounter, or circle met | a number's field that the path passes through; empty boxes crossed are not listed |
| aggregated prediction | the forecast made from all the simulated predicted draws together: TOP, and WORST |
| setting | one value of each: starting numbers, history, vector, circle, radius share |
| repeat | one pass of the 10,000: it makes one simulated predicted draw |
| recipe | the setting with everything needed to play a result again: seeds, inputs, launches, versions |
| exit place | first to seventh number out of the barrel |
| box | the unit of length: the side of one place on the board |
| usual spread | one standard deviation of what luck gives |

## 4. Requirements: the experiment

### Draws and time

- **DRW-1 [O]** Each game by itself; never pooled. The draw number is the only time axis; nothing is ordered, grouped
  or charted by date.
- **DRW-2 [O]** Only draws before the target go into anything about its forecast: starts, directions, weighting, ties.
  The target itself never does; it is used for scoring alone. **[B]** A move counts only when BOTH its draws are
  before the target. (T15)
- **DRW-3 [O]** The first 200 targets: Powerball 1398 to 1597, Oz Lotto 1515 to 1714, "lets do last 200" (REM, 29
  December). The last 100 of them are shown inside. **[B]** They stay the marked 200 and never slide. The draws before
  them: Powerball from 1144, Oz Lotto from 1474, so 254 and 41 before the first targets.
- **DRW-4 [O]** After them, each new draw is added and any missed ones are caught up: "cumulative i,e, added to at
  each run ... perform a "catchup"" (REM, 21:11). They are "the draws since", shown apart from the 200. The i5's PROD
  already held 1598 and 1715 on 31 December.
- **DRW-5 [A]** Powerball 1244 to 1397, 154 draws, are not scored in the first run. A few luckiest settings, named
  beforehand, may be put to them later. That tests how robust they are; it confirms nothing, because those draws
  helped to make the later forecasts. PCF holds back no other draws; the reserves of other studies stand as they are.
  (e1578, T15)
- **DRW-6 [B]** The draws come from a finished, checked R-052 results database of each game, read only: main numbers
  in drawn order (`dnm_drawn_order`), and the Powerball. Which database, and exactly which draws, is written into the
  recipe and can be read again even when that database is gone. **[P, D-7]** If a draw is missing in the middle, PCF
  stops and says which: a move across a gap would be wrong.
- **DRW-7 [O]** PCF forecasts the seven main numbers of each game and, for the game Powerball, the Powerball itself
  (PBL-1 to PBL-7; 1 January 2027, 19:39). Oz Lotto's supplementaries are not forecast; they count in the scoring.

### The board

- **BRD-1 [O]** Boxes side by side on a flat surface. **[B]** Powerball 7 rows of 5, Oz Lotto 7 rows of 7: number 1 at
  the top left, then to the right, then down. Oz Lotto's last two boxes are empty: they take up room and catch
  nothing. That is our board; whether a ticket is printed just so does not matter to it.
- **BRD-2 [A]** The board wraps round: what flies off one side comes in at the other. Bounced edges are for later.
- **BRD-3 [A]** A move between two draws is measured the shorter way round, down and across each by itself. (e1573)

### Where the particles start, and which way they fly

- **LCH-1 [O]** Seven particles, each from the CENTRE of its start number's box, in launch order. (e1571)
- **LCH-2 [A]** **STARTING_NUMBERS_TYPE**, three values (e1574; names e1633): **The exit place of the last two:** his
  "tentatively yes", to be set beside the reviewer's record of their talks (1 January 2027, 19:54; T-15).

| Value | The seven | Launch order | Exit place used for the vector |
| :-- | :-- | :-- | :-- |
| LAST_DRAW | the last draw's | as they came out | its own |
| MOST_DRAWN | most drawn | most drawn first | where that number last came out, in any earlier draw |
| LEAST_DRAWN | least drawn | least drawn first | where that number last came out, in any earlier draw |

- **LCH-3 [A]** **INITIAL_VECTOR_TYPE**, three values. It gives the direction at launch. A move is so many boxes down
  and so many across, from one draw to the next, at one exit place. (Names and values: e1634)

| Value | The direction |
| :-- | :-- |
| EXIT_PLACE_AVERAGE | the average of that exit place's moves, carried on (was ONWARD) |
| EXIT_PLACE_AVERAGE_REVERSED | the exact opposite (was BACK) |
| SAME_NUMBER_AVERAGE | the average of the moves made after that NUMBER's own earlier appearances (was OWN) |

- **LCH-4 [A]** In SAME_NUMBER_AVERAGE every earlier appearance counts, in whatever exit place; each move goes from
  that number to the next draw's number at the exit place where it had come out. All three are averages and not single
  moves: a single move runs from centre to centre, and would leave nothing to chance. (e1634) With ALL that is still
  partly so: T-14.
- **LCH-5 [A]** **PRIOR_HISTORY_LENGTH_CONSIDERED**, two values, with two jobs (names e1633):

| Value | Picking the most and least drawn | Averaging the moves |
| :-- | :-- | :-- |
| RECENT | counted over the last 25 draws | every earlier move, each counting half of the one three later |
| ALL | counted over every draw before the target | every earlier move alike |

- **LCH-6 [A]** In SAME_NUMBER_AVERAGE "three later" means three later APPEARANCES of the number, not draws (REM,
  21:06). With LAST_DRAW there is nothing to pick, and only the second job applies. Every value of each of the three
  goes with every value of the others: 3 x 2 x 3 = 18 combinations, with no exceptions.
- **LCH-7 [A]** Only the DIRECTION of an average counts, not its length (e1634). **[B]** Three cases without one, each
  flagged and counted apart:
  - a LEAST_DRAWN start that has never been drawn: its exit place is kept empty, and that of its launch order is used
    for the vector;
  - SAME_NUMBER_AVERAGE for a number with no earlier move to go by, because it never came or came only in the last
    draw: the direction of EXIT_PLACE_AVERAGE is borrowed, at its real exit place if it has one;
  - an average that comes to nought: **[O]** the first launch is one radian clockwise from straight right (e1582).
    This comes last, after any borrowing.
- **LCH-8 [B]** So, at one target and setting, the seven starts, directions and paths are worked out ONCE. All 50,000
  repeats fly the same seven paths; only what catches differs.
- **LCH-9 [O]** **IN RESERVE: ANY,** a direction by pure chance, the control for direction. It leaves the first run
  ("ok lets do away with ANY ?", e1633). **[A]** If something looks interesting, ANY is run for those settings before
  anyone says that the direction matters. How it works, when it is run: one of 360 directions, the middle of each
  degree, chosen afresh for each particle of each repeat; kept once for each game, target, seed, repeat and particle,
  and shared by all settings (e1582). If the others do no better than ANY, no gain from direction has been shown; that
  does not prove that direction does not matter.

### The circles and the weighting

- **CIR-1 [O]** Two circles: small touches the sides of the box (0.5 of a box), large its corners (half the square
  root of 2, about 0.707). **CIRCLE** is one loop of four values, his: small_radius_unweighted, small_radius_weighted,
  large_radius_unweighted, large_radius_weighted (e1633). In reserve for it: small_curve_weighted and
  large_curve_weighted (open items, section 6). **[B]** The database keeps the circle and the weighting as two fields,
  so that either can be ranked by itself.
- **CIR-2 [O]** **RADIUS_SHARE:** the radius is a share of that circle: 20, 60 and 100% to begin with, his 10% steps
  later. So six radii to try, in boxes: 0.100, 0.300, 0.500 (small) and about 0.141, 0.424, 0.707 (large); all six are
  kept for the first run. Each is a run of its own. They are not bands or rings inside a circle.
- **CIR-3 [O]** The chance is 100% at the centre and falls in a straight line to 0% at that radius: chance = 1 -
  (distance / radius), the distance being that of the path's closest point to the centre, worked out exactly. Beyond
  the radius: none.
- **WGT-1 [O]** His weighting: a number's radius is multiplied by (times drawn / times expected) over every draw
  before the target, worked out afresh at each one. Expected: 7 x the draws counted / the numbers in the barrel. Drawn
  10% more often than expected: a circle 10% wider. The whole percentage, no cap and no softening: "it'll be bumpy at
  the start but even out". (e1576; kept so on 1 January 2027, e1632) **[B]** So a number's radius is circle x share x
  weighting. The first two are the same for every number and every draw of a setting; the third is the number's own,
  new at each draw. The large circle at 60%: 0.424 of a box, 0.467 for a number drawn 10% more often, 0.382 for one
  drawn 10% less often.
- **WGT-2 [O]** ON and OFF are in the values of CIRCLE: weighted, and unweighted (then 1). ON is what he starts from.
  Both are run, then compared at once: REP-12. "If they turn out much the same, I'd keep on". (REM, 21:32 and 21:34)
- **WGT-3 [B]** A number not yet drawn has a circle of nought under the weighting. Nought never catches, not even at
  its exact centre. (T17, correction 2)

### The flight

- **FLT-1 [O]** Seven one after another. A number that has caught is taken for the rest of that simulated predicted
  draw. **[B]** A particle passes through a taken circle; no chance is asked, and it is recorded as met. The next
  simulated predicted draw starts with all numbers free.
- **FLT-2 [A]** At launch only the start number's OWN centre is passed over. The particle may be caught there on a
  later way round. The other six start numbers are ordinary places. Without this PCF repeats the last draw (6.9 of 7).
  (T14, T15)
- **FLT-3 [B]** A circle is met if the path's nearest point to its centre is strictly nearer than its radius, ahead of
  the launch, and no more than 1,000 boxes on. Touching the edge exactly is not a meeting. (T15, T19)
- **FLT-4 [B]** Circles are asked in the order of those NEAREST POINTS, not of where the path enters them. Each time a
  free one is met there is one fresh chance; a circle missed may be met again on a later way round. Circles reached at
  the same instant go by the tie order (RNK-3), and the first that catches ends it. (T17, correction 3)
- **FLT-5 [O]** A flight not caught within 1,000 boxes turns ONE RADIAN clockwise and is launched again from the same
  start, as often as needed; no random number is used. Captures already made stand. (REM, 21:06)
- **FLT-6 [B]** Every launch CAN reach its full 1,000 boxes. One that catches ends there, and nothing beyond is
  recorded; one that fails has flown the whole 1,000. (T17, correction 1; T19)
- **FLT-7 [B]** Headings are the first heading plus a whole number of radians, never added up step by step. **[P,
  D-7]** A particle not caught in 1,000 launches stops the run, which says which one. It is never awarded a number and
  never left out. This should never happen.

### The Powerball itself

- **PBL-1 [O]** In the game Powerball one more particle flies in every repeat, after the seven, on a board of its own:
  "the powerball also needs to use those parameters in its own single-ball space to predict an occupied spot, likely
  after the particles loop" (1 January 2027, 19:39). What section 4 says holds for it too, unless it is said otherwise
  here.
- **PBL-2 [A]** Its board: 4 rows of 5, number 1 at the top left, wrapped round. A move of exactly two rows is as
  short up as down, and counts as none up or down.
- **PBL-3 [A]** It goes by the history of the Powerball alone: it starts from the last, the most or the least drawn
  Powerball; there is one exit place, so EXIT_PLACE_AVERAGE is the average of the moves from each Powerball to the
  next; its weight is times drawn / times expected, one in 20.
- **PBL-4 [P, T-16]** It has its board to itself: nothing on it is ever taken. Its random numbers come from each seed
  by a stream of their own, so the main numbers' flights are the same with it or without it.
- **PBL-5 [A]** The Powerball caught most often is TOP, the one caught least often WORST.
- **PBL-6 [A]** "Powerballs right" is a column of its own, and never added to the main numbers' hits.
- **PBL-7 [P, T-16]** Since nothing is taken, each Powerball's chance along the path can be worked out exactly. The
  counts are checked against it: a test of the program that costs nothing.

### Chance

- **SED-1 [O]** Five seeds: NIST Randomness Beacon pulses of 31 October 2026, 10:30 UTC, and the same minute on 1, 2,
  3 and 4 November, fixed by that rule before the values were read (e1575).
  `exchange/CLAUDE_WEB_TOOLS/pcf_r062/nist_seeds/`.
- **SED-6 [O]** What a seed is for: it starts a run of random numbers, and each time a particle meets a free circle
  the next number, between 0 and 1, decides. Below the chance at that point: caught. Otherwise: missed, and it flies
  on. The same seed gives the same numbers, so every capture can be played again. Nothing else in the first run uses
  them, but for the tie order, which has a stream of its own (RNK-3). (1 January 2027, 19:36)
- **SED-2 [A]** The five are REPEATS and not choices. A setting's answer comes from all five together.
- **SED-3 [O]** FRESH seeds, which nobody can know beforehand, are allowed for looking. **[B]** Each is written down
  before it is used, and its results are kept apart from the five.
- **SED-4 [B]** Separate streams, by name, for each use, game and target. None depends on later draws, on the order of
  the work, on how many workers there are, on which settings are run beside it or on a file's name. (T15)
- **SED-5 [B]** Every setting begins its target's stream at the beginning. So settings are compared on the same
  chances until their flights part; after that they need not match. (T14, T19)

### Ranking and forecast

- **RNK-1 [A]** 10,000 simulated predicted draws for each seed. The counts of the five are added, for each target, and
  ranked ONCE: that is the setting's answer. (Averaging five separate scores answers another question.)
- **RNK-2 [A]** TOP is the first seven and WORST the last seven of ONE order; for the Powerball the first one and the
  last one of its own order. WORST is a ticket like any other and is scored the same way.
- **RNK-3 [A]** One shuffled order of the numbers for each game and target, from a stream apart from the five seeds,
  settles every tie: starts, ranks, frequency, circles met at once. The same order whichever seeds are looked at.
  **[B]** Equal counts are still SHOWN as equal. (REM, 21:06; T15)
- **RNK-4 [B]** Counting comes first. Ranking by exact chances is a later check. (T15)

### The grid

- **GRD-1 [O]** 18 combinations x 4 circles x 3 radius shares = 216 settings a game: 108 weighted and 108 not. (e1633;
  before that 276, with ANY)
- **GRD-2 [O]** Each loop reads its values from a list that he can shorten, to one value if he likes, lengthen or make
  finer without touching code. New settings are added beside the old. The lists are kept with every run. (e1581)
- **GRD-3 [A]** Every setting ever tried is counted.
- **GRD-4 [A]** Beside every result, not as loops: LAST (the last draw's seven again; not the same as starting from
  LAST_DRAW); plain frequency so far, TOP and WORST (for the Powerball likewise the last one and plain frequency),
  which is the order his weighting gives with no geometry; and blind luck (section 6).

## 5. Requirements: what is kept, and where

- **EVD-1 [O]** ALL the evidence is kept: every flight of every simulated predicted draw; ANY's too, whenever it is
  run. "I had discussed with claude the need to have those available in the db in full for analysis." (REM, 21:06).
  What a report shows never limits what is kept.
- **EVD-2 [O]** For any flight, by plain SQL, with no other program and no random number (e1579 and the addendum to
  T15):
  - which run, source, game, target, setting, seed, simulation and particle, and its place in the launch order;
  - its start number, how that was chosen, the exit place used and the draw it came from, and any borrowing or flag;
  - its direction, exactly, and what went into it;
  - every launch, numbered: why, its heading, how far it flew, and where it ended;
  - in order, every circle met: the number, the distance flown, how near its centre, the chance, the times drawn, the
    weighting and its rank, and MISSED, ALREADY TAKEN or CAUGHT. For one already taken the chance is shown, though
    none was asked.
- **EVD-3 [B]** A launch that met nothing has its row too. The same number met again on a later way round is a meeting
  of its own. (T17, correction 4)
- **EVD-4 [O]** Every result carries its recipe (e1571). **[B]** With it the versions of the program and of the random
  number generator, and how the streams were named.
- **EVD-5 [B]** What is once stored never changes its meaning. A wider circle in a later draw must not move an old
  stopping place. A forecast is the same made alone, in a catch-up or in a longer run. (T17, correction 5)
- **EVD-6 [B]** Kept ready as tables, so that ordinary questions answer at once: with the results, for each setting
  and target, the count and rank of every number by seed and together, TOP and WORST, hits, repeaters and newcomers,
  divisions and points; with the flights, for each circle on a path, how many were asked, caught and passed because
  taken, by seed.
- **EVD-7 [B]** Each forecast keeps the day and time it was made and the last draw its database held. It is called
  RETROSPECTIVE if the outcome was already in that database, and otherwise MADE WITHOUT THE OUTCOME. Whether it was
  truly ahead of its draw is read from the time: a tree that is weeks behind makes no real forecasts by that. A saved
  forecast is scored as saved, and never made again for scoring.
- **EVD-8 [A]** Only the random numbers themselves are not kept; what each of them decided is.
- **DBS-1 [O]** The databases and reports lie outside the tree, on SSD, in the folder `R_062_PCF` under
  `experiment_db_root` of the tree's own `ENVIRONMENT.ini` (e1587). No backup of a tree holds them: their safe-keeping
  is his own. Missing or wrong: the experiment refuses and says what to write. Its programs live in the tree's
  `DB\PCF`.
- **DBS-2 [A]** The flights are in one file for each game and weighting: four to begin with. **[B]** Each holds what
  its own views need. About 9 GB each is reckoned from a sample, before paths and indexes (11.4 with ANY); whether one
  fits in memory under his 75% rule is for the trial to show. Everything must work on disk.
- **DBS-3 [P, D-3]** The results of a game, all settings, ON and OFF, are in one file of their own, which every report
  and ranking reads. So six files. The trial measures its size before we call it small.
- **DBS-4 [B]** No view reads across two files. A draw is written whole to both or counts as not made; stopped in
  between, the next run puts it right without doubling anything and without making whole draws again.
- **DBS-5 [O]** "good db documentation (ERD with crows feet, table/view/field descriptions etc) ... done here and
  updated as it evolves" (e1626). As good as R-052's, with keys and joins shown at both ends. **[B]** Made by a
  program from the database's own definitions, with a test that they agree; a draft in step 2, whole in step 5, made
  afresh at every change from step 7 on; a worked SQL example that follows all seven flights of one simulated
  predicted draw, misses, taken circles and relaunches included; third normal form unless a packed table is explained.
- **DBS-6 [B]** The commands he has for the R-052 database (query, open, Python) must be able to open these too, by
  name, on disk and in memory. They go on opening the R-052 database when nothing else is asked for.

### What lives on, and what is made again

- **LIF-1 [B]** **The lists are the request.** A run makes, for every draw due, just what the lists in force ask for.
  What is not on them is not a gap.
- **LIF-2 [B]** A value taken off a list: all that was made with it stays, is reported as far as it went, and goes no
  further. Put back on, it is caught up.
- **LIF-3 [B]** The program never deletes anything. **[O]** When he has chosen between ON and OFF, the flights of the
  other go, to save about 22 GB; its small tables stay (REM, 21:32). **[B]** He takes it off the list and deletes its
  two files himself. What stays: its results, every number's counts, the recipes, the comparisons. What goes:
  following one of its flights by SQL. They can be made again exactly from the recipe; that is shown on a slice before
  he deletes.
- **LIF-4 [B]** A file of flights that is not there is said to be not there. It is not made again unless he asks for
  it.
- **LIF-5 [B]** A new set of files is begun beside the old one, which is left alone, only for: a change that can alter
  a forecast or a flight; another seed in the five; another number among the earlier mains. A corrected supplementary
  or Powerball only scores again. A mended report, view or scoring rule makes nothing again.

## 6. Requirements: the reports

His direction of 31 December (RPT). Reports are made from the databases, never by simulating again, and never set off
a catch-up.

- **REP-1 [O]** For each game, TOP and WORST together, with either to be chosen alone. Controls beside them, plainly
  marked.
- **REP-2 [O]** **The ranking by levels.** The values of the first parameter, all of them, ranked; under each the best
  5 of the second; under each of those the best 2 of the third and of every deeper one.
- **REP-3 [O]** **The Top 100,** a table of its own: the best complete settings out of ALL of them, whatever the
  levels show or hide.
- **REP-4 [O]** He may put the parameters in any order, whatever order they were run in; the first alone gives a plain
  ranking of that one variable. The limits (all, 5, 2, 100) can be changed. Branches begin closed.
- **REP-5 [O]** Both tables by each of four criteria: hits, then points; points, then hits; wins in a division he
  chooses, with all the divisions in view; and how far from luck, with the comparison and its unit shown.
- **REP-6 [O]** The report opens with **hits first, then points**; **points first, then hits** is as easy to choose
  and does everything the other does, levels and Top 100 alike: "D2 as long as [points first, hit second] is an option
  to choose (and I will look at that)." (1 January 2027, T19; this settles D-2)
- **REP-7 [B]** A group's figure is worked out from ALL its settings before any limit of display, and is an average
  for each setting, not a total. The table says how many settings, targets and seeds are behind it, how many are
  hidden, and which filters are on.
- **REP-8 [B]** Since ANY left, all groups of one level are made up alike. Where a shortened list or a later addition
  changes that, the table says so. To COMPARE two values, only settings alike in everything else are set against each
  other, and it says how many pairs there were: weighted against not, small against large, one start against another
  with the same history, vector and size.
- **REP-9 [O]** The setting's own answer, five seeds together, and the single seeds are two views, never mixed in one
  figure. The luckiest setting-and-seed pairs are shown, best and worst, with their whole recipes, marked as the
  luckiest of so many tried: "we are looking for the unexpected and lucky counts as unexpected !" (REM, 19:11)
- **REP-10 [B]** The 200, the last 100 inside them, and the draws since, each apart, and any other run of draws he
  asks for. Draw by draw and running totals, hits and points. How many of the last draw's numbers a forecast took and
  how many of those came again; the same for newcomers. How much it changes from draw to draw, and the numbers
  themselves.
- **REP-11 [B]** How steady the simulation is: do the first and the last 5,000 of each seed agree; how wide is the gap
  at the edge of TOP (7th and 8th) and of WORST (its first and the one before).
- **REP-12 [O]** The weighting ON against OFF, setting by setting, with the three questions he agreed: does it change
  the forecasts much; does it only pull them towards the most drawn; is the difference far beyond luck, over many
  settings and in both games (REM, 21:34).
- **REP-13 [B]** Divisions in the study AV's short form, 3x1 5x2 6x12, noughts told, with a legend of what each is
  worth.
- **REP-14 [O]** Points ("D1 yes as changed today", 1 January 2027, 19:59): each draw once, at the highest division
  reached, by the owner's weights, which are not money. For Powerball the divisions are the REAL ones, TOP's seven
  with TOP's Powerball as one ticket and WORST's with WORST's. Beside them, and to be chosen in their place, the
  points "as if the Powerball were matched", as in AV, labelled so wherever they stand. Oz Lotto's supplementaries
  count for divisions only.
- **REP-15 [O]** One, some or all values of each parameter may be reported or run. **[B]** What was never run is shown
  as missing and not as nought. An impossible pairing is a third thing. A value left out of the levels because there
  is only one is still in the recipe.
- **REP-16 [B]** The forecast for the next draw, not yet scored, stands apart from every total. For each entry its
  seven numbers and its recipe can be reached. The first and the last simulated predicted draw of each seed can be
  asked for.
- **REP-17 [B]** A page of its own that opens closed and small, with a plain text beside it and SQL views that give
  the same tables, whole. Reordering on the page where it is practical; if not, the report is made again in the order
  asked for.
- **REP-18 [B]** True ties are shown as ties, and what falls at the edge of a limit is said. Choices made after
  looking (a new filter, a finer grid) are marked apart from the first grid.
- **REP-20 [O]** His bins (REM, 29 December, 19:46): the circles met, sorted by their chance into bins, with how many
  in each bin were asked and how many caught; the exact 100% by itself. "for bins of them how many in each bin
  occurred how eg yes it was captured or not it was not captured". **[B]** It is a check as well: in each bin the
  share caught must be near the chance. With it, how often a particle ends on one of the seven numbers they started
  from.
- **REP-19 [B]** The report begins with the question, what was compared, how much of it is there, and any fault or
  limit. Then how PCF behaves, and the controls. Then the rankings.

**Blind luck, by arithmetic** (exact; no draw read; `luck_by_arithmetic.py`, `luck_by_counting.py`,
`luck_with_powerball.py`):

| In 200 draws | Powerball | Oz Lotto |
| :-- | --: | --: |
| One forecast: hits | 280.0, spread 13.6 | 208.5, spread 12.4 |
| One forecast: Powerballs right | 10.0, spread 3.1 | |
| One forecast: points, real divisions | 6.7, spread 3.5 | 5.2, spread 2.8 |
| The same, as if the Powerball were matched | 118.9, spread 11.7 | |
| One forecast: draws that win any division | 4.5 (as if matched 86.3) | 4.0 |
| Best of 216 settings: hits that luck reaches 5 times in 100 at most | 329 | 254 |
| The same, points | 24 (as if matched 163) | 19 |
| The same, Powerballs right | 23 | |
| Best of 1,080 settings with a seed: hits, likewise | 335 | 259 |
| Points for Division 1, 2, 3 ... | 18 8 7 6 5 4 3 2 1 | 14 6 5 4 3 2 1 |
| Divisions that cannot come | none (as if matched: 2, 4, 7) | none |

**Real points rest on four or five draws in 200 in either game.** A ranking by them is mostly a ranking of who had one
lucky draw; hits say much more.

## 7. How a result is judged

- **JDG-1 [A]** The whole grid is there to be seen, never only the best.
- **JDG-2 [B]** Settings share their targets; the seeds repeat the simulation. Neither adds evidence: 200 draws are
  200 draws.
- **JDG-3 [A]** For a lucky one, in this order: is the recipe right, does it replay, do its halves agree; how many
  were searched to find it; do the other four seeds agree, and its neighbours (next radius, weighting off); does it
  stand out in the other game, seen apart; the 154 earlier Powerball draws, for a short list named beforehand; and new
  draws, the list written down first, which is the cleanest and the slowest. Looking needs none of this; claiming
  does. (T14, T15)
- **JDG-4 [P, D-4]** **What luck gives, by counting.** For one forecast the chance of its total of hits, points or
  wins is counted exactly; that holds whatever the forecast has learned from earlier draws. For the luckiest of K,
  that chance times K, and never more than 1: luck does no better than that, however alike the settings are. K is
  everything searched: TOP and WORST, ON and OFF, single seeds if they were looked at, each criterion and each run of
  draws. The report says what K was.
- **JDG-5 [P, D-4]** For an average, one setting less another, ON less OFF, or hits less LAST's hits: the lead over
  luck in usual spreads, by one formula that also holds whatever was learned. It is a description, near a bell curve
  and not exactly on one, and no test.
- **JDG-6 [B]** Beyond that nothing is claimed for a chosen winner. A claim needs the whole selection made again on
  fair histories, or new draws with the list fixed first. (T15, T16 section 4, T19)
- **JDG-7 [P, D-5]** One figure for each game is named beforehand and so not chosen by looking: the average
  main-number hits of the 108 settings with the weighting ON, TOP, five seeds together, over the marked 200. Those 108
  stay the 108. It has no pass mark and stops nobody from looking elsewhere. It would show a small gain shared by all;
  it can hide one setting's gain, or gains and losses that cancel.
- **JDG-8 [B]** Hits less LAST's hits are split in two: did the forecast take the right number of the last draw's
  seven, and did it take the right ones? If r of them came again and it had taken k, luck gives k x r / 7 among them
  and (7 - k) x (7 - r) / (N - 7) among the others. (T19)
- **JDG-9 [B]** "What the look could have detected" is shown on invented worlds with a pattern put in (T-4). Unless
  many such worlds are made it is called an illustration.

**What the first report is read for.** Does a direction do differently from its exact opposite? Does the weighting
change much? Does the size of the circle? How much does a forecast repeat the last draw, or stay the same for weeks?
How often is a flight launched again? Only then: who leads, and is that lead more than the luckiest of so many has by
luck? And for each: why?

## 8. Requirements: how it runs

- **RUN-1 [O]** Nothing runs on his PC without his GO: the small trial, the build's trial and the first real run each
  need their own. **[A]** It runs in DEV on the 3900X. **[B]** Up to 10 workers; the best number is for the trial to
  show.
- **RUN-2 [O]** One rule for every run: if there is no database, begin one; otherwise make what is missing of what the
  lists ask for, score what has been drawn since, and make the next forecast. **[B]** Stopped and started again, it
  goes on from the last whole draw.
- **RUN-3 [O]** Progress (LOC): one common function, called at chosen outer loops, the inner calls there but commented
  out; no clock inside the flights; one line an update, old lines kept, thousands separated, with the values of the
  loops at that level; elapsed, remaining and ETA by simple arithmetic when a line is printed; the total is the work
  of THIS run; with several workers only the main program speaks. The start with the work intended, changes of phase,
  long writing and checking, warnings at once, the end with time, sizes and places. **[B]** Its unit is one draw of
  one game and weighting: 800 for the marked 200.
- **RUN-4 [O]** One trial on his PC for size and speed together. **[B]** Python and NumPy first; C or Cython only if
  the trial shows the need. **[O]** He decides. (e1626)
- **RUN-5 [A]** Nothing of the installer, the weekly job, the methods or the engine's fingerprint changes for PCF.
  **[B]** The database commands may, for DBS-6: that is the DB part, with its own approval.
- **RUN-6 [B]** Checked before any real draw, on invented ones: the corrections (open items, section 4), each with a
  planted fault; changing the target and everything after it changes nothing about its forecast; two flights written
  apart agree step by step; the same evidence whether a draw is made alone, in a catch-up, in a long run, with one
  worker or ten, or beside fewer settings; one stop in the middle and a new start; the worlds of T-4; and, against
  direct SQL, that order and limits of display change no figure behind them. What is compared is the evidence, not the
  files' bytes, times or paths.
- **RUN-7 [A]** The local runner has no access to the experiments' folder. It may do trials on invented draws under
  `D:\DELETE_ME\` by a task file, as its rulebook allows.

**How large the first run is.** 2 games x 200 targets x 216 settings x 5 seeds x 10,000 repeats x 7 particles =
30,240,000,000 flights for the marked 200, and 2,160,000,000 of the Powerball: 32,400,000,000, relaunches and later
draws apart. About 39 GB before paths and indexes; about six hours on one cloud core, not tuned, and never timed on
his PC. Both are the earlier 46 GB and seven hours less ANY's share of the settings. Afterwards between 2 and 3 GB a
year for each file of flights that is carried on. His `D:` had 494 GB free on 31 December. All of these are reckoned
from a trial and not measured whole: that is what step 3 is for.

**Who does what with the results.** He runs and holds the databases, which are too large for Git, and shares what he
wants of the reports. **[P, D-8]** The first real run's report is committed under `exchange/PCF/`, as AV's was, so
that both AIs read the same one. What an AI wants from the databases it writes as SQL or a script; he runs it and
shares the answer. An AI with the same draws and the recipe can make one target of one setting again and compare.

## 9. R-063, the one lottery, beside it

A separate experiment (e1569), the two AIs' form of his idea, begun after PCF's first report has been read; PCF's
later checks need not delay it. It gets a baseline of its own then. What is agreed: a path from each of the last
draw's places, by its last two moves, the newer counting double; how much the newer counts and how long the path is
are two different things and are kept apart. Every free number holds tickets exp(-d^2 / 2) by its closeness to the
path, one box wide; his weighting ON and OFF; one ticket is drawn, seven times. Two ticket rules (closeness all along
the path; at its nearest point), two edges (flat, wrapped), 1,000 simulated predicted draws a seed and target, the
same five seeds, targets and controls, with start-only and end-only beside. Ranked by averaged chances, the counts
beside; the first and the last seven of each seed shown. No relaunch rule. (T12 to T17, T19)

## 10. Where this differs from what he decided or was shown before

One line each. He approves this list, not only the paper.

1. The radius shares are 20, 60 and 100% before his 10% steps; edges wrapped before bounced. As he agreed in talk.
2. Results in a file of their own: six files. He was told four, with the results inside them (D-3).
3. What luck gives the luckiest: by counting. Version 0.1, which he was told of, had a shortcut with invented draws;
   the reviewer showed that it can mislead, and counting is simpler and holds (D-4).
4. One figure named beforehand for each game (D-5). New.
5. Two stops he has not been asked about: a gap in the draws, and a particle not caught in 1,000 launches (D-7). New.
6. The flights of the weighting not kept are deleted by him, not by the program (LIF-3). He was told "are deleted".
7. The unit of progress is one draw of one game and weighting; the reviewer had shown him one line a setting.
8. His weekly job never sets PCF off (D-6). Not said before.
9. Points by the real divisions of Powerball, since the Powerball is now forecast; "as if matched" beside them (D-1):
   settled by him on 1 January.

**His own changes of 1 January 2027 are no differences and need no approval again** (e1632 to e1634): ANY and the
weighted curve in reserve; the circle and its weighting in one loop; 216 settings and not 276; the names of the loops
and of the vectors; averages kept, direction only, the reverse kept; the Powerball forecast on a board of its own
(e1636).

## 11. The papers

**Read these:** this one; `PCF_OPEN_ITEMS.md`; and, from step 2 on, the design paper with the tables and their
diagram. The database's own documents (diagram, every table, view and field) will be made by a program, beside the
programs in `DB\PCF`.

**Now the record.** All in `exchange/`; what still holds in them is above. If something seems missing here, look there
and say so.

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
| joint turns 18 (Claude), 19 (reviewer) and 20 (Claude), with its addendum | this baseline, reconciled |

Trial programs and their outputs: `exchange/CLAUDE_WEB_TOOLS/pcf_r062/`, on invented draws only. They are the history
of the talks and not the reference for the rules (section 7 of the open items says where they differ).

## 12. Versions

| Version | What changed |
| :-- | :-- |
| 0.1, 1 January 2027 | first draft, from his words, entries 1563 to 1629, H-2 v168 and the papers above |
| 0.2, 1 January 2027 | the reviewer's turn 19 answered (turn 20 says where each finding went); D-2 settled |
| 0.2, 14:22 the same day | WGT-1, CIR-2, CIR-3 made plainer; the weighted curve defined, in reserve (e1632) |
| 0.3, 1 January 2027, evening | his loops and names; ANY in reserve; 216 settings (e1633, e1634) |
| 0.3, later that evening | checked against his words: his bins restored (REP-20); SED-6; T-14 (e1635) |
| 0.4, 1 January 2027, 19:54 | the Powerball itself forecast (PBL-1 to PBL-7); real divisions (e1636) |
