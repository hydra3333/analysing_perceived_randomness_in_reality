# PCF (R-062): what is open. Roadmap, decisions, points for the design, checks to make, ideas kept

**Version 0.4, 1 January 2027. DRAFT, for the owner's decisions and the reviewer's second reading.** The companion of
`PCF_BASELINE.md`, whose codes it uses. When an item is settled, it moves into the baseline with its source and stays
here as one line under "Settled". Nothing is dropped without a word.

## 1. The roadmap, and where we are

He asked for a plain one (to the reviewer, 1 January 2027). This is the only one; both AIs have agreed its steps.
**NOW: step 1, waiting for his decisions.**

| Step | What comes out of it | What it needs | What the owner does |
| :-- | :-- | :-- | :-- |
| 1 | The baseline and these open items, agreed | the reviewer's second reading | decides section 2; ratifies |
| 2 | A preview: tables, diagram, a flight told, sample reports, trial plan | step 1 | looks; says how fast is enough |
| 3 | A small trial on his 3900X: how long, how large; thrown away after | step 2 | his GO; some of his PC's time |
| 4 | One page: plain NumPy, C or Cython; how many workers | step 3's figures | decides |
| 5 | The whole design, the database's documents with it | step 4 | |
| 6 | The review, with every difference in plain words | step 5 | ratifies |
| 7a | The programs, tested in the cloud on invented draws | step 6 | his GO to build |
| 7b | The same tried on his PC, on invented draws | 7a, read by the reviewer | his GO |
| 7c | **The first real run:** 200 draws, 216 settings, both games | 7b passed; what is searched, fixed | his GO |
| 7d | The report read by all three: what is unexpected or missing, and why | 7c | weighting ON or OFF; what next |

**After it:** each new draw caught up; the 154 earlier Powerball draws for a short list written down first (I-7);
finer or other values in the loops; then R-063. None of it follows by itself.

**What hangs on what.** The tables must come before the trial, because the trial has to measure what keeping all the
evidence costs. The way of building is chosen only on the trial's figures. How the reports look can be talked over
from step 2 on, without waiting for anything. How long it all takes on his PC is not known before step 3.

**What can wait, and is not to grow into a stage:** a large replay on fair histories, anything automatic each week,
every panel a page could have, a compiler, and sending PCF to QA and PROD.

## 2. For the owner to decide

One list, with both AIs' views. D-2 is settled. "Yes to all" is a full answer.

| No | The question | Claude recommends | The reviewer |
| :-- | :-- | :-- | :-- |
| D-1 | Real divisions for Powerball, "as if matched" beside them? | **Yes (recommended)** | changed; to read it |
| D-3 | Results in files of their own: six files, not four? | **Yes (recommended)** | yes, if the trial agrees |
| D-4 | Judge "the luckiest of so many" by counting? | **Yes (recommended)** | to read it; he named it as an option |
| D-5 | Name one figure for each game beforehand? | **Yes (recommended)** | yes |
| D-6 | PCF runs only when he starts it, never from the weekly job? | **Yes (recommended)** | yes |
| D-7 | Let PCF stop by itself in two cases that should never come? | **Yes (recommended)** | yes, once he is told |
| D-8 | Commit the first real run's report to GitHub, as AV's was? | **Yes (recommended)** | his choice |

- **D-1.** Changed on 1 January, 19:39: PCF now forecasts the Powerball too. So its divisions can be the real ones,
  and the points "as if the Powerball were matched" stand beside them, to compare with AV. Real wins are rare: 4 or 5
  draws in 200 by luck, against 86. Oz Lotto's supplementaries count for divisions only. The other way: one of the two
  alone.
- **D-3.** His rankings mix ON and OFF, which lie in two large files, and he may delete the flights of one of them
  later. With the results apart, every report reads one file, and no result goes with the flights. The other way: the
  results inside the files of flights, as he was told on 29 December.
- **D-4.** The report will show the best of 216 settings. A lead means nothing until we know what luck gives the BEST
  OF THAT MANY. For one setting that can be counted exactly: 303 hits or more in 200 Powerball draws come 5 times in
  100. For the best of 216 the chance is at most 216 times one setting's, which puts the mark at 329; in Oz Lotto 230
       and 254. No simulation, and it holds whatever a setting has learned from the past. Checked on 10,000 fair
       invented histories a game with cheap rules: the luckiest was called a 5-in-100 event 2.4 and 3.2 times in 100,
       so it is on the careful side. With PCF's own forecasts, 120 histories a game: 6 and 5 times, as good as the
       shortcut (6 and 6). **It takes the place of the shortcut of version 0.1,** which froze the forecasts and tried
       them on fresh draws. The reviewer showed by two small examples that this can mislead where a rule learns as it
       goes; Claude worked both out in full, and he is right. The other way: only the figure for a single setting,
       which says nothing about the best of many.
