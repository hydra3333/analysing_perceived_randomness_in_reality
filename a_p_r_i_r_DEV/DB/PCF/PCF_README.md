# PCF, probabilistic capture fields (R-062): how to use it

Seven particles fly over a board of the numbers until circles round the numbers catch them. Where they start, and
which way they fly, comes from earlier draws; only the recipes with ANY fly any way at all, by pure chance, and the
others are compared with them. The seven numbers caught first are a ticket, TOP; the seven left at the very end are
another, WORST. **The question: do such tickets get more numbers right than blind luck? We expect not.**

What PCF is, rule by rule: `exchange/PCF/PCF_BASELINE.md`. How it is built: `exchange/PCF/DESIGN/PCF_DESIGN.md`. Every
table and column of its databases: `PCF_DATABASE.md`, beside this file.

There are two experiments. **A (R-062A)** makes one prediction from each recipe, a recipe being one full set of
choices with its seed. This is the one you can run. **B (R-062B)** makes the whole prediction of each recipe over and
over, 10,000 times unless you say otherwise, and counts how often each number is caught; it comes later.

## Running A

From the tree's `DB\PCF` folder:

| Command | What it does |
| :-- | :-- |
| `PCF_A.bat REAL` | Sees for itself what is missing: the first time everything, later the new draws alone. Scores the tickets whose draws are known, makes the tickets for the next draw, checks its own work, makes the report |
| `PCF_A.bat REPORT` | The report again, from the newest real database of each game. Or from the database that you name after it, by its whole path: of that one it looks only whether it is A's and finished. Nothing is scored or checked again: a database counts as finished only once its checks were sound |
| `PCF_A.bat INVENTED 6202` | The same as REAL on invented fair draws, which are pure chance. Any other number is another history |
| `PCF_A.bat FRESH` | The real draws with one fresh seed, which nobody could know beforehand. Each start makes a new seed, and a database for it, unless the last one was stopped before it was finished: then that one is gone on with |

It asks nothing. When nothing is new, it says so and ends.

**First:** the draws come from each game's results database, so when new results are in, run `DB_BUILD.bat BOTH` in
the `DB` folder. If you forget, PCF stops and says so. And `ENVIRONMENT.ini` must name the folder for experiments: the
line `experiment_db_root = `.

**Stopping it:** press Ctrl+C. Every draw that was finished stays, and the same command goes on from there. A start
that was stopped, for whatever reason, is finished by the next one. FRESH goes by each game: one that was not finished
is gone on with, and one that was gets a new seed.

**How long it takes** with one worker, in the cloud: the first run about 10 minutes, a new draw in both games a
quarter of a minute, and the report of both about half a minute. It uses as many workers as `ENVIRONMENT.ini` allows.

## Where everything is

Nothing is written in the tree, and no backup of the tree holds it. In the folder for experiments:

```
R_062_PCF\R062A\            R062A_SINGLE_POWERBALL_<stamp>.sqlite   about 0.7 GB after the first run
                            R062A_SINGLE_OZLOTTO_<stamp>.sqlite     about 0.7 GB
R_062_PCF\R062A\REPORTS\    one ZIP for each run
R_062_PCF\R062A\INVENTED\   the same for invented draws
```

**A report** is one ZIP with three files: the page (`.html`: open it in your browser), the same in short as text, and
what the screen said until the ZIP was made. In Windows 11 a ZIP opens like a folder.

**A database** is gone on with at every run, and no ticket in it is ever changed or removed. If a draw that shaped its
forecasts is corrected later, or if the rules change, PCF leaves it as it is and begins a new one beside it, and says
so. If only a supplementary of Oz Lotto is corrected, which shapes no forecast, the scores of that draw are made again in
the same database. Keep the files' names: PCF finds them by name, and looks inside whether the name is true.

**Which ones can go?** An older one, once a newer one has taken its place, if you have no more use for what it showed:
all of it can be made again from the draws as they were then. Not so a FRESH one: nobody can make its seed again, so keep
the file if the tickets of that seed matter to you.

## A recipe's ID

Every recipe has a number of its own, eight figures long, which say its settings. So it is the same in both games, in A
and in B and in every database, and it never changes. The page shows it wherever it shows a recipe, and its section 6
has a box to type one in. In the database, `v_recipe` has a row for each: the ID, every setting with its value, and the
same in plain English. `WHERE recipe = 11140601` finds a recipe in every view that has recipes.

