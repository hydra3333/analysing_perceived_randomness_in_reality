# PCF (R-062): the whole design, A and B

**Version 0.4, 2 January 2027. RATIFIED BY THE OWNER, 16:00 (RAT-206, e1665), with its eleven differences and the
reviewer's notes of turn 33 (open items, T-19): "Ratified, and GO for 7a". Since then these have changed: the status
words, one tie-break (section 6, number 6), and two more tiny limits, which the owner approved at 17:42 (RAT-207,
e1669; section 2, number 8, and section 10); what "the same" means between two computers (RAT-208, section 10); and,
at the owner's word on the evening of 2 January (RAT-209, e1675), every recipe's own lasting ID (section 11), the
described parts of the lists' file, and the look at the memory (section 5).** New in 0.4: the reviewer's turn 31
answered (`../../Claude_R062_PCF_Joint_Turn_32_20270102.md` says where each point went), and the owner's three answers
of 15:25. New in 0.2 and 0.3, after his questions of 14:34 to 14:55: one flight routine in C for A and B from the
first day; any number of repeats. The paper says how the baseline (`../PCF_BASELINE.md`, now v1.2) is to be built:
both experiments on the same tables, with the project's worker scheme in it from the start. A is being built in the
cloud since his GO (step 7a; the open items say how far); nothing has run on the owner's PC, and what was tried ran in
the cloud, on invented draws. Written on Opus, Fable not being available.

**Sections 1 to 6 are for everybody, in plain words. Sections 7 to 15 are the exact part,** for the reviewer and for
whoever writes the programs. What the owner approved is the list in section 2; the rest carries out what he had
decided already.

## 1. What it is, in one page

Earlier draws give each of seven particles a place to start and a direction. Each flies over the board until a circle
round some number catches it, by chance. In Powerball one more particle does the same for the Powerball, on a board of
its own.

- **A makes two tickets from one flight of the seven,** for each recipe (one full set of choices, the seed included;
  1,380 recipes a game). TOP is the seven numbers caught first. The particles then fly on until seven numbers are
  left: those are WORST. A keeps every flight, so any ticket can be followed afterwards.
- **B flies the seven 10,000 times for each recipe and counts.** TOP is the seven numbers caught most often, WORST the
  seven caught least often. The five seeds are also added up into tickets of their own. B keeps the counts, not the
  flights.

**What you would do.** Start `PCF_A.bat REAL` in the tree's `DB\PCF` folder. It sees for itself what is missing: the
first time everything, later only the new draws. It scores the tickets whose draws are now known, makes the tickets
for the next draw, checks its own work, and puts the report into a ZIP of its own. Nothing is asked along the way. The
first time takes some minutes, a new draw some seconds and its page half a minute.

**Where things go.** Into the experiments' folder outside the tree, never into the tree or its backups:

```
D:\...\R_062_PCF\R062A\   R062A_SINGLE_POWERBALL_<stamp>.sqlite     about 0.65 GB
                          R062A_SINGLE_OZLOTTO_<stamp>.sqlite       about 0.6 GB
                          REPORTS\   one ZIP for each run, the newest like the others
                          INVENTED\  the same for invented draws, kept apart
              \R062B\     the same for B, later
```

**The order of things:** A is built, tested in the cloud, tried on your PC on invented draws, and then run. B follows
later, on its own merits. Each step on your PC needs your GO.

## 2. Where this differs from what you decided or were shown

One line of plain words each, with why. Approving the design means approving this list. All are recommended.

| | What is different | Why |
| --: | :-- | :-- |
| 1 | **Several workers from the start,** for A and for B. The baseline said one worker first | you asked for it (13:09 today). With one worker no extra process is started, and every result is the same, number for number |
| 2 | **The flying is in C from the first day, one routine for A and B alike,** and neither runs without the C file. A plain Python copy of it is kept for the tests alone. The baseline had plain Python first, and C only if a trial showed the need | your words of this afternoon: one code is a good thing of itself. Tried: the same rows; B takes half the time, A about the same |
| 3 | **B's databases are larger than you were told:** about 1.1 GB for both games, not "small" | its circles are counted for each seed, as the reviewer asked |
| 4 | **"Result not there yet" and "result already there"** take the place of "outcome absent from the source" and "retrospective" | plain words. They say what the results database held when the ticket was made, and no more: not that the draw had not been drawn |
| 5 | **A fresh seed is made by your PC's own source of chance,** when you ask for one, and written down before it is used | nobody can know it beforehand, and nothing has to be fetched from the internet. The five agreed seeds stay as they are, and a fresh one has files of its own |
| 6 | **The page can also put the results furthest from luck first, whether far above or far below** | the baseline asks for the unlucky ones too, and for an order by distance from luck; the sample page had neither |
| 7 | **It checks its own work after every run, and if anything does not fit it says so and makes no page** (section 4). At the start it also tries one known example of the random numbers and one of the C file | both AIs want it: a wrong page would be worse than none. It asks you nothing |
| 8 | **Three tiny limits are written down.** The 1,000 boxes of a flight are measured in whole millionths of a box. A path nearer than a thousand-millionth of a box to a centre goes through it. An average move shorter than a million-millionth of a box counts as none. (Two more since, RAT-207: a circle is met only if the path comes inside its edge by more than a thousand-millionth of a box; "ahead" begins at the first whole millionth) | a computer's sums are not exact to the last digit, and without a written limit two programs could decide differently. The second you saw in the preview; the other two are new |
| 9 | **A run that finds nothing new ends at once,** without a new report. One that was stopped is finished first. What the screen said is kept in each run's ZIP | so that a command can be left to run by itself, with nobody watching |
| 10 | **For the best of so many, the page says how many entries as good luck gives on average,** in place of a chance with a ceiling. The mark that luck reaches 5 times in 100 at most stays beside it | you saw it in the sample. The chance with its ceiling says nothing just where it matters most |
| 11 | **Your database commands open PCF's files on the disk, but not in memory** | as with the average vectors' file. You decided on 25 December to work on the disk, and these files are up to 0.65 GB |