- **D-5.** The average hits of all 108 settings with the weighting ON, TOP, over the 200. Nobody picked it by looking,
  and luck moves it by about 3 hits, against 13 for one setting. It decides nothing and stops nobody from looking
  elsewhere. The other way: none.
- **D-6.** One command makes and catches up; another makes reports only. To be looked at again if he wishes, once he
  has lived with it. The other way: the weekly job sets it off, as with AV.
- **D-7.** (a) A draw is missing in the middle of the database. (b) A particle has not been caught in 1,000 launches
  of 1,000 boxes each. Going on would give wrong results without a word in the first case, and might never end in the
  second. The other way: a loud warning, and that draw left out.
- **D-8.** The databases are too large for Git; the report is how both AIs see the same results. Later reports only as
  he likes. The other way: he shares each by hand.

## 3. Points for the design

Both AIs agree on these, after turn 19. The words in italics are where Claude's answer differs a little from the
reviewer's.

- **T-1. Circles reached "at the same instant".** Take the nearest one still to come; all within one part in a
  thousand million of a box beyond IT are asked together, in the tie order. The order flown is stored. *No rule is
  needed for two images of ONE number: they lie at least 5 boxes apart, and no circle comes near to reaching both.*
- **T-2. From a pulse to a stream.** SHA-256 of a line of text naming the pulse, the experiment, the use, the game,
  the target and the seed. The generator's raw numbers are used, not NumPy's conveniences, which may change with a
  version; generator, version and wording are kept in the recipe. The tie order comes from one source only, under a
  name of its own.
- **T-3. A stop at 1,000 launches of one particle:** D-7.
- **T-4. Invented worlds.** First fair ones. Then one named beforehand in which direction matters: at each exit place,
  with chance 1 in 5, the next number is the first free one met along the average move (LAST_DRAW, RECENT,
  EXIT_PLACE_AVERAGE, a middle circle), and otherwise any free one. Then one in which only frequency matters: with
  chance 1 in 5 the next number is the most drawn one still free. Strong first; weaker ones only if they teach
  something. A rate of detection needs many such worlds and a mark set beforehand; otherwise it is an illustration.
  *The reversed vector, from the same starts, is already the check that it is the direction that counts; no others are
  made for it.*
- **T-5. Groups made up unlike each other:** REP-8.
- **T-6. The unit of progress:** RUN-3. If the lines come too fast, one for several draws.
- **T-7. How his commands open these databases:** by the file's own name, with the commands he has. For step 2.
- **T-8. File names.** Game, weighting and a stamp of the moment it was begun. A FRESH seed has files of its own. An
  ordinary update makes no new file.
- **T-9. Versions.** Of what can change a forecast or a flight; apart from it, of scoring and of reports. A corrected
  scoring rule scores the saved tickets again and says so. A changed view of the flights is tried on known flights.
- **T-10. The trial of step 3.** Section 5 of the acceleration paper, with the draft tables: both games, ON and OFF, a
  narrow and a wide circle, a slice of the whole grid, one draw added afterwards, writing, reopening, one ranking and
  one flight told, memory, disk and heat. The corrections come BEFORE the timing, and two ways of building must agree
  on every flight before their speed is compared. How fast is fast enough is asked of him in step 2; Claude suggests
  the first run in one night and a week's catch-up in minutes.
- **T-11. WORST as a ticket:** RNK-2.
- **T-12. PCF against LAST:** JDG-5 and JDG-8. AV's yardstick stays with AV.
- **T-13. QA and PROD:** not yet. Neither install list names `DB\PCF` or a folder above it (looked at on 1 January),
  so no release carries it.
- **T-14. Dead centres, with ALL.** Found on 1 January, when the baseline was checked against his words; new to the
  reviewer. A move is a whole number of boxes, so an average in which all moves count alike points exactly at the
  centre of some box, and a free number there catches for certain. On fair invented draws (`dead_centre.py`, LAST_DRAW
  starts) such a centre lies within 3 boxes of the start for 7 in 100 particles in Powerball and 10 in Oz Lotto with
  EXIT_PLACE_AVERAGE, and 14 and 23 with SAME_NUMBER_AVERAGE; within 10 boxes for 23 to 67 in 100. RECENT has none.
  *Claude proposes: leave it, since a certain catch at the centre is his rule, show how often it happens (REP-20, the
  100% by itself), and compare ALL with RECENT with that in mind.*