| Figure | Setting | What it says |
| :-- | :-- | :-- |
| 1st | `STARTING_NUMBERS_TYPE` | 1 LAST_DRAW, 2 MOST_DRAWN, 3 LEAST_DRAWN |
| 2nd | `PRIOR_HISTORY_LENGTH_CONSIDERED` | 0 NOT_USED (ANY from LAST_DRAW), 1 RECENT, 2 ALL |
| 3rd | `INITIAL_VECTOR_TYPE` | 1 EXIT_PLACE_AVERAGE, 2 EXIT_PLACE_AVERAGE_REVERSED, 3 SAME_NUMBER_AVERAGE, 4 ANY |
| 4th | `CIRCLE` | 1 small unweighted, 2 small weighted, 3 large unweighted, 4 large weighted |
| 5th to 7th | `RADIUS_SHARE` | 001 to 100, in % |
| 8th | `SEED` | 1 to 5 the agreed seeds; 9 a fresh one; 0 in B, the five added up |

So **11140601** is LAST_DRAW, RECENT, EXIT_PLACE_AVERAGE, large_radius_weighted, 60%, seed 1. 90000001 is the last draw
again and 90000002 the numbers drawn most and least. **A prediction's number** is its draw and then the ID: 159711140601
is that recipe at draw 1597. Every FRESH database has a seed of its own, so an ID that ends in 9 is that recipe with
that database's seed.

## Changing what it makes

`PCF_LISTS.ini`, in any text editor. The next start reads it. Each line in it has its meaning beside it, and what it can
be set to. It has three parts: `[A_SINGLE_PREDICTION]` for A's lists, `[REPORT]` and `[DIAGNOSTICS]`; B will get one of
its own.

- **Take a value off a list:** what was made with it stays and is still reported; nothing new is made with it.
- **Put it back,** or add one (`RADIUS_SHARE` takes any whole percentage from 1 to 100): what is missing is made, for
  the old draws too. Such tickets say that the result was there already, and the report marks a value that came later
  with a star.
- **One game alone:** `GAME = POWERBALL`. That is also how to finish only one of the two after a stop.
- **RECENT means two things,** one for each job of `PRIOR_HISTORY_LENGTH_CONSIDERED`: the numbers drawn most and least
  are counted over the last 25 draws; and in the average of the earlier moves each move counts for half after three
  more. ALL takes every draw and every move alike.
- **The `[REPORT]` part** is how many rows the page shows when it opens, and how many leaders section 7 counts, in the
  text too. `PCF_A.bat REPORT` is enough to see a change; on the page itself you can choose others.
- **The `[DIAGNOSTICS]` part** has `CHECK_MEMORY`. While it is TRUE, each start says at its end how much memory the
  program and each worker used: at first, at the last, and the most that was seen. It changes nothing else. A high
  figure alone is no fault; one that goes on growing from draw to draw may be.
- To run on other draws than the 200 test draws is not a matter of the lists: they are fixed.

## Reading the report

Every section begins in the same way: what we did, what we found, what it means. You can stop there. The tables below
are for looking further, in any order you like: by hits, by points, by wins in a division, by how far from luck; TOP,
WORST or both; the 200 test draws, the last 100, the draws since, or any run of draws.

Three things to remember. The first of thousands of entries always looks good: section 4 says how many as good luck
gives among so many. The 200 draws are the same 200 for every recipe, so a thousand recipes that agree are no more
evidence than one; and by luck many of them can look unusual at once. And the figure that was named beforehand, in
section 1, puts 540 recipes together: a gain that only one kind of them has may hardly show in it.

**What would a pattern look like?** We put one into invented draws and ran the whole on them, 200 test draws of each
game. Each number of a draw came with chance 1 in 5 from the pattern, and else from anywhere:

- **The next number lies along the average move from the last one of its exit place.** The recipes that look for that,
  LAST_DRAW with RECENT and EXIT_PLACE_AVERAGE, filled the first places with up to 428 hits in Powerball and 356 in Oz
  Lotto, where luck averages 280 and 209. In section 5 that direction beat its own reverse and ANY by more than three
  usual spreads. Weighted circles made no difference.
- **The number drawn most often so far comes again.** TOP with weighted circles was on average some 90 hits ahead of
  luck, and with unweighted ones no more than ordinary. In Powerball one direction beat ANY too, though direction meant
  nothing in that world: it led to where the often-drawn numbers lay. So look at the circles first.

These were strong patterns, one history of each, and say nothing about how often a weak one would be seen.

## Asking the databases yourself

Any program that opens SQLite files will do. Close it before you start PCF again, since PCF holds its databases while
it runs. In the folder `SQL` are questions to begin with:

| File | What it asks |
| :-- | :-- |
| `01_one_prediction_told.sql` | one prediction from launch to capture, circle by circle |
| `02_rankings.sql` | the page's rankings, whole |
| `03_one_recipe_by_its_id.sql` | one recipe by its ID: what it is, how it did, and the numbers of every ticket, with what each got right |

Make your own questions in a copy, and your own tables in a database of your own: a new PCF database begins without
them.

## When it stops

It says what happened, where, why and what to do, in plain words. The draws that were finished stay, and nothing is left
half written. If it says that **the work does not fit together,** one of its own checks found something: tell Claude
before you start it again.