The baseline has these eleven changes in it since its version 1.0, so that the two papers say the same.

**You have decided these today, and they are in:**

- **If the results database is behind the tree's own results, PCF stops** and tells you to run `DB_BUILD.bat`, the
  command you have already (15:25).
- **After a corrected draw a new database is begun beside the old one,** and no old tickets are copied into it (15:25;
  and 10 December: the same draws always give the same forecasts). The old file stays. A corrected supplementary only
  scores again.
- **The small taste of B on your PC is part of step 7b,** before B is built, since the C file is tried on B's kind of
  runs there anyway (15:25).

**Your other words of this afternoon**

- **The 10,000 can be changed.** It is a line in the lists file, and 10,000 if the line is missing. Each number of
  repeats has a database of its own, with the number in its name, so none spoils another (section 5).
- **B may run by itself on the i5, with two workers.** You said "likely", so it is not taken as decided; until now B
  was to run by your command alone. The design leaves the way open. You decide at step 8. It would then need: PCF in a
  release, so that the i5's PROD gets it (that is the DB part, with its own approval); the line `experiment_db_root`
  in that tree's `ENVIRONMENT.ini`; about 1.1 GB. The C file is meant to need nothing installed there; that is tried
  before it runs there.

**You have said yes to these already, and they are in:** past sevens by SQL and not on the page; no rough trial of its
own; each run's reports in one ZIP; the leaders' favourite numbers with their tickets; about 1.3 GB and some 8 minutes
for A with one worker (10 with the checks and the page); the page's words as you liked them.

## 3. How fast is it, and what can make it faster?

Times are from the cloud, for both games, 200 draws and the next, reckoned up from a few draws: 12 of each game for A
and 2 or 3 for B. Your PC will differ: step 7b measures it.

**A is quick already.** With one worker the first run takes about 10 minutes, its checks and page included. Two
workers took about 60% of the time over the flying itself. Writing the databases (1 to 2 minutes in all) and the
checks (about a minute and a half) are the main program's own and cannot be shared out. So with ten workers I reckon
on 4 to 5 minutes. A new draw in both games takes about a quarter of a minute, and the page half a minute.

**B is where speed counts.** All of its work, counted whole, with 10,000 repeats:

| | First run, one worker | A new draw, both games |
| :-- | --: | --: |
| Written plainly | 201 minutes | 60 s |
| With two gains in plain Python (counting circles in batches; the 360 random directions worked out once a draw) | 110 to 131 | 33 to 39 s |
| **The same two gains, and the one flight routine in C** | **52** | **15 s** |

All of them gave the same counts, tickets and bins. The last line is the design.

**With several workers** (a reckoning from these figures, not a measurement; checks and page come on top): on the
3900X with ten, B's first run about 6 to 9 minutes. On the i5 with two, perhaps half an hour to an hour; it is an
older processor, and nothing was measured on it. A new draw takes about half a minute on either, since one draw is one
worker's task.

| Opportunity | What it gives | Recommendation |
| :-- | :-- | :-- |
| The project's own workers (`workers`, `spread` in `ENVIRONMENT.ini`) | the most, for A and B | **in from the start** |
| The two gains in plain Python | B about 35 to 45% less | **in from the start** |
| One flight routine in C | B half the time again. A gains nothing: flying is only a quarter to a third of its work, and handing over the paths costs as much | **yes, for both, from the start,** so that there is one code |

**What the time could buy instead**

| | B's first run, one worker | A new draw | What you would get |
| :-- | --: | --: | :-- |
| 1,000 repeats | about a quarter of an hour | 4 s | nearly the same TOP |
| **10,000** | 52 minutes | 15 s | |
| 100,000 | about 9 hours | 3 minutes | hardly another TOP: two seeds already share 6.9 to 7.0 of their seven at 10,000 (measured without ANY). Fewer ties in WORST |
| 10,000 with your 10% steps of the radius | 3 hours | 50 s | a finer look. B about 3.5 GB, A about 4 GB |

So left to run by itself, B is quick enough with or without C. What C gives is room: for your 10% steps above all,
more than for more repeats.

**Heat.** Your 3900X has run hot under long loads. Minutes should not trouble it; hours may. `workers` can be set
lower, and step 7b watches for it.

## 4. What happens when it is started

1. It reads the tree's settings and the lists (section 5).
2. It finds the results database of each game that goes furthest and reads the draws from it, without changing it. It
   holds them to the tree's own accepted results, as the average vectors do. If that database is behind, or was built
   from other results, it stops and tells you to run `DB_BUILD.bat`. If a draw is missing in the middle it stops and
   says which.
3. It finds its own database, or begins one, and holds it until the run is over, so that a second start is refused. If
   a draw it has used has been corrected since, it begins a new one and says so.
4. If there is nothing new, and no earlier run was stopped half-way, it says so and ends. Otherwise it says what it
   will make: how many draws, how many recipes, how many workers. Then one line for each finished draw, with the time
   gone, the time left and when it should end.
5. Each draw is written whole or not at all. Stopped with Ctrl+C or otherwise, it goes on at the next start from the
   last whole draw.
6. It scores every saved ticket whose draw is now known. A ticket never changes.
7. It checks its own work with 14 questions (section 12): is every ticket there that the lists ask for, does each
   agree with its flights, does each score agree with the draw, and so on.
8. It makes the page and its text, puts them into a ZIP with what the screen said, and says where everything is, how
   large, and how long it took. Only now does the run count as finished. If it is stopped anywhere before, the next
   start finishes it, its checks among the rest.

**If a check finds something,** the screen says what in plain words, no page is made, and the run stays unfinished, so
the next start says it again. Nothing is deleted. Everything can be made again, A in minutes and B in the time of its
first run, so the remedy is a simple one: once the cause is known and mended, move that database aside and start
again.