- **T-15. What the vectors mean, and which exit place MOST_DRAWN and LEAST_DRAWN use.** The owner's yes is tentative
  until the reviewer has looked in his own record of their talks (1 January, 19:54). EXIT_PLACE_AVERAGE needs an exit
  place, whose moves it averages. For LAST_DRAW it is the place where each number came out. For a most or least drawn
  number there are four ways: (1) the place where it LAST came out, as now; (2) its rank, so that the most drawn uses
  the 1st place and each place is used once; (3) the place where it has come out most often; (4) all seven places
  together, one direction for all. *Claude: (1), a real position of that number; two particles may then share a place,
  and fly alike.* SAME_NUMBER_AVERAGE needs no exit place to be chosen, and the Powerball has only one.
- **T-16. The Powerball's own flight** (PBL-1 to PBL-7), new to the reviewer: the board of 4 rows of 5, the move of
  exactly half way round, a stream of its own, the exact chances as a check of the program.

## 4. The five corrections, and what will prove each

From joint turn 17, section 3; all accepted. Each proof is made with the fault planted, to show that it is noticed.

1. ANY's paths were cut to the shortest of the 360, so a flight could turn early and lose evidence. Now FLT-6; it
   matters again only when ANY is run (LCH-9), but the rule holds for all. Proof: a long path with a late catch; a
   full miss to 1,000 boxes.
2. A circle of nought could catch at its exact centre. Now WGT-3. Proof: a number never drawn, straight ahead.
3. Circles met at once went by their place in a list. Now FLT-4, RNK-3. Proof: a tie that the shuffled order turns
   round; a catch in the middle of a tie; three circles in a chain (T-1).
4. A launch that met nothing left no row, and a relaunched flight showed its first heading. Now EVD-3. Proof: an empty
   launch, then two relaunches.
5. A wider circle later on could move an old stopping place. Now EVD-5. Proof: a draw with a wider circle added, a
   setting put in before an old one.

Besides these, the three cases without a direction (LCH-7), each by itself.

## 5. Checks and investigations waiting

- **I-1.** Counting (D-4), once more on fair histories with PCF's real program, hits and points. *When:* step 7, on
  invented draws.
- **I-2.** How many flights are relaunched under the agreed rules? *When:* step 7. (The 4,412 of 386 million were
  timeouts at 2,000 boxes in the trial program.)
- **I-3.** How much do ANY's results move from seed to seed when each seed makes its own directions? In the trial all
  five shared one list. *When:* step 7. Only when ANY is run.
- **I-4.** Speed with the corrections in; is C or Cython needed? *When:* step 3.
- **I-5.** Exact chances in place of counts. Along one path, with what is taken known, they can be reckoned; for all
  seven together, where each depends on the ones before, they cannot so simply. *When:* after the first run, if the
  ranking is unsteady.
- **I-6.** Does the BOARD matter? The same run with the numbers shuffled over the places. Does matching by exit place
  matter? The same with the exit places shuffled. *When:* whenever something needs explaining, and before any claim
  about geometry.
- **I-7.** The 154 earlier Powerball draws, for a short list written down first. *When:* after the first run, his GO.
- **I-8.** PCF against the one lottery on the same board and settings; no like comparison exists. *When:* with R-063.

## 6. Kept for later, set aside, and discarded

