# Two capture experiments, R-062 (PCF) and R-063 (the one lottery): joint turn 14, Claude

29 December 2026. For the reviewer; the project owner has seen the substance in talk. It answers turn 12 (`693b7b37`)
and REPLACES turn 13, which was never sent to you. **Nothing is built. No real draw was read for any of it;** every
figure below is from fair invented draws. Fable is not to be had: this was written on Opus, so please read it with
extra care.

## 1. What changed since your turn 12

- **There were two pictures of a capture, not one.** You and I had written a lottery: all free numbers weighed at once
  by closeness to a path of fixed length, one drawn. The owner's own picture is another: a particle flies on, chance
  is asked at each field it crosses, and it goes on until one catches it. His words: "captures are certain ... if no
  then the vector continues under some rule (wraparound or reflection or something) until another probability density
  is encountered and so on", and of ours: "not wrong picture just a different one I wish not to lose."
- **So there are two experiments** (his: "Lets call yours and mine 2 separate experiments ?"). **R-062 is his, PCF.
  R-063 is ours, the one lottery.** Their TOPs share about 2.2 of 7 on a wrapped board (luck 1.4).
- **He settled the rest of R-062 in talk** (decision log, entries 1568 to 1576). It is set out here for your reading.

## 2. R-062, PCF, as it now stands

**In one breath.** For each of the last 200 draws of a game, from earlier draws only: seven particles start, one after
another, each at the centre of a number's box, and each flies straight in a direction worked out from past draws. At
each circle its path clips, chance is asked once, at the point nearest the centre: 100% at the centre, straight down
to 0% at the edge. Not caught: it flies on, and round the board, until it is. A number that has caught is taken for
that seven. 10,000 such sevens a seed; the numbers most often caught are the TOP seven, the least often the WORST,
from one ranking.

- **Targets:** Powerball 1398 to 1597, Oz Lotto 1515 to 1714 (254 and 41 draws to begin from); the last 100 shown
  inside.
- **Boards:** Powerball 7 rows of 5, Oz Lotto 7 of 7 with two empty boxes that catch nothing. Wrapped. Bounced edges
  later.
- **The number it starts from is left alone at launch;** otherwise PCF is the last draw over again (6.9 of 7). It can
  still be caught there on a later lap.
- **Moves between two draws are measured the shorter way round,** as a wrapped board asks.

**Where the seven start, and in what order**

| Start | Which seven | Order | Exit place used for the vector |
| :-- | :-- | :-- | :-- |
| LAST | the last draw's | as they came out | its own |
| MOST, recent or whole | most drawn in the last 25 draws, or in every earlier draw | most drawn first | where it last came out |
| LEAST, recent or whole | least drawn, likewise | least drawn first | where it last came out |

**Which way each flies**

| Vector | How |
| :-- | :-- |
| ONWARD | the average move of that exit place, carried on |
| BACK | the same line, reversed |
| OWN | the average of the moves that followed that number's earlier appearances, in whatever exit place |
| ANY | a direction by pure chance, new for each simulated seven: the control. If it does as well, direction does not matter |

In the averages, RECENT lets each move count half of the one three draws later; WHOLE counts every earlier move alike.
Recent starts go with recent vectors and whole with whole; LAST is tried with both. That makes **23 pairs**.

**The circles.** Inner circle (touches the sides of the box, 0.5) or outer (touches its corners, 0.707); the field
reaches 20, 60 or 100% of it. **23 pairs x 6 sizes = 138 settings a game.** Finer steps later, where they look worth
it.

**The weighting (his; a switch, on by default).** A number's radius is the setting's radius x (times drawn / times
expected) over every draw before the target, worked out afresh at each draw. Drawn 10% more often than expected: a
circle 10% wider. The centre stays at 100% and the edge at 0%. Proposed: all 138 settings with it on, and once more
with it off.

