# Average vectors as a forecast, and the final movie of study MV: a proposal for review

**Version 0.2, 27 December 2026 (v0.1 of the same day was not sent; this adds the owner's points for prize divisions,
2.6, and his method family for later, 2.14). By the Claude web chat, for the ChatGPT reviewer; then the owner
decides.**
**Status: a proposal. NOTHING OF PART 2 HAS BEEN RUN ON A REAL DRAW,** and nothing is authorised by this paper.

**To the reviewer:** the owner's Fable allowance is still out ("fable is not back yet hence put all of this ... into a
comprehensive proposal for chatgpt to review"). A study's statistical design is normally Fable's. This one was written
under Opus 5.6, so please be extra vigilant with section 2, and look for a simpler form of anything in it.

| Part | What it is | State | What is asked of you |
|---|---|---|---|
| 1 | What the owner asked for, in his words | | Check that nothing of it is lost |
| 2 | Average vectors: a forecast from the movie's own movements | designed; sized on invented draws; not run | Review the design |
| 3 | The final movie, `DB_MOVIE.bat`, and every setting it has | built, in DEV, pushed (`b26f2939`) | Review the code; you last read `a9a5c82d` |

## 1. The owner's words (27 December 2026; entries 1511 and 1512 of the decision log)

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

**His purpose for the whole of MV** (entry 1498): to see whether something can be spotted in the data shown in this
form, and then let good maths look at it. This proposal is that second half, for movement.

## 2. Average vectors

### 2.1 The step, for one number

Fill the main numbers row by row into a matrix, as the movie does. Follow one drawn number of draw i back through its
companions: the number in draw i-1 that slid to it, the one in i-2 that slid to that, and so on. Each slide is an
arrow: so many boxes across, so many down, and one draw forward. Average the last x arrows, and lay that average down
from draw i. Where it ends is the forecast box for draw i+1. All seven numbers do this, so there are seven forecast
numbers.

**An example (7x5, x = 2):** box 1 slides to box 8 (2 across, 1 down), which slides to box 13 (0 across, 1 down). The
average is 1 across, 1 down. From box 13 it ends in box 19.

**A consequence to keep in mind:** the arrows between cancel, so the average of x arrows is (where it is now less
where its trail was x draws ago) / x. The draws between matter only by deciding WHOSE trail it is. This is why
averaging every arrow back to the first draw was dropped: on invented draws it shrinks to nothing by about draw 20,
and forecasts the last draw again whatever the matrix or pairing (`trail_average_shrinks.py`). He chose x = 1 to 5
after that.

### 2.2 What is varied

| Setting | Values | How many | Whose |
|---|---|---|---|
| Game | Powerball; Oz Lotto. Never pooled | 2 | the owner |
| Matrix | every smallest rectangle: Powerball 11, Oz Lotto 13. N x 1 is the same line as 1 x N, so one is calculated | 10; 12 | the owner |
| Pairing | least distance; least squares; drawn order; greatest distance | 4 | the owner |
| All together | the seven move as one, by the average arrow of the seven: experiment (a) as a forecast (2.3) | 1 more | the owner's (a) |
| Arrows averaged, x | the last 1, 2, 3, 4, 5 | 5 | the owner |
| Off the chart | comes back on the other side; stops at the edge (2.4) | 2 | the owner's; Claude's |

**Combinations: Powerball 10 x 5 x 5 x 2 = 500; Oz Lotto 12 x 5 x 5 x 2 = 600.** A number drawn twice running stands
still in every pairing (the owner), so that arrow is 0 across, 0 down.

### 2.3 Experiment (a): the average of the seven arrows

The average arrow between two draws is the movement of the seven's centre. **It is the same whatever the pairing,** so
it is about the draws and not about our drawing. Two uses:

- **As a forecast:** all seven shift together by the average of the last x of these. It is one more column of the
  table.
- **As a plain look, once per matrix:** does one average arrow agree with the next? Under pure chance it does NOT come
  out as nought: successive arrows tend to undo each other, with a correlation of -0.5, because a centre that has gone
  far one way comes back. The yardstick is the same draws in shuffled order. Drift would show as a figure above that.

