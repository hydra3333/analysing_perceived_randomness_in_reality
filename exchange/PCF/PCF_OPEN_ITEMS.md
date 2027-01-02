# PCF (R-062): what is open. Roadmap, decisions, points for the design, checks to make, ideas kept

**Version 1.1, 3 January 2027, with the baseline v1.2 and the design v0.4, RATIFIED (RAT-206, e1665; RAT-207, e1669;
EVD-11, his words, RAT-209).** The companion of `PCF_BASELINE.md`, whose codes it uses. A is R-062A, the single
prediction; B is R-062B, 10,000 added up. When an item is settled, it moves into the baseline with its source and
stays here as one line under "Settled". Nothing is dropped without a word.

## 1. The roadmap, and where we are

He asked for a plain one (to the reviewer, 1 January 2027). This is the only one. **STEPS 1, 2, 5 AND 6 ARE DONE:**
the baseline (now v1.0), the preview ("I like that report", e1657) and the whole design, `DESIGN/PCF_DESIGN.md`,
reviewed twice (turns 31 to 33) and ratified on 2 January 2027, 16:00 (RAT-206). **NOW: step 7a, on his GO of the same
words:** A is built in the cloud, in four parts, each read by the reviewer. **Part 1, the rules, the paths and the
flight, is built and passed (joint turns 34 to 36, e1667 to e1669; RAT-207; turn 38). Part 2, one draw's work, the
database, the workers and the command, is built (joint turn 37, e1670); he gives it a conditional pass (turn 38), and
what he found is put right (joint turn 39, e1671). Part 3, the report with its ZIP, REPORT, the documents and the
README, is built (joint turn 40, e1672). He passes part 2, and part 3 on conditions (turn 41); what he found is put
right, with the recipes' IDs, the lists' described parts and the look at the memory that the owner asked for (joint
turn 42, e1675). Part 4, the whole in the cloud with the counting on fair histories and two worlds with a pattern put
in, is done (joint turn 43, e1676): so A is built, and he reads turns 42 and 43.** A goes first; B follows on its own
merits.

| Step | What comes out of it | What it needs | What the owner does |
| :-- | :-- | :-- | :-- |
| 1 | The baseline and these open items, agreed | the reviewer's reading | ratifies |
| 2 | A preview: tables, diagram, one prediction told, sample reports | step 1 | looks; says what to change |
| 3, 4 | (The rough trial and the page on it: left out, RAT-205; their work is in 7b and 8) | | |
| 5 | The whole design, A and B on the same tables, the database's documents with it | step 2 | |
| 6 | The review, with every difference in plain words | step 5 | ratifies |
| 7a | A's programs, the one flight routine in C among them, tested in the cloud on invented draws | step 6 | his GO to build |
| 7b | The same on his PC, invented draws: the C file built and tried, a taste of B, and **shaking the bottle** (T-10) | 7a, read by the reviewer | his GO; watches |
| 7c | **A's first real run:** 200 draws, 1,380 combinations, both games | 7b passed; what is searched, fixed | his GO |
| 7d | The report read by all three: what is unexpected or missing, and why | 7c | weighting ON or OFF; what next |
| 7e | A joins the weekly job | he has kicked its wheels | his GO |
| 8 | B: a sample of its page; B built, on A's flight routine; a try on the i5 if it is to run there; run | A's report; his wish | his GO at each |

**After it:** the 154 earlier Powerball draws for a short list written down first (I-7); finer or other values in the
loops. None of it follows by itself. R-063 is parked.

**What can wait, and is not to grow into a stage:** a large replay on fair histories, every panel a page could have,
and sending PCF to QA and PROD.

## 2. For the owner to decide

**Nothing at the moment.** D-1 to D-11 are all settled: section 9.

## 3. Points for the design

Both AIs agree on these, after turns 19 to 25, but for the new form of T-1 and T-17, which is Claude's answer in turn
26.

