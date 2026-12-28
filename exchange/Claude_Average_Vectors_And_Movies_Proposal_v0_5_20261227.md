# Average vectors in the movies: an experiment, its database and its report. Proposal v0.5

**Version 0.5, 27 December 2026. By the Claude web chat, for the owner's decision.** It takes the place of v0.4, which
the reviewer passed on conditions; every condition is met here (section 11), and the reviewer asks for no further
round on the design. New since v0.4: LOWEST is kept, WORST is added at the owner's wish (2.6), section 5 is corrected,
and the evidence rules of 4.5 and 6.1 are tightened.

**Status: APPROVED by the owner on 27 December 2026, 21:06 (entry 1519): A, B, E, F, G, H, J and K, with GO for step 1,
invented draws only. K was changed first: WORST is worked out for the first 999 histories, not all.** The run on real
draws (step 2) waits for a GO of its own. NO REAL DRAW HAS BEEN USED for this paper. Written under Opus 5.6; Fable is
still out. **Corrected the same evening at the reviewer's focused review (a pass with corrections, entry 1520): the
wording of 2.5, 2.6, 4.1, 4.3 and 6.1, and the marks for low totals; and Claude's own estimates of time, which were far
too high. And at the reviewer's reading of the whole build (a pass with corrections, entry 1522): the limits in 6.1, the
final marks in 6.2, and 4.5 and 7 on the agreed files, the fixed ends and the times.** The design is as approved, but
for one thing. **CHANGED AT THE OWNER'S WORD, 28 December, 00:03 (entries 1525 and 1526): "I am happy for the study to
use all available draws in each game whenever I run it." So decision G, the last draws fixed at 1597 and 1714, no longer
stands: 2.5, 4.5, 6.1, 7 and the row G of section 9 say how it is now.** And at the reviewer's reading of that change (a
pass with corrections, entry 1528): 2.5, 4.5, 4.6, 6.1, 7 and 10, on what a run on real draws is held to before it makes
anything, on its report's name, and on how nearly luck's places are known in a longer run.

| Read | For |
|---|---|
| Sections 1 to 3 | What is asked, what is calculated (WORST is 2.6), how it is scored and followed |
| Section 4 | The database, `AV-DB`: every calculation kept and open to your SQL |
| Section 5 | Do averaged arrows steer away from the edges? What was found, and the study it becomes |
| Section 6 | The report, and what luck allows |
| Sections 7 and 8 | How it would be built and run; the movie and its corrections |
| Section 9 | **What the owner decided: A to K** |
| Sections 10 to 12 | Where this differs from your words; answers to the reviewer; what is left out |

**What the reviewer said, latest first:** `exchange/ChatGPT_AV_v0_4_Consolidated_Response_To_Claude_20261227.md`
(`1604bc89`); its addendum on LOWEST, TOP and WORST (`e21a97e7`); its review of v0.4 (`7fa6fc3a`), findings R1 to R9.
Before them, on v0.2: `81f963bc` and `18c36587`.

## 1. What is asked

**The question: do the positions and the movements seen in the movie tell us anything about the next draw?**

### 1.1 The owner's words

- **14:24:** "can we enquire about average vectors in the movie ?"
- **14:44:** keep Claude's assumed meaning "for one experiment", and "for another set of experiments: for each game
  separately: iterating draws i from 1..N ... iterating each s of all matrix sizes; iterating each p of all pairing
  types ... for each occupied position in draw i, locate it's pre-moved paired companion in draw i-1 and calciulate
  its 3d vector forward (assume a draw has unit length 1) ... average the vectors ... try to use the averaged vectors
  to project a predicted number for the next draw (i+1) ... measure "successful hits" ... In effect we are going along
  all movies timelines (re)calculating as we go".
- **14:46:** "given the parings are different within each matrix there should be a lot of different vectors".
- **14:53:** "take 3 frames i-2, i-1, i ... those 2 3d vectors can be averaged and used to predict via the averaged 3d
  vector a new occupied position in draw i+1".
- **15:02:** "can we make the "last x steps" the last 1,2,3,4,5 ? ... Acknowledge a prediction may be off the chart
  (maybe wrap around in 3d space ?) as is what to do about predicting an already-occupied prediction (suggestions
  welcome) ? Measuring predictive success of each as it goes is the key. numbers drawn twice stand still."
- **17:53:** "There are multiple ways of scoring/ranking in thsi experiment. Once of them is cumulative points for
  "wins", eg ozlotto there 7 divisions so maybe div 7 = 1 point, div 6 = 2 points, etc with div 1 double points 7*2=14
  points; powerball there are 9 divisions, but a powerball and we are not predicting for a powerball so let us assume
  a powerball ball is "won", hence diov 9 = 1 point, div 8 2 points, etc with div 1 double points 9*2=18 points. Later
  after the experimentation, separately in terms of making a method family with a lot of variants: maybe each variant
  is just calls a shared code function with its unique parameters ? ... maybe one variant for each chosen parameter
  combination, well named so we know which paramater combination yields what method ranking; maybe we use the
  experiment results to limit the combinations we choose to make into method variants although using shared code
  function leaves it open to extensions whenever we choose ?"
- **18:04 to 18:07:** each forecast gets the points of its highest division only (entry 1515).
- **To the reviewer, in the evening:** "every vector path set is unique and its predictions scored at every frame not
  influenced by success."
- **On the edges, relayed 18:41:** "I anticipate that averaging vectors may have steered away from edges under some
  edge addressing methods, lets see how that goes maybe wraparound et al may address that."
- **18:44 to 18:48, on storing invented histories:** "I do not care if we store every trajectory. In fact it may be a
  good think if you think so too." "Unless it is meant to conserve your memory etc in simulating in which case be
  conservative !" "(my disk space is not an issue, so if it can be readily easily stored and easily queried feel free
  to add it)"
- **19:02, on keeping 100 whole invented histories (12 GB):** "I am provisionally uncomfortable with that invented
  hostory stuff so as to compare against chance only on the basis (a) i hope it is excluded from backup in DEV as that
  is definitely unsustainable ... (b) I hope it is excluded from make installable etc on the same basis since it is an
  experiment (c) how long will it take on my PC to calculate what you suggest ? I value comparisons with chance but
  not that expensively."
- **19:10, on a folder outside the tree:** "that defeats the purpose of having a project with all code etc in git (and
  may complicate .venv usage and DB usage) - unacceptable unless it is only a large "chance" db placed outside git ...
  if it is now back to small-ish then it becomes like any other study/experiment again".
- **19:16, on the arrangement in 4.5 and 4.6:** "I like what you suggest with "This one, as I now propose" as long as
  the now-small comparison-with-chance required underpinning data "a few MB" travels with it. yes to the experiment
  installed like the others. yes to the simpler proposal, easy to add files to the installable lists."
- **19:17:** "can we create a blurb/doc for chatgpt outlining all this including your proposals and clarified
  recommendations and seek review ?"
- **To the reviewer, after its review (as the reviewer relays it; Claude has not seen his own words):** keep LOWEST if
  feasible; time the parts, and be able to leave out dear work; two ways of making WORST, by assignment cost
  (the default) and by spatial density, chosen by a flag; the seven main numbers stay as TOP; copying TOP to WORST
  only if nothing else would do.
- **18:37:** "larger design/development steps rather than smaller ones is preferred"; and Claude may question any
  decision.

### 1.2 What the owner has settled