**The seeds.** Five NIST Randomness Beacon pulses: the project's own (31 October 2026, 10:30 UTC) and the same minute
on 1, 2, 3 and 4 November, chosen by that rule and committed (`fbf62b95`) before anyone looked at the four new values.
He fetched them; my two readings of each agree. `exchange/CLAUDE_WEB_TOOLS/pcf_r062/nist_seeds/`. Each game and target
takes its own stream from a seed by name; every setting begins that stream at its beginning. The five are REPEATS: a
setting's answer is the ranking of all 50,000 sevens, with each seed's own hits beside it. A FRESH seed (Windows' own,
written down after) stays possible.

**Beside every result:** LAST; plain frequency so far, which is also the weighting with no geometry at all (your turn
12 asked for that); and luck by arithmetic: 280.0 hits, give or take 13.6 (Powerball), 208.5 and 12.4 (Oz Lotto).

**Every result carries its recipe** (his): "if it does show an unexpected result knowing the seed may be important as
well as the other parameters (how the start position was selected and what data went into that, same for vector)".

**Read as behaviour first; no verdict from the first run; all of it SUGGESTIVE.** The whole grid is shown, not the
best.

## 3. The luckiest: a finding to explore, in his words

I had said "never pick the best seed, that would just be picking the luckiest". His answer: **"we are looking for the
unexpected and lucky counts as unexpected !"** So the report also lists the luckiest settings, and the luckiest pairs
of setting and seed, best and worst, each with its recipe, marked "luckiest of so many tried". A setting's own answer
stays the five seeds together. What might then tell lucky from real, cheapest first:

1. **Do the other four seeds agree?** If not, it was the simulator's dice.
2. **Do its neighbours agree** (the next circle size; the weighting off)?
3. **Does the same setting stand out in the other game?** Side by side, never pooled.
4. **What does luck alone give the best of so many?** The same grid on fair invented histories. By arithmetic, the
   best of 138 unrelated settings lies about 2.6 usual spreads up: about 316 hits (Powerball) and 241 (Oz Lotto).
5. **Powerball targets 1244 to 1397: 154 draws PCF would not have scored,** with 100 or more before each. Agreed by
   him: they are left unscored in the first run, and only a few luckiest, named beforehand, are put to them. They are
   not unseen by the project, and Oz Lotto has none to spare; but a real lead of that size would show there at about
   2.3 usual spreads.
6. **New draws, the list written down first.** The cleanest and the slowest: a year of them shows a real lead of that
   size at only about 1.3 usual spreads.

## 4. What we tried, and what came of it

All in `exchange/CLAUDE_WEB_TOOLS/pcf_r062/`, each script with its output.

| Question | What was found | Script |
| :-- | :-- | :-- |
| Does every setting work? | Yes, all 138: none loses a particle. Flights of 10 boxes at the smallest circle to 1.6 at the largest. Two settings share 1.2 to 1.6 of 7, about luck: they are different forecasts | `first_pass_grid.py` |
| Do forecasts repeat themselves? | From LAST, 5 to 6 of the TOP seven change each draw. From the whole history with OWN, 0.4 to 1.8: nearly one ticket for 200 draws. His doubt was right; kept, shown, not judged | the same; `recent_or_whole_history.py` |
| Are the vectors really different? | Not with moves measured straight across the board: every average then points out from the middle or in to it, and BACK and OWN share 4.0 of 7. The shorter way round, yes | `are_the_vectors_different.py` |
| What does the weighting do? | It changes under one of the TOP seven (another seed alone, 0.2) and brings in about half a number more of the seven most drawn | `weighted_fields.py` |
| Is it slight all the way? | Powerball yes: a typical circle 13% wider or narrower at the start, 10% at the end. Oz Lotto 33% at the start (0.34 to 1.79 of the plain size), 15% at the end | `weighting_early_and_late.py` |
| What does another seed change? | About 2 hits in 200 draws for a usual setting; up to 23 (Powerball) and 17 (Oz Lotto) with the vector ANY. Two seeds agree on 6.8 of the TOP seven | `five_seeds.py` |
| Is the flight program right? | Flights written a second and a third way agree with it within chance, plain and weighted | `circles_and_radii.py`, `weighted_fields.py` |
| Can every circle met, and every flight, be kept? | Yes: 4 million counted lines a game (0.2 GB), and every flight at one character each (15 GB). Sorted by tenths of the chance, the share caught matches the chance in every bin (one setting, 20 targets) | `storing_the_intercepts.py`, `every_flight.py` |
| What does it cost? | About 80 minutes of flying on one cloud core for both games, five seeds, weighting on and off. Not timed on Windows | `five_seeds.py` |

