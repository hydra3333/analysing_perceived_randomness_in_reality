# Average vectors in the movies: an experiment, its database and its report. Proposal v0.4

**Version 0.4, 27 December 2026. By the Claude web chat, for the reviewer's review and then the owner's decision.** It
takes the place of v0.3, which the reviewer has not read. **What changed since v0.3 is only where it lives, what is
kept and what is installed** (4.5, 4.6, sections 7, 9 and 10); the calculation, the scoring and the statistics are
v0.3's, unchanged.

**Status: a proposal. NO REAL DRAW HAS BEEN USED for it,** and nothing is authorised by it. Written under Opus 5.6;
Fable is still out.

| Read | For |
|---|---|
| Sections 1 to 3 | What is asked, what is calculated, how it is scored and followed |
| Section 4 | The database, `AV-DB`: every calculation kept and open to your SQL |
| Section 5 | Do averaged arrows steer away from the edges? What was found, and the study it becomes |
| Section 6 | The report, and what luck allows |
| Sections 7 and 8 | How it would be built and run; the movie and its corrections |
| Section 9 | **What is settled, and the decisions still open: A, B, E, F, G, H** |
| Sections 10 to 12 | Where this differs from your words; answers to the reviewer; what is left out |

**What the reviewer was given and said:** `exchange/ChatGPT_Average_Vectors_And_Movies_Response_v0_2_20261227.md`
(`81f963bc`) and `exchange/ChatGPT_Average_Vectors_And_Movies_Review_20261227.md` (`18c36587`): a conditional pass.
Its findings are accepted (section 11). Two were real faults of Claude's prototype and are corrected and checked
again.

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
- **18:37:** "larger design/development steps rather than smaller ones is preferred"; and Claude may question any
  decision.

### 1.2 What the owner has settled

1. Pairing is flat, in two dimensions, as in the movie. The arrow is in three: so many boxes across, so many down, and
   exactly one draw forward.
2. The last 1, 2, 3, 4 and 5 arrows, each a combination of its own. A number drawn twice running stands still in the
   pairing.
3. Every combination forecasts at every draw, for ever. Its own success, and anyone else's, NEVER touches what it
   forecasts.
4. Supplementaries score. They never forecast and never pair.
5. Hits, and his points by the highest division reached, with the Powerball taken as won.
6. Two make-believe followers, scored apart from the experiment, each against its own luck. **They must be extremely
   clear in the report, or the results are worth nothing to him.**
7. A companion SQLite database with the whole of the real calculation, for questions foreseen and not.
8. The experiment and its findings come BEFORE any recommendation about a method family.
9. No whole invented history is kept beyond the preview (4.5).
10. It lives inside DEV's `DB` folder, its code in Git, and is installed like his other work, with the
    comparison-with-chance data travelling with it (4.6).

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
test.

### 2.3 The edges: two rules, side by side

- **Comes back on the other side:** past the right side, on at the left of the same row; past the bottom, on at the
  top. Each way by itself. It never spills into the next row, and time never wraps.
- **Stops at the edge:** it stays in the last box that way.

Only the landing wraps. The paths behind it are the movie's own, on the flat matrix. (A world that is round for the
paths too would be another experiment.) Exactly between two boxes, the further one in the direction of travel is
taken, and that holds at the seam as well.

### 2.4 Seven different boxes

A number of the last draw may be forecast again. An empty box may not. When two want one box, or one wants an empty
box, the seven take the seven different boxes with the least total distance from their adjusted goals; of equals, the
one that keeps the most wanted boxes; of equals, the lowest box for the lowest number, then the next.

**The arithmetic is exact.** Goals are whole numbers over x (or 7x). No goal is ever nudged to break a tie: v0.2's
prototype did that, by a hair of 1.001, and it sometimes changed a better forecast into a worse one (the reviewer's
AV-2, a true fault). Totals of distances are called equal within 0.0000000001; the nearest two unequal ones seen were
66 times further apart.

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

**The last draws are fixed now, at 1597 and 1714,** whatever the database holds on the day it is run. The draws after
them are the only fresh evidence there will be, and are kept for that.

## 3. Scoring, and the two followers

### 3.1 Three questions that must not be mixed

| Question | How it is answered | What it is NOT |
|---|---|---|
| **Who is in front?** (the scoreboard) | After every draw: every combination's hits and points so far, its place, and those level with it | A record anyone could have earned: the leader changes |
| **Who finished in front?** (BEST) | The most hits, and the most points, at the end | Something that could be known beforehand |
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
score is in it. No question needs the program to be run again.

