# AV: average vectors in the movies

A study, not a ranking method. **The question: do the positions and movements seen in the movie say anything about the
next draw?** Each number's last 1 to 5 arrows are averaged and carried one draw on, in every matrix, by every pairing,
with two rules for the edges: 500 combinations for Powerball, 600 for Oz Lotto. Everything it does and why:
`exchange/Claude_Average_Vectors_And_Movies_Proposal_v0_5_20261227.md` (approved 27 December 2026, decision log entry
1519).

**The first run on real draws was made on 28 December 2026: not beyond luck, in either game** (entry 1534). Any later
one describes.

## To run it

From the tree's `DB\AV` folder:

```
AV_RUN.bat INVENTED
AV_RUN.bat REAL
```

| Words | What they do |
|---|---|
| `INVENTED`, with a number from 1 to 9999 if you like | runs it on one invented fair history of each game: pure chance, to see how it looks |
| `REAL` | runs it on the drawn history, read from the results database of each game that goes furthest, which it does not change |
| `--game POWERBALL` or `OZLOTTO` | one game alone. The answer then says PENDING, because its rule is for the two together |
| `--if-needed` | with `REAL`: runs only if the `DB` folder has no finished report of the same draws, both games, that holds as much. By hand, leave it out to run again |
| `--worst assignment`, `density` or `off` | which rule of WORST is shown first (`assignment`, that is by cost, if you say nothing), or none |

- **You can run it whenever you like, and `Run_Research.bat` has `REAL` run after a clean job, if it is needed** (your
  word of 28 December 2026): when there is a new draw, when the last run did not get as far as its report, or when a
  report now holds more than the last one did. It goes by the finished reports in `DB`, so an old study database you
  have deleted stays deleted; a report you delete or move away is made again. You can put words before a report's
  name, `20261228-` for example, if you do the same to its `.html` and its `.txt`. `REAL` takes every draw there is:
  from 1144 (Powerball) and 1474 (Oz Lotto) to the last one in the results database of each game that goes furthest.
- **Before `REAL`, run `DB_BUILD.bat BOTH`, in the `DB` folder;** `AV_RUN.bat` is in `DB\AV`. Each game's database
  must be built from exactly the results your tree accepts now: the same last draw and the same fingerprint. If it is
  behind them, ahead of them, or was built before something in them was put right, or if they cannot be read, `REAL`
  makes nothing for either game and says what to do. Use it as it was built: a drawn number changed in it by hand
  would not be noticed.
- **Only the first real run of both games answers the main question.** Later runs are laid beside luck in the same
  way, but they describe and are no new test: nearly all their draws are the same. The report says this under its
  answer every time; it cannot know which run it is. Running the same draws again gives the same figures, and is no
  second look.
- **What luck gives is worked out for every last draw from 1597 to 1701 and from 1714 to 1818,** about two years. Past
  that it says so and stops, until the files by length are made longer.
- **It takes one to two minutes** (measured in the cloud, both games: 53 to 103 seconds, as busy as it was). Each run
  shows its own times, part by part: pairing, settling, WORST by each rule and the rest. Work that two parts share is
  counted once.
- **Each run makes a NEW database for each game** in the `DB` folder, `AV_POWERBALL_d1597_<date>_<time>.sqlite` or
  `AV_POWERBALL_INVENTED_1_<date>_<time>.sqlite`: about 150 MB for both games. They go into every backup of the tree
  while they are there, unless you leave them out (the manual, section 7). Delete the ones you no longer want.
- **The report** is made in the `DB` folder, to open in a browser, and the same in short as `.txt`.
  `AV_REPORT_INVENTED.html` is made afresh each time. **A `REAL` report has a name of its own**, with its last draws and
  its stamp: `AV_REPORT_REAL_POWERBALL_d1597_OZLOTTO_d1714_<date>_<time>.html`. A new run gets a name
  of its own, so the first one stays as it was. Neither kind goes into Git. The page holds the draws; the text does
  not, but a seven it gives for the next draw can be the last draw's own, repeated.
- **Its part 11 ranks every combination's TOP and WORSTs together,** by points and by hits, and under that gives the
  seven of each for the next draw, which is not drawn yet. The text has the first 100 of both in its parts 9 and 10.
  That describes, and raises no claim.
- **Nothing is written into `DB\AV` itself.** This folder is installed with the database software and is part of its
  approval, so anything left here would look like changed software.

## To ask it questions

Open one with the commands you know, by its file's name:

```
DB_QUERY.bat AV_POWERBALL_d1597_<date>_<time>.sqlite my_query.sql
DB_OPEN.bat AV_POWERBALL_d1597_<date>_<time>.sqlite
```

- Every table, view and column is explained inside: `SELECT * FROM dictionary WHERE dic_object = 'v_landing';`
- The views to open first: `v_final` (every combination at the end, with its divisions), `v_landing` and `v_trail` (one
  forecast, position by position, and its paths), `v_arrow` and `v_average_arrow` (how far, which way, and how it
  turned), `v_scoreboard`, `v_follower`, `v_top_and_worst`, `v_where`, `v_ranking` (TOP and WORST
  ranked together, with the divisions of each and its seven for the next draw).
- Divisions are written as in the workbook, Division 1 first: `8x42 9x101` is Division 8 at 42 draws and Division 9 at
  101. A draw counts once, at the highest division it reached.
- Columns and rows of the matrix are counted from 0 in the database, and from 1 on the report's page.
- SQLite's own mathematics (`sqrt`, `degrees`, `atan2`, `ln`, `exp`, `power` and the rest) can be used in your queries
  and views: seen on the 3900X in the tree's Python and in the shell. In SQLite `log(x)` is base 10; `ln(x)` is the
  natural one.
- The final rankings in the very order of the report, ties and all:
  `SELECT * FROM v_ranking ORDER BY points DESC, hits DESC, cmb_id, instr('TOP COST DENSITY', selection) LIMIT 100;`
  By hits: put `hits DESC` first.
- Total scores from `forecast` or `v_final`, never from `landing`, which has seven rows for each forecast.
- Your own tables and views in it are kept. `--memory`, `--save` and `DB_SAVE.bat` are refused for these databases: to
  keep a copy, copy the file.

## What is here

| File | What it is |
|---|---|
| `av_rules.py` | the calculation: from the draws to the seven forecast, and WORST |
| `av_walk.py`, `av_games.py` | every combination at every draw, the scores, the two followers; the games' ranges and points |
| `av_invented.py` | invented fair histories, each made again exactly from its number |
| `chance_POWERBALL.csv`, `chance_OZLOTTO.csv` | what 9,999 invented fair histories gave (WORST: the first 999): what every result is laid beside. No real draw is in them |
| `chance_POWERBALL_by_length.csv`, `chance_OZLOTTO_by_length.csv` | the same histories gone on with for 104 more draws: how many had each total after each last draw, so that a run is laid beside luck over just as many draws as it has |
| `av_chance.py` | reads those files, and no others: each is held to its agreed SHA-256; works out the chances |
| `av_definition.sql`, `av_checks.sql`, `av_database.py` | the database, the checks every one must pass, and the program that makes it |
| `av_report.py`, `av_page.txt` | the report |
| `av_run.py`, `AV_RUN.bat` | the command |

The chance files were made in the cloud by a second program, written apart from this one. The two were compared number
by number on 40 whole invented histories, 7.3 million forecasts, with no difference
(`exchange/CLAUDE_WEB_TOOLS/av_step_1`). An INVENTED run checks on your own PC that its history's totals are the ones
in the chance file, and says so.