1. Pairing is flat, in two dimensions, as in the movie. The arrow is in three: so many boxes across, so many down, and
   exactly one draw forward.
2. The last 1, 2, 3, 4 and 5 arrows, each a combination of its own. A number drawn twice running stands still in the
   pairing.
3. Every combination forecasts at every draw of the range, and none is ever dropped. Its own success, and anyone
   else's, NEVER touches what it forecasts.
4. Supplementaries score. They never forecast and never pair.
5. Hits, and his points by the highest division reached, with the Powerball taken as won.
6. Two make-believe followers, scored apart from the experiment, each against its own luck. **They must be extremely
   clear in the report, or the results are worth nothing to him.**
7. A companion SQLite database with the whole of the real calculation, for questions foreseen and not.
8. The experiment and its findings come BEFORE any recommendation about a method family.
9. No whole invented history is kept beyond the preview (4.5).
10. It lives inside DEV's `DB` folder, its code in Git, and is installed like his other work, with the
    comparison-with-chance data travelling with it (4.6).
11. LOWEST is kept, and WORST is made in two ways (2.6, 3.1), as the reviewer relays his wish.

**So the parts are:** AV-A, the seven move together; AV-B, seven separate paths; AV-C, the two followers; AV-DB, the
database; AV-REPORT, the report; and one investigation to follow, AV-EDGE (section 5).

## 2. What is calculated

### 2.1 AV-B: seven separate paths

Fill the main numbers row by row into a matrix, as the movie does. The draws are parallel planes, one unit apart.

1. **Pair** each draw with the one before. Numbers in both stand still. The others are paired by the least total
   distance, the least total of squares, the order drawn (first with first), or the greatest total distance. If
   several pairings are equally good: the lowest number takes the lowest partner that is still part of a best one,
   then the next number.
2. **Trace** each of the seven numbers of draw i back along those pairs, x draws.
3. **Average** its last x arrows. Each is (across, down, 1). The average is (where it is now less where it was x draws
   ago) / x, and 1 forward. The draws between matter by deciding whose path it is. No arrow is stretched to a common
   length.
4. **Project** it one draw on, from where the number is now. That exact place is the RAW GOAL.
5. **The edge rule** brings a goal that is off the matrix back onto it (2.3): the ADJUSTED GOAL.
6. **Round** to a box: the WANTED box.
7. **Settle the seven together** (2.4): the GIVEN boxes. They are the forecast for draw i+1.

**An example (7x5, x = 2):** 1 to 8 is 2 across, 1 down; 8 to 13 is 0 across, 1 down. The average is 1 across, 1 down,
1 forward. From 13 it lands on 19.

**Standing still is about the pairing, not the forecast.** 1, 3, 3 with x = 2 averages 1 across, so 3 is projected to
4.

### 2.2 AV-A: the seven move together

Average the seven arrows of each step, then the last x of those. That is the movement of the seven's centre, and it is
the same whatever the pairing, so it is counted once for each matrix and not once for each pairing. All seven numbers
move by it. Steps 4 to 7 are the same.

**A plain look beside it:** does one movement of the centre agree with the next? Under fair draws the answer is not
nought but -1/2, because a centre that went far one way comes back. The figure is the sum of (this step x next step)
over the sum of (steps squared), across and down, against the same draws in shuffled order. It is a description, not a
test. (The -1/2 is for the long run; a finite history varies about it. A direction the matrix does not have is left
out.)

### 2.3 The edges: two rules, side by side

- **Comes back on the other side:** past the right side, on at the left of the same row; past the bottom, on at the
  top. Each way by itself. It never spills into the next row, and time never wraps.
- **Stops at the edge:** the goal is brought back to the middle of the last box that way.

Only the landing wraps. The paths behind it are the movie's own, on the flat matrix. (A world that is round for the
paths too would be another experiment.) Exactly between two boxes, the further one in the direction of travel is
taken, and that holds at the seam as well.

### 2.4 Seven different boxes

A number of the last draw may be forecast again. An empty box may not. When two want one box, or one wants an empty
box, the seven take the seven different boxes with the least total distance from their adjusted goals; of equals, the
one that keeps the most wanted boxes; of equals, the lowest box for the lowest number, then the next.

