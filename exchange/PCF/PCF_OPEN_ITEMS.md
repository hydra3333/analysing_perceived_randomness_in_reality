# PCF (R-062): what is open. Decisions, points to settle, checks to make, ideas kept

**Version 0.1, 1 January 2027. DRAFT, for the reviewer (joint turn 18) and then the owner.** The companion of
`PCF_BASELINE.md`, whose codes it uses. When an item is settled, it moves into the baseline with its source and stays
here as one line under "Settled". Nothing is dropped without a word.

## 1. The roadmap, and where we are

He asked for a plain one (to the reviewer, 1 January 2027). A draft, for the reviewer to add to. **NOW: step 1.**

| Step | What comes out of it | What it needs | What the owner does |
| :-- | :-- | :-- | :-- |
| 1 | The baseline and these open items, agreed | the reviewer's turns | decides D-1 to D-6; ratifies |
| 2 | A first design: tables, diagram, report samples, the trial's plan | step 1 | looks at the samples of the reports |
| 3 | A small trial on his 3900X: how long, how large; thrown away after | step 2 | his GO; some of his PC's time |
| 4 | One page: plain NumPy, or C; how many workers | step 3's figures | decides |
| 5 | The whole design, the database's documents with it | step 4 | |
| 6 | The review | step 5 | ratifies |
| 7a | The programs, tested in the cloud on invented draws | step 6 | his GO to build |
| 7b | The same tried on his PC, on invented draws | 7a, read by the reviewer | his GO |
| 7c | **The first real run:** 200 draws, 276 settings, both games | 7b passed | his GO |
| 7d | The report read by all three: what is unexpected, and why | 7c | weighting ON or OFF; what next |

**After it:** each new draw caught up; the 154 earlier Powerball draws for a short list written down first (I-7);
finer or other values in the loops; then R-063.

**What hangs on what.** The tables must come before the trial, because the trial has to measure what keeping all the
evidence costs. The way of building is chosen only on the trial's figures. How the reports look can be talked over
from step 2 on, without waiting for anything. How long it all takes on his PC is not known before step 3.

## 2. For the owner to decide

Nothing here is needed today. They come to him once the reviewer has answered, as one list.

- **D-1. How are divisions and points counted?** Recommended: **as in the study AV:** the Powerball taken as matched
  and labelled so; Oz Lotto's supplementaries count for divisions, never as hits. He knows it, and the two studies can
  be set side by side. Or no divisions for Powerball at all.
- **D-2. Which ranking does the report open with?** Recommended: **Hits first, then points.** Oz Lotto's points rest
  on about 4 draws in 200. Or points first, as in AV and first in his own list. The other is one click away.
- **D-3. Where do the results lie?** Recommended: **One small file a game for all results,** beside the big files of
  flights. See below. Or inside the flights' files, as he was told on 29 December.
- **D-4. How do we know what luck gives the luckiest?** Recommended: **Score the kept forecasts against thousands of
  fresh fair draws.** See below. Or only the arithmetic for a single setting, which says nothing of the best of 1,380.
- **D-5. Is one figure named beforehand?** Recommended: **Yes:** the average of all 138 settings, weighting ON, TOP,
  over the 200. It is the one figure that nobody picked by looking, and luck moves it by only about 2.8 hits in either
  game, where it moves a single setting by 13.6 and 12.4: five times steadier. Something that helped every setting a
  little would show here first; something in one setting alone would not. Or none: behaviour only.
- **D-6. After the first run, who sets off a catch-up?** Recommended: **He does, by one command of its own.** Decide
  after the first run. Or the weekly job does, as with AV.

**D-3, the thinking.** His rankings set the weighting ON against OFF and mix both in one Top 100. ON and OFF lie in
two files of 11 GB. SQLite cannot keep a view that reads across two files, and he may delete the flights of one of
them later, while its results are to stay. With a small file for the results of a game, every report and every ranking
in SQL reads that one file; the big ones are opened only to follow a flight. The cost: six files and not four, and
each draw must be written to both or to neither.