### 2.4 Awkward landings: suggestions, sized on invented draws

| What can happen | How often (Powerball; Oz Lotto) | Suggested rule |
|---|---|---|
| It ends exactly between boxes | 21; 22 in 100 (with x = 2 alone, about 72) | The further box, in the direction of travel. The nearer would quietly turn many forecasts into "stays put" |
| It ends off the chart | 35; 36 in 100 | **Both of two rules, as a setting of its own:** come back on the other side (his wrap-around: off the right of a row, on at the left of the same row; off the bottom, on at the top); or stop at the edge |
| Two numbers land on one box, or one lands on an empty box at the end of a matrix | 54; 51 in 100 sets of seven | The seven take seven different real boxes with the least total distance from where they landed: the movie's own way of pairing, used once more. Always seven forecasts, so hits stay comparable |
| A forecast box is occupied in draw i | often | Nothing: the next draw is a fresh draw, and a box can be drawn again |

**Why both edge rules.** With over a third of landings off the chart, this rule matters, and nothing in the data tells
us which is right. In 2.8 each does best in its own kind of world, and stopping at the edge nearly misses movement
that comes back round. Using both doubles the combinations; it raises the luck to be beaten a little and costs some of
the catching (2.8), which is the price of not having to guess. Bouncing back off the edge is a third; it is left out
to keep it simple.

**Not suggested:** counting a doubled forecast once, with fewer than seven numbers. Its hits could not be compared.

### 2.5 Equal pairings: a rule the study needs, and a small fault of the movie

An independent version of the calculation disagreed with the first, and the cause was ties: **about 3 draws in 10 have
more than one equally good pairing** (least distance 29 in 100, least squares 35, greatest distance 22). Which one is
taken changes the trail, and so the forecast. The suggested rule: numbers in ascending order; the lowest takes the
lowest partner that is still part of a best pairing, then the next. With it both versions agree on all 1,100 sums.

The movie also settles ties always the same way, but by the order drawn, which means nothing. **Proposed: give the
movie this same rule when the study's program is built,** so that the arrows he sees are the ones counted.

### 2.6 Walking forward, and what counts as success

- **At draw i only draws up to i are used.** The forecast for i+1 is complete before i+1 is looked at. No setting is
  fitted, and nothing is learnt from later draws.
- **Every combination is scored on the same draws:** the first forecast is for the game's 7th draw (x = 5 needs six
  draws). Powerball: 448 forecasts, for draws 1150 to 1597. Oz Lotto: 235, for 1480 to 1714.
- **Hits:** how many of the seven forecast numbers are among the seven drawn. Chance gives 7 x 7 / 35 = 1.4 for
  Powerball and 7 x 7 / 47 = 1.043 for Oz Lotto, whatever the rule. That is exact for fair draws.