- **T-1. Circles reached "at the same instant".** Agreed: they go in the tie order; each image of a number is asked by
  itself; the first catch ends it; the order flown is stored. *How to tell the same instant is now simpler (turn 26).*
  The rule of turn 21 took the nearest circle still to come and all within a hair of it. The reviewer showed in turn
  25 that the grouping then depends on which circles are asked for, so one stored path could not serve all. So: **the
  distance is rounded to a millionth of a box; equal ones go by the tie order, then by the row and the column of the
  unrolled box.** That is one fixed order, whatever circles are asked for, and a wider circle added later moves
  nothing. Looked at on the paths of the trial, 13.4 million neighbours (`same_instant.py`): 174,487 true ties, none
  parted by it; no other two joined by it; the nearest that were not tied lay more than 0.0001 of a box apart. The
  reviewer agrees (T27). For step 2: the rounded distance is kept as a whole number of millionths, a half going up,
  and the same number orders in the program and in SQL; a tie that falls across two pieces of a path is one more test.
- **T-2. From a pulse to a run of random numbers.** SHA-256 of a line of text naming the pulse, the use, the game, the
  barrel, the target and the seed, the same for A and B. The generator's raw numbers are used, not NumPy's
  conveniences, which may change with a version; generator, version and wording are kept in the recipe. The numbers
  come in blocks with a row for each repeat, and A uses the first row; tried in `b_streams.py`. The tie order comes
  from one source only, under a name of its own.
- **T-3. A stop at 1,000 launches of one particle:** D-7. A further check that seven free numbers exist is not needed:
  the draw before always gives seven numbers and a Powerball that can be caught (T21). For WORST: SNG-3.
- **T-3a. A limit longer than 1,000 boxes?** The owner asked (2 January 2027, 12:33, e1655) whether 5,000 would end
  the relaunches. No: on invented draws (`longer_flights.py`, 20 draws a game, every recipe) 97% of them remain at
  5,000 and 96% at 20,000, and every one of those was on a closed loop of at most 136 boxes, past the same places for
  ever. All of them come from ALL, whose averages are ratios of whole numbers; none from RECENT or ANY. His one radian
  is what frees them: no flight there needed more than three launches. So 1,000 stays.
- **T-4. Invented worlds.** First fair ones. Then one named beforehand in which direction matters: at each exit place,
  with chance 1 in 5, the next number is the first free one met along the average move (LAST_DRAW, RECENT,
  EXIT_PLACE_AVERAGE, a middle circle), and otherwise any free one; if none lies on that line, any free one too, so
  that a history always exists (T21). Then one in which only frequency matters: with chance 1 in 5 the next number is
  the most drawn one still free. Strong first; weaker ones only if they teach something. **Both done, strong (e1676,
  `BUILD/part4_worlds.py`).** Direction: the recipes that look for it fill the first places, and their vector beats
  its reverse and ANY by more than three spreads; but the figure named beforehand is ordinary against ANY. Frequency:
  weighted circles lead by some 90 hits; but one direction beats ANY too, though direction means nothing there. A rate
  of detection needs many such worlds and a mark set beforehand; otherwise it is an illustration. The reversed vector
  and ANY, from the same starts, are already the checks that it is the direction that counts.
- **T-5. Groups made up unlike each other:** REP-8.
- **T-6. The unit of progress:** RUN-3. If the lines come too fast, one for several draws.
- **T-7. How his commands open these databases:** by the file's own name, with the commands he has. For step 2, with
  what each says of the experiment it has opened (DBS-2).
- **T-8. File names:** DBS-2. The stamp is the moment it was begun. A FRESH seed has files of its own. An ordinary
  update makes no new file.
- **T-9. Versions.** Of what can change a forecast or a flight; apart from it, of scoring and of reports. A corrected
  scoring rule scores the saved tickets again and says so. A changed view of the flights is tried on known flights.