**D-4, the thinking.** The report will show the best of 276 settings, and of 1,380 settings with a seed. A lead means
nothing until we know what the BEST OF THAT MANY has by luck. The reviewer's sure way is to make the whole grid again
on fair histories: about seven hours of one core for each history, and it takes hundreds. The short way: the forecasts
are kept, so score all of them, as they are, against fresh fair draws, 9,999 times over. That takes seconds, and it
takes in how alike the settings are, because all of them meet the same invented draws. It serves every figure alike:
one setting, a group's average, ON less OFF, the best of so many, a division's wins. What it leaves out: that in a
true history the next forecast depends on the last draw. **Tried on fair invented draws, and it holds so far.** If it
is right, 5 fair histories in 100 should have a best that it calls a 5-in-100 event. With cheap rules that lean on the
past, 3,000 histories a game: 4.2 in 100, give or take 0.4, in both games, in hits and in points, a little on the
careful side (`luck_of_the_best.py`). With PCF's own forecasts, 138 settings with the weighting ON, 120 histories a
game: 5.0 in 100 in both, give or take 2 (`luck_of_the_best_pcf.py`). By luck the best of the 138 has about 314 hits
in Powerball and 240 in Oz Lotto. It says what luck gives; it does not say that a lucky one is real.

## 3. To settle between the two AIs, for the design

Claude's proposal follows each.

- **T-1. When are two circles reached "at the same instant"?** When the distances flown differ by less than one part
  in a thousand million of a box. The order flown is stored, so no view works it out again.
- **T-2. How does a pulse become a stream?** SHA-256 of a line of text naming the pulse, the experiment, the use, the
  game and the target. The generator's raw numbers are used, not NumPy's conveniences, which may change with a
  version. The tie order comes from pulse 1 under a name of its own.
- **T-3. Is there an end to relaunching?** After 1,000 launches of one particle the run stops and says so. It should
  never come.
- **T-4. Which invented worlds must PCF see?** Fair; one number in five is the first circle met going ONWARD; one in
  five leans to the most drawn, with no geometry. Each also weaker, one in ten and one in twenty, to find what PCF
  could still see (JDG-7).
- **T-5. Groups made up unlike each other (REP-7).** The plain average over all settings, and a mark where the make-up
  differs. By luck every setting expects the same, so it is not unfair, only unlike.
- **T-6. The unit of progress.** One draw of one game and weighting, all its settings: 800 for the first run, all of
  about the same size, so the ETA is fair; catching up is the same piece fewer times. Or one line for each setting,
  552, as the reviewer first had it.
- **T-7. How his commands open these databases.** A name of a file or of an experiment given to `DB_QUERY`, `DB_OPEN`
  and `DB_PYTHON`; for step 2. It changes the DB part, which has its own approval, and nothing of the engine.
- **T-8. File names; when a new file begins.** Game, weighting and the day begun in the name. A FRESH seed always has
  a file of its own.
- **T-9. Which change of software begins a new file.** Only one that can change a forecast or a flight: that part has
  a version of its own. A mended report or view must never make him run seven hours again.
- **T-10. What the trial of step 3 measures.** Section 5 of the acceleration paper, with the draft tables of step 2,
  the smallest circle with a fixed direction and with ANY, a small slice of the whole grid, one draw added afterwards,
  and one ranking.
- **T-11. WORST as a ticket.** Scored like TOP, as in AV: the best WORST is the one with most hits. The unluckiest of
  both are listed too.
- **T-12. PCF against LAST.** Hits less LAST's hits, with what luck gives by D-4's way. The AV yardstick stays with
  AV.
- **T-13. Do PCF's programs travel to QA and PROD?** Not yet: on neither install list until it has shown that it is
  worth it.

## 4. The five corrections, and what will prove each

From joint turn 17, section 3; all accepted. The trial programs have these faults still. Each proof is made with the
fault planted, to show that it is noticed.

1. ANY's paths were cut to the shortest of the 360, so a flight could turn early and lose evidence. Now FLT-6. Proof:
   a long path with a late catch; a full miss to 1,000 boxes.