- **Points (the owner's):** the same forecast scored by the prize division it would have won. The lowest division is 1
  point, the next 2, and so on up, with Division 1 double. For Powerball the Powerball is taken as won.
- **"As it goes":** after every draw each combination has its hits so far, and its points so far, less what chance
  would have given. Either can rank the combinations.

**The points, exactly** (`points_chances.py`, on the project's own division rules):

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

- **Two things follow from his scheme.** A forecast is given the points of its HIGHEST division only, as a real ticket
  is paid (the owner, 18:07). With the Powerball taken as won, the main numbers that meet Divisions 2, 4 or 7 always
  meet 1, 3 or 5 as well, so those three are met but are never the one that counts. Adding up every division met would
  differ only at 5 or more main numbers, about 1 draw in 830. And Oz Lotto needs the drawn supplementaries, which are
  used to score and never to forecast.
- **How much there is to count.** Pure chance gives Powerball 0.594 points a draw, about 266 over the 448 forecasts,
  from about 193 wins. It gives Oz Lotto 0.026, about 6 points over its 235 forecasts, from about 5 wins.
- **What each is good for (2.8).** For Powerball, points see almost as well as hits. For Oz Lotto they rest on a
  handful of wins, and luck swamps them. **So hits stay the main score, and points stand beside them as a second
  ranking with luck of its own.** Points show what the owner would have won in kind; hits show best whether anything
  is there.

**The figures, for each game:**

| Figure | The question it answers | Why it is there |
|---|---|---|
| **BEST** (the main one) | Is the best combination better than the best that luck throws up among as many? | Answers "does any of these work?" fairly, though hundreds were tried |
| **LEADER** | At each draw, back whichever combination has done best SO FAR. Does that beat chance? | The owner's "as it goes". The choice is always made before the draw, so it has no hindsight. From the 51st forecast; ties go to the first in the table |
| LATER | How does the best of the first half do in the second half? | The same, in one step that is easy to picture |
| ALL | The average of every combination | A weak effect that is everywhere |
| LOWEST | The worst combination, against the worst that luck throws up | Being wrong too often would be as strange as being right |

**BEST and LEADER are the two to judge by; the others are shown.** Each is worked out twice, by hits and by points.
LEADER by points backs the combination with the most points so far.

### 2.7 The luck to be beaten

With 500 combinations, about 25 will lie outside "19 in 20" by luck alone, so no square of the table is judged by
itself. The whole search is run again on many invented fair histories of the same length, and the real figures are
laid beside those, hits against hits and points against points. Two scores are two looks: in fair histories one or
other of them passes its own "1 in 20" about 6 times in 100. **If something
stands out,** a second yardstick follows: the real draws in shuffled order. It keeps the hot numbers and destroys the
order, so it says whether MOVEMENT did it or merely hot numbers.

### 2.8 What could be caught: sized on invented draws

1,000 fair histories of each game, and 100 of each planted world, in which each number carries on by its own last
arrow with chance q and is else drawn afresh (`sizing.py`; the C program checked against an independent version).

| Hits a draw | Powerball (448 forecasts) | Oz Lotto (235) |
|---|---|---|
| Chance | 1.400 | 1.043 |
| One combination, 19 in 20 | 1.31 to 1.49 | 0.93 to 1.16 |
| BEST of all, one edge rule: 1 in 20 above | 1.560 | 1.247 |
| BEST of all, both edge rules: 1 in 20 above | 1.569 | 1.260 |
| LEADER, 1 in 20 above | 1.48 | 1.15 |

| Caught, of 100 (Powerball; Oz Lotto) | q = 0.1 | q = 0.2 | q = 0.3 |
|---|---|---|---|
| The world comes back on the other side: BEST with that rule | 5; 10 | 30; 14 | 66; 59 |
| the same, BEST with the wrong rule (stops) | 5; 3 | 10; 9 | 11; 17 |
| the same, BEST with both rules | 4; 7 | 23; 11 | 50; 48 |
| the same, LEADER with the right rule | 7; 8 | 27; 14 | 45; 37 |
| The world stops at the edge: BEST with that rule | 99; 91 | 100; 100 | 100; 100 |
| the same, BEST with the wrong rule (comes back) | 71; 28 | 100; 97 | 100; 100 |

**The same, by points:**

| Points a draw | Powerball | Oz Lotto |
|---|---|---|
| Chance | 0.594 | 0.026 |
| BEST of all, both edge rules, typically | 0.705 | 0.072 |
| the same: 1 in 20 above | 0.743 (333 points in all) | 0.089 (21 points in all) |
| LEADER, 1 in 20 above | 0.66 | 0.05 |

| Caught by BEST with the right edge rule, of 100 (hits; points) | q = 0.1 | q = 0.2 | q = 0.3 |
|---|---|---|---|
| Powerball, the world comes back on the other side | 5; 10 | 30; 27 | 66; 57 |
| Oz Lotto, the same | 10; 5 | 14; 3 | 59; 11 |
| Powerball, the world stops at the edge | 99; 99 | 100; 100 | 100; 100 |
| Oz Lotto, the same | 91; 28 | 100; 98 | 100; 100 |

**Read it plainly:** where movement truly wraps round, about three numbers in ten must carry on before it is caught
even half the time. Weaker movement would be missed. The high figures of the second world flatter: numbers that carry
on there pile up along the edges, so they are caught as hot numbers as much as by their movement. The planted worlds
are in one layout (7x5; 7x7), and are only two of many that could be thought of.

### 2.9 How the findings would be shown

One page, opened in a browser like the movie, with the game chosen at its top:

1. **Running success,** by hits or by points, as chosen: the total so far less chance, draw by draw, for the LEADER,
   the BEST and any combination chosen, with the band that luck keeps to.
2. **The table:** matrices down, pairings across, one table for each x and edge rule; average hits or points, as
   chosen, and the ranking that each gives; coloured only where a square leaves its ordinary range, with the number
   that luck would colour said beside it.
3. **The five figures,** each beside its luck, in words.
4. **By stretches of draws** (each 50): so that a passing success can be seen as passing.

A text report with the same figures lies beside it.

### 2.10 How it would run

One script in `exchange/CLAUDE_WEB_TOOLS/average_vectors/`, run by `DB_PYTHON.bat` in DEV on the latest database of
each game, READ-ONLY; it writes its page and report where it is told, nothing in the tree. No engine file changes,
nothing is recalculated, no release is needed. Python with numpy and scipy, which the trees have; its time will be
measured and told before he runs it. Its sums must agree with the C program's on invented draws. **If it proves worth
keeping, it can become a DB command as the movie did; that is a later decision.**

### 2.11 What has been tried already

MATRIX_A (18 December, Oz Lotto only, 189 forecasts, 99 arms, all within chance): CURVE LINE2 (24 arms) is this idea
with x = 1; CURVE LINE4 (24) fits a line to the last four places, near x = 3; CENTRE (12) is (a) as a forecast with x
= 1. Its best, 24x2, had 1.233 hits, 3.0 spreads up, which 12 fair histories in 100 matched. **New here:** Powerball;
the owner's four pairings with repeats standing still; x = 2, 4 and 5; both edge rules; seven forecasts always; LEADER
and LATER. The draws overlap with MATRIX_A's, so for Oz Lotto x = 1 is partly a repeat, and is not independent
evidence.

### 2.12 What each outcome would mean

- **Nothing stands out (what fair draws would give):** these forecasts do no better than chance here. It would not say
  that no movement exists: 2.8 shows how strong it must be to be seen.
- **BEST or LEADER beyond its luck:** suggestive only. The rule is then frozen and followed on draws not yet drawn,
  which is the only fresh evidence left (the reserve is open, and MATRIX_A used most of Oz Lotto's).

### 2.13 Left out, and why

Averaging every arrow back to the start (it becomes "the last draw again"). Weighting recent arrows more (x = 1 to 5
already asks whether recent is better). Learning arrows box by box ("from box 13, where do they go?"): under fair
draws they all point to the middle, which looks like a flow and is not; it could be a later look. Pairing that wraps
round the edges: the movie does not, and the pairings are to be the movie's. The Powerball number and the
supplementaries: the movie shows the seven main numbers.

### 2.14 Afterwards, and separately: a method family (the owner's idea)

**Not part of this experiment, and nothing here is asked to be built.** It is written down so that the experiment does
not close any door. Claude agrees with all three of his thoughts.

1. **Each variant calls one shared function with its own settings: yes, and that is how the families here are built.**
   `E_009` is the pattern: `core_v1.py` holds the calculation, `variants.py` is a table with one line of settings for
   each variant, and each variant's folder is a small file that names its line. A further variant later is one more
   line and one more small folder.
2. **One variant for each combination chosen, named by its settings: yes.** For example `AVGVEC_7X5_DIST_X2_WRAP_V1`:
   matrix 7x5, least distance, the last 2 arrows, comes back on the other side. The rankings then say by themselves
   which settings do what.
3. **The experiment limits which are made: yes, with one warning.** The full set is 1,100 (500 and 600) against the
   106 methods installed today. Every method added also raises the luck that the best of all must beat, for every
   other method.

**The warning: combinations chosen because they did well on these draws will look good in the rankings on these same
draws.** That part of their record is hindsight. Only draws after they were chosen are fair evidence, and the reports
would have to say so. **The LEADER avoids it:** made into a variant of its own, it always backs whatever has done best
so far, so its whole record is made without hindsight. If a family is wanted, Claude would begin with the LEADER (by
hits, and by points) and a few combinations beside it.

**What its design would have to settle, later:**

- **A matrix belongs to a game:** 7x5 holds 35 numbers, not 47. All 106 methods serve both games today. `VARIANT.json`
  has a list of games, so a variant for one game looks possible, but none exists and it would have to be proved. The
  other way is to name the matrix by its place from the middle one.
- **A method must score EVERY number,** because TOP and WORST come from one ranking, while this experiment names
  seven. A suggestion: the seven first, then the others by how near they lie to the seven landing places; WORST is the
  seven furthest.
- **A Powerball ticket needs a Powerball number.** One number a draw needs no pairing, so its arrows are simple; or
  another rule.
- **The program for the experiment should keep its calculation in one function of its settings,** so that it could be
  carried over. That costs nothing and is what Claude would do anyway.

## 3. The final movie: `DB_MOVIE.bat`

The owner's own idea, and he calls the result wonderful. You passed its first form (`a9a5c82d`) for the first viewing;
everything below is later, and you have not read it. All of it is recorded in entries 1504 to 1510.

### 3.1 What it is

`DB\DB_MOVIE.bat` runs `DB/system/db_movie.py`, which reads the main numbers of each game from the latest database in
that tree's `DB` folder, READ-ONLY, checks every draw, and writes one page, `DB\DB_MOVIE.html`, from
`DB/system/movie_page.txt`. `DB_BUILD.bat` calls it after a build that made every database asked for; the build's
result does not depend on it. The page always has that name, is made afresh each time, asks nothing of the network,
and is neither committed nor installed; the command and its two files are, with the database software.

### 3.2 Every setting

| Setting | Choices | At the start | Whose |
|---|---|---|---|
| Game | each game with a database; the other stops and is hidden | Powerball | the owner |
| Show | real draws; invented draws, pure chance, each movie coming back by its number | real | the owner; Claude |
| Layout | eight in two rows of four; the middle five in a row; any one matrix (11 or 13) | eight | the owner |
| Grey circles, orange blobs | each on or off; with both off the drawn boxes are coloured | both on | the owner; the last is yours |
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

### 3.3 What changed since you read it

| Your finding, or his | What was done |
|---|---|
| His: the movie jumped left and right (you suspected it) | The controls have a fixed width, and nothing that changes while it plays sets a width; a check reads the movie's place at every step |
| MV-1, the notes | Kept by game; a note now gives PERCENT_FILL, the pairing and the invented movie's number |
| MV-2, completeness | Every draw from the game's first to the database's last must be whole, or no page is made. With the reserve open, the first viewing's cut is gone |
| MV-3, display | The bare boxes are shown when both layers are off; a line under the movie says that the movement is drawn in |
| His: pairings, repeats, five, eight, size, one page for both games, the database command | As in 3.2 |

### 3.4 What was seen, and the reserve

All of it suggestive. The owner watched with every pairing: nothing stood out in the movement. One sighting, clumping
in Powerball: 218 of the 303 watched draws had 5 or more numbers in their two largest blobs; pure chance gives 211,
and 19 histories in 20 give 195 to 226. The rule was committed before any real draw was counted (`0e38a61d`) and
checked once in 145 unwatched draws just before the reserve was opened: 70.3 in 100 against 69.5. Closed. **He then
opened the reserve for good.** Section 2 therefore has no untouched past draws.

### 3.5 Checks, and what is not yet seen

Six tests of its own among the 341 database tests, all passing; 25 checks of the page in a real browser, on invented
draws; every board the study's page to the pixel. **When this was written the owner had said that he was installing
it; its two launchers had not yet been reported to Claude as run on Windows.** The runner's rulebook does not yet name
the command or its page (a v0.14 waits for the owner's word).

## 4. For the owner, after the review

| | Decision | Recommendation |
|---|---|---|
| A | The design of part 2, as the review leaves it | Yes (recommended) |
| B | Off the chart: both rules, as a setting of its own | Yes (recommended). The other choices: come back on the other side only, or stop at the edge only |
| C | GO to write the program and test it on invented draws; his GO to RUN it on real draws is a separate one | Yes (recommended) |
| D | Average vectors go on "studies to perform", as the study AV; the method family (2.14) goes on "to be developed", waiting for the study's result | Yes (recommended) |
| E | Points beside hits, as a second ranking, with hits the main score | Yes (recommended). The other way round is possible for Powerball; for Oz Lotto it would hide nearly everything |
| F | The movie takes the rule for equal pairings (2.5) when the program is built | Yes (recommended). It changes the database software, so it would travel with the next release |

## 5. Where this differs from what the owner said

1. **He said "average ... all previously calculated ... back in time";** after seeing that it becomes "the last draw
   again" he chose the last 1, 2, 3, 4 and 5.
2. **He asked about wrap-around with a question mark;** this proposes it AND stopping at the edge, side by side.
3. **Between two boxes, the further one,** and the least-distance rule for doubled forecasts, are Claude's
   suggestions, as he invited.
4. **Experiment (a) becomes one more way of forecasting,** beside the four pairings, and a plain look. He asked only
   that it be kept.
5. **One of his matrices is calculated once for two:** 35x1 is 1x35, and 47x1 is 1x47. Both are shown.
6. **The first six draws are used but not forecast,** so that every x is scored on the same draws.
7. **His points are used exactly as he gave them,** beside hits and not in place of them. He did not say which should
   lead.
8. **LEADER, LATER, ALL, LOWEST and the invented histories are Claude's,** to answer his "success of each as it goes"
   without being fooled by the number of combinations.

## 6. Questions for the reviewer

1. Is BEST against invented fair histories the right main figure, and LEADER the right second? Is five figures too
   many?
2. Are both edge rules worth doubling the combinations, given 2.8? Does wrapping the forecast but not the pairing
   matter?
3. Is the rule for equal pairings sound, or should a forecast that rests on a tie be treated in some other way?
4. Is the "further box" rule sound? It lengthens some arrows slightly.
5. Is anything here a disguised repeat of an installed method, beyond 2.11?
6. The movie: does `movie_page.txt` draw what the joint paper says, can anything on it mislead his eye, and is
   `DB_BUILD.bat` calling `DB_MOVIE.bat` sound on Windows?
7. Points beside hits: is a second ranking with luck of its own sound, or should one score be named in advance for
   each game? Is there a better third score, such as weighing a win by how rare it is?
8. Section 2.14: does it leave every door open, and is the warning about hindsight put strongly enough?
9. What would you leave out?

## 7. Files

- **Part 2:** `exchange/CLAUDE_WEB_TOOLS/average_vectors/`: `average_vectors.c` (the whole walk, invented draws),
  `check_the_c.py` (an independent version), `points_chances.py`, `sizing.py`, `trail_average_shrinks.py`,
  `two_arrows_between_boxes.py`, each with its output.
- **Part 3:** `a_p_r_i_r_DEV/DB/DB_MOVIE.bat`, `DB_BUILD.bat`, `DB/system/db_movie.py`, `DB/system/movie_page.txt`,
  `tests/test_research_db_movie.py`, `DB/DB_README.md` part 2; `exchange/CLAUDE_WEB_TOOLS/db_movie/`;
  `exchange/CLAUDE_WEB_TOOLS/mv_sighting_1/`.
- **Before them:** `exchange/Claude_Draws_As_Movies_Concept_Paper_v0_3_20261227.md`;
  `exchange/ChatGPT_MV_Viewer_Review_20261227.md`; `exchange/MORPH_SPACETIME_Subproject_Status_Paper_20261218.md`,
  section 5.