- **T-10. What was the rough trial** (RAT-205, e1654). The owner had kept one of its own: "nothing like a roughie test
  to shake the coke bottle on the actual PC (dev or QA) to see what happens" (e1643). After the preview he said "with
  that speed I think i'd be happy to forego a rough trial", both AIs advised the same, and he said yes. What it was
  for stays: whatever comes UNEXPECTED on the real machine, in time, disk, space, memory, heat, messages or anything
  odd.
  - **At 7b, with A's finished program, on invented draws, before any real run:** first his one fixed combination
    (LAST_DRAW, RECENT, EXIT_PLACE_AVERAGE, large_radius_weighted, 60%, one seed; one prediction told by SQL); then
    the whole of A, whose tickets for that one must be the same; stopped in the middle of a draw and started again,
    nothing missing or double; one invented draw added and the saved ticket scored unchanged; times, sizes (the
    largest while it runs, temporary files too) and memory; whether the PC stays usable; a folder with a space in its
    name; the files closed, renamed and opened again; his own database commands (DBS-6) and the report. Everything
    lies under `D:\DELETE_ME\`. It stops at the first surprise.
  - **Also at 7b, and so before B is built** (the owner, 2 January 2027, 15:25, "yes as it will test the C build
    process up-front"; it had stood at the start of step 8): a taste of B, a few draws a game, with ANY and its long
    flights, to reckon its hours, its memory and the heat; workers by the project's own scheme (I-4). **A question to
    keep for B** (the owner's, by way of the reviewer, 2 January 2027, 19:45, e1671): one draw is one worker's task,
    so a week's one new draw of a game keeps one worker busy, also where ENVIRONMENT.ini allows ten. In the cloud a
    new draw of B took about 15 seconds. Measure it first; if it is quick enough, the simpler way stays. If not, a
    seed or a batch of repeats could be a task, since each begins at its own row of random numbers. **Whatever is
    done, A and B work in the same way** (the owner, 2 January 2027, 21:16, e1673): "not forgetting I prefer a common
    code base with common operating ... if one does something then perhaps the other should do the same." So the work
    is not divided in one way for B and in another for A: there is one way of dividing it, in the code that both use.
    To look at first, since it is small and serves both alike: the new draws of the two games in one list of tasks,
    and not one game after the other.
  - **How the tables of two computers are compared at 7b** (turn 38): by key, as in `part2_windows_rehearsal.py`, and
    not by one sum for a table, in which two opposite errors could hide each other. The databases are too large to
    send, so the cloud leaves a small file in Git: for each draw and table a fingerprint of all that is no real
    number, and for the real ones two sums, plain and by place.
  - **How the C file is built on his PC: to be talked over with him before 7b** (the owner, 2 January 2027, 15:02,
    e1661). He has Visual Studio 2026 and would work from VS Code and compile by a command line, without project or
    solution files and without starting the Visual Studio window. The reviewer's paper of 31 December describes such a
    way, section 4 of `ChatGPT_R062_PCF_Windows_Acceleration_Discussion_20261231.md`. The design's `PCF_COMPILE.bat`
    is a proposal until then.
  - Each has a GO of its own.
- **T-11. WORST as a ticket:** RNK-2.
- **T-12. PCF against LAST:** JDG-5 and JDG-8. AV's yardstick stays with AV.
- **T-13. QA and PROD:** not yet. Neither install list names `DB\PCF` or a folder above it (looked at on 1 January),
  so no release carries it.
- **T-14. Dead centres.** An average in which all moves count alike points exactly at the centre of some box, and a
  free number there catches for certain. On fair invented draws (`dead_centre.py`, LAST_DRAW starts, ALL) such a
  centre lies within 3 boxes of the start for 7 in 100 particles in Powerball and 10 in Oz Lotto with
  EXIT_PLACE_AVERAGE, and 14 and 23 with SAME_NUMBER_AVERAGE; within 10 boxes for 23 to 67 in 100. That is geometry
  alone: the box may be empty, taken, or never reached. "RECENT has none" was wrong: two moves the same way still
  point straight (T21). Settled by both AIs: leave it, a certain catch at the centre being his rule; REP-20 shows how
  often it happens; compare ALL with RECENT with that in mind.
- **T-15. The exit place of MOST_DRAWN and LEAST_DRAWN.** Settled by the owner: where the number last came out
  (LCH-2). The other three ways stay on record: its rank as the place, each place used once; the place where it has
  come out most often; all seven places together.
- **T-16. The Powerball's own flight** (PBL-1 to PBL-7): accepted by the reviewer in turn 21.
- **T-17. How paths and stopping places are stored** (EVD-9), for step 2. The place where a flight ended is its launch
  and the unrolled row and column of the box, never a running number alone and never a distance. The order along a
  path is that of T-1. Paths belong to one target and board, since the tie order does. Boxes that a new circle needs
  are added, and nothing old is moved. To be tried with: two images of one number at the same instant, the first
  missed and the second caught; a wider circle added afterwards; two targets with the same path and different tie
  orders; an empty launch.
- **T-18. ANY in B.** Every particle of every repeat has a path of its own, so one table of the 360 directions serves
  all starts of a board. The trial left out flights not caught within 60 boxes (100 to 200 in a million); the program
  follows each to 1,000 boxes and turns it.
- **T-19. For the whole design (step 5), from turns 29 and 30.** The draft tables stay as they are in outline. To be
  built in:
  - each prediction names the run that made it, so that a recipe added later to an old draw can never pass for a
    forecast made in advance; a later score or correction is told apart from it;
  - no doubles where a key may be empty: a rule of uniqueness for each kind of row (a recipe, a control, B's pool of
    five), and a control has no parameters;
  - one check after a run that prediction, launches, starts, paths and flights belong together, and that each ticket
    is seven different numbers of the barrel and agrees with who was caught;
  - a score that is missing is shown as missing, and not as NEXT; Oz Lotto's supplementaries are not called
    Powerballs;
  - everything of EVD-2 by SQL: the draw a start came from, its own place and a borrowed one apart, every flag when
    two hold at once, the exact heading, the weighting's rank;
  - the limit of a flight is 1,000,000,000 whole millionths of a box, measured as every other distance; nearer than a
    thousand-millionth of a box to a centre is through it, and an average move shorter than a million-millionth has no
    direction: each written down, and tried just on both sides;
  - the names of the random numbers frozen to the letter, with a small worked example over two blocks; adding a recipe
    changes no other's numbers;
  - replays compared in the order met, with two circles swapped on purpose; a wider circle added later leaves old
    flights alone;
  - TOP on both boards first, then the going on (SNG-2); the preview did one board after the other, with the same
    tickets;
  - FLY takes and gives numbers alone, and says when it needs more path or more random numbers; it never cuts a flight
    short;
  - for B, settled before it is built, since its flights are not kept: numbers never caught have their row too; the
    bins, launches and borrowed directions for each seed; how many seats the tie order filled.
  - **For step 7a, from turn 33 (e1664),** each with a small planted case; none of them changes the design:
    - a run stopped, and then the lists changed: the lists in force are the request (LIF-1), so "is everything there?"
      is asked of the newest run alone, through its own last draw and the next; what an older unfinished run did make
      is checked all the same, and the next start after that is quiet. (The reviewer would first finish the old
      request by its old lists; that would go on making what has just been taken off a list.) The saved lists are
      compared with what was read when they are written;
    - `endings` and `v_met` use one and the same rule, nearer than the radius, strictly; no distance below nought;
      `drawn_rank` ranks by the true counts, so never drawn comes after drawn once;
    - B's first and last ticket are held to the same seven rules as any ticket, and with one repeat they are the same;
      the small table of prizes is compared with the scoring rules; the fingerprint of the draws has the Powerballs in
      it;
    - the last tie among the leaders goes by the order of the loops' values, the seed last, and not by the order in
      which lists came (since e1675 that is the lowest ID, EVD-11); the same database built whole and in steps gives
      the same favourites;
    - boxes that are not there get infinity where the table is made, and no real distance is ever changed by its value
      (9 can be one; done in part 1, e1667); tables from two computers are compared by what they say, without times,
      runs and machine;
    - REPORT names the file it used, its game, kind, seeds and number of repeats, and refuses an unfinished one.
  - **For parts 2 to 4, from turn 35 (e1668):** the caller gives only earlier draws; one run of random numbers for
    each use and board; TOP on both boards before the going on; a replay meets the same circles in the same order; the
    PCF tests have a pattern of their own (`test_pcf_*.py`), said where test coverage is reported; the directions of a
    path are kept unrounded. No second way of flying and no extra pass of checks.
  - **For part 4, from part 2 (e1670); done (e1676):** `real()` reads once a database made in the cloud of the
    accepted results' draws, and forecasts nothing (a whole results database is read first at 7c, since `DB_BUILD`
    needs the stored science); B's own three checks (`ranks`, `counts`, `kept`) get their planted faults again with B.
  - **For part 3, from turn 38 (e1671); done in it (e1672):** the run is finished after the ZIP is written, and one
    that fails is tried: the next start makes it. Both games that were asked for are on the page, also when only one
    has something new. What the lists left out is said. REPORT holds a file to what its name says, as the command
    does. The README says how to go on with one game alone (GAME), and that a stopped FRESH start is finished first.
- **T-20. The leaders' favourite numbers** (the owner, 2 January 2027, 12:48 and 12:50, e1656; in the sample report's
  section 7). For the next draw: how many of the 100 best on hits, and of the 100 best on points, pick each number and
  each Powerball (the 100 can be changed), the average score of those that do, all entries beside them, how often the
  number was drawn; and the seven most picked with the most picked Powerball as a ticket, for each of the two. With
  it, whether such tickets would have done well at past draws, each made from the leaders of that moment alone. It is
  one more thing that is looked at, and counts as such (JDG-4).

## 4. The corrections, and what will prove each

The first five from joint turn 17, section 3, the others from turns 21 and 23; all accepted. Each proof is made with
the fault planted, to show that it is noticed.

1. ANY's paths were cut to the shortest of the 360, so a flight could turn early and lose evidence. Now FLT-6. ANY is
   in the first run, so it matters at once. Proof: a long path with a late catch; a full miss to 1,000 boxes.
2. A circle of nought could catch at its exact centre. There is none any more (WGT-3). Proof: a number never drawn has
   the circle of one drawn once.
3. Circles met at once went by their place in a list. Now FLT-4, RNK-3. Proof: a tie that the shuffled order turns
   round; a catch in the middle of a tie; three circles in a chain (T-1).
4. A launch that met nothing left no row, and a relaunched flight showed its first heading. Now EVD-3. Proof: an empty
   launch, then two relaunches.
5. A wider circle later on could move an old stopping place. Now EVD-5. Proof: a draw with a wider circle added, a
   setting put in before an old one.
6. ANY's headings and the catches used one run of random numbers in a trial, so a change of circles moved the headings
   of later particles. Now LCH-9 and SED-4. Proof: the headings are the same whatever circles are asked for. (T23)
7. A run that goes on for WORST could never end when more numbers than it may leave had a circle of nought. There is
   none any more (WGT-3, SNG-3). Tried in `drawn_once.py`. (T23)
8. A corrected Powerball was said only to score again. Now LIF-5. Proof: a correction at the last draw, and one draw
   earlier. (T21)

Besides these, the three cases without a direction (LCH-7), each by itself.

## 5. Checks and investigations waiting

- **I-1.** Counting (D-4), once more on fair histories with the real program, hits and points. **Done for A (e1676,
  `BUILD/part4_fair_histories.py`):** 20 histories a game give as many entries at every mark as the counting says, and
  the mark of 5 in 100 was reached 4 times in 80. What it does not say is how they clump: of section 3's 44 averages
  up to 24 were beyond 2 in one history, 3.6 on average; of section 5's 22 pairs up to 5, 1.3 on average; no lead
  beyond 3.5. The report now says so. *For B:* step 8.
- **I-2.** How many flights are launched again under the agreed rules? In the trial of A 32 of TOP's 4.1 million
  flights, and 424,000 of the 19.9 million that went on for WORST; none needed more than three launches. **With the
  program (e1676):** 686 of TOP's 82.8 million and 10.7 of the 397 million for WORST, 2.7 in 100; five launches at the
  most. *When:* on his draws by the report.
- **I-3.** How much do ANY's results move from seed to seed, each seed making its own directions? **Done (e1676):**
  TOP's hits of one setting lie 13.9 apart in Powerball and 12.6 in Oz Lotto (one usual spread), as two blind tickets
  do; under the vectors that go by history 9.7 and 8.6.
- **I-4.** How long does B take with ANY whole, each repeat having its own run of random numbers? ALL of its work,
  both games, 201 draws, one cloud core (e1658, e1659; the 75 minutes of e1650 were the flying alone): 201 minutes
  written plainly, 110 to 131 with two gains in plain Python, 52 with these and the one flight routine in C that
  serves A and B alike (`one_routine.py`); the same rows each time. The project's own worker scheme (`workers`,
  `spread` in the tree's `ENVIRONMENT.ini`; `src/research/work_pool.py`) is in the design from the start. **C is in
  for both from the first day** (the owner, 2 January 2027, 14:34, 14:43 and 14:55; e1660). A worker of B takes about
  0.3 GB. Still to be measured: his PCs. *When:* step 8.
- **I-10. B left to run by itself on the i5,** with two workers: the owner's leaning, "likely", 2 January 2027, 14:34
  (e1659); until he decides, RUN-5 stands: by his command alone. It would need PCF in a release (the DB part, with its
  own approval; T-13), the line `experiment_db_root` in the i5's `ENVIRONMENT.ini`, about 1.1 GB, and a try of the C
  file there. *When:* step 8.
- **I-5.** Exact chances in place of counts. Along one path, with what is taken known, they can be reckoned; for all
  seven together, where each depends on the ones before, they cannot so simply. For the Powerball in B they can, with
  the turns and what is left at the stop counted in, and for ANY as the average over its headings. They are what the
  counts estimate, so they would end most of its ties (RNK-5) without bringing in another question; not all, since a
  catch that is certain leaves every later number at exactly nought. *When:* after B's first run, if he wants a WORST
  Powerball that means something.
- **I-6.** Does the BOARD matter? The same run with the numbers shuffled over the places. Does matching by exit place
  matter? The same with the exit places shuffled. *When:* whenever something needs explaining, and before any claim
  about geometry. The frequency world of T-4 shows why: where some numbers come more often, a direction can beat ANY
  only because it leads to where they lie.
- **I-7.** The 154 earlier Powerball draws, for a short list written down first. *When:* after the first run, his GO.
- **I-8.** PCF against the one lottery on the same board and settings; no like comparison exists. *When:* only if
  R-063 is taken up.
- **I-9.** Are 10,000 repeats the right number, with ANY in it? Two seeds' TOP at 1,000 and at 10,000. *When:* step 8.

## 6. Kept for later, set aside, and discarded

- **In reserve, his: the weighted CURVE,** another place for the weighting to act. The circle stays the same size for
  every number, 100% at the centre and 0% at the edge, and the line between them bends: chance = 1 - (distance /
  radius) ^ (times drawn / times expected). Drawn more often than expected: it holds up further out, then drops
  sharply near the edge. Less often: it falls fast, then tails off. Exactly as expected: the straight line. About half
  as strong as weighting the radius, by arithmetic; not tried. This is what the weighted "gradient" now means ("let's
  not lose (c) gradiant as an idea though"): with a straight line a steeper fall is only a smaller circle. If it is
  ever run, a number never drawn counts as drawn once there too (WGT-3). (e1632)
- **For later, his:** 10% steps of the circle; a chance raised from nothing at the edge; only a part of the
  weighting's percentage; often-drawn numbers placed nearer the MIDDLE of the board, which is another thing than wider
  circles; walking backwards from a draw to its likelier launches; 5 to 10 variables in a factorial design, whole or
  in part (a part cannot tell every joint effect), grid or sweep; honing the loops to a smallest good set, tried on
  draws that did not choose it.
- **Files in ZIPs (the owner's thought, 2 January 2027, e1651 to e1653):** Windows 11 opens a ZIP as a folder, so
  files other than databases can lie in one and still be looked at. For PCF: each run's reports go straight into a ZIP
  of their own, the newest like the others: "why muck around with leaving stuff out and zipping later". To be weighed
  at step 5. For the project's other reports: reminder R-065.
- **For later, from the talks:** bounced edges; starting anywhere inside the box; starts from the longest absent, or
  from an exit place's average place; geometry learned from the draws (R-050); more seeds; how B's forecast settles
  after 10, 100 and 1,000 repeats (his checkpoints: B's totals and halves do not hold it, so it must be counted while
  B runs, or B run again); on the page, two-variable colour tables, medians, spreads, and how alike the forecasts are.
- **Kept for B, from turns 22 and 23:** to carry some of B's repeats on until seven numbers are left, and use how late
  each number goes, as a second measure beside the counts. Claude had proposed it to end the ties of WORST; the
  reviewer showed that it measures something else (who is left when the board fills up, and not who is seldom caught),
  and Claude agrees. Also, should a trial show the need, more than one worker, C and Cython:
  `ChatGPT_R062_PCF_Windows_Acceleration_Discussion_20261231.md`.
- **Set aside, kept on record:** R-063 (baseline, section 11); paths from centre to centre (HABIT, and the last two
  moves alone; R-063 has the two moves), which leave nothing to chance in small circles; curved surfaces (R-061,
  parked); SQL Server (parked).
- **Discarded:** a weighting from the last 25 draws alone (circles from 0.2 to 2 times: not slight); the best seed as
  a setting's answer; launching a trapped flight again in a random or the opposite direction (his one radian took
  their place); keeping only ten, or 1,000, simulated predicted draws a seed; judging luck by freezing the forecasts
  and drawing afresh (D-4); the average of five seeds as a setting's answer in A (e1639); files for each weighting,
  and files of results apart (D-3 of v0.4).

## 7. The trial programs: where they differ from the rules, and figures not to be quoted

(Old names, in these and in every paper before 1 January 2027: ONWARD, BACK, OWN and ANY are the vectors; MEMORY is
the history, RECENT or WHOLE; INNER and OUTER are the small and the large circle.)

The trial programs in `exchange/CLAUDE_WEB_TOOLS/pcf_r062/` were written while the rules were being talked over.
Besides the five corrections, some or all of them: turned at 2,000 boxes and not 1,000; gave a flight that was never
caught a number by chance; sent a particle with no direction off by chance; settled tied starts by the lower number;
used exit place 1 for a start never drawn; and took ANY's directions from one list of 360 made for each target and
particle, the same for every seed. How much that moves their figures is not known. They stay as they are, as history.

**The newer ones** (`single_and_aggregated.py`, `any_in_b.py`, `worst_in_a.py`, `worst_ties_in_b.py`, `a_whole.py`,
`b_streams.py`; all but `drawn_once.py` give a number never drawn no circle) follow the rules of v0.4 and later, but
for this, most of it from the reviewer's turn 23:

- circles at the same instant are sorted by distance rounded to 9 places, not 6, and two images of one number by row
  and column; that comes to the same on all the paths looked at (`same_instant.py`);
- in `single_and_aggregated.py` all repeats share one run of random numbers, and a taken circle uses one up when many
  fly at once; `b_streams.py` does it as SED-5 says. Its bins put the exact 100% with the last tenth, and its count of
  "certain catches" has circles already taken in it;
- `any_in_b.py` takes headings and catches from one run, and leaves out flights longer than 60 boxes;
- `worst_in_a.py` has no way out for numbers of a circle of nought; `a_whole.py` has. It settles B's ties afresh each
  time and not by the one tie order, so its "0.07 of 1" for the Powerball is that;
- `worst_ties_in_b.py` counts ties between equal counts, not how often settings end with the same Powerball; its
  "100%" and "0%" are rounded;
- "by luck" beside what two seeds share means two tickets with nothing in common. Two seeds have the history and the
  board in common, so more than that is no sign of a pattern;
- `a_whole.py` writes one new file in one go and has no way to go on after a stop; it numbers the boxes of a path as
  they come, has no row for each launch, and its check by SQL looked at the place, number, outcome and chance, not at
  distances or launches. Its "at most 41" and "59" launches are for a whole order of capture; for one flight it is
  three;
- `b_streams.py` leaves ANY out, compares labels caught and not circles, has no stop at 1,000 launches, and its time
  is reckoned from four targets;
- their seeds are 0 to 4 and not the five pulses, the game is not part of their random numbers' name, and their
  histories are invented: one for each game.

- "No particle is lost": wrong. A flight can be trapped; hence FLT-5.
- "2.6, 2.3 and 1.3 usual spreads" for the luckiest: these took the settings as unrelated and an effect as large as
  the extreme.
- "316 and 241 hits", and "314 and 240", for the best of 138: averages of what luck gives in the trials, and no mark
  for judging. The marks are in the baseline, section 8.
- "The shortcut is right, or a little careful" (turn 18): withdrawn. And its Oz Lotto points left out the
  supplementaries, so they showed nothing about D-1.
- "Two seeds agree on 6.8 of the TOP seven": the trial's, with ANY's one list. Not a general figure.
- "The two pictures share 2.0 to 2.3 of 7": a wrapped flight against a flat lottery.
- "The weighting changes under one of the TOP seven": true of the last 40 draws; early in Oz Lotto it is 1.85.
- "80 minutes", "3.5 hours", "seven hours", "46 GB", "39 GB" and "22 GB" all belong to B with every flight kept, which
  is not done any more. Now: baseline, section 10.
- "15 minutes" and "45 minutes" for B: before each repeat had a run of random numbers of its own.
- "20 seconds and 0.4 GB" for A: without WORST and without ANY.
- "336" and the other marks for 1,380: one score, one period, one side. More is searched, more is needed (JDG-4).
- "15 GB a game", "0.2 GB a game": earlier ways of keeping the evidence.
- "14% to 10%" for the swing of luck is TWO usual spreads.

## 8. Outside PCF

The project's other open matters stay in `exchange/OWNER_REMINDERS.md` and are not copied here: R-063 (parked), R-058,
R-057, AV-EDGE, the design note for S1, and the small leftovers of RAT-202.

## 9. Settled

- **D-1** (the owner, 1 January 2027, 19:59: "D1 yes as changed today"): Powerball is scored by its real divisions,
  with the forecast Powerball; "as if matched" beside them, to compare with AV. Oz Lotto's supplementaries count for
  divisions only. Now REP-14.
- **D-2** (the owner, 1 January 2027, relayed in turn 19): the report opens with hits first, then points; points
  first, then hits is as easy to choose and does all that the other does. Now REP-6.
- **The weighting stays on the radius;** the weighted curve is defined and in reserve (1 January 2027, e1632).
- **The loops, their names and values** (1 January 2027, e1633 and e1634): baseline, section 2. Six radii kept.
- **The vectors** (1 January 2027, e1634): averages and not single moves; direction only, not length; the reversed one
  stays.
- **The Powerball is forecast too,** by a particle of its own after the seven, on a board of 4 rows of 5 (1 January
  2027, e1636): PBL-1 to PBL-7.
- **The five seeds:** each by itself and, in B, added up into one answer, both kept (1 January 2027, e1636, e1639).
- **Two experiments, A and B** (1 January 2027, e1638): databases, folders, commands and reports apart; A first. R-063
  parked.
- **Every combination of the loops is one prediction,** the seed a parameter like the others; **ANY in both;** 276
  settings, 1,380 combinations (1 January 2027, e1639). This takes back the reserve for ANY.
- **A has a WORST** (e1641); the way is D-9.
- **D-3** (1 January 2027, e1642, his yes to turn 22's question): one program with a command for A and one for B; one
  database for each game and experiment, four in all; reports apart.
- **D-6** (1 January 2027, e1639 and e1641): B very infrequently, by his command; A by his command until he has tried
  it, then in the weekly job. It is an experiment, not a method.
- **T-15** (1 January 2027, e1642, his yes): MOST_DRAWN and LEAST_DRAWN use the exit place where the number last came
  out, looking through all earlier draws.
- **Ties in B's WORST** (both AIs, T23): the tie order stays; what it decided is shown (RNK-5).
- **A's evidence for WORST is kept whole** (T23, EVD-9): Claude had proposed less, and it is not needed.
- **The six answers of 1 January 2027, 22:33 (e1643).** In plain words what each was:
  - **D-4,** how the AIs judge the luckiest of so many: by exact counting. "you may judge luckiest by that, I will
    look at hits and points and divisions won and form a view as well." Now JDG-4 and REP-5.
  - **D-5,** one figure chosen before anyone has seen a result, and looked at first whatever it says: he leaves it to
    both AIs to recommend one. They do: the average hits, TOP, of all weighted predictions whose direction comes from
    earlier draws, with ANY from the same starts beside it. It adds a line or two to the report, and limits nothing.
    Now JDG-7.
  - **D-7,** yes: PCF stops and says so if a draw is missing in the database, or if a particle is still not caught
    after 1,000 launches. His turning by one radian after every 1,000 boxes is untouched by it.
  - **D-8,** yes: the first real report of A, and of B, is committed to GitHub.
  - **D-9,** A's WORST by going on with the same run: "yes of you and chatgpt both agree on it". Turn 23 agrees, with
    amendments, all of them taken in. Now SNG-2 to SNG-5. Other ways looked at: the seven least likely by exact chance
    (that is B's question); the seven farthest from the paths (leaves the dice out); seven new particles that avoid
    the circles (a second mechanism).
  - **D-10,** the rough trial on his own PC was kept (e1643; Claude had proposed to leave it out), and on 2 January
    left out after all as a step of its own, its work going to 7b and 8 (RAT-205, e1654): T-10.
  - **D-11,** what "the same" means between two computers (2 January 2027, 21:19, RAT-208, e1674): whole numbers and
    words exactly the same; the other saved figures within a thousand-millionth. His "yes" to Claude's recommendation.
    In the design, section 10, with the reviewer's closer words of turn 41; used at 7b.
- **No number without a circle** (the owner, 1 January 2027, 23:54 and 23:59, e1647): "for weighting purposes yes to A
  number never drawn counts as drawn once". Not taken: a smallest size for every circle; one added to both counts of
  every number. Now WGT-3.