2. A circle of nought could catch at its exact centre. Now WGT-3. Proof: a number never drawn, straight ahead.
3. Circles met at once went by their place in a list. Now FLT-4, RNK-3. Proof: a tie that the shuffled order turns
   round.
4. A launch that met nothing left no row, and a relaunched flight showed its first heading. Now EVD-3. Proof: an empty
   launch, then two relaunches.
5. A wider circle later on could move an old stopping place. Now EVD-5. Proof: a draw with a wider circle added, a
   setting put in before an old one.

## 5. Checks and investigations waiting

- **I-1.** D-4's short way on PCF's own forecasts: done for hits, 138 settings, with the trial program and 300
  simulated predicted draws. To be done again with the corrected program, for points, for ON less OFF and for settings
  with a seed. *When:* step 7, on invented draws.
- **I-2.** How many flights are relaunched over the whole grid, once the five corrections are in? (4,412 of 386
  million in the trial, at a limit of 2,000 boxes) *When:* step 7.
- **I-3.** How much do ANY's results move from seed to seed when each seed makes its own directions? In the trial all
  five shared one list. *When:* step 7.
- **I-4.** Speed in NumPy with the corrections in; is C needed? *When:* step 3.
- **I-5.** A path's exact chances in place of counts. *When:* after the first run, if the ranking is unsteady.
- **I-6.** Does the BOARD matter? The same run with the numbers shuffled over the places. Does matching by exit place
  matter? The same with the exit places shuffled. *When:* only if something is to be claimed.
- **I-7.** The 154 earlier Powerball draws, for a short list written down first. *When:* after the first run, his GO.
- **I-8.** PCF against the one lottery on the same board and settings; no like comparison exists. *When:* with R-063.

## 6. Kept for later, set aside, and discarded

- **For later, his:** 10% steps of the circle; the weighting on the GRADIENT ("let's not lose (c) gradiant as an idea
  though"); only a part of the weighting's percentage; walking backwards from a draw to its likelier launches; 5 to 10
  variables in a factorial design or sweep; honing the loops to a smallest good set, tried on draws that did not
  choose it.
- **For later, from the talks:** bounced edges; starting anywhere inside the box; starts from the longest absent, or
  from an exit place's average place; a chance raised from nothing at the edge; geometry learned from the draws
  (R-050); more seeds.
- **Set aside, kept on record:** paths from centre to centre (HABIT, and the last two moves alone), which leave
  nothing to chance in small circles; curved surfaces (R-061, parked); SQL Server (parked).
- **Discarded:** a weighting from the last 25 draws alone (circles from 0.2 to 2 times: not slight); the best seed as
  a setting's answer; launching a trapped flight again in a random or the opposite direction (his one radian took
  their place); keeping only ten, or 1,000, simulated predicted draws a seed.

## 7. Figures not to be quoted any more

- "No particle is lost": wrong. A flight can be trapped; hence FLT-5.
- "2.6, 2.3 and 1.3 usual spreads" for the luckiest, and "316 and 241 hits" for the best of 138: these took the
  settings as unrelated. Measured by D-4's way: about 314 and 240.
- "The two pictures share 2.0 to 2.3 of 7": a wrapped flight against a flat lottery.
- "The weighting changes under one of the TOP seven": true of the last 40 draws; early in Oz Lotto it is 1.85.
- "80 minutes" was the C program, and "3.5 hours" came before all the evidence was kept. Now: about 7 hours on one
  cloud core, not tuned and not timed on his PC.
- "11.4 GB a file" leaves out paths, indexes and results.
- "15 GB a game", "0.2 GB a game": earlier ways of keeping the evidence.
- "14% to 10%" for the swing of luck is TWO usual spreads.

## 8. Outside PCF

The project's other open matters stay in `exchange/OWNER_REMINDERS.md` and are not copied here: R-063 (after PCF's
first run), R-058, R-057, AV-EDGE, the design note for S1, and the small leftovers of RAT-202.

## 9. Settled

Nothing yet.