**A trial was built from invented draws, to measure it** (`trial_schema.sql`, `trial_database.py`). It has all the
large tables and most of the views; what is still to add is small (`centre`, the dictionary, the luck of 4.5).

| | Powerball | Oz Lotto |
|---|---|---|
| Size on disk, with its index | 75 MB | 48 MB |
| Nearly every question tried | under half a second | under half a second |
| The largest: every position of every combination | 1.0 second | 0.7 second |
| Its own checks | all pass | all pass |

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
| `follower_choice` | whom a follower followed at a draw, and how many were level | 796; 370 |
| `luck`, `luck_place` | the invented histories' results (4.5) | below |
| `dictionary` | what every table, view and column means, in your terms | |

How they join: `layout` to `box` and `combination`; `combination` to `landing` and `forecast`, by draw; `forecast` to
`follower_choice`; `draw` to `drawn`, `scoring_only`, `link` and `centre`.

### 4.3 The views: what you would open first

| View | One row is |
|---|---|
| `v_landing` | a position, stage by stage: from, average arrow, raw goal, adjusted goal, wanted, given, how far it was moved, whether it was drawn |
| `v_trail` | one step back of one position's path |
| `v_crossing` | a position that passed a side: which side, and how far past |
| `v_forecast` | a forecast beside what was drawn, with the last draw repeated as a comparison |
| `v_scoreboard` | a combination after a draw: totals so far and its places, equals sharing a place |
| `v_follower` | a follower at a draw: known up to which draw, whom it followed, how that was settled, what it earned |
| `v_two_edges` | a draw where the two edge rules, all else the same, gave different sevens |
| `v_same_seven` | a draw and a seven that several combinations gave |
| `v_where` | a combination and a kind of box: how often forecast there, how often drawn, how many such boxes there are |
| `v_final` | a combination at the end: hits, points, wins by division |

**No view multiplies a score.** Scores are totalled from `forecast`, one row a combination and draw, and never from
the seven positions or their steps; the dictionary says so at each view.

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
| **The chance file,** from 9,999 fair histories of each game | Claude's cloud, about 40 minutes (estimated from 200) | **about 6 MB as plain text, both games** (measured on stand-in figures; 2.4 MB zipped) | In Git and installed, with the code |
| The preview: one invented history of each game, whole | His PC, 3 to 5 minutes (estimated) | about 125 MB | Until he has read it |
| Any other single history | His PC, the same, from its number | about 125 MB | As he likes |

**What the chance file holds:** for each history, every figure of section 6; for each combination, stage and box, and
for each kind of box, how often a forecast fell there, with its spread; and at its head, the rules' version, the last
draws and the numbers of the histories. A run whose rules or last draws differ from the head says so and stops: it
would be comparing unlike things. It holds no real draw. It is loaded into `luck` and `luck_place`, so that every AV
database carries its own comparison.

**Two checks that the fast program and the slow one are the same:**

1. In the cloud, 20 whole histories of each game are made by both the C program and the Python one, and compared box
   by box, follower by follower: over 7 million forecasts. (v0.3 had 100, on his PC, which were to be kept anyway.)
2. On his PC, the preview's own history is one of the 9,999, so its figures must equal its line in the chance file. So
   the Python that will read the real draws is proved on his Windows, at no extra cost.

### 4.6 Where it lives, and how he opens it

**SETTLED by his words of 19:10 and 19:16: inside DEV, as his other work is.** v0.3 put the databases in a folder of
their own outside the tree. That was for the 12 GB, which has gone.

