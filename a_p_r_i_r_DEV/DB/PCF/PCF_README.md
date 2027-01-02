# PCF, probabilistic capture fields (R-062): how to use it

Seven particles fly over a board of the numbers until circles round the numbers catch them. Where they start, and
which way they fly, comes from earlier draws. The seven numbers caught first are a ticket, TOP; the seven left at the
very end are another, WORST. **The question: do such tickets get more numbers right than blind luck? We expect not.**

What PCF is, rule by rule: `exchange/PCF/PCF_BASELINE.md`. How it is built: `exchange/PCF/DESIGN/PCF_DESIGN.md`. Every
table and column of its databases: `PCF_DATABASE.md`, beside this file.

There are two experiments. **A (R-062A)** makes one prediction from each recipe, a recipe being one full set of
choices with its seed. This is the one you can run. **B (R-062B)**, which adds up 10,000 flights of each, comes later.

## Running A

From the tree's `DB\PCF` folder:

| Command | What it does |
| :-- | :-- |
| `PCF_A.bat REAL` | Sees for itself what is missing: the first time everything, later the new draws alone. Scores the tickets whose draws are known, makes the tickets for the next draw, checks its own work, makes the report |
| `PCF_A.bat REPORT` | The report again, from the newest real database of each game. Or from the database that you name after it, by its whole path |
| `PCF_A.bat INVENTED 6202` | The same as REAL on invented fair draws, which are pure chance. Any other number is another history |
| `PCF_A.bat FRESH` | The real draws with one fresh seed, which nobody could know beforehand. Each start makes a new one |

It asks nothing. When nothing is new, it says so and ends.

**First:** the draws come from each game's results database, so when new results are in, run `DB_BUILD.bat BOTH` in
the `DB` folder. If you forget, PCF stops and says so. And `ENVIRONMENT.ini` must name the folder for experiments: the
line `experiment_db_root = `.

**Stopping it:** press Ctrl+C. Every draw that was finished stays, and the same command goes on from there. A start
that was stopped, for whatever reason, is finished by the next one: also a FRESH one, which is then gone on with, and
no new one is begun.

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
what the screen said. In Windows 11 a ZIP opens like a folder.

**A database** is gone on with at every run. It is never changed back and nothing in it is removed. If a draw that it
has used is corrected later, or if the rules change, PCF leaves it as it is and begins a new one beside it, and says
so; then the older one can go whenever you like. Everything can be made again from the draws. Keep the files' names:
PCF finds them by name, and looks inside whether the name is true.

## Changing what it makes

`PCF_LISTS.ini`, in any text editor. The next start reads it.

- **Take a value off a list:** what was made with it stays and is still reported; nothing new is made with it.
- **Put it back,** or add one (`RADIUS_SHARE` takes any whole percentage from 1 to 100): what is missing is made, for
  the old draws too. Such tickets say that the result was there already, and the report marks a value that came later
  with a star.
- **One game alone:** `GAME = POWERBALL`. That is also how to finish only one of the two after a stop.
- **The `[REPORT]` part** is how many rows the page shows when it opens. `PCF_A.bat REPORT` is enough to see a change;
  on the page itself you can choose others.
- To run on other draws than the 200 test draws is not a matter of the lists: they are fixed.

## Reading the report

Every section begins in the same way: what we did, what we found, what it means. You can stop there. The tables below
are for looking further, in any order you like: by hits, by points, by wins in a division, by how far from luck; TOP,
WORST or both; the 200 test draws, the last 100, the draws since, or any run of draws.

Two things to remember. The first of thousands of entries always looks good: section 4 says how many as good luck
gives among so many. And the 200 draws are the same 200 for every recipe, so a thousand recipes that agree are no more
evidence than one.

## Asking the databases yourself

Any program that opens SQLite files will do. Close it before you start PCF again, since PCF holds its databases while
it runs. In the folder `SQL` are questions to begin with:

| File | What it asks |
| :-- | :-- |
| `01_one_prediction_told.sql` | one prediction from launch to capture, circle by circle |
| `02_rankings.sql` | the page's rankings, whole |
| `03_tickets_of_one_entry.sql` | the numbers of every ticket of one recipe, with what each got right |

Make your own questions in a copy, and your own tables in a database of your own: a new PCF database begins without
them.

## When it stops

It says what happened, where, why and what to do, in plain words, and changes nothing. If it says that **the work does
not fit together,** one of its own checks found something: tell Claude before you start it again.
