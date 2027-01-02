# PCF (R-062): the baseline. What it is, what it must do, and how its results are read

**Version 1.2, 2 January 2027, 21:44:** v1.1 with EVD-11, every recipe's own lasting ID, as the owner asked that
evening (RAT-209, e1675). **Version 1.1, 2 January 2027, 17:42:** v1.0 with two tiny limits in FLT-3 that the owner
approved then (RAT-207, e1669): "1 yes as recommended ... 2 ok". **Version 1.0, 2 January 2027, 16:00. RATIFIED BY THE
OWNER with the design (RAT-206, e1665):** "Ratified, and GO for 7a". It is v0.9 with the eleven differences of the
design's section 2 and his decisions of that afternoon put in, so that the two papers say the same; section 12 lists
them. Before it: v0.8 was ratified at 00:03 (RAT-204, e1648), and v0.9 took in no rough trial of its own (RAT-205,
e1654) and past sevens by SQL (e1650). One of two living documents. The other, `PCF_OPEN_ITEMS.md`, holds the roadmap
and what is still to be decided, done, looked into or kept for later. How it is built: `DESIGN/PCF_DESIGN.md`. Between
them they are meant to be all that anyone needs; section 13 says which older papers are now only the record. Nothing
here builds or runs anything. Written on Opus, Fable not being available.

**Since 0.5 PCF is two experiments.** **A, R-062A, single prediction:** each combination of the loops makes ONE
prediction for a draw. **B, R-062B, aggregated prediction:** each makes 10,000 (provisional), and their counts are
added up into one forecast. **The two are separate and run independently of each other, and both use the real draws
alone:** the real earlier draws to forecast from, the real result to score against. Random numbers decide in both
whether a particle is caught, and under ANY which way it flies. Invented draws are for testing the programs. A is made
first. They share the rules of section 4 and one program; each has its own command, databases, folder, reports and
name, and neither ever starts the other. Section 12 lists every difference from what the owner decided or was shown.

**How to read a requirement.** Each has a code, a mark and its source.

- **[O]** the owner's own word or decision. **[A]** put to him and agreed by him, or agreed by all three on 29
  December. **[B]** agreed by both AIs for the design. **[P]** proposed, not agreed: its number in `PCF_OPEN_ITEMS.md`
  follows. A mark in the middle of a clause holds from there on.
- A rule that holds for one of the two experiments says so; otherwise it holds for both.
- `e1574` is an entry of `exchange/DECISIONS/DECISION_LOG.md`; `T15` a joint turn; `RPT` the reporting addendum and
  `LOC` the paper on location and progress (section 13); `REM` his words in `exchange/OWNER_REMINDERS.md`, R-062.
- **If this document and his words ever differ, his words stand,** and the document is wrong and is put right.

## 1. The question, and what we expect

If each number is a place on a flat board, and seven particles are sent off from places and in directions taken from
earlier draws, and each is caught, by chance, by the fields it passes through: do the numbers that catch them come up
in the next draw more often than luck allows? **A asks it of the seven that one run catches. B asks it of the seven
that are caught most often when the run is made 10,000 times.**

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
    B["Seven starts, directions and paths<br/>for each start, history and vector"]
    C["Each number's weighting, when ON<br/>max(times drawn, 1) / times expected"]
    S["Random numbers<br/>from five NIST pulses"]
    D["Seven particles, one after another,<br/>then the Powerball's own:<br/>straight on, round the edges, to a catch"]
    X["A: one prediction<br/>TOP = the seven caught first<br/>go on: WORST = the seven left last"]
    Y["B: 10,000 predictions, counted<br/>TOP = caught most often<br/>WORST = caught least often"]
    P[("A's databases<br/>every flight and circle met")]
    Q[("B's databases<br/>counts, no single flights")]
    T["The actual draw"]
    R["A's reports"]
    U["B's reports"]
    A --> B --> D
    A --> C --> D
    S --> D
    D --> X --> P --> R
    D --> Y --> Q --> U
    T --> P
    T --> Q
```

For each game by itself, for each target draw, for each combination of the loops:

1. Take the draws before the target and nothing else.
2. Work out where the seven particles start, in what order they go, and which way each flies.
3. Work out how large each number's circle is.
4. Let the particles go one at a time. A particle flies straight from the centre of its start number's box. For each
   circle it passes through, chance is asked once, at the point nearest that circle's centre: 100% at the centre, down
   in a straight line to 0% at the edge. Caught: that number is taken, and the next particle goes. Not caught: it
   flies on. In the game Powerball one more particle then does the same on a board of its own.
5. **A:** the seven caught are the prediction, TOP. The same particles then go on until only seven numbers are left:
   WORST.
6. **B:** do step 4 10,000 times over, all numbers free again each time. Count how often each number was caught. The
   seven caught most often are TOP, the seven caught least often WORST.
7. Only when both are finished, score TOP and WORST against the actual draw.

**The loops, outermost first** (talked through with him, e1633, e1634 and e1639). The names are the ones to be used in
the lists, the database and the reports; a report may shorten a heading.

```
FOR GAME                                    POWERBALL, OZ_LOTTO                                 2
  FOR SEED                                  the five NIST pulses                                5
    FOR TARGET_DRAW (the real one)          the marked 200, then each new draw                200
      FOR STARTING_NUMBERS_TYPE             LAST_DRAW, MOST_DRAWN, LEAST_DRAWN                  3
        FOR PRIOR_HISTORY_LENGTH_CONSIDERED   RECENT, ALL                                       2
          FOR INITIAL_VECTOR_TYPE           EXIT_PLACE_AVERAGE, EXIT_PLACE_AVERAGE_REVERSED,
                                            SAME_NUMBER_AVERAGE, ANY                            4
            FOR CIRCLE                      small_radius_unweighted, small_radius_weighted,
                                            large_radius_unweighted, large_radius_weighted      4
              FOR RADIUS_SHARE              20%, 60%, 100%                                      3

   A (R-062A)                                      B (R-062B)
                                                   FOR REPEAT   1 to 10,000
     FOR PARTICLE  1 to 7, each to a catch            FOR PARTICLE  1 to 7, each to a catch
     IF POWERBALL  one more, on its own board         IF POWERBALL  one more, on its own board
     -- that is TOP --                                -- add to the counts --
     go on with the same particles                 -- rank the counts: TOP and WORST --
     until seven numbers (one) are left            -- the same for the five seeds added up --
     -- that is WORST; now score both --           -- now score them --