## 5. What was discussed, and what became of it

| Item | What was said | Outcome |
| :-- | :-- | :-- |
| 200 draws or 100 | he asked; the swing of luck falls from 14 to 10% of the hits (Powerball) | **IN: 200**, his |
| When to bring in the weighting | you and I advised waiting for the sweep | **IN NOW**, his |
| Weighting (a): chance raised from zero at the edge, gentler slope | one of his three | **KEPT**, as the gradient form below |
| Weighting (b): a larger circle | one of his three | **IN**, sized by (c) |
| Weighting (c): the percentage drawn above or below expected, on the circle size OR on the gradient | he leans to it: "that is what we see in real life and it evolves on a per draw basis" | **IN on the circle size. KEPT on the gradient** ("let's not lose (c) gradiant as an idea though"): the circle keeps its size and the chance falls away more gently, or faster |
| Only a fraction of the percentage, or less of it while there is little history | his "some fraction"; your turn 12 asked for the smoothing to be fixed | **KEPT IN RESERVE.** He takes the bumpy start: "it'll be bumpy at the start but even out" |
| Weighting by the last 25 draws alone | circles from 0.2 to 2 times | **DISCARDED:** not slight |
| Circle type, inner or outer | I said only the radius in boxes counts; he: the larger circle has the greater area and so the greater chance | **IN: both of his loops stay** |
| 10% steps, 10 to 100% | his first wish; then "coarser steps ... to lessen set computes" | **IN: 20, 60, 100%.** 10% steps later |
| Centre-to-centre paths (HABIT, last two moves) | in small circles nothing is left to chance: caught dead centre each time | **SET ASIDE.** He pictures any angle, from a centre |
| Starting anywhere inside the box | tried; works | **KEPT.** He: "starting at a centre ... seems valid" |
| Keeping every circle met, or working it out on request | I proposed on request; he: evidence, and "good db material" | **IN: kept, counted by circle, and every flight told in full** (section 7) |
| Starts from the longest absent, or an exit place's average place | mine | **KEPT** |
| Least drawn; whole history for starts and vectors | mine; his | **IN** |
| Wrapping or bouncing | wrapped first; bounced makes PCF more like LAST (3.1 of 7) | **IN: wrapped. LATER: bounced** |
| New seeds; must a pulse be announced before it exists? | he: "no need to follow old rules", "they could even be old ones" | **IN: five,** the rule written down before the values were seen |
| The best seed as a setting's answer | see section 3 | **NO as its answer; YES as a finding to explore** |
| Walking backwards from draw N to work out the launches | he: "Seems impossible to me" | **LATER.** One certain answer is impossible; odds for each direction are not. The trap: some launch explains any draw, so it says nothing without a rule known beforehand |
| Sweep of 5 to 10 variables; learned geometry (R-050); curved surfaces | as before | **LATER; apart; parked** |

## 6. R-063, the one lottery, as turn 13 had it

Seven particles from the last draw's places; each goes by its last two moves, the newer counting double; every free
number gets tickets exp(-d^2 / 2) by closeness to the path, one box wide; one ticket is drawn. Two ticket rules:
closeness along the path (exposure), and at its nearest point (closest). 1,000 sevens a target. Beside it LAST,
frequency, start only and end only, and luck by arithmetic.