**Goals are exact fractions; distances are compared within a tolerance.** Goals are whole numbers over x (or 7x). No
goal is ever nudged to break a tie: v0.2's prototype did that, by a hair of 1.001, and it sometimes changed a better
forecast into a worse one (the reviewer's AV-2, a true fault). Totals of distances are called equal within
0.0000000001; the nearest two unequal PAIRING totals seen were 66 times further apart. Close cases of the settling are
to be tested on purpose in step 1.

### 2.5 How many

| For each game, by itself | Powerball | Oz Lotto |
|---|---|---|
| Matrices (one line counts once: 35x1 is 1x35) | 10 | 12 |
| AV-A: matrices x 5 lengths x 2 edge rules | 100 | 120 |
| AV-B: matrices x 4 pairings x 5 lengths x 2 edge rules | 400 | 480 |
| **Combinations** | **500** | **600** |
| Draws used | 1144 to 1597 | 1474 to 1714 |
| Draws forecast, the same for every combination (from the 7th) | 448 | 235 |
| Forecasts of seven | 224,000 | 141,000 |
| Single positions, each kept | 1,568,000 | 987,000 |

**Every draw there is on the day of a run is used** (the owner, 28 December 2026; before that the last draws were fixed
at 1597 and 1714, the newest there were when he approved this). The first draws, 1144 and 1474, stay. The table is for
runs that end at 1597 and 1714; each draw more adds one forecast for every combination.

**Only the first run of both games on real draws answers the main question; a later run describes, and is no new
test** (DECIDED by the owner, 28 December, entry 1529; both AIs had recommended it). It is ONE comparison,
both games together, over every accepted draw there is that day, and neither game is looked at by itself first. Nearly
all of a later run's draws are the same ones, and every further look is another chance of a false alarm, which "at
most 1 time in 20" does not cover. The report cannot know which run it is, so it says this under its answer every
time, and gives its answer "against the first run's limits". Running the same draws again gives the same figures, and
is no second look. New draws are fresh evidence only for a rule that was fixed before their results were known.

### 2.6 WORST: the seven it would choose last

**What it is.** For each combination and each draw, the seven numbers its own way of forecasting puts LAST, scored
like any seven. It is a different thing from LOWEST (3.1), which is the combination that finished with the poorest
total.

**One ranking, two ends,** as in your methods. The seven of the forecast come first and are TOP, unchanged. Every
other number follows by one of two rules, and the last seven are WORST. So TOP and WORST never share a number, and TOP
is never copied to WORST.

| Rule | What is asked of each other number | Goes last |
|---|---|---|
| **By cost, density breaking its ties (the default)** | How much longer would the least total distance be if one of the seven had to go to this box? | The dearest |
| **By density** | How crowded is this box by the seven goals? Each goal is a soft hill one box wide (a bell curve), added up | The emptiest |

**What the hills stand on (decision J).** Proposed: the seven goals **one draw ahead**, after the edge rule and before
the settling, for both rules. The other reading of "the current draw", the seven numbers where they stand now, would
give every pairing, length and edge rule of a matrix the same WORST, and so say nothing about the movement.

**A trial on invented draws** (`worst_trial.c`, 200 fair histories of each game) found:

| | Powerball | Oz Lotto |
|---|---|---|
| **Numbers the two WORST sevens share, of 7** | **6.3** | **6.4** |
| WORST by cost, settled by a mere tie, if ties go by number | 43 in 100 | 38 in 100 |
| The same, if equal costs are settled by density first (proposed) | 1 in 100 | 1 in 100 |
| Corners in WORST on the squarest matrix, 1.00 being their fair share: by cost; by density | 1.70; 1.85 | 2.20; 2.28 |

- **The two rules are nearly one.** Both pick what is furthest from the seven goals, and the first settles its ties by
  the second, so part of the 6.3 and 6.4 is built in. Both are kept, as he asked; he should not expect them to tell
  different stories, nor take their agreement as proof of anything.
- **WORST leans to the corners,** because they are far from most goals. In fair draws it matters to no expected score.
- **Equal costs go by density, then by number.** By number alone, the tie rule would choose the numbers 4 times in 10.
  The ties of cost are still there, and the database keeps the three things apart: whether the costs were equal at the
  edge, whether density settled it, and whether the number had to.
- **The reviewer's short calculation of the cost was tried against the long way** 142,000 times more, on goals from
  whole invented histories: no difference above 0.00000000000001.

**Both are always made; the flag chooses which is shown first:** `--worst assignment`, `--worst density`, or
`--worst off` to make neither. The reviewer offered a fourth, to make only one. It is left out: on his PC each should
take seconds, and the page needs both to show them side by side.

## 3. Scoring, and the two followers

### 3.1 Questions that must not be mixed

| Question | How it is answered | What it is NOT |
|---|---|---|
| **Who is in front?** (the scoreboard) | After every draw: every combination's hits and points so far, its place, and those level with it | A record anyone could have earned: the leader changes |
| **Who finished in front?** (BEST) | The most hits, and the most points, at the end | Something that could be known beforehand |
| **Who finished last?** (LOWEST) | The fewest hits, and the fewest points, of TOP at the end, with every combination level there | WORST. It is TOP forecasts that did badly |
| **Did the numbers put last do badly?** (WORST, 2.6) | Each combination's last seven, scored by themselves, never mixed with TOP's | A second forecast. It feeds nothing: not the scoreboard, not the followers |
| **What if I had followed the leader?** (AV-C) | At each draw, take the combination that led BEFORE it, and earn only what that one gets | A forecast. It never touches any combination |

### 3.2 The points

The highest division only, the lowest worth 1, the next 2 and so on, Division 1 double.

| Powerball, the Powerball taken as won | Division | Points | One draw in |
|---|---|---|---|
| 2 main numbers | 9 | 1 | 3.3 |
| 3 | 8 | 2 | 9.4 |
| 4 | 6 | 4 | 59 |
| 5 | 5 | 5 | 847 |
| 6 | 3 | 7 | 34,309 |
| 7 | 1 | 18 | 6,724,520 |

| Oz Lotto | Division | Points | One draw in |
|---|---|---|---|
| 3 main numbers and a supplementary | 7 | 1 | 71 |
| 4 main numbers | 6 | 2 | 182 |
| 5 | 5 | 3 | 4,497 |
| 5 and a supplementary | 4 | 4 | 26,271 |
| 6 | 3 | 5 | 242,824 |
| 6 and a supplementary | 2 | 6 | 2,994,833 |
| 7 | 1 | 14 | 62,891,499 |

With the Powerball taken as won, every Powerball points figure is labelled **"Powerball assumed"**. Points are not
money. The number of wins in each division is always shown beside them.

### 3.3 AV-C: the two followers

Both start at the 51st draw forecast, so that there is a record to go by. Each time they look at the totals up to the
draw BEFORE, over ALL the combinations.

| | Takes the combination with | If level | If still level |
|---|---|---|---|
| **The hits follower** | the most HITS so far | the most points so far | the first in the published order |
| **The points follower** | the most POINTS so far | the most hits so far | the first in the published order |

Then the draw comes. Each earns what its own choice earned on that one draw, BOTH hits and points, and nothing of that
combination's past. **The published order** is by matrix (fewest rows first), then pairing (as listed in 2.1, then
together), then x, then comes back before stops.

**An example from an invented history (Powerball, one draw):**

| | It followed | Because, before the draw | It earned |
|---|---|---|---|
| The hits follower | 5x7, order drawn, 2 arrows, stops | it led outright with 93 hits | 3 hits, 2 points (Division 8) |
| The points follower | 1x35, least distance, 5 arrows, comes back | several were level on 47 points, and still level on hits, so the first in the published order | 1 hit, 0 points (no prize) |

**One thing to know:** Oz Lotto points come partly from supplementaries, so past supplementaries can change whom a
follower follows. They can never change what any combination forecasts. A make-believe follower is allowed that; it
gives no leave to use supplementaries for a real forecast.

## 4. AV-DB: the companion database

### 4.1 What it is

**One SQLite file for each game,** as with your results databases, so that games are never pooled:
`AV_POWERBALL_d1597_<date>_<time>.sqlite` and `AV_OZLOTTO_d1714_<date>_<time>.sqlite`. Everything from the draw to the
score is in it, so that every recorded step can be looked at with SQL. Some later questions may still need new
calculation.

**A trial was built from invented draws, to measure it** (`trial_schema.sql`, `trial_database.py`). It has all the
large tables and most of the views; what is still to add is small (`centre`, the dictionary, the luck of 4.5).

| | Powerball | Oz Lotto |
|---|---|---|
| Size on disk, with its index | 75 MB | 48 MB |
| Nearly every question tried | under half a second | under half a second |
| The largest: every position of every combination | 1.0 second | 0.7 second |
| Its own checks | all pass | all pass |
| WORST, both rules, will add about (`worst_size.py`) | 18 MB | 11 MB |

### 4.2 The tables: a fact is stored once

| Table | One row is | Rows (Powerball; Oz Lotto) |
|---|---|---|
| `run` | this database: source build, draws, rules and program versions | 1 |
| `layout` | a matrix, its empty boxes, and its other name if it is a line | 10; 12 |
| `box` | a number's place in a matrix: column, row, side or corner, boxes from the nearest side, beside an empty box | 350; 564 |
| `combination` | a way of forecasting, with each setting in a column and a readable name, `7x5_DIST_X2_COMES_BACK` | 500; 600 |
| `draw`, `drawn` | a draw; a main number of it, in the order published | 454; 3,178 (241; 1,687) |
| `scoring_only` | a supplementary. In a table of its own, so that no forecast can read it by accident | 0; 723 |
| `link` | a number and its companion in the draw before, for a matrix and a pairing; whether another pairing was as good | 126,840; 80,640 |
| `centre` | the seven's centre at a draw, for a matrix (AV-A) | 4,540; 2,892 |
| `landing` | **one position of one forecast:** where it starts, where its path began, its arrows added up exactly, the adjusted goal, the box wanted, the box given | 1,568,000; 987,000 |
| `forecast` | a combination's seven for a draw: hits, supplementaries, division, points, totals so far | 224,000; 141,000 |
| `worst` | the last seven of a combination for a draw by one rule: hits, supplementaries, division, points, whether a tie settled its edge | 448,000; 282,000 |
| `follower_choice` | whom a follower followed at a draw, and how many were level | 796; 370 |
| `luck`, `luck_place` | the invented histories' results (4.5) | below |
| `dictionary` | what every table, view and column means, in your terms | |