**It stops by itself only when:** the experiments' folder is not named in the settings; a list holds a word it does
not know; the results database is behind, or a draw is missing; PCF's own database knows later draws than the results
do, belongs to the other experiment, or is open elsewhere; a known example does not come out right, of the random
numbers or of the C file, or the C file is missing; a check finds something; or a particle is still not caught after
1,000 launches (never yet seen; the most needed so far, in any trial, was 9). Each time it says what to do.

**The commands**

| Command | What it does |
| :-- | :-- |
| `PCF_A.bat REAL` | the whole of section 4, on the real draws |
| `PCF_A.bat REPORT` | the page again, from the newest finished database of each game, or from a file you name; needs neither the results nor the C file, and makes no tickets |
| `PCF_A.bat INVENTED 6202` | the same on an invented fair history, in files of its own |
| `PCF_A.bat FRESH` | the real draws with one fresh seed, in files of its own |
| `PCF_B.bat ...` | the same four for B, when it is built |

`PCF_A.bat` alone shows these lines. Neither command ever starts the other.

## 5. What you can change

One text file, `PCF_LISTS.ini`, with a part for A, one for the report and one for diagnostics, and a part for B when B
is built. Each line has its meaning, what it can be set to and how it is delivered written above it:

```
[A_SINGLE_PREDICTION]
GAME = POWERBALL, OZLOTTO
SEED = 1, 2, 3, 4, 5
STARTING_NUMBERS_TYPE = LAST_DRAW, MOST_DRAWN, LEAST_DRAWN
PRIOR_HISTORY_LENGTH_CONSIDERED = RECENT, ALL
INITIAL_VECTOR_TYPE = EXIT_PLACE_AVERAGE, EXIT_PLACE_AVERAGE_REVERSED, SAME_NUMBER_AVERAGE, ANY
CIRCLE = small_radius_unweighted, small_radius_weighted, large_radius_unweighted, large_radius_weighted
RADIUS_SHARE = 20, 60, 100

[REPORT]
SECOND_CHOICES = 5
DEEPER_CHOICES = 2
BEST_ENTRIES = 100
FAVOURITES_OF_THE_BEST = 100

[DIAGNOSTICS]
CHECK_MEMORY = TRUE
```

- **Shorten a list:** what was made stays, and is reported as far as it went. Put the value back, and it is caught up.
- **Lengthen one** (RADIUS_SHARE takes any whole percentage from 1 to 100): the next run adds the new recipes, to the
  old draws too. Those tickets are marked "result already there". Nothing old is moved or made again.
- **B's part, `[B_AGGREGATED_PREDICTION]`, has the same lists and one line more, `REPEATS = 10000`.** Any whole number
  from 1 may stand there; without the line it is 10,000. (With 1 there is no second half to compare with.) Another
  number of repeats is another forecast, so each has a database of its own with the number in its name, for example
  `R062B_AGGREGATED_10000_POWERBALL_<stamp>.sqlite`. Put 10,000 back, and the run goes on with the old one. The first
  10,000 runs are the same ones, whatever the number. The page always says the number that was used.
- Each run keeps a copy of the lists it was given. The `[REPORT]` part changes only the page and its text, and
  `PCF_A.bat REPORT` is enough to see it.
- **`CHECK_MEMORY`** (TRUE or FALSE): each program looks at its own memory between the pieces of its work, and at the
  end a line for each says what it had at first, at the last, and the most that was seen, all by one measure: the main
  program, and every worker by its process number. It looks from Python, outside the flying, in A and B alike; it is
  no part of what makes a forecast and is in no database. A high figure alone is no fault; one that goes on growing
  may be.

## 6. The report

**A's page is the sample you liked,** with real draws in it, and these additions. The first five were asked for in the
baseline and were not in the sample; the sixth is yours.

1. In sections 3 and 4 one more order: **furthest from luck, either way** (difference 6). It is measured in main
   numbers right: how many more, or fewer, than luck gives on average over the same draws. The largest difference
   comes first, above or below; equal ones, those above first. For a group it is the average of its entries. Points
   and division wins stand beside it and do not change the order, since a few lucky draws decide them.
2. Besides the three choices of draws, **any run of draws,** by its first and last.
3. In section 2, how often a particle ends on one of the numbers the seven started from; and beside "drawn again" what
   luck would give.
4. In section 5, whether weighted circles only pull the tickets towards the numbers drawn most; and at the rows for
   EXIT_PLACE_AVERAGE_REVERSED, that you had a hunch in its favour before any real result (2 January, entry 1655).
5. In section 6, the chart for points as well as for hits.
6. In section 7, the leaders' favourites as in the sample: number by number, the two tickets they make, and how such
   tickets would have done on past draws, the Powerball now too. That look back is always done in one way: it begins
   at the 51st test draw, and for each draw takes the 100 entries that lead over the test draws before it (by hits,
   then points; and by points, then hits; then TOP before WORST, then the lowest ID), or all of them if they are
   fewer, and the seven numbers and the Powerball they pick most, the lower number first among equals. It is a look
   back and no new test, and the page says so.
7. Every recipe's ID (section 11) wherever the page shows a recipe; and in section 6 a box to type one in, with what
   it is in plain English and its ticket for the next draw.
8. At the top, that the database's own checks were sound, what the lists left out, and for how many of the later
   tickets the result was not there yet.

**One ZIP for each run,** in `REPORTS`, with the page, the text and what the screen said in it, for example
`20270110-R062A_SINGLE_REAL_d1599_d1716_<stamp>.zip`. In Windows 11 it opens like a folder.

**B's page** has the same sections and the same words. What differs: an entry is a ticket made from 10,000 runs; the
five seeds added up are a list of their own, never mixed with the single seeds; section 2 says how settled the counts
are (the first half of the runs against the second, and how wide the gap is at the edge of the seven); wherever the
counts are level, it says how many places in the ticket the tie order filled; section 8 shows counts, since single
flights are not kept. **You see a sample of it before B is built,** as you did with A.