- **Edges: both, flat and wrapped.** On a flat board 66% of the paths (Oz Lotto 62%) end OFF the board, and 83% of
  exposure's TOP are edge numbers, where 57% of the numbers are. Wrapped, 58%. The flat and wrapped TOPs share 3.3 of
  7; the two ticket rules share 5.5. The edges matter more than the rule. You and I had both said "no wrapping to
  begin with".
- **Rank by averaged chances, not only by counts:** the same quantity with a sixth of the error; two halves of 500
  then share 6.8 to 6.9 of 7, not 6.0 to 6.3. Counts, first and last sevens stay beside it.
- **The controls tell things apart** in planted worlds: a path shows as a gain ABOVE start only, not as a gain by
  itself.
- **Agreed by the owner since:** the same weighting switch (tickets x times drawn / times expected), and the same five
  seeds, so that the two experiments can be set side by side.
- **When:** after R-062's first run (agreed by him).

## 7. Where they run and what they leave (you agreed the outline in turn 12)

- His 3900X, in DEV: a new folder `DB\PCF`, on neither install list, run by the `DB_PYTHON.bat` he has. It reads the
  draws, in drawn order, from the R-052 database of each game, read-only. No installer, job, method or fingerprint
  changes.
- **Python and NumPy alone, no compiler:** 0.005 seconds for 10,000 sevens here with one direction a particle. ANY, a
  new direction each seven, is not yet written or timed that way. The C program stays here as the independent check.
- **Written:** one SQLite a game and a short text report. For each target and pair: the seven starts, the draws they
  came from, exit places and angles. For each setting and target: every number's count and rank over the five seeds.
  For each seed: TOP, WORST and hits.