How they join: `layout` to `box` and `combination`; `combination` to `landing` and `forecast`, by draw; `forecast` to
`follower_choice`; `draw` to `drawn`, `scoring_only`, `link` and `centre`.

### 4.3 The views: what you would open first

| View | One row is |
|---|---|
| `v_landing` | a position, stage by stage: from, average arrow, raw goal, adjusted goal, wanted, given, how far it was moved, whether it was drawn |
| `v_trail` | one step back of one position's path. A missing link shows as a gap and never as a missing row (R7) |
| `v_crossing` | a position that passed a side: which side, and how far past |
| `v_forecast` | a forecast beside what was drawn, with the last draw repeated as a comparison |
| `v_scoreboard` | a combination after a draw: totals so far and its places, equals sharing a place |
| `v_top_and_worst` | a combination and a draw: its TOP and both WORST sevens side by side, each with its own score |
| `v_follower` | a follower at a draw: known up to which draw, whom it followed, how that was settled, what it earned |
| `v_two_edges` | a draw where the two edge rules, all else the same, gave different sevens |
| `v_same_seven` | a draw and a seven that several combinations gave |
| `v_where` | a combination and a kind of box: how often forecast there, how many of those hit, how many numbers were drawn there in all, how many such boxes there are |
| `v_final` | a combination at the end: hits, points, wins by division |

**No view multiplies a score.** Scores are totalled from `forecast`, one row a combination and draw, and never from
the seven positions or their steps; the dictionary says so at each view.

**Its checker counts as well as compares,** and stops on a fault: seven links, one to one, for every draw, matrix and
pairing; seven positions for every forecast; x steps for every path, 7 times x for every forecast that moves apart; a
centre for every draw; every follower's choice worked out again from the scoreboard before the draw. The trial's
checks could not see a missing link, as the reviewer showed by removing one.

### 4.4 Questions it answers, each tried on the trial

1. Which path or centre gave each of the seven, stage by stage, and was it drawn?
2. On which draws did the two edge rules differ, and which did better on those same draws?
3. Where did the followers differ, who led before, how was it settled, and what did each earn?
4. Which combinations gave the same seven on a draw? How often did each merely repeat the last draw? (Invented draws:
   4 in 100 with one arrow, 21 with five.)
5. The scoreboard after any draw. 6. The final table. 7. to 9. The edges (section 5).

**An example, in ordinary SQL:**

```sql
SELECT lnd_number, average_across, average_down, raw_col, raw_row, lnd_wanted, lnd_given, was_drawn
FROM v_landing WHERE cmb_key = '7x5_DIST_X3_COMES_BACK' AND lnd_target = 1500;
```

### 4.5 The comparison with chance: what is kept

**SETTLED: no whole invented history is kept beyond the preview.** v0.3 recommended keeping 100 of each game (12 GB).
The owner found that too dear for what it gives, and Claude agrees: it is the summary of all 9,999 that measures luck.
The 100 would only have let him browse the paths of invented draws.

| What | Where it is made | Size | Kept |
|---|---|---|---|
| **The chance file,** from 9,999 fair histories of each game | Claude's cloud: about an hour, WORST for the first 999 among it (estimated from 200; decision K), saved batch by batch | **about 6 MB as plain text, both games** (measured on stand-in figures; 2.4 MB zipped) | In Git and installed, with the code |
| The preview: one invented history of each game, whole | His PC, one to two minutes (measured in the cloud: 53 to 103 seconds) | about 150 MB with WORST | Until he has read it, then deleted: he is told which two files |
| Any other single history | His PC, the same, from its number | about 155 MB | As he likes |
| **The chance file by length** (28 December) | Claude's cloud: the same 9,999 histories gone on with for 104 draws more, two to three hours | 2.8 MB as plain text, both games | In Git and installed, with the code |

**So that luck is always over as many draws as the run:** after each last draw from 1597 to 1701, and from 1714 to
1818, the file by length holds how many of the histories had each value of each total. A longer history begins with
the shorter one, draw for draw, so at its first length the values of each total, over all the histories together, are
exactly the first file's; that is checked for all 22. That the two programs agree history by history, and at every
length, is shown apart, on five histories of each game. Past 1701 and 1818, in about two years, a run says that the
file must first be made longer.

**Where forecasts fall in a longer run is told from the first file.** In fair draws every draw forecast is like every
other, so the average grows exactly as the number of them does. The spread is carried on as its square root, which is
close and not exact, because neighbouring forecasts share some of the same earlier draws. Laid beside the histories
104 draws longer, places hardly anything falls in left out: the averages are out by 0.03 of a spread at most, and 95
in 100 of the spreads by about 1 in 100. That is no bound on each one, nor a count at the lengths between. These
figures describe and feed no test, and the report says this where they stand in a run past 1597 or 1714.

**What the chance file holds:** for each history, every figure of section 6, LOWEST's two among them; for each
combination, stage and box, and for each KIND of box added up within each history first (R6), how often a forecast
fell there, with its spread; and at its head, the rules' version, the ranges, the numbers of the histories, the
program's version and how its draws are made. A run whose rules differ from the head says so and stops:
it would be comparing unlike things. A missing, doubled or extra history is refused too. It holds no real draw. It is
loaded into the tables `luck` and `place`, so that every AV database carries its own comparison.

**Every history has a stream of its own, from its game and number** (R3), so any one can be made again by itself, in
any order. The prototype did not do that: it ran on from one history to the next. The trial of 2.6 already does, and
history 7 made alone equals history 7 in the batch.

**The checks that the fast program and the slow one are the same:**

1. In the cloud, 20 whole histories of each game, their numbers fixed beforehand, are made by both the C program and
   the Python one, EACH MAKING ITS OWN DRAWS from the number. They are compared link by link, and number by number:
   where each came from, its goal, the box wanted, the box given, the score, and both followers' choices: over
   7 million forecasts. (Until now only the finished sevens were compared, so two numbers that had changed places would
   not have shown. "Box by box", in v0.3 and v0.4, claimed too much.)
2. The followers' totals over all 9,999 are held against the reviewer's exact law, with the simulation's own
   uncertainty.
3. On his PC, the preview's own history is one of the 9,999, so its figures must equal its line in the chance file.
   That shows that the two agree on his Windows. It is not a finding of any kind.
4. The file and the procedure are frozen, with the file's SHA-256 in the record, before any real draw is used. The
   program holds each file to that SHA-256 and takes no other.

### 4.6 Where it lives, and how he opens it

**SETTLED by his words of 19:10 and 19:16: inside DEV, as his other work is.** v0.3 put the databases in a folder of
their own outside the tree. That was for the 12 GB, which has gone.