```

**Every combination of the loops is ONE prediction** (the owner, 21:25 to 21:30, e1639). The seed is a parameter like
the others, and stands at the top, as he first put it: "iterating all that over our chosen NIST seeds" (e1575). So for
each game and target draw there are 276 settings and, with the seed, **1,380 predictions**; over the 200 draws 276,000
a game. In B each of the 1,380 is a forecast made from 10,000 repeats, and beside them stand the 276 of the five seeds
added up; the two kinds are both kept and scored, and never mixed in one figure. ANY with LAST_DRAW uses no history
and stands once, hence 276 and not 288.

The order of the loops changes no result, so the program may run them in another. **Fixed, and no loop in the first
run:** the wrapped edge; RECENT's 25 draws and its half for every three; the weighting over every earlier draw at its
whole percentage; 1,000 boxes and one radian; the tie order.

**The two beside each other**

| | A, R-062A, single prediction | B, R-062B, aggregated prediction |
| :-- | :-- | :-- |
| What is scored | the ticket that one run catches | a ticket made from the counts of 10,000 runs |
| WORST | the seven left last | the seven caught least often |
| Evidence | every flight, every circle met | counts, bins, first and last ticket of each seed |
| All 200 draws of both games (trials, one cloud core; more workers, less) | about 10 minutes, 1.3 GB | under an hour, 1.1 GB |
| When | by his command; weekly once he has tried it | by his command, very infrequently; by itself on the i5 is his leaning (open items, I-10) |
| Made | first | after it, on its own merits |
| Draws used, to forecast from and to score against | the real ones | the real ones |

## 3. Words

| Word | Meaning |
| :-- | :-- |
| actual draw | a real, historical outcome |
| target | the draw being forecast |
| setting | one value of each: starting numbers, history, vector, circle, radius share |
| combination | a setting with its seed: what makes one prediction |
| recipe | all that is needed to play a result again: combination, inputs, launches, versions; in B the repeats |
| simulated predicted draw | one run: seven particles caught one after another, and the Powerball's own |
| single prediction (A) | one simulated predicted draw, itself the ticket that is scored |
| repeat (B) | one of the 10,000 simulated predicted draws behind a forecast. A has none |
| aggregated prediction (B) | the forecast made from all its repeats together |
| TOP | A: the seven caught first. B: the seven caught most often |
| WORST | A: the seven left last. B: the seven caught least often |
| particle flight | one particle's journey from launch to capture, relaunches included |
| encounter, or circle met | a number's field that the path passes through; empty boxes crossed are not listed |
| exit place | first to seventh number out of the barrel |
| box | the unit of length: the side of one place on the board |
| usual spread | one standard deviation of what luck gives |
| rank of a recipe | its place by score over many draws; not the rank of a number within B's counts |

## 4. Requirements: the rules that both share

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
- **DRW-6 [B]** The draws come from the finished, checked R-052 results database of each game that goes furthest, read
  only, held to the tree's own accepted results as the study AV does it: main numbers in drawn order
  (`dnm_drawn_order`), the Powerball, and Oz Lotto's three supplementaries, these for scoring alone. Which database,
  and exactly which draws, is written into the recipe and can be read again even when that database is gone. **[O]**
  (2 January 2027, 15:25, e1663) If that database is behind the tree's results, or was built from others, PCF stops
  and names `DB_BUILD.bat`. **[A]** (D-7, e1643) If a draw is missing, at the beginning or in the middle, PCF stops
  and says which: a move across a gap would be wrong.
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
- **LCH-2 [A]** **STARTING_NUMBERS_TYPE**, three values (e1574; names e1633). **The exit place of the last two [O]:**
  the place where that number last came out, looking through ALL earlier draws, even when RECENT picked it (settled 1
  January 2027, e1642; both AIs' records agree).

| Value | The seven | Launch order | Exit place used for the vector |
| :-- | :-- | :-- | :-- |
| LAST_DRAW | the last draw's | as they came out | its own |
| MOST_DRAWN | most drawn | most drawn first | where that number last came out, in any earlier draw |
| LEAST_DRAWN | least drawn | least drawn first | where that number last came out, in any earlier draw |

- **LCH-3 [A]** **INITIAL_VECTOR_TYPE**, four values. It gives the direction at launch. A move is so many boxes down
  and so many across, from one draw to the next, at one exit place. (Names and values: e1634)

| Value | The direction |
| :-- | :-- |
| EXIT_PLACE_AVERAGE | the average of that exit place's moves, carried on (was ONWARD) |
| EXIT_PLACE_AVERAGE_REVERSED | the exact opposite (was BACK) |
| SAME_NUMBER_AVERAGE | the average of the moves made after that NUMBER's own earlier appearances (was OWN) |
| ANY | one of 360 by pure chance: the control for direction (LCH-9) |

- **LCH-4 [A]** In SAME_NUMBER_AVERAGE every earlier appearance counts, in whatever exit place; each move goes from
  that number to the next draw's number at the exit place where it had come out. The three are averages and not single
  moves: a single move runs from centre to centre, and would leave nothing to chance. (e1634) With ALL that is still
  partly so, and with RECENT now and then: T-14.
  - An example: number 23 is the most drawn and last came out fifth. The particle starts at the centre of box 23. If
    the fifth numbers out were 8, 23, 12, 30, their moves are 8 to 23, 23 to 12 and 12 to 30: EXIT_PLACE_AVERAGE is
    the average of all such moves, REVERSED its opposite. SAME_NUMBER_AVERAGE asks what followed 23 each time it came:
    here 12, and another time, when 23 came second, the next draw's second number. (T21)
- **LCH-5 [A]** **PRIOR_HISTORY_LENGTH_CONSIDERED**, two values, with two jobs (names e1633):

| Value | Picking the most and least drawn | Averaging the moves |
| :-- | :-- | :-- |
| RECENT | counted over the last 25 draws | every earlier move, each counting half of the one three later |
| ALL | counted over every draw before the target | every earlier move alike |

- **LCH-6 [A]** In SAME_NUMBER_AVERAGE "three later" means three later APPEARANCES of the number, not draws (REM,
  21:06). With LAST_DRAW there is nothing to pick, and only the second job applies. Every value of the three goes with
  every other, 3 x 2 x 3 = 18 combinations, and ANY with each start and history, but once only with LAST_DRAW, where
  no history is used at all: 5 more. So 23. (e1639)
- **LCH-7 [A]** Only the DIRECTION of an average counts, not its length (e1634). **[B]** The moves are averaged as
  they are, in boxes, down and across, and the direction is taken after that: an average of two boxes to the right and
  one down points just so, two across for each one down. Three cases without a direction, each flagged and counted
  apart:
  - a LEAST_DRAWN start that has never been drawn: its exit place is kept empty, and that of its launch order is used
    for the vector;
  - SAME_NUMBER_AVERAGE for a number with no earlier move to go by, because it never came or came only in the last
    draw: the direction of EXIT_PLACE_AVERAGE is borrowed, at its real exit place if it has one;
  - an average that comes to nought: **[O]** the first launch is one radian clockwise from straight right (e1582).
    Nought means shorter than a million-millionth of a box (RAT-206). This comes last, after any borrowing. **[B]**
    REVERSED then takes that same heading, not its opposite.
- **LCH-8 [B]** So, at one target, a start, history and vector give one set of seven starts, directions and paths, the
  same for every seed, circle and radius share, and in B for every repeat; only what catches differs. Under ANY the
  directions come from the seed, and in B are new in each repeat.
- **LCH-9 [O]** **ANY is in the first run, in A and in B** (e1639: "so ANY in both A and B"). It is the control for
  direction: if the others do no better than ANY from the same starts, no gain from direction has been shown; that
  does not prove that direction does not matter. **[A]** One of 360 directions, the middle of each degree, chosen
  afresh for each particle, and in B for each particle of each repeat; the same for all starts, histories, circles and
  shares of a target and seed (e1582). **[B]** It comes from a run of random numbers of its own, so that a change of
  circles cannot move a heading (T23).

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
  before the target, worked out afresh at each one; a number never drawn counts as drawn once (WGT-3). Expected, for
  the main numbers: 7 x the draws counted / the numbers in the barrel (for the Powerball: PBL-3). Drawn 10% more often
  than expected: a circle 10% wider. The whole percentage, no cap and no softening: "it'll be bumpy at the start but
  even out". (e1576; kept so on 1 January 2027, e1632) **[B]** So a number's radius is circle x share x weighting. The
  first two are the same for every number and every draw of a setting; the third is the number's own, new at each
  draw. The large circle at 60%: 0.424 of a box, 0.467 for a number drawn 10% more often, 0.382 for one drawn 10% less
  often.
- **WGT-2 [O]** ON and OFF are in the values of CIRCLE: weighted, and unweighted (then 1). ON is what he starts from.
  Both are run, then compared at once: REP-12. "If they turn out much the same, I'd keep on". (REM, 21:32 and 21:34)
- **WGT-3 [O]** **For the weighting a number never drawn counts as drawn once** (1 January 2027, 23:59, e1647), so
  every number always has a circle: no position may have "a 0% capture probability distribution" everywhere in it
  (23:54). It holds for the main numbers and the Powerball, and for the weighting alone: in counting the most and the
  least drawn such a number still counts as never drawn. What is stored is the true count, 0; no appearance, exit
  place or move is made up for it, and LCH-7 holds. Until then the two AIs had given it no circle, without asking him.
  In the marked 200 real targets it never comes to that: every number had come at least twice before the first of them
  (`lightest_weights.py`; suggestive).

### The flight

- **FLT-1 [O]** Seven one after another. A number that has caught is taken for the rest of that simulated predicted
  draw. **[B]** A particle passes through a taken circle; no chance is asked, and it is recorded as met. The next
  simulated predicted draw starts with all numbers free.
- **FLT-2 [A]** At launch only the start number's OWN centre is passed over. The particle may be caught there on a
  later way round. The other six start numbers are ordinary places. Without this PCF repeats the last draw (6.9 of 7).
  (T14, T15)
- **FLT-3 [B]** A circle is met if the path's nearest point to its centre is strictly nearer than its radius, ahead of
  the launch, and no more than 1,000 boxes on. Touching the edge exactly is not a meeting. (T15, T19) The 1,000 boxes
  are measured in whole millionths of a box, as in FLT-4; a path that comes nearer to a centre than a
  thousand-millionth of a box goes through it. (RAT-206) **[O]** A computer's sums are off in the last digits, so two
  more limits: a circle is met only if the path comes inside its edge by more than a thousand-millionth of a box, and
  otherwise it has only been touched; and "ahead of the launch" begins at the first whole millionth of a box. They
  hold for every direction and every board: "we cannot avoid 45 degrees vectors on the basis we may change geometries"
  (2 January 2027, 17:42, RAT-207, e1669).
- **FLT-4 [B]** Circles are asked in the order of those NEAREST POINTS, not of where the path enters them. Each time a
  free one is met there is one fresh chance; a circle missed may be met again on a later way round. Circles reached at
  the same instant go by the tie order (RNK-3), and the first that catches ends it. (T17, correction 3) The same
  instant means: the same distance flown when rounded to a millionth of a box. If two images of ONE number are reached
  at the same instant, as can happen on a wrapped board when its circle is very large, each is asked by itself, by the
  row and then the column of its box. So the order along a path is one fixed order, whichever circles are asked for.
  (T21, T25, T26; open items, T-1)
- **FLT-5 [O]** A flight not caught within 1,000 boxes turns ONE RADIAN clockwise and is launched again from the same
  start, as often as needed; no random number is used. Captures already made stand. (REM, 21:06)
- **FLT-6 [B]** Every launch CAN reach its full 1,000 boxes. One that catches ends there, and nothing beyond is
  recorded; one that fails has flown the whole 1,000. (T17, correction 1; T19)
- **FLT-7 [B]** Headings are the first heading plus a whole number of radians, never added up step by step. **[A]**
  (D-7, e1643) His turning by one radian (FLT-5) goes on as often as needed; the one limit to it is that a particle
  still not caught after 1,000 launches, so after 999 turns, stops the run, which says which one; what was finished
  stays. It is never awarded a number and never left out. This should never happen; if it does, it is looked into
  before anything else: in a trial of all 200 invented draws of both games, 24 million flights of A with its WORST, no
  flight needed more than three launches.

### The Powerball itself

- **PBL-1 [O]** In the game Powerball one more particle flies in every simulated predicted draw, after the seven, on a
  board of its own: "the powerball also needs to use those parameters in its own single-ball space to predict an
  occupied spot, likely after the particles loop" (1 January 2027, 19:39). What section 4 says holds for it too,
  unless it is said otherwise here.
- **PBL-2 [B]** Its board: 4 rows of 5, number 1 at the top left, wrapped round. A move of exactly two rows is as
  short up as down, and counts as none up or down; what it has across stays. How often that leaves no move at all is
  counted.
- **PBL-3 [A]** It goes by the history of the Powerball alone: it starts from the last, the most or the least drawn
  Powerball; there is one exit place, so EXIT_PLACE_AVERAGE is the average of the moves from each Powerball to the
  next; when weighted, its circles go by max(times drawn, 1) / (earlier draws / 20), as in WGT-3. Under ANY it has a
  heading of its own.
- **PBL-4 [B]** It has its board to itself: no main number is taken on it, and it takes none of theirs. Its random
  numbers and its tie order are its own, so the main numbers' flights are the same with it or without it.
- **PBL-5 [A]** In A the Powerball caught is TOP, and the one left last WORST; in B the one caught most often and the
  one caught least often.
- **PBL-6 [A]** "Powerballs right" is a column of its own, and never added to the main numbers' hits.
- **PBL-7 [B]** In B nothing on its board is ever taken, so each Powerball's chance along a path can be worked out
  exactly. On chosen invented cases the counts are set beside it, as a test of the program; they need not agree to the
  last one.

### Chance

- **SED-1 [O]** Five seeds: NIST Randomness Beacon pulses of 31 October 2026, 10:30 UTC, and the same minute on 1, 2,
  3 and 4 November, fixed by that rule before the values were read (e1575).
  `exchange/CLAUDE_WEB_TOOLS/pcf_r062/nist_seeds/`.
- **SED-6 [O]** What a seed is for: it starts a run of random numbers, and each time a particle meets a free circle
  the next number, between 0 and 1, decides. Below the chance at that point: caught. Otherwise: missed, and it flies
  on. The same seed gives the same numbers, so every capture can be played again. (1 January 2027, 19:36) **[B]**
  ANY's headings come from the seed too, by a run of their own. The tie order comes from none of the five (RNK-3).
- **SED-2 [O]** In the loops the seed is a parameter like any other, and each seed's prediction is ranked and scored
  (e1639). **[B]** Five seeds are not five times the evidence: they play the same draws again. In B the counts of the
  five are added up as well, and that answer stands beside the single ones (e1636).
- **SED-3 [O]** FRESH seeds, which nobody can know beforehand, are allowed for looking. **[B]** Each is made by the
  PC's own source of chance, written down before it is used, and has files of its own; its results are never mixed
  with the five. (RAT-206)
- **SED-4 [B]** Separate runs of random numbers, by name, for each use (catching, ANY's headings, the tie order),
  game, barrel, target and seed. The tie order alone is the same for all seeds (RNK-3). None depends on later draws,
  on the order of the work, on how many workers there are, on which settings are run beside it, on what is recorded or
  on a file's name. (T15, T23)
- **SED-5 [B]** Every combination begins its target's run at the beginning, so settings are compared on the same
  chances until their flights part; after that they need not match. (T14, T19) **Each repeat of B has a run of its
  own,** and B's first uses the same random numbers as A's one prediction. That is only a check of the program: B's
  first repeat must give A's TOP, number for number, the forecast Powerball with it (it ends before A goes on for
  WORST). B works it out by itself and takes nothing from A. And the first 1,000 repeats are the same whether 1,000 or
  10,000 are made; and a taken circle uses no random number. Tried on invented draws: the same in all 12,960 cases
  looked at (`b_streams.py`). It about doubles B's time.

### Ties

- **RNK-3 [A]** One shuffled order of the numbers for each game, barrel and target, from a source apart from the five
  seeds, settles every tie: starts, ranks, frequency, circles met at once. The same order whichever seeds and settings
  are looked at. **[B]** Equal counts are still SHOWN as equal. (REM, 21:06; T15, T21)

### The grid

- **GRD-1 [O]** 23 combinations of start, history and vector x 4 circles x 3 radius shares = **276 settings a game,**
  216 with a direction from history and 60 with ANY; half of each weighted. With five seeds 1,380 combinations.
  (e1639)
- **GRD-2 [O]** Each loop reads its values from a list that he can shorten, to one value if he likes, lengthen or make
  finer without touching code. New settings are added beside the old. The lists are kept with every run. (e1581)
- **GRD-3 [A]** Every setting ever tried is counted.
- **GRD-4 [A]** Beside every result, not as loops: LAST (the last draw's seven again; not the same as starting from
  LAST_DRAW); plain frequency so far, TOP and WORST (for the Powerball likewise the last one and plain frequency),
  which is the order his weighting gives with no geometry; and blind luck (section 8).

## 5. Requirements: A, the single prediction (R-062A)

- **SNG-1 [O]** One run is one prediction: "we use it on a draw (including its prior draws data) once to perform
  calculations and form a single prediction of a draw (x numbers) once for each combination of the nested FOR
  parameters" (1 January 2027, e1638). The seven numbers caught are **TOP,** with the Powerball caught on its own
  board. Nothing is added up, and no average of five seeds stands for a setting.
- **SNG-2 [O]** **A has a WORST too:** "I want a worst in A ... you and chatgpt can figure out a reasonably valid way
  ?" (e1641). **[A]** Both AIs' way (D-9, "yes of you and chatgpt both agree on it", e1643; the reviewer agrees, T25):
  go on with the same run. When TOP is complete on both boards, the same seven particles are launched again and again,
  in the same order, from the same starts, in the same first directions (ANY's too), with the same run of random
  numbers, numbers once taken staying taken, until seven numbers are left. **Those seven are WORST.** On the
  Powerball's board its particle goes on until one is left. So 28 of 35, 40 of 47 and 19 of 20 are caught. A new round
  for a particle is another thing than a flight's turn by one radian after 1,000 boxes, and is recorded as such.
- **SNG-3 [B]** Since every number has a circle (WGT-3), the run goes on until seven (one) are left, subject to the
  stop of FLT-7. Tried on invented histories with up to nine numbers never drawn: always 19 of 20 and 40 of 47 caught,
  no flight needing more than nine launches (`drawn_once.py`). A circle does not promise a catch: the stop stays.
- **SNG-4 [B]** TOP and WORST are the two ends of ONE order, the order of capture. WORST means "the last left by this
  run", and nothing more: not the seven least likely by exact chance. The seven have no order among themselves. In a
  fair draw WORST is a ticket as good as any.
- **SNG-5 [B]** TOP is the same whether or not the run goes on for WORST. The actual draw is looked at only when both
  are finished.
- **SNG-6 [B]** One line in A's report says what one prediction is: in the trials two seeds' tickets for one setting
  share about 4 of 7, TOP and WORST alike, so the dice have a large part in any lucky recipe of A.

## 6. Requirements: B, the aggregated prediction (R-062B)

- **RNK-1 [B]** 10,000 repeats for each seed, PROVISIONAL. That the simulation be repeated and the numbers ranked is
  his idea, as the reviewer noted it on 29 December in the reviewer's words. The number is the AIs'. **[O]** It is a
  line in the lists, any whole number, and 10,000 if the line is missing (2 January 2027, 14:34, e1659); each number
  has a database of its own, with the number in its name. **[B]** The first 10,000 are the same ones whatever the
  number. It is settled when ANY has been measured too: without ANY two seeds share 6.9 to 7.0 of the TOP seven at
  10,000, and 6.8 to 6.9 at 1,000.
- **RNK-2 [A]** The counts are ranked once for each seed, and once for the five added up. TOP is the first seven and
  WORST the last seven of ONE order; for the Powerball the first one and the last one of its own order. WORST is a
  ticket like any other and is scored the same way.
- **RNK-4 [B]** Counting comes first. Ranking by exact chances is a later check. (T15)
- **RNK-5 [B]** **Many numbers are never caught in 10,000 repeats, and then the tie order gives the seats of WORST.**
  In a trial without ANY: 4 of 35, 13 of Oz Lotto's 47, and 13 of Powerball's 20; the edge of WORST fell between equal
  counts in about 20, 80 and nearly 100 of 100 cases. TOP had no such ties. It is no fault of the mathematics: nought
  means "not seen", and the ticket is valid. But it limits what WORST says. So with every WORST the report shows the
  count at its edge, how many numbers share it, and how many seats the tie order gave, as "1 of 13 by tie order". The
  tie order being the same for all settings, many settings then have the same WORST Powerball: that is said too. (T23)
- **RNK-6 [A]** The first and the last simulated predicted ticket of each seed are kept and can be looked at beside
  each other, which he had asked for (the same note, in the reviewer's words). They are examples, are not scored, and
  their flights are not kept.

## 7. Requirements: what is kept, and where

- **EVD-1 [O]** **A keeps ALL the evidence:** every flight of every prediction, ANY's too: "I had discussed with
  claude the need to have those available in the db in full for analysis." (REM, 21:06). What a report shows never
  limits what is kept. **[B]** The flights that go on for WORST are kept just as whole as TOP's (T23). **[O]** **B
  need not keep single flights:** his thought was "the same structures but some writes using B flag "no"" (e1638).
  **[B]** By default it keeps none. EVD-10 says what B keeps.
- **EVD-2 [O]** For any flight of A, by plain SQL, with no other program and no random number (e1579 and the addendum
  to T15):
  - which run, source, game, target, setting, seed and particle, its place in the launch order, its place in the order
    of capture, and whether it was for TOP or went on for WORST;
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
  stopping place. A forecast is the same made alone, in a catch-up or in a longer run, recorded or not. (T17,
  correction 5)
- **EVD-6 [B]** Kept ready as tables, so that ordinary questions answer at once: for each prediction TOP and WORST,
  hits, repeaters and newcomers, divisions and points; in B the count and rank of every number, by seed and together;
  and, by chance in bins, how many circles were asked, missed, caught and passed because taken (REP-20).
- **EVD-7 [B]** Each forecast keeps the day and time it was made and the last draw its database held. It is marked
  "result already there" if the outcome was in that database, and otherwise "result not there yet" (RAT-206; until
  then RETROSPECTIVE and OUTCOME ABSENT FROM THE SOURCE). That and the time say where it came from, and do not prove
  that it was ahead of its draw: a tree that is weeks behind makes no real forecasts. A saved forecast is scored as
  saved, and never made again for scoring. (T21)
- **EVD-8 [A]** Only the random numbers themselves are not kept; what each of them decided is, in A.
- **EVD-9 [B]** **How A's evidence is kept whole and still small.** Many flights share a path. So each path is stored
  once, with the boxes on it that some flight met; for each target and circle each number's radius, or what it is made
  of; and for each flight the very box where it ended. That box is named by its launch and its place on the board
  unrolled, rows and columns counted on beyond the edges, so that two images of one number are never taken for each
  other; what the flight met before it follows from the fixed order of FLT-4 and is never guessed from a distance.
  From these a view gives back every circle met, in order, with MISSED, ALREADY TAKEN or CAUGHT; launches that met
  nothing, headings, distances, source moves and flags likewise (EVD-2, EVD-3). A wider circle added later brings its
  own boxes, and changes no old flight (EVD-5). **What was tried** (`a_whole.py`; invented draws, 276 settings, WORST
  and ANY in it, 200 targets): Powerball 427 MB in 135 seconds, Oz Lotto 455 MB in 166, on one cloud core, writing
  included, for about 254 and 226 million circles met. 1,983 orders of capture, picked by chance, were told by SQL and
  set beside the run: in all 1,150,263 circles met the place in the order, the number and the outcome were the same,
  and the chance to within rounding. That is a pilot's storage and a pilot's order of ties; it did not try every field
  of EVD-2. The real tables are designed in step 2 and must pass that whole.
- **EVD-10 [B]** **What B keeps:** the recipe with the number of repeats; for each target, setting and seed every
  number's count, noughts too, whole and by halves, and the five seeds added up; ranks, ties and the seats given by
  the tie order; the bins; how many flights were launched again, had no direction or passed a taken circle; the first
  and the last simulated predicted ticket of each seed; TOP, WORST and their scores. These are added up while it runs.
  A question about a single flight of B cannot be answered from its database, and the database and the report say so;
  it can be made again from the recipe.
- **EVD-11 [O]** **Every recipe has an ID of its own that never changes.** "I think we are going to need to assign
  each recipe (unique combination of setting choices) an enduring unique ID and show it in all relevant tables and in
  DB. Later If I spot something of interest I can use that specific ID to query specifics" (2 January 2027, 21:38,
  RAT-209, e1675). Every database has a table with a row for each: its ID, the setting and value of each loop, and the
  whole in plain English (21:44). The seed is one of the settings. The ID is made from the settings alone, so it is
  the same in both games, in A and B, and in every database; the design, section 11, says how.
- **DBS-1 [O]** The databases and reports lie outside the tree, on SSD, in the folder `R_062_PCF` under
  `experiment_db_root` of the tree's own `ENVIRONMENT.ini` (e1587). **[B]** There A's in `R062A` and B's in `R062B`.
  **[O]** No backup of a tree holds them: their safe-keeping is his own. Missing or wrong: the experiment refuses and
  says what to write. Its programs live in the tree's `DB\PCF`.
- **DBS-2 [O]** **Separate databases for A and B** (e1638), **one for each game: four files in all** (e1642). Each is
  whole in itself: results, recipes and what evidence the experiment keeps. **[B]** Their names say what they are even
  away from their folder: `R062A_SINGLE_POWERBALL_<stamp>.sqlite`, `R062B_AGGREGATED_10000_POWERBALL_<stamp>.sqlite`,
  and so for Oz Lotto; reports likewise. Each says inside which experiment and game it is; a command that is given the
  other's file refuses before it writes anything, and never goes over to the other experiment by itself.
- **DBS-3 [O]** **The same tables for both:** his thought of 1 January (e1638). **[B]** One definition, one
  dictionary, one diagram, one set of views. The run's own row says which experiment it is, how many repeats, and
  whether flights are kept. So an empty table explains itself: empty on purpose, missing, unfinished, or not fitting
  this experiment.
- **DBS-4 [B]** A draw of a game is written whole, for all the settings and seeds asked for, or counts as not made;
  stopped in between, the next run makes that draw again and no other. An answer of five seeds together is never given
  from fewer.
- **DBS-5 [O]** "good db documentation (ERD with crows feet, table/view/field descriptions etc) ... done here and
  updated as it evolves" (e1626). As good as R-052's, with keys and joins shown at both ends. **[B]** Made by a
  program from the database's own definitions, with a test that they agree; a draft in step 2, whole in step 5, made
  afresh at every change from step 7 on; a worked SQL example that follows one whole prediction of A (the seven
  flights, the Powerball's own, and the going on for WORST, with misses, taken circles and relaunches), and one that
  follows B's counts to a score; each table and field marked with the experiment it is for; third normal form unless a
  packed table is explained.
- **DBS-6 [B]** The commands he has for the R-052 database (query, open, Python) must be able to open these too, by
  the file's path, on the disk; not in memory (RAT-206, as for the study AV; he works on the disk). They go on opening
  the R-052 database when nothing else is asked for.

### What lives on, and what is made again

- **LIF-1 [B]** **The lists are the request.** A run makes, for every draw due, just what the lists in force ask for.
  What is not on them is not a gap.
- **LIF-2 [B]** A value taken off a list: all that was made with it stays, is reported as far as it went, and goes no
  further; but a forecast already saved for a coming draw is still scored. Put back on, it is caught up.
- **LIF-3 [B]** The program never deletes anything. Nor is there anything left that would have to go to save space:
  the flights of the weighting not chosen would have been some 22 GB, and A whole is now under one.
- **LIF-4 [B]** A database that he has moved or deleted is for the program one that is not there: the next run says so
  and begins a new one (RUN-2). All of it can be made again from the same draws and recipes. A report he has deleted
  is made again only when he asks.
- **LIF-5 [B]** A new database is begun beside the old one, which is left alone, only for: a change that can alter a
  forecast or a flight; another seed in the five; another number of repeats; another number, or another order of
  drawing, among the earlier mains, or **an earlier Powerball,** which since 1 January also shapes later forecasts
  (T21). **[O]** After a corrected draw the new one is made whole, and no old ticket is copied into it (2 January
  2027, 15:25, e1663; his words of 10 December, e959: the same draws always give the same forecasts, and if official
  results ever changed "we toss prod and start afresh"). **[B]** A corrected supplementary of Oz Lotto, or a mended
  scoring rule, only scores again, also when there is no new draw. A mended report or view makes nothing again.

## 8. Requirements: the reports

His direction of 31 December (RPT). Reports are made from the databases, never by simulating again, and never set off
a catch-up. A and B have reports of their own, each naming its experiment and saying in its first lines what makes one
scored ticket. What follows holds for both unless it is said otherwise.

- **REP-1 [O]** For each game, TOP and WORST together, with either to be chosen alone. Controls beside them, plainly
  marked.
- **REP-2 [O]** **The ranking by levels.** The values of the first parameter, all of them, ranked; under each the best
  5 of the second; under each of those the best 2 of the third and of every deeper one.
- **REP-3 [O]** **The Top 100,** a table of its own: the best whole recipes out of ALL of them, whatever the levels
  show or hide. In A these are combinations, the seed among them.
- **REP-4 [O]** He may put the parameters in any order, whatever order they were run in, the seed like any other; the
  first alone gives a plain ranking of that one variable. The limits (all, 5, 2, 100) can be changed. Branches begin
  closed.
- **REP-5 [O]** Both tables by each of four criteria: hits, then points; points, then hits; wins in a division he
  chooses, with all the divisions in view; and how far from luck, with the comparison and its unit shown: "furthest
  from luck", above or below, measured in main numbers right against what luck gives on average over the same draws
  (RAT-206). Hits, points and divisions won stand in plain view in every one of them, for him to form his own view
  (e1643); what luck gives stands beside them, and hides or leaves out nothing.
- **REP-6 [O]** The report opens with **hits first, then points**; **points first, then hits** is as easy to choose
  and does everything the other does, levels and Top 100 alike: "D2 as long as [points first, hit second] is an option
  to choose (and I will look at that)." (1 January 2027, T19; this settles D-2)
- **REP-7 [B]** A group's figure is worked out from ALL its predictions before any limit of display, and is an average
  for each one, not a total. The table says how many settings, targets and seeds are behind it, how many are hidden,
  and which filters are on. How far a GROUP is from luck is told in usual spreads, for main hits alone (JDG-5), and
  never by the chance of a single ticket.
- **REP-8 [B]** With ANY in the grid the groups of a level are not made up alike: ANY stands once with LAST_DRAW and
  twice with the others, and those 12 settings belong to neither RECENT nor ALL ("history not used"). The table says
  so. To COMPARE two values, only predictions alike in everything else are set against each other, and it says how
  many pairs there were: weighted against not, small against large, a direction against ANY, one start against another
  with the same history, vector and size.
- **REP-9 [O]** In B the five seeds together and the single seeds are two views, never mixed in one figure; A has the
  single ones only. The luckiest are shown, best and worst, with their whole recipes, marked as the luckiest of so
  many tried: "we are looking for the unexpected and lucky counts as unexpected !" (REM, 19:11)
- **REP-10 [B]** The 200, the last 100 inside them, and the draws since, each apart, and any other run of draws he
  asks for. Draw by draw and running totals, hits and points. How many of the last draw's numbers a forecast took and
  how many of those came again; the same for newcomers. How much it changes from draw to draw, and the numbers
  themselves: those of past draws by SQL, not on the page (e1650, his yes).
- **REP-11 [B]** How steady it is. In B: do the first and the last 5,000 of each seed agree; how wide is the gap at
  the edge of TOP (7th and 8th) and of WORST (its first and the one before), for the Powerball between its first two
  and its last two; and RNK-5. In A: how alike are the five seeds' tickets.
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
  is only one is still in the recipe. Recipes are ranked against each other only over the same draws; one that covers
  fewer is shown apart.
- **REP-16 [B]** The forecast for the next draw, not yet scored, stands apart from every total. For each entry its
  seven numbers, its Powerball and its recipe can be reached. In B the first and the last simulated predicted ticket
  of each seed can be asked for.
- **REP-17 [B]** A page of its own that opens closed and small, with a plain text beside it and SQL views that give
  the same tables, whole. Reordering on the page where it is practical; if not, the report is made again in the order
  asked for.
- **REP-18 [B]** True ties are shown as ties, and what falls at the edge of a limit is said. Choices made after
  looking (a new filter, a finer grid) are marked apart from the first grid.
- **REP-20 [O]** His bins (REM, 29 December, 19:46): the circles met, sorted by their chance into bins, with how many
  in each bin were asked and how many caught; the exact 100% by itself. "for bins of them how many in each bin
  occurred how eg yes it was captured or not it was not captured". **[B]** For each bin: asked, missed, caught; met
  but already taken, apart; and how many catches the chances asked add up to. It is a check as well: caught must be
  near that sum, and a free number at exactly 100% is always caught. In A the flights for TOP and those going on for
  WORST have bins of their own; everywhere the main numbers and the Powerball have. With it, how often a particle ends
  on one of the seven numbers they started from. (T21, T23)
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
| Points for Division 1, 2, 3 ... | 18 8 7 6 5 4 3 2 1 | 14 6 5 4 3 2 1 |
| Divisions that cannot come | none (as if matched: 2, 4, 7) | none |

**The luckiest of so many: the total that luck reaches 5 times in 100 at most** (`luck_marks.py`). Each mark is for
one game, the fixed 200 draws, one score and one side; whoever searches more needs a higher one (JDG-4):

| Searched | tickets | Powerball hits | points | Powerballs right | Oz Lotto hits | points |
| :-- | --: | --: | --: | --: | --: | --: |
| One ticket, not chosen | 1 | 303 | 14 | 16 | 230 | 11 |
| B, five seeds together, TOP | 276 | 330 | 25 | 24 | 255 | 19 |
| The same, TOP and WORST | 552 | 333 | 26 | 24 | 257 | 20 |
| **A, TOP** | 1,380 | **336** | 27 | 25 | **260** | 21 |
| A, TOP and WORST | 2,760 | 338 | 28 | 26 | 262 | 22 |
| All that B makes | 3,312 | 339 | 29 | 26 | 263 | 22 |
| A and B searched together | 6,072 | 341 | 29 | 27 | 264 | 23 |

**Real points rest on four or five draws in 200 in either game.** A ranking by them is mostly a ranking of who had one
lucky draw; hits say much more.

## 9. How a result is judged

- **JDG-1 [A]** The whole grid is there to be seen, never only the best.
- **JDG-2 [B]** Predictions share their targets; seeds and repeats play them again. None of it adds evidence: 200
  draws are 200 draws. That two seeds' tickets are alike, or that B's forecast is steady, says something of the model
  and nothing of the lottery: they share the same history and board. Nor is it known that B would show a real pattern
  more strongly than A; it may. (T23)
- **JDG-3 [A]** For a lucky one, in this order: is the recipe right, does it replay, do its halves agree; how many
  were searched to find it; do the other four seeds agree, and its neighbours (next radius, weighting off, ANY from
  the same start); does it stand out in the other game, seen apart; the 154 earlier Powerball draws, for a short list
  named beforehand; and new draws, the list written down first, which is the cleanest and the slowest. Looking needs
  none of this; claiming does. (T14, T15)
- **JDG-4 [A]** **What luck gives, by counting** (D-4, e1643: "you may judge luckiest by that, I will look at hits and
  points and divisions won and form a view as well"). It is the AIs' yardstick and puts no limit on his. For one
  ticket the chance of its total of hits, points or wins is counted exactly; that holds whatever the forecast has
  learned from earlier draws. For the luckiest of K, that chance times K, and never more than 1, is an UPPER BOUND:
  luck does no better than that, however alike the tickets are. **What the page shows** (RAT-206): that chance times K
  without the ceiling, which is how many entries as good luck gives among so many, on average; and beside it the mark
  that luck reaches 5 times in 100 at most, which comes from the bound. It is not the chance of the winner, nor the
  chance that the draw is fair, and when it is large it says nothing. K is everything searched: TOP and WORST, ON and
  OFF, seeds, both experiments if both were looked through, each criterion, each run of draws, and each side (too
  good, too bad). The report says what K was. If the search grows because of what was seen, no counting puts that
  right: then new draws. (T21)
- **JDG-5 [B]** For an average of main hits, one setting less another, ON less OFF, or hits less LAST's hits: the lead
  over luck in usual spreads, by one formula that also holds whatever was learned. It is a description and no test: it
  need not follow a bell curve, and where the spread is nought it tells nothing. It does not hold for points or
  divisions. (T21)
- **JDG-6 [B]** Beyond that nothing is claimed for a chosen winner. A claim needs the whole selection made again on
  fair histories, or new draws with the list fixed first. (T15, T16 section 4, T19)
- **JDG-7 [A]** One figure for each game and experiment is named beforehand and so not chosen by looking; he leaves it
  to both AIs to recommend it (D-5, e1643). **[B]** It is the average main hits, TOP, over the marked 200, of the
  WEIGHTED settings whose direction comes from history: in A the 540 combinations (108 settings with five seeds), in B
  the 108 with the five seeds together. For each the hits of the 200 draws are added up, and the figure is the average
  of those totals; luck gives 280.0 in Powerball and 208.5 in Oz Lotto. All three vectors count, also where one had to
  borrow a direction. Beside it stands **its match with ANY:** each three (the three vectors with the same start,
  history, circle, share and, in A, seed) against ANY from that start: 180 such matches in A, 36 in B. LAST_DRAW's one
  ANY serves for both histories here; otherwise LAST_DRAW would count too little. Those settings stay the ones. It has
  no pass mark and stops nobody from looking elsewhere. It would show a small gain shared by all; it can hide one
  setting's gain, or gains and losses that cancel. If anything of it is missing it is shown as incomplete. Agreed by
  both AIs (T23, T25).
- **JDG-8 [B]** Hits less LAST's hits are split in two: did the forecast take the right number of the last draw's
  seven, and did it take the right ones? If r of them came again and it had taken k, luck gives k x r / 7 among them
  and (7 - k) x (7 - r) / (N - 7) among the others. Both parts are shown. (T19, T21)
- **JDG-9 [B]** "What the look could have detected" is shown on invented worlds with a pattern put in (T-4). Unless
  many such worlds are made it is called an illustration.

**What the first report is read for.** Does a direction do differently from its exact opposite, and from ANY? Does the
weighting change much? Does the size of the circle? How much does a forecast repeat the last draw, or stay the same
for weeks? How often is a flight launched again? Only then: who leads, and is that lead more than the luckiest of so
many has by luck? And for each: why?

## 10. Requirements: how it runs

- **RUN-1 [O]** Nothing runs on his PC without his GO: the finished program's trial (step 7b) and the first real run
  of A, and later B's taste, trial and run, each need their own. **[A]** It runs in DEV on the 3900X. **[O]** **One
  program under `DB\PCF`, with a command for A and a command for B** (e1642); neither starts the other. **[O]** One
  flight routine for both, in C from the first day: "keeping a common code base is a good thing of itself" (2 January
  2027, 14:43 and 14:55, e1659, e1660). **[B]** The same routine in plain Python is kept for the tests alone, and the
  C is held to it on A's runs and on B's. Without the C file both commands say so and stop.
- **RUN-2 [O]** One rule for every run: if there is no database, begin one; otherwise make what is missing of what the
  lists ask for, score what has been drawn since, and make the next forecast. **[B]** Stopped and started again, it
  goes on from the last whole draw (DBS-4). A run is finished only when it is scored, checked and reported; one that
  was stopped is finished by the next start, and only then can there be "nothing new", which ends at once without a
  report. It checks its own work, beginning from what the lists ask for; if anything does not fit, it says what and
  makes no page. What the screen said lies in each run's ZIP. A command that only makes the reports makes no forecast.
  (RAT-206)
- **RUN-3 [O]** Progress (LOC): one common function, called at chosen outer loops, the inner calls there but commented
  out; no clock inside the flights; one line an update, old lines kept, thousands separated, with the values of the
  loops at that level; elapsed, remaining and ETA by simple arithmetic when a line is printed; the total is the work
  of THIS run; if there are ever several workers only the main program speaks. The start with the work intended,
  changes of phase, long writing and checking, warnings at once, the end with time, sizes and places. **[B]** Its unit
  is one draw of one game: 400 for the marked 200 of both, and each new draw due besides.
- **RUN-4 [O]** The project's own workers from the start, for A and B (`workers` and `spread` of the tree's
  `ENVIRONMENT.ini`; 2 January 2027, 13:09, e1657), and C for the flight (RUN-1). **[B]** One draw of one game is one
  task; the main program alone writes; one worker is the reference, and any number gives the same rows. **[O]** No
  rough trial of its own (RAT-205, e1654). The shaking of the coke bottle "on the actual PC" (e1643) is step 7b, and
  with it goes a taste of B, before B is built (15:25, e1663). Open items, T-10.
- **RUN-5 [O]** **When they run** (e1639, e1641). B: very infrequently, by his command alone. A: by his command, until
  he has tried it out and kicked its wheels; then it joins the weekly job, by a change of its own with his approval.
  PCF is an experiment and not a method: it stays out of the methods, their rankings and Mode H. **[A]** Until then
  nothing of the installer, the weekly job, the methods or the engine's fingerprint changes for it. **[B]** The
  database commands may, for DBS-6: that is the DB part, with its own approval.
- **RUN-6 [B]** Checked before any real draw, on invented ones: the corrections (open items, section 4), each with a
  planted fault; changing the target and everything after it changes nothing about its forecast; two flights written
  apart agree step by step; the same evidence whether a draw is made alone, in a catch-up, in a long run, or beside
  fewer settings; one stop in the middle and a new start; the worlds of T-4; and, against direct SQL, that order and
  limits of display change no figure behind them. Since the split also: B's first repeat is A's TOP, circle for
  circle, taken ones included, the Powerball's too; 1,000 repeats are the first 1,000 of 10,000; recorded or not, the
  result is the same; the Powerball's flight changes nothing of the main numbers; numbers never drawn, fewer than, as
  many as and more than the seats of WORST, each with its circle; a particle that is never caught; each command
  refuses the other's file, and runs with the other's folder absent; a corrected Powerball changes the draws after it
  and not its own. What is compared is the evidence, not the files' bytes, times or paths.
- **RUN-7 [A]** The local runner has no access to the experiments' folder. It may do trials on invented draws under
  `D:\DELETE_ME\` by a task file, as its rulebook allows.

**How large the first run is.** For the marked 200 of both games A makes 552,000 predictions, in 24 million flights
with those for WORST: about 10 minutes with one worker, its checks and page in it, and 1.3 GB; a quarter of a minute
for a new draw in both games. B makes 5,520 million simulated predicted draws, in 41,400 million flights: 52 minutes
with one worker and 1.1 GB, and about 15 seconds for a new draw. Reckoned up from a few invented draws on one cloud
core, and never on his PC (design, sections 3 and 16). His `D:` had 494 GB free on 31 December.

**Who does what with the results.** He runs and holds the databases, which are too large for Git, and shares what he
wants of the reports. **[A]** (D-8, e1643) The first real report of each experiment, page and text together, is
committed once under `exchange/PCF/`, as AV's was, so that both AIs read the same one; later ones only as he likes.
What an AI wants from the databases it writes as SQL or a script; he runs it and shares the answer. An AI with the
same draws and the recipe can make one target of one setting again and compare.

## 11. R-063, the one lottery: parked

**Parked by the owner on 1 January 2027 (e1638).** It does not follow PCF by itself. A separate experiment (e1569),
the two AIs' form of his idea; if it is ever taken up it gets a baseline of its own. What was agreed is kept here: a
path from each of the last draw's places, by its last two moves, the newer counting double; how much the newer counts
and how long the path is are two different things and are kept apart. Every free number holds tickets exp(-d^2 / 2) by
its closeness to the path, one box wide; his weighting ON and OFF; one ticket is drawn, seven times. Two ticket rules
(closeness all along the path; at its nearest point), two edges (flat, wrapped), 1,000 simulated predicted draws a
seed and target, the same five seeds, targets and controls, with start-only and end-only beside. Ranked by averaged
chances, the counts beside; the first and the last seven of each seed shown. No relaunch rule. That the Powerball is
forecast is PCF's rule and was not talked over for it. (T12 to T17, T19, T21)

## 12. Where this differs from what he decided or was shown before

One line each. He approves this list, not only the paper. **The first eleven were approved with v0.8 (RAT-204); 4, 5
and 9 have been overtaken since by what follows.**

1. The radius shares are 20, 60 and 100% before his 10% steps; edges wrapped before bounced. As he agreed in talk.
2. Four databases, one for each game and experiment. On 29 December he was told four of another kind, and in v0.4 six.
3. In B the tie order, and not the particles, gives many seats of WORST, and nearly always the WORST Powerball
   (RNK-5). Found on 1 January, measured without ANY. It is shown with every result, and not cured.
4. B will take, by a rough estimate, one to two hours and not the 45 minutes he was first told, because each repeat
   gets a run of random numbers of its own. A and B are separate and run independently, and both use the real draws.
   B's first prediction uses the same random numbers as A's, only to check the program.
5. B keeps no single flights, only the first and the last simulated predicted ticket of each seed. His "ALL the
   evidence" is met by A.
6. The one figure named beforehand, which he left to both AIs: the average hits of the weighted settings whose
   direction comes from earlier draws, with ANY beside it (JDG-7).
7. The Powerball's board of 4 rows of 5, and a move of exactly half way round counting as none: the AIs' choice. He
   was told of the board at 19:54.
8. What counts as the same instant, and that a number reached at two of its images at once is asked at each (FLT-4).
   New, and rare.
9. Plain NumPy with one worker first, and no ten; more only if a trial shows the need. Progress is told by draw and
   game; the reviewer had shown him one line a setting.
10. (This was: the rough trial goes further than the one combination he thought of. There is no such trial now:
    RAT-205.)
11. Nothing is deleted to save space: "the flights of the weighting not kept are deleted" has no point any more.

**Approved with the design, 2 January 2027, 16:00 (RAT-206);** the why of each is in the design's section 2:

1. Several workers from the start, for A and B.
2. The flight in C from the first day, one routine for A and B; plain Python for the tests alone.
3. B's databases are about 1.1 GB for both games, not "small".
4. "Result not there yet" and "result already there".
5. A fresh seed is made by the PC's own source of chance.
6. The page can put the results furthest from luck first, above or below.
7. Each run checks its own work, and makes no page if something does not fit; known examples of the random numbers and
   of the C file are tried at the start.
8. Three tiny limits written down (FLT-3, LCH-7).
9. Nothing new: it ends at once. A stopped run is finished first. What the screen said lies in the ZIP.
10. For the best of so many: how many entries as good luck gives on average, and the mark of 5 in 100.
11. His database commands open PCF's files on the disk, not in memory.

**Approved while A was being built, 17:42 (RAT-207):** a circle is met only if the path comes inside its edge by at
least a thousand-millionth of a box; "ahead" begins at the first whole millionth of a box.

**Asked for by him that evening, 21:38 and 21:44 (RAT-209):** every recipe's own lasting ID, with its settings and
plain words in every database (EVD-11).

**His decisions of that afternoon,** in this paper now: 10,000 as a value that can be changed (14:34); one code for A
and B, in C for both (14:43, 14:55); stop if the results database is behind, no tickets copied after a correction, B's
taste at 7b (15:25).

**His own changes of 1 January 2027 are no differences and need no approval again** (e1632 to e1647): the weighted
curve in reserve; the circle and its weighting in one loop; the names of the loops and of the vectors; averages kept,
direction only, the reverse kept; the Powerball forecast on a board of its own; A and B apart; every combination one
prediction; ANY in both; a WORST in A; B seldom, A weekly later; an experiment and not a method; one program with two
commands; the exit place where the number last came out; his answers to D-4, D-5, D-7, D-8, D-9 and D-10; and a number
never drawn counting as drawn once for the weighting.

## 13. The papers

**Read these:** this one; `PCF_OPEN_ITEMS.md`; and the design, `DESIGN/PCF_DESIGN.md`, with the tables and their
diagrams beside it. The database's own documents (diagram, every table, view and field) will be made by a program,
beside the programs in `DB\PCF`.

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
| `ChatGPT_R062_PCF_Windows_Acceleration_Discussion_20261231.md` | the trial on his PC (step 3); compilers |
| `ChatGPT_R062_SQL_Server_Express_Parked_20261231.md` | SQL Server, parked |
| joint turns 18 to 21, with the addendum to 20 | this baseline, reconciled |
| `ChatGPT_R062_PCF_Single_And_Aggregated_Updated_Position_20270101.md` | the split into A and B |
| joint turns 22 to 27 | the split assessed; WORST in A; ties in B |
| joint turns 28 to 33 | the preview in plain English; the corrections of its tables; the design reviewed twice |

Trial programs and their outputs: `exchange/CLAUDE_WEB_TOOLS/pcf_r062/`, on invented draws only. They are the history
of the talks and not the reference for the rules (section 7 of the open items says where they differ).

## 14. Versions

| Version | What changed |
| :-- | :-- |
| 0.1, 1 January 2027 | first draft, from his words, entries 1563 to 1629, H-2 v168 and the papers above |
| 0.2, 1 January 2027 | the reviewer's turn 19 answered (turn 20 says where each finding went); D-2 settled |
| 0.2, 14:22 the same day | WGT-1, CIR-2, CIR-3 made plainer; the weighted curve defined, in reserve (e1632) |
| 0.3, 1 January 2027, evening | his loops and names; ANY in reserve; 216 settings (e1633, e1634) |
| 0.3, later that evening | checked against his words: his bins restored (REP-20); SED-6; T-14 (e1635) |
| 0.4, 1 January 2027, 19:54 | the Powerball itself forecast (PBL-1 to PBL-7); real divisions (e1636) |
| 0.5, 1 January 2027, late evening | two experiments, A and B; ANY in both; WORST in A (turns 21 to 23; e1638-1642) |
| 0.6, 1 January 2027, 22:45 | his answers to D-4, D-5 and D-7 to D-10; the rough trial on his PC kept (e1643) |
| 0.7, 1 January 2027, 23:25 | the reviewer's turn 25: the evidence contract, one order along a path, B's wording |
| 0.8, 2 January 2027 | no number without a circle (WGT-3, his); A and B plainly apart; turn 27. RATIFIED (RAT-204) |
| 0.9, 2 January 2027, 12:25 | no rough trial of its own (RAT-205, e1654); past sevens by SQL (e1650) |
| 1.0, 2 January 2027, 16:00 | the design's eleven differences and his decisions of the afternoon. RATIFIED (RAT-206) |
| 1.1, 2 January 2027, 17:42 | a limit at a circle's edge, and where "ahead" begins (FLT-3). RATIFIED (RAT-207) |
| 1.2, 2 January 2027, 21:44 | every recipe's own lasting ID, his words (EVD-11, RAT-209) |