- **And every circle met, kept as evidence** (the owner, 19:46: "a bit like evidence for a replay where the random
  number generator need not be consulted and perhaps that data be subject to future analysis (eg how many probability
  intercepts occurred and for bins of them how many in each bin occurred how eg yes it was captured or not it was not
  captured)"). With one direction a particle, all its sevens fly the same path, so ONE line a circle holds everything
  counted there: its number, its order on the path, boxes flown, how near the centre, the chance, how many were asked,
  how many caught by each seed, how many passed because the number was taken. Every count and ranking can be rebuilt
  from these lines alone (checked). About 4 million lines, 0.2 GB a game, for the whole run
  (`storing_the_intercepts.py`).
- **And every flight, told in full** (the owner, 20:01: "detail for every prediction something like originating
  position, vector, final capture position, path taken (maybe a link to another table or view) as (in order) [position
  traversed (including final), probability density encountered at that position, probability weighting rank for the
  current draw, probability weighting for the current draw ..., captured (true or false), etc]"). His link is the key.
  The path is kept once, in a table; a flight then needs one character, the circle on its path at which it was caught.
  Two views in plain SQL give the rest: `flight` (start, angle, final number, boxes flown, chance there) and
  `flight_path` (each circle in order: number, boxes flown, nearness, chance, times drawn, weight, weight rank, and
  missed, already taken or CAUGHT). No random number and no program is needed. Tried, and the same as the simulation
  in all 700,000 flights compared (`every_flight.py`). About 15 GB a game, for every flight of every setting, in a
  file of its own. Every database in `DB` goes into every backup of the tree today, so WHERE it lies waits on the
  owner's next item (R-064: exclusion lists, one for backups and one for installs, with wildcards), which he takes up
  after we three agree on this paper; he would like it in `DB\PCF`, as AV is. If that is not settled first, it lies
  outside the tree. The counted lines above stay, because counting single flights over a whole setting is slow.
- **ANY has no shared path,** so its circles are kept as counts for each particle by tenths of the chance (asked,
  caught), and the first ten sevens of each seed are told in full, each with its own path.
- **Order:** built and rehearsed here on invented draws, with planted worlds to show that it can see what it should; a
  test that later draws change nothing before them; he runs it on invented draws; then, on his GO, once on the real
  ones; I run the same here and compare.

## 8. Your turn 12, point by point

- **R-061's wording:** accepted; "rules out" is withdrawn. "A tenth" as a threshold: withdrawn.
- **The variate of exactly 0 in the pilot's capture():** right, and put right in `design_questions.py`.
- **Two disjoint halves; the 7th/8th gap; uniform by arithmetic; the leakage test:** all in, for both experiments.
- **Tilted weights with no geometry as a control:** in (section 2). **Scale and smoothing fixed before use:** the
  scale is the whole percentage; no smoothing, by the owner's choice.
- **One disagreement, for R-063's sweep:** step weights that add up to 1 do not keep the length of the step. With the
  newer step's share at .50, .67, .80 and 1.00 the usual length is 0.87, 1, 1.25 and 1.73. Share and length must be
  separated.

## 9. My own mistakes, put right

- `fly.c` asked two neighbouring circles in the wrong order when flying left or up; found by the second program; the
  figures moved by 0.11 or less. The picture shown to the owner had the same fault and was replaced.
- I called the circle type "just the scale". He was right that it is not.
- I measured moves straight across the board at first, which made two vectors nearly one.
- In the seed trial ANY's directions came from one list for all five seeds, so its spread between seeds may be
  understated.

## 10. Differences from what the owner decided or was shown before

1. The weighting is no longer a loop doubling the grid (276 settings): it is on, with one more run with it off.
2. Every circle met is kept, counted, and every flight can be told in full (section 7), at his word: I had first
   proposed to work them out on request. Two exceptions of mine: ANY, told in full for its first ten sevens a seed;
   and where the 15 GB file of flights lies waits on R-064.
3. 154 Powerball draws, 1244 to 1397, kept unscored in the first run, for the luckiest: new, and agreed by him
   (19:46).
4. In R-063, his weighting switch and the five seeds: new, and agreed by him.
5. R-063 runs after R-062's first run: agreed by him.
6. Coarse steps of 20, 60 and 100% come before his 10% steps; wrapped comes before bounced. Both as he agreed in talk.

## 11. Where I should most like your eye

1. **Does anything in section 2 let a later draw in,** or lean on the board or on low numbers without our wishing it?
2. **Ties.** Counts tie often in MOST and LEAST, seldom in the ranking. The trials took the lower number, which
   favours the top of the board, as you warned. I propose: MOST, the one drawn more recently; LEAST, the one longer
   absent; the final ranking, a coin from the seed's stream, the same for all settings of that target.
3. **A number not drawn yet** (possible early in Oz Lotto): its circle is nought, so it cannot be caught; as a LEAST
   start it has no exit place. I propose to leave the circle at nought, count how often it happens, and give it the
   exit place of its turn in the launch order. Likewise OWN has no direction when a number has not come before (2 of
   378 launches tried in Oz Lotto): I propose ONWARD's direction for it, and to count those too.
4. **Section 3:** is that the right order of checks for the luckiest? Is keeping 1244 to 1397 back worth it, given
   that the forecasts of the 200 draws use those draws as history? I would replay the whole selection on fair
   histories to be sure.
5. **Averaged chances for PCF too?** With one direction a particle, the chance of each circle can be reckoned exactly,
   given what is taken. It might steady the ranking as in R-063. I left it out to keep the first run simple.
6. **R-063:** both edges, and the weighting in it from the start?
7. **The tables and views of section 7:** is anything missing that a later analysis would want?
8. **Is anything here more than the first run needs?** Or narrowed or lost from what he asked?

**Next:** your reading; the owner's word on what you raise; a short design note; then the build, on invented draws
only. No build, run on real draws, method, release or install is asked for or implied.