| | Where | In Git | In a tree's backup | Installed in QA and PROD |
|---|---|---|---|---|
| Programs, the chance file, a README | `DB\AV\` | Yes | Yes | **Yes:** one line, `AV`, in the project's list |
| Tests | `tests\` | Yes | Yes | As the other tests are |
| The databases | `DB\` | No, as every `*.sqlite` | Yes, where made | Never: each tree makes its own |
| The report's page and text | `DB\` | No: the page holds the draws, as the movie's does. A SHORT evidence report, totals and settings only, is committed under `exchange/` | Yes, where made | No |

- **Nothing is ever written into `DB\AV\`.** Everything in a listed folder is installed and is part of the approval of
  DB, so a page or database left there would look like changed software.
- **What it costs a backup:** both databases together are about 155 MB with WORST, and zip to about 46 MB; perhaps ten
  seconds more. Each run kept adds the same again. DEV's four results databases were 1,785 MB at the last backup
  recorded. Only a tree where it has been run pays.
- **Their names cannot be mistaken for the results databases:** those begin `DB_`, and the commands look for that
  form. Like `DB_BUILD.bat`, each run makes a NEW file with its date and time, so nothing he has added to an earlier
  one is lost.
- **His usual commands open them** (decision F). Today `DB_QUERY`, `DB_OPEN` and `DB_PYTHON` refuse any file that
  `DB_BUILD` did not make (tried). Proposed: they accept an AV database too, by its path, know it by a mark inside it,
  and say so on opening. A game's name alone always means the results database, never an AV one.
- **Saving, kept simple (R9).** SQL that changes the AV file, and his own tables and views in it, work as they do now.
  `--memory`, `--save` and `DB_SAVE` are refused for an AV database, in plain words and before any work begins: they
  name and check their copies as results databases. To keep a copy, copy the file. This is a small narrowing, told
  here; it can be lifted later if he misses it.
- **What a run on real draws is held to** (the reviewer, 28 December). Before anything is made for either game, each
  game's results database must be built from exactly the results that tree accepts now: its last draw, by its name,
  its build record and its drawn numbers, is theirs, and so is the SHA-256 it was built from. If the accepted results
  cannot be read, or the database is behind them, ahead of them, or older than a correction in them, the run stops and
  says which it is and what to do: nearly always `DB_BUILD.bat BOTH`, run in `DB`, where `AV_RUN.bat` is run in
  `DB\AV`. There is no going on unchecked.
- **A run on real draws has a report of its own name,** with its last draws and its stamp, as the databases have. A
  new run gets a name of its own, so the first pair's draws, fingerprints and report stay as they were. (Only a report
  made again from the very same databases would have the same name.) The preview's report is still made afresh under
  one name.
- **It is the tree's own Python** (`.venv`), with nothing new installed.
- **Run by hand only** (decision H), whenever he likes. E_68 runs after every research job; this would each time be an
  update on nearly the same draws, and no new test (2.5).

## 5. The edges: do averaged arrows steer away from them?

**CORRECTED. v0.3 and v0.4 said that averaged arrows steer towards the edges everywhere, and that his guess came out
the other way round. That was wrong.** It holds for many combinations, not for all, and Claude's own table showed the
exceptions. **His question is open, and the answer depends on the pairing, the arrows averaged and the edge rule.**

### 5.1 What the arithmetic says

For the seven separate paths, a number in the first column can only have come from that column or from further in, so
its raw arrow points outward or along. That is all it says. Coming back on the other side can carry a long arrow deep
into the matrix; rounding and settling move it again. And when the seven move together, a number at a side can be
carried inward.

### 5.2 What was measured

200 fair histories of each game (`where_forecasts_fall.py`), boxes GIVEN, matrix 7x5. 1.00 is a fair share.

| Pairing, arrows averaged | Comes back: inside; edge; corner | Stops: inside; edge; corner |
|---|---|---|
| Least distance, 2 | 0.71; 1.12; 1.59 | 0.60; 1.15; 1.92 |
| **Greatest distance, 1** | **1.22; 0.89; 0.63** | **0.25; 1.09; 3.46** |
| Greatest distance, 2 | 0.80; 1.08; 1.44 | 0.49; 1.13; 2.40 |
| Together, 5 | about 1.00 throughout | about 1.00 throughout |

The reviewer measured three of these afresh, on 20 histories of its own, and found the same.

- **Coming back can TURN IT ROUND.** With the greatest distance and one arrow, corners get only 0.63 of their share:
  forecasts do steer away from the edges, as he suspected, and by the very means he named, wraparound.
- **Stopping at the edge piles forecasts up in the corners,** most of all with long arrows.
- **All together, with five arrows, is almost even,** because it hardly moves.
- **In fair draws no box is better than another:** any seven chosen from the past expect 49/35 or 49/47 hits. What each
  combination actually gets can still change, and so can how alike the combinations are. The comparison with luck
  carries the same leanings, so it is not upset by them.

**Why it matters all the same:** if the real draws favoured the numbers at the sides of some matrix, a combination
could do well for that reason and not because of movement. So it must be possible to look.

### 5.3 AV-EDGE: a named investigation, to follow the experiment

**"Spatial and boundary bias in vector forecasting."** Where do the occupied, projected, adjusted, given and
successful positions fall, stage by stage, by game, matrix, pairing, arrows averaged and edge rule? Which leanings
come from the calculation, which are in the real draws, and does either help a forecast? It is a diagnosis. It adds no
combination, changes no calculation, and chooses nothing.

- **Its place:** after AV's findings are discussed, and before any method family is considered. It goes on the lists
  now, with AV (decision E), so that it is not left to some later edit.
- **What it needs is in AV-DB already:** the raw goal, sides passed and how far, the adjusted goal, the box wanted and
  given, how far it was moved, and whether it was drawn. Kinds of box are worked out from the matrix, not stored again
  and again.
- **Kept apart in every count:** where the seven stand, where the next draw fell, the raw goal, the box wanted, the box
  given, and the hits; and positions that passed a side apart from sides passed, since a corner passes two.
- **How a box is classed:** a side counts only where the matrix is more than one box long that way, so 1x35 has two
  ends and no edges. Empty boxes are not a side; "beside an empty box" is a class of its own.
- **Its comparison:** `luck_place` holds the same counts for all 9,999 fair histories, with their spread.

## 6. What luck allows, and the report

### 6.1 The comparison

**The one main question, for each game: did the best of all combinations get more HITS than luck gives the best of as
many?** The whole search is run on 9,999 invented fair histories of the same length, every combination on the same
invented draws, and the real best is laid beside those bests. Everything else is second.

**Fixed before any real draw is used:** that only the first real run of both games counts (2.5), 9,999 histories,
numbered 1 to 9,999, and what counts:

- **Two main tests, one for each game.** The smaller chance must be at most 1 in 40; if it is, the other must be at
  most 1 in 20 (Holm's rule). So a false alarm in either of these two tests comes at most 1 time in 20. If the first
  passes and the second fails, the first still stands.
- The chance is (1 + the invented histories that do as well or better) / 10,000, given with its uncertainty. In whole
  numbers: the smaller of the two chances needs at most 249 such histories; only then is the other tried, at 499.
- **What that protects, and what it does not (R1).** The two tests, and nothing else: not the movies watched before,
  not MATRIX_A, not other studies, not the choice of this idea, nor anything looked at afterwards. He has seen this
  history already, so it is a comparison of known draws with a model of chance, not a fresh trial. "Not beyond luck"
  will mean that this search did not stand out in this many draws, and no more.
- **"Fair" means:** every draw independent; seven different numbers in a random order; Oz Lotto's three
  supplementaries from the rest. If a result stands out, an oddity in the published order or in some numbers' counts
  could be the reason, and not movement.
- **BEST by points, both followers, LAST, LOWEST, WORST, coloured squares and places are second:** each beside its own
  luck, and none of them raises a claim.
- **If a main test stands out,** a separate step is proposed to him: the real draws shuffled, whole draws at a time, and
  the full search run on each shuffle. How many, their numbers, the time and the statistic would be fixed first, with
  a GO of its own. It tests whether the draws are compatible with any order being as good as another. It
  cannot say that their order caused the result, nor that movement did. The cheap shuffle of the centre's movement (2.2)
  is in the first run.

**What it takes** (1,000 histories, to the corrected rules, `sizing_v2.py`):

| Totals | Powerball: usual; 1 in 20; 1 in 40 | Oz Lotto: usual; 1 in 20; 1 in 40 |
|---|---|---|
| One combination by itself, hits | 627 | 245 |
| **BEST by hits** | 683; 703; 707 | 283; 296; 299 |
| BEST by points | 316; 334; 338 | 17; 22; 22 |
| Hits follower: its hits | 557; 589; 594 | 193; 213; 218 |
| Hits follower: its points | 236; 265; 269 | 5; 10; 12 |
| Points follower: its hits | 558; 589; 596 | 192; 215; 218 |
| Points follower: its points | 236; 265; 270 | 5; 11; 12 |
| LAST, the last draw repeated: hits | 628; 661; 666 | 244; 267; 274 |

These were for sizing only. **The marks the report uses, from the 9,999 fair histories made on 27 December** (WORST from
the first 999; entry 1521). A mark is a value that luck reaches 1 time in 20 (or 40) or less, equals counted; for the
poor end that means at or BELOW it:

| Totals | Powerball: usual; 1 in 20; 1 in 40 | Oz Lotto: usual; 1 in 20; 1 in 40 |
|---|---|---|
| **BEST by hits** | 683; 702; 707 | 284; 297; 299 |
| BEST by points | 316; 333; 337 | 17; 22; 22 |
| LOWEST, hits of TOP | 572; 554; 550 | 207; 196; 193 |
| LOWEST, points of TOP | 220; 205; 202 | **0; no attainable cutoff** |
| Hits follower: its hits | 557; 590; 596 | 193; 214; 218 |
| Hits follower: its points | 237; 265; 271 | 5; 11; 12 |
| Points follower: its hits | 557; 589; 595 | 193; 214; 218 |
| Points follower: its points | 236; 264; 270 | 4; 11; 12 |
| LAST, every draw scored: hits | 627; 662; 669 | 245; 268; 272 |
| LAST, every draw scored: points | 266; 297; 302 | 6; 12; 14 |
| WORST by cost, the poorest: hits | 572; 552; 548 | 208; 196; 194 |
| WORST by density, the poorest: hits | 572; 554; 551 | 208; 196; 192 |
| WORST by cost, the best: hits | 684; 703; 706 | 284; 296; 299 |
| WORST by density, the best: hits | 684; 702; 706 | 284; 297; 299 |

**LOWEST by points says nothing in Oz Lotto:** in 97 of 100 fair histories some combination ends with no points at all,
so no low total is rare. It is shown, with that said beside it.

The reviewer's exact calculation for a follower, 590 and 214 hits, 265 and 11 points, agrees with the 9,999 to within
one. It is the check on the simulation.

**What could be caught** (100 invented worlds of each kind, in which each number carries on by its own last arrow with
the chance given; caught by BEST by hits at 1 in 20):

| The world | 1 in 10 | 2 in 10 | 3 in 10 |
|---|---|---|---|
| Comes back on the other side: Powerball; Oz Lotto | 4; 9 | 22; 12 | 56; 51 |
| Stops at the edge: Powerball; Oz Lotto | 99; 88 | 100; 100 | 100; 100 |

**So weak movement of the kinds tried was often missed,** and a null does not say that there is none. The second line
flatters: numbers that stop at the edge pile up there and are caught as hot numbers. By points, Oz Lotto catches almost
nothing until movement is strong (7 of 100 at 3 in 10, coming back). Its two followers differ on 93 draws in 100, and
earn about 5 points in the whole history: **for Oz Lotto, points are for interest and not for judging.**

### 6.2 AV-REPORT: one page, and the same in text

The game is chosen at the top, as in the movie. In this order:

1. **The answer, in words,** with both games' chances, or "pending" until the other game has been run. "The best of
   500 combinations got N hits. Luck gives the best of 500 about 683, and 702 or more only 1 time in 20. So ..."
2. **How the seven are made:** one real forecast drawn step by step: paths, average arrows, goals, edge, settled
   boxes, what was drawn. Any combination and draw can be chosen.
3. **Together, and apart:** AV-A and AV-B each with its own table: matrices down, pairings across, one for each number
   of arrows and edge rule, by hits or by points. Beside it, how many squares luck alone would colour.
4. **Who is in front:** the scoreboard after any draw, draw by draw, those level shown as level. It says "chosen as it
   went" or "chosen at the end, with hindsight" on the picture itself.
5. **What if I had followed the leader?** The two followers, each in a box of its own (below).
6. **LAST:** what simply repeating the last draw would have got on the same draws, and how often each combination did
   just that.
7. **Where forecasts fell:** inside, edge and corner beside luck: the start of AV-EDGE.
8. **LOWEST and WORST,** each explained in two lines where it stands: LOWEST with those level; TOP beside both WORST
   sevens for any combination and draw, and the totals beside luck.
9. **How to look further:** one short query for each figure or view, linked.
10. **What was run:** the settings, what was left out and so is "not made" (never nought), and the time each part took.
11. **The final rankings** (asked for by the owner on 28 December): every combination's TOP and both its WORSTs, each
    an entry of its own, by points and by hits side by side; the first 100 (50 until 28 December, 14:05), with those
    level, or all; all together, or some of them. Under each: how many of the places TOP and each WORST hold, and the
    average of ALL the entries of each, which says how far apart they are. It describes and raises no claim: the
    comparison with luck is for the best TOP alone. **Under them, the same entries with the seven each gives for the
    next draw, not yet drawn** (his of 13:57 and 14:05): by the same calculation, from the draws there are and nothing
    later. The text report has the first 100 of all four tables. It stands last on the page.

LATER and ALL are dropped, as the reviewer advises.

**How a follower would be shown.** The rule stands beside the figure every time, for a reader who has read nothing
else:

> **FOLLOW THE MOST HITS.** Before each draw it compared all the combinations of this game, using only the earlier
> draws. It took the one with the most main hits so far. If several were level, the most points among those; if still
> level, the first in the published order. It earned only what that one got on this ONE draw, and never anyone's past.
> Then it chose again.
> The first 50 forecasts were only scored, so that there was a record to go by. It followed from draw 1200 to 1597: 398
> draws. Hits earned: 557. Luck: about 557; 590 or more 1 time in 20. **Ordinary.** Repeating the last draw instead,
> on the same draws: so many.
> Points earned (Powerball assumed won): 236. Luck: about 236; 265 or more 1 time in 20. **Ordinary.** Division 9, so
> many times; Division 8, so many; no prize, so many. Points are not money.
> It changed whom it followed so many times. It followed the same COMBINATION as the points follower on so many draws,
> and had the same SEVEN on so many.
> *Draw by draw:* known up to draw | followed | its hits and points before | why | level with it | seven | drawn |
> earned | so far.

The points follower has the same box, with "most POINTS" in its rule. Between them stands one draw on which they chose
differently, told in words, and one where a tie was settled and nothing was won. In Oz Lotto (first followed: draw 1530)
it says that past supplementaries, through points, can change whom a follower follows, and never what any combination
forecasts.

### 6.3 The preview, before any real draw

The whole report and both databases are first made from INVENTED draws, for the owner to read: a full path of seven, a
landing past a side, two on one box, the followers differing, a tie, a draw with no prize. **If he cannot tell what
was known, what was chosen and what was earned, the page is put right first.**

## 7. How it would be built and run

He prefers larger steps, so there are two, each with its own GO.

| Step | What | Real draws? |
|---|---|---|
| **1. Build it all** | The calculation, as one pure function of its settings; the databases; the report; the commands' acceptance of an AV database; the movie's corrections (8.5); WORST by both rules; tests; the chance file; the preview. The reviewer reads it once, whole. The owner looks at the preview | **None** |
| **2. Run it** | One command in DEV, on the latest results databases, read-only. One to two minutes for both games (measured in the cloud: 53 to 103 seconds). Then the findings, discussed | **Yes: a GO of its own** |

- **The calculation is in Python** and runs with what the trees have. The C program is Claude's, in the cloud, and makes
  the 9,999 fair histories. Python alone, as built, takes about 5 seconds for one history of both games, 8 with WORST:
  all of them would take the owner's 3900X somewhere between one and three hours, not the two days Claude had said. How
  the two programs are shown to agree is in 4.5. For the corrected rules, every one of 73,500 forecasts already agreed
  as a set of seven, with both followers' choices (`check_av_walk.py`); the reviewer scored 365,000 more afresh and
  agreed; and the programs as built agree position by position on 40 whole histories, 7.3 million forecasts
  (`exchange/CLAUDE_WEB_TOOLS/av_step_1/`).
- **No engine file changes,** and no science is calculated again. The DB part changes, and so needs its own approval
  and travels with his next release.
- **DEV first.** Being installed runs nothing. In QA or PROD he may run it later if he wishes; on the same draws it
  must give the same figures.
- **The times on his PC are measured in the preview** and told to him before step 2. Every run times its parts and
  says so: pairing, paths, settling, WORST by cost, WORST by density, scoring, the followers, where forecasts fell,
  the look at the centre, writing and checking the database, the report. What two parts share is counted once: the
  density, which also settles equal costs, is timed with density. Turning a part off never changes another part's
  figures.
- **Every draw there is, and each checked whole.** `REAL` reads from 1144 and from 1474 to the last draw in the results
  database of each game that goes furthest, and only if that was built from exactly the results the tree accepts now
  (4.6). The former reserve of the movies is in it (G). The draws'
  fingerprint is kept in the run's record. No draw is used to forecast itself or an earlier one, and none is made up
  for after the last. (R2's wall at a fixed end, and AV1-6, went with the fixed end.)
- **The one function of its settings** is what a method family could use later. Building it that way costs nothing and
  decides nothing.

## 8. The final movie: `DB_MOVIE.bat`

The reviewer has now read it: **it passes on the ordinary path,** with three findings (8.5).

### 8.1 What it is

`DB\DB_MOVIE.bat` runs `DB/system/db_movie.py`, which reads the main numbers of each game from the latest database in
that tree's `DB` folder, READ-ONLY, checks every draw, and writes one page, `DB\DB_MOVIE.html`, from
`DB/system/movie_page.txt`. `DB_BUILD.bat` calls it after a build that made every database asked for; the build's
result does not depend on it. The page always has that name, is made afresh each time, asks nothing of the network,
and is neither committed nor installed; the command and its two files are, with the database software.

### 8.2 Every setting

| Setting | Choices | At the start | Whose |
|---|---|---|---|
| Game | each game with a database; the other stops and is hidden | Powerball | the owner |
| Show | real draws; invented draws, pure chance, each movie coming back by its number | real | the owner; Claude |
| Layout | eight in two rows of four; the middle five in a row; any one matrix (11 or 13) | eight | the owner |
| Grey circles, orange blobs | each on or off; with both off the drawn boxes are coloured | both on | the owner; the last is the reviewer's |
| Pairing | least distance, least squares, drawn order, greatest distance | least distance | the owner |
| Repeated numbers stand still | on or off | on | the owner |
| First and last draw | any range | every draw | the owner |
| Frames a second | 1 to 60 | 20 | the owner |
| In-between frames | 0 to 30 (0: hard cuts, actual draws only) | 10 | the owner |
| Extra hold on each draw | 0 to 20 frames | 3 | Claude, accepted |
| PERCENT_FILL, black at a circle's edge | 0 to 100 | 50 | the owner |
| Size of the picture | 30 to 100 in 100 of what fits | 100 | Claude, for his eyes |
| Notes | "Note this moment" writes the draw and every setting; kept for each game by the browser; saved to a file | | the owner; Claude |

**The eight.** Powerball: 3x12, 4x9, 5x7, 6x6 over 7x5, 9x4, 12x3, 18x2. Oz Lotto: 4x12, 5x10, 6x8, 7x7 over 8x6,
10x5, 12x4, 16x3: the middle one, three before it and four after. **The drawing itself** is the joint paper's (b).B1,
unchanged: outer circles, loose filled blobs, holes open, one field of all seven circles.

### 8.3 What changed since the reviewer first read it

| The finding | What was done |
|---|---|
| His: the movie jumped left and right (the reviewer suspected it) | The controls have a fixed width, and nothing that changes while it plays sets a width; a check reads the movie's place at every step |
| MV-1, the notes | Kept by game; a note now gives PERCENT_FILL, the pairing and the invented movie's number |
| MV-2, completeness | Every draw from the game's first to the database's last must be whole, or no page is made. With the reserve open, the first viewing's cut is gone |
| MV-3, display | The bare boxes are shown when both layers are off; a line under the movie says that the movement is drawn in |
| His: pairings, repeats, five, eight, size, one page for both games, the database command | As in 8.2 |

### 8.4 What was seen, and the reserve

All of it suggestive. The owner watched with every pairing: nothing stood out in the movement. One sighting, clumping
in Powerball: 218 of the 303 watched draws had 5 or more numbers in their two largest blobs; pure chance gives 211,
and 19 histories in 20 give 195 to 226. The rule was committed before any real draw was counted (`0e38a61d`) and
checked once in 145 unwatched draws just before the reserve was opened: 70.3 in 100 against 69.5. Closed. **He then
opened the reserve for good.** This experiment therefore has no untouched past draws.

### 8.5 Its corrections, in step 1

| Finding | What will be done |
|---|---|
| MV-4: a failure while writing could spoil the page made before, though the words promise it is kept | The new page is written beside the old one and takes its place only when whole |
| MV-5: a database edited by hand, with draws beyond its stated last, could confuse the page | The draws must be exactly the first to the last, each with seven numbers in places 1 to 7, or it says so and makes nothing |
| MV-6: with circles and blobs both off, the boxes stand still while the words say "moving" | The words say "holding draw i". A note also gives the picture's size; the time for a draw is called nominal |
| Equal pairings (decision F of v0.2) | The movie takes the rule of 2.1, so that the movements seen are the ones counted. The order drawn stays as it is |
| After a build, a page that could not be made is easy to miss | `DB_BUILD.bat` ends with a line saying so |

## 9. For the owner

**All decided on 27 December.** At 19:16: C (no invented history kept beyond the preview); D (inside DEV's `DB`, its
code in Git); installed like his other work, with the chance file; LOWEST kept; WORST in two ways, by cost first. **At
21:06: yes to every line below (entry 1519).**

| | Decided: yes | Why Claude recommended it | Reviewer |
|---|---|---|---|
| **A** | The design in this paper, with the differences in section 10 | Yes (recommended). Both AIs now agree on it | Yes |
| **B** | **GO for step 1:** build it all and test it, on invented draws only; the reviewer reads the whole build; then the preview | Yes (recommended). Nothing real is touched | Yes |
| **E** | The lists: AV on "studies to perform", with AV-EDGE after it. No method family is listed until the findings are in | Yes (recommended). The findings should say whether methods are worth building | Yes |
| **F** | The database software changes, in step 1: the commands accept an AV database (without `--memory`, `--save` and `DB_SAVE`), and the movie's corrections | Yes (recommended). Without it his usual commands refuse the new databases | Yes |
| **G** | The last draws fixed at 1597 and 1714 | Yes (recommended). It leaves every later draw outside the study. **Replaced by the owner on 28 December (entry 1525): every draw there is, whenever he runs it** | Yes |
| **H** | Run by hand only, not after every research job as E_68 is | Yes (recommended). With the same draws, another run gives the same answer | Yes |
| **J** (new) | WORST is measured from the seven goals **one draw ahead**, not from the numbers where they stand now | One draw ahead (recommended). Otherwise every pairing, length and edge rule of a matrix has the same WORST | One draw ahead |
| **K** (new) | WORST's poorest and best totals go into the chance file too, **from the first 999 histories** (settled 21:06; first put as all 9,999, under 4 hours) | Yes (recommended). About an hour of Claude's cloud time in all, instead of 40 minutes, and none of his. A "1 in 20" is then good to about 0.7 in 100, enough for a side question. Without it his WORST totals have nothing to be compared with | "Price it first": this is the price |

**Not asked now:** the GO to run on real draws (step 2), and anything about a method family. (There is no decision I,
so that it is not taken for a 1.)

## 10. Where this differs from what the owner said or was shown

1. **"Installed like the others" is read as installed, not as run by itself.** E_68 does run by itself. Decision H asks
   him.
2. **The two WORST rules are kept as he asked, but nearly agree** (6 of 7 numbers the same). He may have hoped for two
   different views.
3. **Equal costs are settled by density** (2.6), which he has not been shown before.
4. **He asked to be able to leave out dear work.** `--worst off` does that. There is no switch for one rule alone,
   since each takes seconds. The whole histories, the dear part, are already gone.
5. **An AV database opens with his usual commands, but `--memory`, `--save` and `DB_SAVE` refuse it** (4.6).
6. **His guess about the edges was wrongly said to have come out the other way round.** It is partly right, and open
   (section 5).
7. **The sizes he was told have grown with WORST:** about 155 MB for both games, not 125; about 46 MB in a backup, not
   36. The chance files are about 6 MB, and about 9 since every length was added (28 December); he was told "a few".
8. **He said he would not mind every trajectory being kept** (18:44), then that comparing with chance must not be so
   dear (19:02). None is kept beyond the preview; any can be made again from its number.
9. **The 100 histories that were to check the fast program are now 20 of each game** in the cloud and one of each on
   his PC (4.5).
10. **The report's page is not in Git,** because it holds the draws; a short evidence report is. He was told "all code,
    tests and reports".
11. **If something stands out, the shuffle that asks whether the draws' order matters is a separate step** with its own
    GO, not part of the first run (6.1).
12. **Each run makes a new, dated database,** as `DB_BUILD.bat` does.
13. **The method family is on no list yet.** v0.2 proposed "to be developed"; he has since put the experiment first.
14. **The times are the cloud's** until the preview measures them on his PC. The earlier estimates were far too high.
    (Measured since: 115 seconds for the whole preview on his 3900X, entry 1527.)
15. **`REAL` stops unless each game's database is of exactly the results the tree accepts now** (4.6). He asked for
    every draw to be used, and not for this stop. He was told of one part of it, for a database that ends too early
    (entry 1526); the reviewer advised the rest and Claude agrees, because only the first look is the test, and it
    should be at the right draws.
16. **A new `REAL` run gives its report a name of its own** (4.6). He was shown one fixed name, made afresh.

## 11. Answers to the reviewer

**On v0.4 and its addendum. Every finding is accepted.**

| Finding | Answer |
|---|---|
| R1, what the two tests protect | Accepted: 6.1. The full shuffle is a separate step, priced and fixed first |
| R2, the end of the range | Accepted: section 7. The C prototype did make a set for the draw after the last; the final one will not |
| R3, numbered histories that can be made again | Accepted: 4.5. Done already in the trial of 2.6 |
| R4, "box by box" claimed too much | Accepted: 4.5. The next comparison follows each number. The Python's small bonus of 0.000001 goes, and close cases are tested on purpose |
| R5, the edges | **Accepted, and Claude was wrong:** section 5 is rewritten. The figure was in Claude's own table |
| R6, spreads by kind of box | Accepted: added up within each history first (4.5) |
| R7, missing links | Accepted: 4.3 |
| R8, the rule beside each result | Accepted, nearly in your words: 6.2 |
| R9, saving, Git, approval | Accepted: 4.6. Unsupported saves are refused before any work. DB has its own approval; if the manual changes, that is INFRA's |
| Keep LOWEST; two WORST rules; never copy TOP | Accepted: 2.6, 3.1 |
| Goals one draw ahead for both rules | Agreed, and put to the owner as decision J |
| `--worst-only-selected` | **Not taken:** it saves seconds and adds a case to test |
| WORST left out of the 9,999 until priced | Priced: under 4 hours of cloud time for all, about an hour in all for the first 999. The owner chose 999 (decision K) |

**Three things to look at in the whole-build review:** equal costs settled by density (2.6); the near sameness of the
two WORST rules, and whether the report says so plainly enough; and the refusal of saves for AV databases (4.6).

**On v0.2:** AV-1 to AV-3 and MV-4 to MV-6 were accepted and stand as v0.4 gave them; the answer there on spatial bias
is withdrawn in favour of section 5.

## 12. Left out, and why

Paths that wrap round as well as landings; bouncing off the edge; weighting recent arrows more; bending or speeding
paths; learning arrows box by box; a third score by rarity; the Powerball number itself. Each could be asked later.
None is needed for the question in section 1. Averaging every arrow back to the first draw shrinks towards "the last
draw again".

**A method family stays possible, and nothing is decided:** the owner's thoughts (shared code, one well-named variant
for each chosen combination, the experiment limiting which) are kept in v0.2, section 2.14, with the reviewer's
qualification: choosing a rule after seeing this history makes this history part of its making, even for a follower
that looks only backwards. Only draws after 1597 and 1714 could then speak for it.

**What has been tried before:** MATRIX_A (18 December, Oz Lotto, 189 forecasts, 99 ways, all within chance) had this
idea with one arrow, and the centre's movement with one. Powerball, these pairings, 2 to 5 arrows, both edge rules and
the followers are new. For Oz Lotto it is the same draws again, and not independent evidence.

## 13. Files

In `exchange/CLAUDE_WEB_TOOLS/average_vectors/`, each with its output: `av_walk.c` (the whole walk, to these rules),
`check_av_walk.py` (the independent version), `sizing_v2.py`, `where_forecasts_fall.py`, `trial_schema.sql`,
`trial_database.py`, `points_chances.py`. History, to the old rules: `average_vectors.c`, `check_the_c.py`,
`sizing.py`. For 4.5: `chance_file_size.py`.
For 2.6: `worst_trial.c`, `worst_summary.py`, `worst_size.py`.