- **In reserve, his: the weighted CURVE,** another place for the weighting to act. The circle stays the same size for
  every number, 100% at the centre and 0% at the edge, and the line between them bends: chance = 1 - (distance /
  radius) ^ (times drawn / times expected). Drawn more often than expected: it holds up further out, then drops
  sharply near the edge. Less often: it falls fast, then tails off. Exactly as expected: the straight line. About half
  as strong as weighting the radius, by arithmetic; not tried. This is what the weighted "gradient" now means ("let's
  not lose (c) gradiant as an idea though"): with a straight line a steeper fall is only a smaller circle. (e1632)
- **In reserve, his: ANY,** the random direction. The condition for bringing it in, and how it works, are in LCH-9. It
  adds 5 combinations of start, history and vector (one with LAST_DRAW, where no history is needed, two each with
  MOST_DRAWN and LEAST_DRAWN): 60 settings a game.
- **For later, his:** 10% steps of the circle; a chance raised from nothing at the edge; only a part of the
  weighting's percentage; often-drawn numbers placed nearer the MIDDLE of the board, which is another thing than wider
  circles; walking backwards from a draw to its likelier launches; 5 to 10 variables in a factorial design, whole or
  in part (a part cannot tell every joint effect), grid or sweep; honing the loops to a smallest good set, tried on
  draws that did not choose it.
- **For later, from the talks:** bounced edges; starting anywhere inside the box; starts from the longest absent, or
  from an exit place's average place; geometry learned from the draws (R-050); more seeds; how a forecast settles
  after 10, 100 and 1,000 repeats (his checkpoints; the evidence holds it); on the page, two-variable colour tables,
  medians, spreads, and how alike the forecasts are.
- **Set aside, kept on record:** paths from centre to centre (HABIT, and the last two moves alone; R-063 has the two
  moves), which leave nothing to chance in small circles; curved surfaces (R-061, parked); SQL Server (parked).
- **Discarded:** a weighting from the last 25 draws alone (circles from 0.2 to 2 times: not slight); the best seed as
  a setting's answer; launching a trapped flight again in a random or the opposite direction (his one radian took
  their place); keeping only ten, or 1,000, simulated predicted draws a seed; judging luck by freezing the forecasts
  and drawing afresh (D-4).

## 7. The trial programs: where they differ from the rules, and figures not to be quoted

(Old names, in these and in every paper before 1 January 2027: ONWARD, BACK, OWN and ANY are the vectors; MEMORY is
the history, RECENT or WHOLE; INNER and OUTER are the small and the large circle.)

The trial programs in `exchange/CLAUDE_WEB_TOOLS/pcf_r062/` were written while the rules were being talked over.
Besides the five corrections, some or all of them: turned at 2,000 boxes and not 1,000; gave a flight that was never
caught a number by chance; sent a particle with no direction off by chance; settled tied starts by the lower number;
used exit place 1 for a start never drawn; and took ANY's directions from one list of 360 made for each target and
particle, the same for every seed. How much that moves their figures is not known. They stay as they are, as history.

- "No particle is lost": wrong. A flight can be trapped; hence FLT-5.
- "2.6, 2.3 and 1.3 usual spreads" for the luckiest: these took the settings as unrelated and an effect as large as
  the extreme.
- "316 and 241 hits", and "314 and 240", for the best of 138: averages of what luck gives in the trials, and no mark
  for judging. The marks are in the baseline, section 6.
- "The shortcut is right, or a little careful" (turn 18): withdrawn. And its Oz Lotto points left out the
  supplementaries, so they showed nothing about D-1.
- "Two seeds agree on 6.8 of the TOP seven": the trial's, with ANY's one list. Not a general figure.
- "The two pictures share 2.0 to 2.3 of 7": a wrapped flight against a flat lottery.
- "The weighting changes under one of the TOP seven": true of the last 40 draws; early in Oz Lotto it is 1.85.
- "80 minutes" was the C program, and "3.5 hours" came before all the evidence was kept. Now: about 7 hours on one
  cloud core, not tuned and not timed on his PC.
- "11.4 GB a file" leaves out paths, indexes and results, and comes from a sample of two targets.
- "15 GB a game", "0.2 GB a game": earlier ways of keeping the evidence.
- "14% to 10%" for the swing of luck is TWO usual spreads.

## 8. Outside PCF

The project's other open matters stay in `exchange/OWNER_REMINDERS.md` and are not copied here: R-063 (after PCF's
first report), R-058, R-057, AV-EDGE, the design note for S1, and the small leftovers of RAT-202.

## 9. Settled

- **D-2** (the owner, 1 January 2027, relayed in turn 19): the report opens with hits first, then points; points
  first, then hits is as easy to choose and does all that the other does. Now REP-6.
- **The weighting stays on the radius;** the weighted curve is defined and in reserve (1 January 2027, e1632).
- **The loops, their names and values** (1 January 2027, e1633 and e1634): baseline, section 2. ANY in reserve; six
  radii kept; 216 settings a game.
- **The vectors** (1 January 2027, e1634): averages and not single moves; direction only, not length; the reversed one
  stays.
- **The Powerball is forecast too,** by a particle of its own after the seven, on a board of 4 rows of 5 (1 January
  2027, e1636): PBL-1 to PBL-7.
- **The five seeds:** each by itself, and added up into one answer, both kept (1 January 2027, e1636).