**One thing about B to know beforehand** (it was told before, and it stays: baseline RNK-5). Many numbers are never
caught at all, and then the tie order, and not the particles, settles who is in WORST: nearly always for the
Powerball, often in Oz Lotto, less often for Powerball's main numbers. In one forecast of the trial 11 of the 20
Powerballs were never caught in 50,000 runs; in one of Oz Lotto's the tie order gave all seven places of WORST. TOP
had no such case. The page says so each time. Should you want a WORST of B that means more, I-5 of the open items says
how, after B's first run.

# The exact part

## 7. Parts and files

Everything lies in `a_p_r_i_r_DEV\DB\PCF`, and on neither install list (T-13).

| File | What it holds |
| :-- | :-- |
| `PCF_A.bat` (step 8: `PCF_B.bat`) | starts `pcf_run.py` with the tree's own Python; no logic |
| `PCF_LISTS.ini` | section 5 |
| `pcf_rules.py` | the boards, the values of the loops, the recipes' IDs and their plain words, what is known before a draw, starts and directions, circles, the named random numbers, and RULES, the version of everything that can change a forecast |
| `pcf_flight.c`, `pcf_flight.dll` | the one flight routine, for A and B, and the file built from it |
| `pcf_path.py`, `pcf_flight.py` | a path's boxes, piece by piece; the hand-over of the runs to the C file, and back |
| `PCF_COMPILE.bat` | builds the DLL from its source. A proposal: how he compiles is to be talked over with him before step 7b (T-10) |
| `pcf_draw.py` | ALL the work of one draw, for a worker: in, the draws before it and what is missing; out, the rows to write |
| `pcf_database.py`, `pcf_definition.sql`, `pcf_checks.sql` | open or begin a database, write a draw whole, score, check, finish a run |
| `pcf_source.py` | the draws out of a results database, held to be whole; invented worlds |
| `pcf_run.py` | the command: section 4, and nothing of the rules |
| `pcf_report.py`, `pcf_page.txt` | the page, its text, the ZIP |
| `pcf_memory.py` | the look at the memory (section 5, CHECK_MEMORY) |
| `pcf_documents.py`, `PCF_DATABASE.md`, `PCF_README.md`, `SQL\` | the database's documents; how to use it; examples to ask with |

Used as they are: `research/work_pool.py` and `research/processor_layout.py` (workers),
`infrastructure/shared/settings.py` (`read_settings`, `worker_count`, `spread_value`, `experiment_folder`),
`infrastructure/shared/command_times.py`, `evaluation/divisions.py`, `DB/system/db_find.py` and `db_session.py` (read
only), AV's points for each division and its invented histories. **No file outside `DB\PCF` changes for A (its tests
go to `tests\`), so no tree recalculates anything.** One small change to the DB part comes at the end of step 7a, with
its own approval, so that it can be tried at 7b (DBS-6): `db_find.py`, `db_session.py` and `db_status.py` learn PCF's
mark (`application_id` 0x50434631), as they know the average vectors'. `DB_OPEN`, `DB_QUERY` and `DB_PYTHON` then open
such a file by its path, on the disk, for reading or writing as he asks; working in memory and the save commands are
refused with a line that says so (difference 11). Without a file's name they go on opening the results database.

## 8. What is known before a draw

For each game and board, from the draws before the target and nothing else. Numbers, rows and columns are counted from
0 here.

- **A number's box:** row = n // cols, col = n % cols. Boards: BRD-1, PBL-2.
- **A move** from a to b, down and across each by itself: d = ((b - a + size // 2) mod size) - size // 2; if 2|d| =
  size, then 0.
- **Average of an exit place,** over its moves whose two draws both lie before the target: ALL, each alike; RECENT,
  each times 0.5^(k / 3), k being how many moves came after it. Reversed: the same with both signs changed.
- **Average of a number's own moves:** the moves that began where it came, k counted in ITS appearances. None: the
  average of the exit place is borrowed, and the start is marked `stt_borrowed`.
- **The seven starts:** LAST_DRAW as drawn; MOST_DRAWN and LEAST_DRAWN by the count over all draws before (ALL) or the
  last 25 (RECENT), equal counts by the tie order. Exit place: LCH-2; a number never drawn takes that of its launch
  order.
- **No direction:** an average shorter than 10^-12 of a box. The heading is then one radian clockwise from straight
  right, and the start is marked `stt_no_direction`. Both marks can hold at once.
- **Heading:** (down, across) divided by its length. **ANY:** degree = floor(360 u), heading = that degree and a half,
  clockwise from straight right, down = sine, across = cosine; u is the number of the particle in the run ANY.
- **Radius** of a number: circle x share x weight; weight = max(times, 1) x numbers / (particles x draws before), or
  1.

## 9. The random numbers

A run is named by one line of text: `PCF|<use>|<game>|<barrel>|<target>|seed|<pulse>|block|<k>`. The use is CATCH or
ANY, the game POWERBALL or OZLOTTO, the barrel MAIN or POWERBALL, the pulse the seed's 128 characters, k = 0, 1, 2 ...
The tie order has `PCF|TIE|<game>|<barrel>|<target>|block|0`.

- The SHA-256 of the line, read as one whole number, highest byte first, starts NumPy's PCG64. Its raw 64-bit output
  is used and none of NumPy's own distributions: u = (raw >> 11) x 2^-53.
- A block is 64 numbers for each repeat, row after row. **Repeat r goes along row r; A is row 1.** So the first 1,000
  repeats are the same whether 1,000 or 10,000 are made, and B's first run uses A's numbers.
- Tie order: the numbers sorted by the first N numbers of its run, the smallest first.
- A free circle uses one number of CATCH when it is met; a taken one uses none.
- **A worked example over two blocks** stands in `pcf_random_example_output.txt`. The program works it out at every
  start, which takes a few thousandths of a second. If the answer differs in any digit it stops before it writes.
- Adding recipes, seeds or draws changes no other run's numbers, since each is named by what it is for.
- A fresh seed is 64 bytes from the PC's own source (`secrets`), written into its database before its first use. It is
  never mixed with the five.

## 10. Flying

**A path** belongs to a board, a target, a starting number and a heading. Seen from the centre of its first box, the
box (row, col) lies `along` = row x down + col x across boxes ahead and `near` = |row x across - col x down| beside.
The box is met by a circle of radius R if `near` < R - 10^-9, and its distance in whole millionths, floor(along x
1,000,000 + 0.5), is at least 1 and at most 1,000,000,000. A `near` under 10^-9 counts as 0. The 10^-9 at the edge,
and the distance of at least 1, are the owner's RAT-207: what only touches a circle has not met it, and a computer's
last digits must not decide (joint turns 35 and 36). Order: millionths, tie order, row, col. Launch n flies at the
first angle plus n - 1 radians, worked out afresh.

**Boxes are found in pieces of 12 boxes of flight,** and only as far as some flight gets. A piece holds the boxes for
the widest circle asked for, so all circles of a target share it, and each passes over what is too wide for it.

**One flight routine, for A and B.** It is given a list of runs. Each run says which setting it belongs to and which
row of random numbers is its own. A hands over one run for each recipe of a draw, B the repeats of one setting. The
particles go round and round in launch order: until TOP is whole, and where WORST is wanted (A), on until seven
numbers (one) are left. The caller asks for TOP on both boards first, then for the going on (SNG-2). Chance = 1 - near
/ radius; caught if u < chance.

- **It gives back** for each run the numbers caught, in order; where each flight ended (piece and place in it, from
  which the launch, millionths, row and col follow) if that is asked for, as A does and B does not; for each setting
  the bins, TOP's and WORST's apart, and the tally. What a flight met before its end follows from the path and is told
  by `v_met`.
- **It takes and gives numbers alone.** It opens nothing and asks nobody. A run that needs a piece of path or random
  numbers that are not there yet stops just there and says which; the caller adds them and calls again, and the run
  goes on from the same place. So no flight is ever cut short. A run asks for more random numbers when fewer are left
  than the next piece has boxes.

**The C does the work for A and for B, from step 7a on.** The same routine in plain Python, with the same in and out,
lies with the tests (`tests\test_pcf_flight.py`) and is used for nothing else: it is the reference. Without the C
file, or if it fails its known example, A and B say so and stop; they never change to another way of flying by
themselves.

**Each of the two is held to the reference on its own kind of runs,** since A tries the going on and the evidence, and
B the rows of random numbers, the 360 directions, the batches and the adding up. Tried so far, every row and every
flight the same: A, 1,440,720 flights (`one_routine.py`). B (`b_against_python.py`), 18 settings unlike each other,
301 repeats in batches of 128, everything that B keeps; 9,270 flights of 10,300 repeats in batches of 10,000, about
the seam and at both ends, each end by its box; and all 23 ways on a history in which one Powerball comes every time,
with circles up to 14 boxes. Places in a table where there is no box are marked with infinity, so that no circle,
however large, can meet them. B's first run was A's TOP in every case, 2,760 in each game, the Powerball with it.

**The C file.** 64-bit, ordinary C, exact arithmetic without short cuts (no fast mathematics, no joined multiply and
add), and no instructions of one processor alone, so that the 3900X and the i5 give the same numbers. It uses no
library, and is meant to need no runtime and no other DLL: a trial build in the cloud asked for none
(`fly_for_windows.py`), but it was not loaded, and the real one is to be looked at on Windows. How he builds it is his
to talk over before 7b. Whatever the way, the rules of the reviewer's paper of 31 December hold: built only when
asked; into a place of its own; a build that fails leaves no older file to be taken for it; then it is looked at
(64-bit, what it gives, what it asks for), loaded by its full path, and held to the reference before anything else
uses it. Source and built file both lie in Git, with what it was built by; the file's fingerprint is part of
`run_program`. DEV needs no change for it. A release would: the DB part takes text files and two named programs now
(`file_form.py`), so a DLL needs a line there, with his approval, when PCF is to go to QA and PROD.

**The last digit.** Sines, cosines and divisions may differ in the 16th figure between kinds of computer. In principle
a flight could then part from another's. Whether it ever does is looked at in step 7b: the same invented history is
run in the cloud and on his PC, and every table is compared, flights and bins as well as tickets. **What "the same"
means (the owner, RAT-208):** whole numbers and words must be exactly the same; the other saved figures (average
moves, directions, distances to a centre, sums of chances) may differ by no more than a thousand-millionth. Rows are
matched by their keys, and none may be missing or too many on either side: every capture, every order, every count in
the bins, every ticket and every score is a whole number or a word, so none of them has any room. Left out of it is
only what says who ran it and where: times, paths, versions, the number of workers, the C file's fingerprint; those
are kept and not compared. The largest difference is told, with its place, and any beyond that is explained before a
real run. On ONE computer one worker and several must still give the same to the last digit (section 13). The run's
row says which kind of computer it was.

## 11. The tables

`pcf_definition.sql` holds them, `PCF_DATABASE.md` explains them (the files here are as ratified; the living ones lie
in `a_p_r_i_r_DEV\DB\PCF` since step 7a): diagrams with crow's feet, and every table, view and field. 28 tables, the
dictionary among them, 15 views and 304 fields, every one with its words. All tables are STRICT. They are in third
normal form where nothing is gained by leaving it; some facts that could be worked out again are stored for speed or
for plain reading: a ticket's seven numbers as one text (`v_ticket_number` has them one by one), the tie order and the
number in `path_box`, `tgt_draws_before`, a path's unit vector, and the bins. What is new since the preview, most of
it from the reviewer's turn 29:

- **Every recipe has an ID that never changes** (the owner, 2 January 2027, 21:38 and 21:44, RAT-209; before, a recipe
  had a number that depended on which list brought it in first). It is eight figures, made from the recipe's settings
  alone, so it is the same in both games, in A and B and in every database, and there is no list of IDs to keep. In
  order: the starting numbers (1 LAST_DRAW, 2 MOST_DRAWN, 3 LEAST_DRAWN); the history (0 NOT_USED, 1 RECENT, 2 ALL);
  the vector (1 EXIT_PLACE_AVERAGE, 2 EXIT_PLACE_AVERAGE_REVERSED, 3 SAME_NUMBER_AVERAGE, 4 ANY); the circle (1 small
  unweighted, 2 small weighted, 3 large unweighted, 4 large weighted); the share in %, 001 to 100; the seed (1 to 5; 9
  a fresh one; 0 B's five added up). 11140601 is LAST_DRAW, RECENT, EXIT_PLACE_AVERAGE, large_radius_weighted, 60%,
  seed 1. The controls have 90000001 (LAST) and 90000002 (FREQUENCY). No figure is ever changed or used again for
  another value; a new value gets a new one. `pcf_rules.py` has them in one place. `recipe` and `v_recipe` have a row
  for each: its ID, every setting with its value, and the whole in plain English, a sentence for each setting. Every
  FRESH database has a seed of its own, so an ID that ends in 9 is that recipe with that database's seed. An ID says
  the settings and not the version of the rules, which the database has.
- **Keys say what they are of.** A prediction's number is its draw and then its recipe's ID: 159711140601. What else
  belongs to a draw (a run's work on it, a set of launches, a path) has the draw's number x 100,000 and a number
  within the draw. So the keys do not depend on how many workers there were, on a stop in the middle, on the lists'
  order, or on the order in which draws were made. There is room for draw numbers up to 20,000 and 99,999 runs; beyond
  that the table refuses.
- **Who made it, and when.** `made` has a row for each run's work on each draw; a prediction points to it. A recipe
  added later to an old draw has a row of its own, and `v_ticket.result_then` says ALREADY THERE. `score` names the
  run that scored.
- **No doubles where a key may be empty.** A recipe has a kind (COMBINATION, FIVE_SEEDS, LAST, FREQUENCY), and there
  is one rule of uniqueness for each. A control can have no loops.
- **The start says both things apart:** whether its direction was borrowed, and whether there was none. `v_start`
  gives the place its number last came out and the place used, and `v_source_move` every earlier move behind a
  direction with its part in the average.
- **A missing score is called MISSING,** and is not taken for the next draw. Supplementaries are called `extra`, not
  Powerballs.
- **For B:** every number has its count, noughts too; `flight_tally` keeps what is still known of the flights;
  `v_count` ranks the counts, for the five seeds added up too; `v_edge` says how many places the tie order filled.
  Bins are kept for each seed in B; in A the seeds stand together there, since A's own flights tell them apart.

**When something is added or changed**

| What happens | What the program does |
| :-- | :-- |
| a new draw | scores the saved tickets, adds the next draw |
| draws missed for weeks | makes them in order; `result_then` tells which results were there already |
| a list made longer | new recipes come with their own IDs; for each old draw only what is missing is made. Paths already there are used again, and wider circles add boxes to them. No row already there changes but one kind: A's bins, when a seed is added to circles they count already |
| a list made shorter | nothing is removed; the tickets waiting for a draw are still scored |
| a supplementary corrected | the scores it touches are replaced, and name the new run |
| any other number of an earlier draw corrected, the draw order too | a new database beside the old one, whole; no ticket is copied (section 2). The same draws give the same tickets again, up to the corrected one and for it; the old file says when its tickets were made. With B this costs its first run again, for each number of repeats in use |
| RULES, the repeats or the five seeds changed | a new database beside the old one |
| the scoring rule changed | every saved ticket is scored again, also when there is no new draw |
| a database deleted or moved | none is found, so a new one is begun |
| a report deleted | nothing by itself; `REPORT` makes it again |
| a run stopped half-way | the next start makes the draws that are missing, then scores, checks and reports for both |

RULES is raised by hand whenever a forecast can change. A test holds a set of tickets made once on an invented
history: if they change and RULES does not, it fails.

## 12. The checks after each run

`pcf_checks.sql`: 14 questions that must find nothing, and SQLite's own question whether every key leads somewhere.
They begin from what SHOULD be there, by the run's own lists, so that what is missing is found as well as what is
wrong; those of v0.3 looked only at what was there, and let eleven of the reviewer's twelve examples through
(`pcf_turn31_looked_at.py`). They look at the work of every run that is not finished: some seconds for a new draw of a
game and about two minutes for a whole first run of both (in the cloud, measured on whole databases in part 2, e1670).
Thirty-three faults were planted, one at a time, his among them: each was noticed by the check meant for it or refused
by the table itself. A run stopped before its checks, with a fault in it, was found at the next start.

**They show that the work fits together, and no more.** They cannot show that a rule is right, that nothing of a draw
leaked into its own forecast, or that a flight met just the circles it should: that is for the tests (section 14).

## 13. Workers

- **One draw of one game is one task.** The history and the lists go to each worker once (`share`); a task names the
  target and what is missing, and for an old draw the paths it has already. The answer is the rows, ready to write.
- **The main program alone opens the database.** It takes the answers in draw order and writes each draw whole, in one
  transaction. It alone speaks.
- `workers` and `spread` come from `ENVIRONMENT.ini`, as for the weekly job, and are said at the start. `workers = 1`
  starts no process: the same function runs in the main program, and that is the reference.
- Tried with A's real work (`a_with_workers.py`, 40 draws a game): one worker and two gave all 24 tables the same, row
  for row; 51 and 54 seconds with one, 29 and 36 with two. A draw's answer is about 3 MB and takes under a tenth of a
  second to hand over.
- **Memory.** In B one seed is done after the other within a draw, and the repeats in batches of 10,000, so that only
  so many random numbers are held at a time. Each batch is counted and then let go, so more repeats need no more
  memory (`b_against_python.py`: 75 MB for 10,000 and 85 for 50,000, a few settings). A worker then takes about 0.3 GB
  for a whole draw; with all five seeds held it was 1 GB (`b_memory.py`). Each batch begins at its own row by PCG64's
  own way of jumping ahead. The first half is the first R // 2 repeats of all R, whatever the batches.
- Only worker processes that the run itself started are ever ended, and only when one has failed or he has pressed
  Ctrl+C. That is the scheme's own rule (RAT-141) and is not touched.
- PCF takes no lock of the tree, since it writes nothing in it. Its own database is the first thing a run opens or
  begins, and it is held until the run ends, between draws too; so a second start, or a database open for writing
  elsewhere, is told and refused.

## 14. Tests, and how it is built

**The tests,** on invented draws only, in `a_p_r_i_r_DEV\tests\test_pcf_*.py`; each of the eight corrections (open
items, section 4) and each line below with its fault planted:

- changing the target and everything after it changes nothing of its forecast, its directions, circles or ties;
- a draw made alone, in a catch-up, in a long run, beside fewer recipes, or in pieces with a list made longer: the
  same rows;
- one worker, two and more: the same rows; stopped in the middle of a draw and started again: nothing missing, nothing
  double;
- every flight told by `v_met` is what the run did, in the order met, with two circles put the wrong way round on
  purpose; a wider circle added later leaves it so;
- just on both sides of each limit: 1,000 boxes, 10^-9 and 10^-12 of a box, the edge of a circle; a tie at the seam of
  two pieces; three circles at one instant; two images of one number; an empty launch; a particle that is never
  caught;
- numbers never drawn: fewer than, as many as and more than WORST has places; each case without a direction, and two
  at once;
- the Powerball's flight changes nothing of the main numbers; a corrected Powerball changes the draws after it and not
  its own;
- the random numbers' worked example; RULES and its saved tickets; the other experiment's file refused; the other
  folder absent;
- a results database that is behind, built from other results, or with a hole; PCF's database ahead of it;
- a run stopped after its last draw, before its checks, and while the ZIP is written: the next start finishes it, and
  does not take it for "nothing new";
- lists in another order, beginning with seed 5 alone, a value taken off and put back: the same IDs and the same
  tickets;
- every recipe that any list can ask for has an ID of its own, and its figures read back as its settings; some IDs
  written down by hand, so that none can ever become another recipe's;
- every figure on the page against direct SQL, in every order and with every limit;
- the look back at the leaders' favourites: worked out afresh from a history in which a draw and all after it are
  changed, the leaders, their picks and the ticket for that draw stay the same, also where that draw would have turned
  the order round;
- the C against the Python reference, on A's runs and on B's, as in section 10, in the cloud, on the 3900X with the
  real DLL, and on the i5 before PCF runs there; the worker scheme with the DLL, as Windows starts processes;
- B: its first run is A's TOP; 1,000 repeats are the first 1,000 of 10,000, in batches of any size; the counts against
  exact chances on the Powerball's board; the five seeds' pool is made only when all five are there.

**Step 7a, A, in four parts, each pushed when it is whole and read by the reviewer.** No engine file, no installer
file.

1. The rules, the paths and the flight in C, with the Python reference and their tests.
2. The database, one draw's work, the workers, the command, the checks.
3. The page, its text, the ZIP, the documents and the README.
4. The whole in the cloud: 200 draws of both games with one worker and two; I-1 (counting on fair histories, hits and
   points), I-2, I-3; the worlds of T-4, strong first.

**Then 7b, on his PC, invented draws,** as T-10 says it, in this order: how he compiles, talked over; the C file
built, looked at, loaded and held to the reference, on A's runs and on B's; the taste of B, a few draws of each game
with ANY, for its time, memory and heat; then A whole, with all that T-10 lists; at the end every table against the
cloud's, as section 10 says (RAT-208). It stops at the first surprise. **7c, the first real run.** What is searched is
fixed by then: the lists of section 5, TOP and WORST, the 200 test draws, and the one figure of JDG-7, which is shown
as incomplete if any part of it is missing.

**Step 8, B,** in this order, each on his GO: a sample of B's page; B's program, which flies with the routine that A
has used all along; a try on the i5, if B is to run there; its first run.

**Not built now:** B (step 8); the weekly job (7e); the change to the DB commands, until he approves it; the 154
earlier Powerball draws (I-7); everything in section 6 of the open items.

## 15. Every requirement, and where it is met

A script (`pcf_design_check.py`) holds this table to the baseline: no code is missing and none is made up.

| Requirements | Met in | How it is shown |
| :-- | :-- | :-- |
| PUR-1 PUR-2 PUR-3 PUR-4 | section 6: every section asks, finds and explains; steps 7c and 7d | the report is read by all three |
| DRW-1 DRW-2 | sections 8, 11 | test: the future changed, the forecast not |
| DRW-3 DRW-4 DRW-5 | `experiment` (the marked draws), `target`, `v_ticket.part` | `v_total` holds the 200 alone; the 154 are not made |
| DRW-6 DRW-7 | section 4, points 2 and 3; tables `run`, `draw`, `drawn`, `scoring_only` | a gap planted; the draws' fingerprint |
| BRD-1 BRD-2 BRD-3 | section 8; table `barrel` | tests of moves and edges |
| LCH-1 LCH-2 LCH-3 LCH-4 LCH-5 LCH-6 LCH-7 LCH-8 LCH-9 | sections 8 and 9; `launch_set`, `start`, `v_start`, `v_source_move` | every average made again by SQL from its moves: the same to the 15th decimal place |
| CIR-1 CIR-2 CIR-3 WGT-1 WGT-2 WGT-3 | section 8; `field`, `number_before`, `v_circle` | tests; a number never drawn |
| FLT-1 FLT-2 FLT-3 FLT-4 FLT-5 FLT-6 FLT-7 | section 10; `path_box`, `flight`, `v_launch`, `v_met` | the eight corrections, each with its fault |
| PBL-1 PBL-2 PBL-3 PBL-4 PBL-5 PBL-6 PBL-7 | sections 8 to 10: a second board; `tkt_powerball`, `scr_extra` | tests; in B exact chances |
| SED-1 SED-2 SED-3 SED-4 SED-5 SED-6 | section 9; `seed`, `exp_seeds`; FRESH has files of its own | the worked example; B's first run |
| RNK-1 RNK-2 RNK-3 RNK-4 RNK-5 RNK-6 | section 9 (ties); `capture_count`, `v_count`, `v_edge`, `example_ticket`; `exp_repeats` | the check `ranks`: every ticket against its counts |
| GRD-1 GRD-2 GRD-3 GRD-4 | section 5; `asked`, `recipe` with its kinds | a list made longer in the trial |
| SNG-1 SNG-2 SNG-3 SNG-4 SNG-5 SNG-6 | section 10, one run; `ticket`; the page's section 2 | TOP the same without WORST |
| EVD-1 EVD-2 EVD-3 EVD-5 EVD-8 EVD-9 | section 11; `v_start`, `v_source_move`, `v_flight`, `v_launch`, `v_met` | replays in order, two circles swapped |
| EVD-4 EVD-7 | `experiment`, `run`, `made`, `v_ticket.result_then` and `made_at` | a recipe added later says ALREADY THERE |
| EVD-11 | `recipe`, `v_recipe`; `pcf_rules.py` makes the ID (section 11) | every ID read back as its settings; some held by hand |
| EVD-6 EVD-10 | `ticket`, `score`, `chance_bin`, `capture_count`, `flight_tally` | the checks `bins` and `counts` |
| DBS-1 DBS-2 DBS-3 | sections 1, 7 and 11 | names, marks and refusals tested |
| DBS-4 | section 13: one draw, one transaction | stopped in the middle |
| DBS-5 | `PCF_DATABASE.md`, made from the definition | the program fails if a field has no words |
| DBS-6 | section 7, the small change to the DB part; on the disk alone, difference 11 | its own approval; tried at 7b |
| LIF-1 LIF-2 LIF-3 LIF-4 LIF-5 | section 11, the table of changes | section 2, decided today; tests of each row |
| REP-1 REP-2 REP-3 REP-4 REP-5 REP-6 REP-7 REP-8 REP-9 | the page's sections 3, 4 and 5; section 6 here; the limits in `PCF_LISTS.ini` | figures against SQL |
| REP-10 REP-11 REP-12 REP-13 REP-14 REP-15 REP-16 | the page's sections 1 to 7; `v_ticket`, `v_total`, `prize`; section 6 here | figures against SQL |
| REP-17 REP-18 REP-19 REP-20 | the page as a whole; its sections 2 and 8; `v_bins` | as above |
| JDG-1 JDG-2 JDG-3 JDG-4 JDG-5 JDG-6 JDG-7 JDG-8 JDG-9 | the page's sections 1 to 5, in its "What it means"; I-1 and T-4 at 7a | the sample's formulas, already read |
| RUN-1 RUN-2 RUN-3 RUN-4 RUN-5 | sections 2 to 4 and 13 | differences 1, 2 and 9 |
| RUN-6 RUN-7 | section 14 | |

**The points of the open items:** T-1, T-2, T-17: sections 9 to 11. T-3: section 4. T-4, I-1 to I-3: section 14. T-5:
the page's section 5. T-6: section 4, one line a draw. T-7, T-8, T-9: sections 7, 1 and 11. T-10, T-13: section 14;
B's taste is now in 7b. T-11, T-12, T-14, T-15, T-16: as settled. T-18, I-4, I-9, I-10: step 8. T-19: section 11, its
corrections all in. T-20: section 6. I-5 to I-8: later, as they stand.

## 16. What was tried for this paper

All in the cloud on fair invented draws. The programs here are trials, and not the ones to be built.

| What | Where | What came out |
| :-- | :-- | :-- |
| The final tables filled for A and B | `pcf_design_trial.py`, its output beside it | A made in three runs, with a list made longer and a draw scored later, is the same as A made at once: tickets, starts, flights and bins. 116 predictions told by `v_met`, circle by circle in the order met, are what the run did, 68 of them flown before the wider circles were added. Every planted fault noticed, every refusal made |
| B on A's tables | the same | its first run is A's TOP in every case, 2,760 in each game; every ticket, the five seeds' too, is the top and the bottom of its counts by SQL |
| The worker scheme with A's work | `a_with_workers.py` | section 13 |
| B's own flying against plain Python, its batches, its memory | `b_against_python.py` | sections 10 and 13 |
| The reviewer's examples of turn 31 on v0.3 | `pcf_turn31_looked_at.py` | section 12; and his fear of boxes marked 9: no difference in the 400 runs tried, and infinity now |
| One flight routine in C for A and B | `one_routine.py`, `pcf_fly.c` | sections 3 and 10: every row the same; with one worker, A 8.4 minutes in Python and 9.1 in C, B 110 and 52 |
| All of B's work, four ways, before that | `b_whole_speed.py`, `b_whole.c` | section 3, the first two lines |
| Other numbers of repeats; batches; memory | `b_repeats.py`, `b_memory.py` | sections 3 and 13 |
| The random numbers' names | `pcf_random_example.py` | section 9 |

`a_with_workers.py`, `one_routine.py`, `pcf_fly.c`, `b_whole_speed.py`, `b_whole.c`, `b_against_python.py`,
`b_repeats.py`, `b_memory.py` and `fly_for_windows.py` lie in `../../CLAUDE_WEB_TOOLS/pcf_r062/`, the rest here. B
from seed 5 alone and the others later is the same as B at once. No trial yet had batches, one seed at a time, several
workers and the real DLL all together; that is for steps 7a and 7b. The sizes are of 9 draws (A) and 2 (B), reckoned
up to 201: A 1.28 GB for both games, B 1.07 GB.

## 17. For the reviewer

Joint turn 32 says where each point of turn 31 went, and the one that was not taken, with why. What is asked now:

1. Does anything that v0.4 took up lie otherwise than you meant it?
2. Is section 2 now complete?
3. The 14 checks: what would still pass them and be wrong, that they could see?
4. What is here that need not be? He wants it simple.