| | Where | In Git | In a tree's backup | Installed in QA and PROD |
|---|---|---|---|---|
| Programs, the chance file, a README | `DB\AV\` | Yes | Yes | **Yes:** one line, `AV`, in the project's list |
| Tests | `tests\` | Yes | Yes | As the other tests are |
| The databases | `DB\` | No, as every `*.sqlite` | Yes, where made | Never: each tree makes its own |
| The report's page and text | `DB\` | No, as the movie's page; the real run's report is committed under `exchange/` as the evidence | Yes, where made | No |

- **Nothing is ever written into `DB\AV\`.** Everything in a listed folder is installed and is part of the approval of
  DB, so a page or database left there would look like changed software.
- **What it costs a backup:** both databases together are about 125 MB, and zip to about 36 MB; perhaps ten seconds
  more. DEV's four results databases were 1,785 MB at the last backup recorded. Only a tree where it has been run
  pays.
- **Their names cannot be mistaken for the results databases:** those begin `DB_`, and the commands look for that
  form. Like `DB_BUILD.bat`, each run makes a NEW file with its date and time, so nothing he has added to an earlier
  one is lost.
- **His usual commands open them** (decision F). Today `DB_QUERY`, `DB_OPEN` and `DB_PYTHON` refuse any file that
  `DB_BUILD` did not make (tried). Proposed: they accept an AV database too, by its path, know it by a mark inside it,
  and say so on opening.
- **It is the tree's own Python** (`.venv`), with nothing new installed.
- **Run by hand only** (decision H). E_68 runs after every research job. This would give the same answer every time,
  since the last draws are fixed.

## 5. The edges: do averaged arrows steer away from them?

### 5.1 What the arithmetic says

**They steer TOWARDS the edges, and further towards the corners.** A number in the first column can only have come
from that column or from further in, so its arrow points outward or along (the reviewer's third point, which is
right). The same holds in a milder way everywhere: a number's companion is, on average, nearer the middle than it is,
so carrying on in the same direction leads outward. In fair draws the next real move does the opposite: from a side
there is nowhere to go but in or along.

### 5.2 What was measured

200 fair histories of each game (`where_forecasts_fall.py`). 1.00 means that a kind of box gets its fair share. 7x5,
least distance:

| 7x5 | Average of | Inside | Edge | Corner |
|---|---|---|---|---|
| Wanted, comes back | 1 arrow | 0.77 | 1.08 | 1.54 |
| | 2 arrows | 0.68 | 1.10 | 1.80 |
| | 5 arrows | 0.81 | 1.06 | 1.48 |
| Given, comes back | 2 arrows | 0.71 | 1.12 | 1.59 |
| Wanted, stops | 1 arrow | 0.54 | 1.03 | 2.60 |
| | 2 arrows | 0.55 | 1.08 | 2.36 |
| Given, stops | 1 arrow | 0.59 | 1.14 | 1.96 |
| | 2 arrows | 0.60 | 1.15 | 1.92 |

- **Coming back on the other side softens it and does not remove it.** The owner's hope is half met. Only one case is
  quite even: the order drawn, one arrow, coming back.
- **Stopping at the edge piles forecasts up in the corners:** with the greatest distance and one arrow they are wanted
  four to six times as often as their share.
- **Settling the seven together takes some of it back,** because only one can have the corner.
- **More arrows shorten the average,** but the pull stays: with five arrows most goals are near the number's own box,
  and still lean outward. All together with five arrows is almost even, because it hardly moves.
- **It costs nothing, and earns nothing, in fair draws.** A forecast in a corner is drawn exactly as often as one
  inside: 0.202 against 0.199, where even is 0.200. The comparison with luck (section 6) carries the same lean, so it
  is not upset by it.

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
- **How a box is classed:** a side counts only where the matrix is more than one box long that way, so 1x35 has two
  ends and no edges. Empty boxes are not a side; "beside an empty box" is a class of its own.
- **Its comparison:** `luck_place` holds the same counts for all 9,999 fair histories, with their spread.

## 6. What luck allows, and the report

### 6.1 The comparison

**The one main question, for each game: did the best of all combinations get more HITS than luck gives the best of as
many?** The whole search is run on 9,999 invented fair histories of the same length, every combination on the same
invented draws, and the real best is laid beside those bests. Everything else is second.

**Fixed before any real draw is used:** the last draws (2.5), 9,999 histories, numbered 1 to 9,999, and what counts:

- **Two main tests, one for each game.** The stronger must be beyond 1 in 40; if it is, the other must be beyond 1 in
  20 (Holm's rule). So a false alarm anywhere comes at most 1 time in 20.
- The chance is (1 + the invented histories that do as well or better) / 10,000, given with its uncertainty.
- **BEST by points, and the two followers, are second:** each beside its own luck, and none of them raises a claim by
  itself.
- **If a main test stands out,** the real draws are then shuffled, whole draws at a time, and everything is run again.
  That says whether their ORDER did it. It does not prove movement.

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

The reviewer's exact calculation for a follower, 590 and 214 hits, 265 and 11 points, agrees to within one or two. It
will be used as the check on the simulation.

**What could be caught** (100 invented worlds of each kind, in which each number carries on by its own last arrow with
the chance given; caught by BEST by hits at 1 in 20):

| The world | 1 in 10 | 2 in 10 | 3 in 10 |
|---|---|---|---|
| Comes back on the other side: Powerball; Oz Lotto | 4; 9 | 22; 12 | 56; 51 |
| Stops at the edge: Powerball; Oz Lotto | 99; 88 | 100; 100 | 100; 100 |

**So weak movement would be missed,** and a null does not say that there is none. The second line flatters: numbers
that stop at the edge pile up there and are caught as hot numbers. By points, Oz Lotto catches almost nothing until
movement is strong (7 of 100 at 3 in 10, coming back). Its two followers differ on 93 draws in 100, and earn about 5
points in the whole history: **for Oz Lotto, points are for interest and not for judging.**

### 6.2 AV-REPORT: one page, and the same in text

The game is chosen at the top, as in the movie. In this order:

1. **The answer, in words.** "The best of 500 combinations got N hits. Luck gives the best of 500 about 683, and 703
   or more only 1 time in 20. So ..."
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
8. **How to look further:** beside every figure, the SQL that gives it.

LOWEST is one line in an appendix; LATER and ALL are dropped, as the reviewer advises.

**How a follower would be shown.** The rule stands beside the figure every time, for a reader who has read nothing
else:

> **THE HITS FOLLOWER.** Before each draw it looked at who had the most HITS up to the draw before. It followed that
> one for one draw, and earned what that one earned on that draw. It never earned anyone's past.
> Draws followed: 398 (from the 51st forecast). Hits earned: 557. Luck: about 557; 589 or more 1 time in 20.
> **Ordinary.**
> Points earned (Powerball assumed): 236. Luck: about 236; 265 or more 1 time in 20. **Ordinary.** Wins: Division 9,
> so many; Division 8, so many; no prize, so many.
> It changed whom it followed so many times. It followed the same one as the points follower on so many draws.
> *Draw by draw:* known up to draw | followed | because | level with it | forecast | drawn | earned | so far.

The points follower has the same box, with "most POINTS" in its rule. Between them stands one draw on which they chose
differently, told in words.

### 6.3 The preview, before any real draw

The whole report and both databases are first made from INVENTED draws, for the owner to read: a full path of seven, a
landing past a side, two on one box, the followers differing, a tie, a draw with no prize. **If he cannot tell what
was known, what was chosen and what was earned, the page is put right first.**

## 7. How it would be built and run

He prefers larger steps, so there are two, each with its own GO.

| Step | What | Real draws? |
|---|---|---|
| **1. Build it all** | The calculation, as one pure function of its settings; the databases; the report; the commands' acceptance of an AV database; the movie's corrections (8.5); tests; the chance file; the preview. The reviewer reads it once, whole. The owner looks at the preview | **None** |
| **2. Run it** | One command in DEV, on the latest results databases, read-only. About 3 to 5 minutes for both games (estimated). Then the findings, discussed | **Yes: a GO of its own** |

- **The calculation is in Python,** exact, and runs with what the trees have. The C program is Claude's, in the cloud,
  and makes the 9,999 fair histories; Python would need about two days on his PC. How they are shown to agree is in
  4.5. For the corrected rules, every one of 73,500 forecasts already agrees box by box, with both followers' choices
  (`check_av_walk.py`). The C program and its output stay under `exchange/CLAUDE_WEB_TOOLS/average_vectors/`.
- **No engine file changes,** and no science is calculated again. The DB part changes, and so needs its own approval
  and travels with his next release.
- **DEV first.** Being installed runs nothing. In QA or PROD he may run it later if he wishes; on the same draws it
  must give the same figures.
- **The times on his PC are measured in the preview** and told to him before step 2.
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

**Settled on 27 December, 19:10 to 19:16:** C (no invented history kept beyond the preview); D (inside DEV's `DB`, its
code in Git); installed like his other work, with the chance file.

| | Still open | Recommendation, and why |
|---|---|---|
| **A** | The design in this paper, with the differences in section 10 | Yes (recommended). The review's findings are met, and two programs agree |
| **B** | **GO for step 1:** build it all and test it, on invented draws only, ending with the preview | Yes (recommended), after this review. Nothing real is touched |
| **E** | The lists: AV on "studies to perform", with AV-EDGE after it. The method family is noted as a possibility and goes on no list until the findings are in | Yes (recommended). The findings should say whether methods are worth building |
| **F** | The database software changes, in step 1: the commands accept an AV database, and the movie's corrections | Yes (recommended). Without it his usual commands refuse the new databases |
| **G** | The last draws fixed at 1597 and 1714 | Yes (recommended). It keeps every later draw fresh, to test whatever is found |
| **H** | Run by hand only, not after every research job as E_68 is | Yes (recommended). With the last draws fixed, another run gives the same answer |

**Not asked now:** the GO to run on real draws (step 2), and anything about a method family.

## 10. Where this differs from what the owner said or was shown

1. **He said he would not mind every trajectory being kept** (18:44), then that comparing with chance must not be so
   dear (19:02). None is kept beyond the preview; any can be made again from its number.
2. **v0.3's 100 whole histories on his PC, which were also the check of the fast program, are replaced** by 20 of each
   game in the cloud and one of each on his PC (4.5).
3. **v0.3's folder outside the tree is gone,** at his word. The reviewer had advised keeping the databases out of the
   tree and its backups; the owner has settled it the other way, now that they are small.
4. **"Installed like the others" is read as installed, not as run by itself.** E_68, the one study installed so far,
   does run by itself. Decision H asks him.
5. **He was told "a few MB" for the chance file:** it measures about 6 MB as plain text.
6. **Each run makes a new, dated database,** as `DB_BUILD.bat` does. v0.3 had one fixed name.
7. **The method family is on no list yet.** v0.2 proposed "to be developed"; he has since put the experiment first.
8. **The followers choose across both edge rules together.** v0.2's figures chose for each rule by itself, which was
   wrong for what he wants; those figures are withdrawn, and v0.2's sizes and rates with them.
9. **LATER and ALL are dropped, LOWEST is one line.** They were Claude's additions.
10. **The times are estimates** until the preview measures them on his PC.
11. **His guess about the edges came out the other way round** (section 5).

## 11. Answers to the reviewer

| Finding | Answer |
|---|---|
| AV-1, scoring, scoreboard and chooser kept apart | Accepted: 3.1, 3.3. Supplementaries have a table of their own. Two tests will change only them, and only later draws, and see that no forecast changes |
| AV-2, the 1.001 hair | Accepted; a true fault of Claude's. Exact fractions, no nudge. Your case now gives 9 and not 10, in both programs |
| AV-3, one follower across both edges | Accepted. Your tie-breaks are taken as they are |
| Agreement of totals can hide different paths | Accepted: the check now compares every forecast box by box, and both followers' choices |
| Landing rates covered only a part | Accepted: now every way and both edge rules. Past a side 30 in 100 (Oz Lotto 31), between boxes 17 (18), sets settled together 48 (46) |
| "By about draw 20 whatever the matrix" claimed too much | Accepted and withdrawn. It was seen in three matrices |
| Holm, whole-number totals, 9,999 histories | Accepted: 6.1 |
| Your exact law for a follower | Accepted, as the check on the simulation |
| LAST beside every result; no third score | Accepted |
| AV-DB | Accepted, with a design measured on a trial (section 4) |
| Spatial and boundary bias | Accepted: section 5. Your points hold wherever they were measured. Two are added: the lean is outward everywhere and not only at a side, and in fair draws it changes no one's hits |
| MV-4, MV-5, MV-6 | Accepted: 8.5 |
| Runtime and retention priced before deciding | 4.5 and section 7 |

These answer the review of v0.2. They were written in v0.3 and stand.

**What Claude asks the reviewer now:**

1. **Is the chance file sound evidence?** The fair histories are made by the C program in the cloud, not on the owner's
   PC. The proof is 20 whole histories of each game in both programs, the preview's line matched on his Windows, and
   your exact law for a follower. Is that enough independence?
2. **The statistics were designed under Opus, with Fable out.** Please look hardest there: section 6.1, the two main
   tests, what is second, the fixed last draws, and what a null could and could not say.
3. **Is it right to install a study that is run by hand and whose answer cannot change?** The owner wants it installed.
   Does anything in 4.6 break a rule of the install lists or of the approval of DB?
4. **The commands should open the AV databases.** You said that no change to R-052 was implied. Without one he would
   be left with bare tools for the very questions he wants to ask.
5. **Two steps and not several,** at his wish: this paper now, then one reading of the whole build, before the
   preview.
6. **Anything narrowed by accident?** Compare 1.1 with sections 2 to 6, and section 10 with what he said.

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
