# Working in the results databases: the guide

Each game can have a results database: one SQLite file, in this `DB` folder, that holds everything the tree has stored
about that game (the draws, the methods, every forecast, ticket and score, the ranking reports and the OV-1 series) in
tables you can question with SQL. You build it, you work in it, and what you make in it is yours.

A database is a copy made for reading and exploring. The tree's own files stay the authority. What you find in a
database is exploration and counts as suggestive only: the project's results come from its reviewed programs.

**The other documents in this folder**

- `DB_FIELD_REPORT_POWERBALL.md`, `DB_FIELD_REPORT_OZLOTTO.md`: every table, view and field, and what each means.
- `DB_DIAGRAMS_POWERBALL.md`, `DB_DIAGRAMS_OZLOTTO.md`: how the tables join, drawn and listed. **To see the drawings,**
  open the file on github.com (the repository's folder `a_p_r_i_r_DEV/DB`); each drawing has buttons to enlarge and move
  it. In a text editor you see the text they are drawn from, and the lists.
- `examples\`: twelve worked examples, to copy and change.

**What is in this guide**

1. The first ten minutes
2. The six commands, and how to name a database
3. What an opening tells you
4. What a database holds, and what it does not
5. Your own work: making it, saving it, carrying it to a newer build
6. Working in memory
7. Backups, disk space, and keeping a database whole
8. Fields that are easy to misread
9. Questions "as at draw D"
10. SQLite beside Access, SQL Server and Oracle
11. Your own Python scripts
12. The SQLite shell, sqldiff, and other programs
13. Sending your own files to the other trees: your list
14. Updating the two SQLite programs (DEV)
15. When something goes wrong
16. For whoever changes the database software (DEV)

## 1. The first ten minutes

Open a command window in the tree's `DB` folder. Nothing needs to be activated first.

```text
DB_BUILD.bat BOTH
DB_QUERY.bat POWERBALL examples\01_missing_history.sql
DB_PYTHON.bat examples\10_one_row_of_everything.py POWERBALL
DB_OPEN.bat POWERBALL
```

- The first line builds a new database of each game. It takes the tree's lock, so no research job can run meanwhile;
  it changes nothing else outside `DB`. In December 2026, on the PC 3900X with 106 variants, Powerball took about 5
  minutes and Oz Lotto about 2. The screen names each stage as it starts and ends.
- The second runs a worked example and prints its answer. The third prints one row of every table and view.
- The fourth starts the SQLite shell on the database. Type SQL ending in `;`, `.tables` for the names, `.quit` to
  leave.

Then copy an example into `DB` under a name of your own, change it, and run your copy.

## 2. The six commands, and how to name a database

| Command | What it does |
|---|---|
| `DB_BUILD.bat POWERBALL \| OZLOTTO \| BOTH` | builds a new database from this tree's stored science. `--if-needed` after it passes over a game whose newest database still matches the tree in all five comparisons; `Run_Research.bat` has it done so after a clean job |
| `DB_BUILD_AND_RUN_AV.bat [--if-needed]` | `DB_BUILD.bat BOTH`, then the study AV on the real draws (`AV\AV_RUN.bat REAL`). With `--if-needed` each only where something is new, as `Run_Research.bat` calls it |
| `DB_QUERY.bat <database> my_query.sql [options]` | runs a file of your SQL, and prints or saves the answer |
| `DB_SAVE.bat <database> <what> [<file to write>]` | backs up the schema, a table, everything, or your work alone |
| `DB_OPEN.bat <database>` | starts the SQLite shell on it |
| `DB_PYTHON.bat my_script.py [its words]` | runs a Python script of yours with this tree's Python |
| `DB_MOVIE.bat` | makes `DB_MOVIE.html`, the page that plays the draws as movies |

**`<database>`** is a file's name or path, or a game's name. **A game's name means the latest database of that game**
among the files directly in this folder that still have the name a build or a save gave them,
`DB_POWERBALL_d1596_20261224_101500123.sqlite` (the game, the last draw it holds, the PC's date and time). "Latest" is
by the time in the name and nothing else. If an older file holds a later draw, one line says so. Renamed files, and
files in subfolders, are reached by their own names only.

**Keep every database's name ending in `.sqlite`,** when you name a copy yourself or rename one too. Git, a release
and an install know a database by that ending and by nothing else. A real database called `copy.db` would be committed
with your other files; in a folder your list names, it would also be sent, and would replace the file of that name in
the other trees. No command stops you giving another ending.

**Name the file itself for any work that deletes or changes things.** After your work has been carried to a newer
build, both files hold your tables, and `DELETE FROM my_notes` meant for one can succeed on the other. Each command
says which file it is using before it does anything; a game's name is for looking.

### DB_BUILD.bat

- Every build makes a new file. **No build ever overwrites, changes or removes a database:** your research in an
  earlier one stays where it is, and you delete old ones yourself when you no longer want them.
- Beside the database it writes a report with the same name ending `.build_report.txt`: what was loaded, what was left
  out and why, the times, the checks and the row counts. The same words are printed.
- **It shows its times:** the date and time it started and ended and the time elapsed, for the whole command, for each
  game and for each of the eight stages of a game; and every twenty seconds or so, in the long loops and check
  queries, how far it has come. Elapsed time is `ddd hh:mm:ss.mmm`: `000 00:07:11.412` is seven minutes and 11.412
  seconds.
- A variant that has too few earlier draws for its first forecast yet is in the database with no forecasts, and the
  report says which draw its first is due for.
- A build that fails makes no database and leaves `DB_<GAME>_FAILED_<time>.build_report.txt`, saying what was found
  and what to do. With `BOTH`, each game stands alone.
- One ranking CSV that is missing, out of date or found faulty does not fail a build. It is left out, and the report
  says so near its top; the science does not depend on it. A draw whose reports are still pending has none of its
  three loaded. What does stop a build is software that does not fit the tree's reporting part, or a fault the checks
  did not foresee.
- **When every database asked for was built, it then runs `DB_MOVIE.bat`,** so that the page of movies goes through the
  same draws. If that page cannot be made, the last lines on the screen say so, and the build is no less sound for it.
- It ends with 0 (all built), 2 (refused before any work) or 3 (a game was not built).

### DB_QUERY.bat

```text
DB_QUERY.bat <database> my_query.sql [--readonly] [--csv out.csv] [--memory [--save | --save-as new.sqlite]]
```

- **The file is run whole or not at all.** If a statement fails, or a row would refer to a parent that is not there,
  or a view the file makes does not work, nothing of the file is kept and the database is as it was.
- So the file may not begin or end transactions, `ATTACH` another database or `VACUUM`. Do those in the shell or in a
  script.
- `--csv out.csv` saves the answer instead of printing it. The file must then have exactly one statement that returns
  rows. Text is quoted, numbers are not, and a missing value is an empty field. It replaces an earlier `.csv` file of
  that name, and no other kind of file.
- `--readonly` refuses anything that would change the database. Use it for SQL you did not write, **after reading
  it.** It is not a sandbox, and it covers this command only, not the shell and not a Python script.
- `--memory` is in part 6.
- **It shows its times,** on the screen only and never in a CSV: when the run started and ended, the time elapsed, and
  the time of each statement, its answer printed or saved among it. Every statement is shown, so loading your saved
  work shows a line for each row. One that failed, or that you stopped, says NOT FINISHED and how long it had run.
- **It ends with a code. 4 is the one to stop at:**

| Code | What it means | Run it again? |
|---|---|---|
| 0 | done | |
| 2 | refused; nothing was run | yes, once put right |
| 3 | a fault; nothing of the file was kept | yes, once put right |
| 4 | the file WAS run whole and something after it failed, or that cannot be told | **look first** |

**After a 4, read the screen, then look at three things before you run anything again:** the database you named; any
new copy that was to be made; and the CSV. The saving of the database and the delivery of the CSV are two things: one
can have succeeded and the other not. Running a file of `INSERT`s again could put its rows in twice. If only the CSV's
name failed, the answer is whole in the file the screen names: give it its name by hand.

### DB_SAVE.bat

| What | What you get | Name, if you give none |
|---|---|---|
| `SCHEMA` | an `.sql` file that makes the same empty database | `SCHEMA_<game>_d<draw>_<time>.sql` |
| `TABLE <name>` | the rows of one table or view as a CSV with headings | `TABLE_<name>_<game>_d<draw>_<time>.csv` |
| `ALL` | the whole database as a second file, sound even while it is in use | a new `DB_...` name |
| `MINE` | your own work alone, as an `.sql` file (part 5) | `MY_WORK_<game>_d<draw>_<time>.sql` |

It shows when it started and ended and the time elapsed. No file is ever written over. An `ALL` copy with a new
`DB_...` name is then the latest of its game.

### DB_OPEN.bat and DB_PYTHON.bat

Parts 12 and 11.

### DB_MOVIE.bat

It makes one page, `DB_MOVIE.html`, in this folder. Open it in any browser and choose the game at its top: the main
numbers of every draw play as a movie of blobs, in eight layouts at once, five, or any one.

- It takes no words. It reads the latest database of each game (by the time in its name) and changes none; a game that
  has no database here is left out, and the screen says so.
- **The page always has the same name and is made afresh each time,** after a build or whenever you run this. Your notes
  are not in the page: the browser keeps them, for each game, and a button saves them to a file. A new page takes the
  old one's place only when it is whole.
- Where several pairings are equally good, the lowest number takes the lowest partner, as in the study AV, so that the
  movements you see are the ones it counts.
- It is for this PC. Git does not keep it and no release carries it: each tree makes its own.
- It can also play invented draws, pure chance, to compare. What you see is for looking, and is suggestive only.
- It ends with 0 (made) or 2 (not made; the page made before is as it was).

### The study AV (average vectors): the folder `AV`

`AV\AV_RUN.bat` runs a study of the movie's movements and makes databases of its own, `AV_POWERBALL_...sqlite` and
`AV_OZLOTTO_...sqlite`, beside the results databases. `AV\AV_README.md` says how. They are another kind of database:

- Open one by its FILE'S name with `DB_QUERY.bat`, `DB_OPEN.bat` or `db_session.connect`. A game's name never means one.
  The opening says that it is the study's, and whether its draws are real or invented.
- Your SQL, tables and views work in them as in any other. `--memory`, `--save`, `--save-as` and `DB_SAVE.bat` are
  refused before anything is run, because those copies are named and checked as results databases. To keep a copy, copy
  the file.

## 3. What an opening tells you

Every command that opens a database first prints lines like these:

```text
DB_POWERBALL_d1596_20261224_101500123.sqlite   (the latest POWERBALL database in DB, by the stamp in its name)
  built 20261224_101500123 in DEV at E:\...\a_p_r_i_r_DEV: POWERBALL through draw 1596
  accepted results     matches
  science identity     matches
  report inventory     differs
  reporting part       matches
  database software    matches
```

The first line is the file; the second is the build that made its data. (A copy saved later has a new name and the
same build.) Then five things the build was made from are compared with the tree as it is now:

| Word | What it means |
|---|---|
| `matches` | the same as when the database was built |
| `differs` | not the same now; it does not say why |
| `not loaded` | the database never held it (there was no inventory to read) |
| `not checked` | it could not be compared: a job has the tree's lock, or a file is missing or cannot be read |

- **It warns and never stops you.** After the next draw the lines say `differs`, and the database is as usable as
  before: it holds what was so when it was built. Build a new one when you want the new draw.
- It compares the build with the tree. It says nothing about changes you have made in the file.
- **A box of asterisks below these lines** means that ranking reports are missing from the database, or incomplete in
  it, for some draws that can have them. It says for how many, and what to do: most often `Run_Reports.bat ALL --game
  <GAME>` in the tree's own folder, then `DB_BUILD.bat <GAME>`; if the reports have been made since the database was
  built, only the build. `DB_BUILD.bat` shows the box at its very end too. With every report loaded there is no box.
- **The box goes by what the build recorded** in `report_endpoint` and `report_coverage`. It does not look at the
  tree's reports of today, and if you change or delete rows of those two tables it no longer tells you what was so.

## 4. What a database holds, and what it does not

**It holds, for one game:** its definition and its fair chances; every accepted draw, and the draw to come (the last
draw plus one, with no numbers); the active method variants; every forecast with the score of every number, both
tickets, and what each ticket did; the ranking reports kept in the tree, as reported through each draw; and both OV-1
series.

**A ticket is a prediction, never the drawn numbers.** A variant's forecast ranks every number; its TOP ticket (its
TOP prediction) is the numbers it ranks highest, and its WORST ticket (its WORST prediction) those it ranks lowest.
Each has the shape of one entry in the game: seven mains and a Powerball, or Oz Lotto's seven. No purchase is
recorded or implied.

**Your words, and the database's** (the names follow the reports and the engine; the dictionary gives yours beside
them):

| Your words | In the database |
|---|---|
| a draw record, drawn or yet to be drawn | `draw`; `drw_has_drawn_results` is 0 for the draw to come |
| the official as-drawn draw results | `drawn_number`; one row a draw in `v_draw_wide` |
| a per-method variant | `variant`; its key is `var_identity`, family/variant |
| a variant's prediction for a draw | `forecast`: one row, FORECAST, or NO_FORECAST where it made none |
| predicted numbers; a TOP or a WORST prediction | `ticket_number`: a ticket's numbers, a row for each |
| (no word of yours yet) the score and place it gave every number | `forecast_number` |
| how a prediction did | `scoring` and `ticket_result`: its matches and its division |
| holes | `v_target_coverage`: every variant at every draw, and what is there |
| "as at" a draw | a report "through" a draw: `trk_drw_number`, `mth_drw_number`, `report_endpoint` |
| rankings; the "best" methods | `track_result`, `method_result`; `v_track_rank`, `v_method_rank` |

Two words of the reports that are not yours: **a track** is one variant's TOP predictions, or its WORST ones, followed
through the draws (so two tracks a variant); **a whole method** is one variant with both taken together.

**It does not hold:**

- **The other game.** Each game has its own database, and they are never pooled.
- **Retired methods.** So every comparison is among survivors. A reported rank still counts those that were in the
  report, which is why ranks can have gaps. The one place where a retired method's name can stand is an old OV-1
  cohort (`ov1_member`), kept whole.
- **Ranking reports for every draw.** Only the ones the tree has kept, current and valid, are there.
  `report_coverage` says for each draw what is loaded and, if not, why. A database without them is much smaller (in
  December 2026 a third of the size), and the science in it is whole. A tree keeps the reports of the draws it was
  asked for: after one `Run_Reports.bat ALL` it holds every draw's, and every later run keeps them all.
- **Every column of the ranking CSVs in one table.** What a file says once of itself is in `track_ranking` or
  `method_ranking`; hit rates are in `hit_rate`; a few columns are only checked (the game, the retired marks), and one
  that names omitted methods is not kept.
- **Dates.** The draw number is the only time axis. The times in it are labels.

**What a loaded report is worth.** A report is loaded if it is current by the tree's report inventory and settings,
and its counts agree with the forecasts and scores. That is not proof of where the file came from. If a reporting run
was once cut off while the CSV format was switched off, old CSVs can have been left behind, and nothing in the tree
shows it once the format is on again. If that may have happened: close any open report file; complete
`Run_Reports.bat ALL` with the CSV format on; **then build a new database.** An existing database is not changed by
new reports. This is a remedy for a doubt, not a thing to do each time.

**To see which reports a database has,** ask `report_coverage`, never the rows of the wide tables:

```sql
SELECT rcv_kind, rcv_drw_number, rcv_is_loaded, rcv_reason
FROM report_coverage
WHERE rcv_kind = 'TRACKS'
ORDER BY rcv_drw_number DESC
LIMIT 20;
```

The kinds are `TRACKS`, `METHODS` and `HIT_RATES`.

**Three ways to find your way about:**

```sql
SELECT sob_name, sob_type, sob_description FROM supplied_object ORDER BY sob_name;
```

```sql
SELECT vdc_table, vdc_field, vdc_type, vdc_meaning
FROM v_dictionary_report
WHERE vdc_meaning LIKE '%supplementary%'
ORDER BY vdc_table, vdc_position;
```

```sql
SELECT vtc_state, count(*) AS method_draws FROM v_target_coverage GROUP BY vtc_state ORDER BY method_draws DESC;
```

**Every field name begins with its table's three letters** (`tkr_division` is in `ticket_result`), so a join never
needs the table's name in front of a field (joining a table to itself still needs two aliases, as example 04 shows).
The supplied views begin `v_`.

**The two very wide tables, `track_result` and `method_result`,** have a field for every figure that the track and the
method CSVs give of a track or a method, each measure's parts included. For most questions their tall views are
easier, because there the measure is a value and not part of a field's name:

```sql
SELECT vtm_var_identity, vtm_type, vtm_Z_low, vtm_Z_high
FROM v_track_measure
WHERE vtm_mea_id = 'MR7.MAIN' AND vtm_drw_number = (SELECT max(trr_drw_number) FROM track_ranking)
ORDER BY vtm_Z_low DESC
LIMIT 10;
```

`v_track_rank` and `v_method_rank` do the same for the ranks, and `v_method_measure` for whole methods. **Some figures
are in the wide tables alone,** and no tall view gives them: a track's counts of draws and hits, its wins by division
(`trk_MR0_W1` ...), its last ten draws and MR1's bits per draw; a method's hits and MR11's wins and ties. The field
report lists them under "Only here" at the end of each wide table.

**The `measure` and `sort` tables say what each is called:**

```sql
SELECT mea_id, mea_title FROM measure ORDER BY mea_id;
```

## 5. Your own work: making it, saving it, carrying it to a newer build

You work in the database itself. Make tables, indexes, views and triggers of your own beside the supplied ones; they
can refer to the supplied tables, and SQLite then keeps the reference true.

```sql
CREATE TABLE my_watch (
    mwt_var_identity TEXT NOT NULL REFERENCES variant (var_identity),
    mwt_type TEXT NOT NULL CONSTRAINT my_watch_type_is_top_or_worst CHECK (mwt_type IN ('TOP', 'WORST')),
    mwt_why TEXT,
    PRIMARY KEY (mwt_var_identity, mwt_type)
) STRICT;

INSERT INTO my_watch (mwt_var_identity, mwt_type, mwt_why)
SELECT var_identity, 'TOP', 'the first one, to try the table' FROM variant ORDER BY var_identity LIMIT 1;

CREATE VIEW my_watch_so_far AS
SELECT mwt_var_identity, mwt_type, count(*) AS scored, sum(tkr_main_matches) AS main_hits
FROM my_watch
JOIN ticket_result ON tkr_var_identity = mwt_var_identity AND tkr_type = mwt_type
GROUP BY mwt_var_identity, mwt_type;
```

- **`STRICT`** makes SQLite hold each field to its type. Without it a number field accepts text. The supplied tables
  are all strict.
- **A name for a rule** (`CONSTRAINT ... CHECK`) is what SQLite quotes when a row breaks it. The supplied tables'
  rules have no names, and SQLite quotes the rule itself.
- **What is yours is every object the build did not make.** No naming rule and no register: the database carries the
  list of its own (`supplied_object`), and all else is yours. A name of your own beginning, such as `my_`, avoids a
  clash with a later definition.
- **You can change the supplied tables too,** and nothing stops a mistaken `UPDATE` or `DELETE`. The build's checks
  speak for the file as built. If you spoil one, take an `ALL` copy first, then save your work with `MINE`, build
  again and load it. Keep the spoiled file until you have seen your work in the new one.

**Carrying your work to a newer build: two commands, when you choose**

```text
DB_SAVE.bat DB_POWERBALL_d1596_20261224_101500123.sqlite MINE my_work.sql
DB_QUERY.bat DB_POWERBALL_d1597_20261231_093000456.sqlite my_work.sql
```

- The file holds your tables with their rows, then your indexes, views and triggers. Loading it is whole or not at
  all.
- **It does not carry** rows you added or changed in supplied tables, a change you made to a supplied table's or
  view's own definition, or the hidden row numbers (`rowid`) of a table that names no `INTEGER PRIMARY KEY`. The tool
  says so each time.
- **A carried table is history; a carried view reads the new data.** A table you filled from draws through 1596 still
  holds what it held.
- **It stops, by name,** at a name the new database already has, at a table or field a view needs and the new build
  lacks, and at a row whose parent is gone (a method since retired). Rename or edit in the `.sql` file and load it
  again.
- **`MINE` refuses, and says so,** where it cannot carry your work faithfully: a virtual table (a full-text search
  table, for one), or a reference to a field of yours that only a separate `CREATE UNIQUE INDEX` makes unique, once
  either table has rows. Make such a field `UNIQUE` in the table itself and it is carried. `ALL` always keeps the
  whole; it does not bring your work into a newer build.
- **It cannot see a supplied field that kept its name and changed its meaning.** If `bld_definition_version` in
  `build` differs between the two databases, compare the older field report (it is in Git) or `system\archive` with
  the present one.

**Keeping an answer.** Keep the `.sql` file beside its output with the first lines printed (which file, which build,
through which draw), and say in the SQL what was left out and why. Nothing is saved for you.

## 6. Working in memory

`--memory` copies the whole database into the PC's memory and works there. The file is not touched.

```text
DB_QUERY.bat POWERBALL my_query.sql --memory
DB_QUERY.bat <file> my_changes.sql --memory --save
DB_QUERY.bat <file> my_changes.sql --memory --save-as my_copy.sqlite
```

- The database may take up to 75 per cent of the PC's installed memory; a larger one is refused, and you work on the
  file instead. That check is a guard and not a promise: your queries need memory too.
- **Without `--save` or `--save-as` the changes are gone at the end,** and it says so. Work that failed in the SQL is
  never saved. A CSV that could not be given its name does not stop the save: that is one way to a code 4 (part 2).
- `--save` writes a new file, checks it, and puts it in the original's place in one step. If the original shows any
  sign of having changed since, or another program holds it, it is left alone and the work goes to a new `DB_...`
  file, named on the screen. It cannot see a program that changes the file in the last instant, so have one program at
  a time in a file.
- `--save-as` always makes a new file and never writes over one.
- If it says `NOT SAVED`, the original is as it was and the work in memory is gone with the command. If the command
  was cut off while it was saving or straight after, the work may be saved already: the screen says where to look. For
  a long session, use a script (part 11), which can catch a failed save and save somewhere else.

## 7. Backups, disk space, and keeping a database whole

- **Every database here is in every backup of the tree,** and a backup is made after every job. Each one you keep adds
  its size and some time to every backup. Delete the ones you have finished with, or leave databases out of that tree's
  backups with a list of your own (`BACKUP_EXCLUDE.ini`; the manual, section 7), but then keep a copy of any that holds
  research tables of yours; a build report can go with its database. `Run_Research.bat` builds a new one after a clean
  job wherever the newest does not match the tree in all five comparisons. While a game's report inventory is missing
  or cannot be read, that is after every job.
- **A tree's backup copies files as they are.** A database that something is writing at that moment can be copied half
  changed. **Close the shell, scripts and graphical programs that have a database open before a job or a backup is
  due.**
- **For work that matters, use `DB_SAVE.bat <database> ALL`.** It makes a whole, sound copy at any time, open or not.
- **The companion files:** while a database is being changed SQLite keeps a file beside it, the same name with
  `-journal` (or `-wal` and `-shm`) added. Never delete or separate them: if a program was cut off, SQLite needs them
  at the next opening to put the database right.
- **`ALL` holds what has been committed,** also what still lies in a companion file; not work that a program has not
  yet committed.
- **To move a database to another PC, copy the closed file.** If a companion file still lies beside it, or you are not
  sure that it is closed, make an `ALL` copy with a new `.sqlite` name and move that. It works there with that tree's
  commands; the five lines will say `differs` where the trees are not the same.
- **Git does not keep databases** whose names end in `.sqlite`, or build reports. In DEV everything else in `DB` can
  be committed, your own files too: `git add -A .` takes them all, so read `git status` before you commit. What is
  committed stays in the repository's history, where both AIs can read it.
- **An install or a copy of software never touches a database whose name ends in `.sqlite`.** It writes only the files
  the two lists name (part 13).

## 8. Fields that are easy to misread

- **A forecast's score and a ticket's result.** `fnm_forecast_score` is the method's own score of a number before the
  draw, in the method's own units; scores of different methods cannot be compared. `tkr_main_matches` and
  `tkr_division` are what the ticket then did. The reports' Z and ranks are a third thing: a track's standing against
  luck.
- **Division 0 is a result.** `tkr_division = 0` is a ticket that was scored and won nothing. A forecast with no row
  in `scoring` was not scored. "No prize" and "not scored" are never the same.
- **Frozen place and mid-rank.** `fnm_frozen_place` is a number's place as stored, ties broken once. `vfr_mid_rank`
  gives tied numbers the middle of the places they share. MR5.FROZEN uses the first and MR5 the second.
- **Drawn order is within a kind.** `dnm_drawn_order` runs 1 to 7 for the main numbers, 1 to 3 for Oz Lotto's
  supplementaries and 1 for the Powerball. It says nothing about which kind came first. It is taken as the operator's
  drawn order by the project's decision and has not been verified as the physical one.
- **A reported rank is kept as reported,** among the report's own population at that draw, retired methods included.
  Gaps are not faults, nothing is renumbered, and NULL is "unranked in that sort".
- **Which way is better.** For a track, a positive Z is more than luck gives. For a whole method, Z is positive in the
  favourable direction, which for MR5 is a LOWER rank.
- **A whole method's three figures.** `observed_a_draw` and `expected_a_draw` are in the measure's own unit: for MR5
  the mean rank of the numbers drawn, for MR10 the mean gain a draw, for MR11 TOP's hits less WORST's. `excess` is a
  total above luck and not their difference. In MR11 it counts draws and not hits: if TOP wins one draw by three hits
  and loses one by one, the mean is +1 hit and the excess is 0.
- **A track's `observed` and `expected` are totals over its scored draws,** not figures a draw; for MR8 the longest
  run, for MR17.EQ the score E. MR1's bits a draw are in `track_result` alone (`trk_MR1_bits_a_draw`).
- **A pair of ends.** Fields ending `_low` and `_high` are the two ends of what is known. Take the one that is less
  favourable to your idea. Where only a bound of a chance is known, the lower end is NULL and the upper end is that
  bound. A chance too small to write is NULL too, and its logarithm holds it: look at `log_P_...` before you call a
  chance unknown. The approximate measures (MR5, MR10, MR10.BOTTOM) have no chances at all, only a Z.
- **NULL and no row.** A NULL in a report's figure means what the CSV's `-` meant in that column, and the field report
  says what for each. **No row in `track_result` for a draw does not say that no report was loaded:** a report can be
  loaded and hold only methods retired since, whose rows are left out. `report_coverage` says which it is (part 4).
- **Three empties in `hit_rate`.** A track with no scored draw has no figures at all, not even `hit_fair_rate` (the
  event's own chance is always in `evt_fair_rate`). `hit_k_3_is_attainable = 0` means that even a success at every
  draw would not reach 3 sigma. A chance too small to write is NULL, with its logarithm beside it.
- **`fct_result_was_on_file`** is the tree's bookkeeping when the line was written. It proves neither that a result
  was used nor that it was not.
- **`trr_tests_in_scope`** counts every test of the game, the tracks' and the whole methods' together. The track CSV's
  own guide describes it as the tracks' alone; the value is stored as reported.
- **Infinity.** A sigma can be infinite, and is stored as SQLite's infinite number. `9e999` is how to write it:
  `WHERE vtm_excess_sigma_high < 9e999` leaves it out.
- **`trk_last_ten` is text,** because its leading noughts matter. The OV-1 series' exact figures are text as supplied,
  and `v_ov1_line_numeric` reads them as numbers; the text is the authority.
- **`var_established_drw_number`** is the last draw the tree held for this game when the version was first used there.
  It differs between trees, and is NULL where it is not known. `var_first_target_drw_number` is another thing: the
  first draw the method was due a line for, which may be a NO_FORECAST.
- **Supplementary numbers** are here to look at. They are kept out of forecasting, and nothing found by studying them
  feeds back into a forecast. A supplementary is not a main hit, though both come from the same numbers.

**A join that multiplies rows.** A ticket has one result, and its forecast has a row for every number of its barrels.
Join the two and each result is counted once for every number, with no complaint. Example 09 shows it, and the cure:
add up each side first, then join. Section 3 of the diagrams document says for every reference how many children a
parent can have.

## 9. Questions "as at draw D"

A question about the past is easily answered with later draws by accident. The rules:

- **To choose something for draw D + 1,** use the draws, forecasts, scores and report rows through D, and D + 1's own
  forecast if you want it. Never D + 1's result or score, a report through a later draw, or a count over the whole
  file.
- **Put the limit before the grouping.** This is right:

```sql
SELECT tkr_var_identity, tkr_type, count(*) AS scored, sum(tkr_main_matches) AS main_hits
FROM ticket_result
WHERE tkr_drw_number <= (SELECT (gam_first_drw_number + bld_last_drw_number) / 2 FROM game CROSS JOIN build)
GROUP BY tkr_var_identity, tkr_type
ORDER BY main_hits DESC
LIMIT 10;
```

- `v_track_running` and `v_track_division_running` count through each row's own draw and no later. The report tables'
  rows for draw D are the tree's own figures through D.
- **The database holds the methods in place today.** "As at D" is what today's methods had done through D, not what
  existed or was known then.
- **A rule made after seeing the outcomes stays exploratory,** however it is tested. Example 07 chooses through D and
  looks only at later draws, beside the same thing done wrongly.
- "None of them", "the inverse" and "no effect at all" are possible answers to every question here.

## 10. SQLite beside Access, SQL Server and Oracle

| | In SQLite |
|---|---|
| Joining text | <code>a &#124;&#124; b</code>, not `&` or `+` |
| The first few rows | `LIMIT 10` at the end, not `TOP 10` or `ROWNUM` |
| A value in place of NULL | `ifnull(x, 0)` or `coalesce(x, y, 0)`, not `Nz`, `ISNULL` or `NVL` |
| Choosing | `CASE WHEN ... THEN ... ELSE ... END`, or `iif(a, b, c)` |
| Yes and no | 1 and 0 |
| Dividing whole numbers | `7 / 2` is 3. Write `7.0 / 2` or `CAST(x AS REAL) / y` |
| Patterns | `LIKE` with `%` and `_`, not `*` and `?`; `LIKE` ignores case for A to Z, and `=` does not |
| Quotes | text in single quotes. **A misspelt name in double quotes can quietly be taken as text:** avoid them |
| Empty text | `''` is not NULL (in Oracle it is) |
| Types | in a `STRICT` table: `INTEGER`, `REAL`, `TEXT`, `BLOB`, `ANY`. No date and no decimal type |
| `GROUP BY` | a field that is neither grouped nor added up is allowed, and gives some row's value. The others refuse it |
| `sum` of no rows | NULL; `total` gives 0.0 |
| Changing a table | `ALTER TABLE` renames, adds or drops a field; for most else, make a new table and copy the rows |
| Insert or update | `INSERT ... ON CONFLICT (key) DO UPDATE SET ...`, not `MERGE` |
| Views | an ordinary view cannot be updated: `UPDATE` its table |
| Foreign keys | kept only where the connection switches them on: `DB_QUERY`, `DB_OPEN` and `db_session.connect` do (part 11) |
| Stored procedures, users, a server | none. A script takes the place of the first; the file is the database |

Three of them to try:

```sql
SELECT 7 / 2 AS whole_numbers, 7.0 / 2 AS with_a_decimal, 'draw ' || 1596 AS joined, iif(2 > 1, 'yes', 'no') AS chosen;
```

## 11. Your own Python scripts

```python
import db_session           # DB_PYTHON.bat makes this importable

database = db_session.connect('POWERBALL')          # or a file's name; memory=True; readonly=True
for name, wins in database.execute("SELECT tkr_var_identity, sum(tkr_division > 0) FROM ticket_result "
                                   "WHERE tkr_type = 'TOP' GROUP BY tkr_var_identity"):
    print(name, wins)
database.close()
```

- Run it with `DB_PYTHON.bat my_script.py`. It is an ordinary connection of Python's `sqlite3`, with foreign keys and
  recursive triggers switched on and the opening lines printed.
- It shows when your script started and ended and the time elapsed. Those lines stay on the screen when you send what
  the script prints to a file (`DB_PYTHON.bat my_script.py > out.txt`); they are not in the file.
- What you change is kept at `database.commit()`. **With `memory=True`** nothing reaches a file until, after the
  commit, `db_session.save(database)` or `db_session.save_as(database, 'new.sqlite')`. Example 11 shows it, and how to
  catch a save that fails (`db_session.DatabaseRefused`) so that a long session is not lost.
- A connection you make yourself with `sqlite3.connect` works too. Switch the two settings on yourself (`PRAGMA
  foreign_keys = ON`, `PRAGMA recursive_triggers = ON`), and mind that `sqlite3.connect` makes a new empty file when a
  name is misspelt.
- A script of yours with the name of a supplied module, or of one of Python's own, is not found in its place. Give
  your modules names of your own.

## 12. The SQLite shell, sqldiff, and other programs

**The shell** (`DB_OPEN.bat`) is SQLite's own program. In it you have full control, transactions included, and what
you change is changed in the file at once. When you leave it, `DB_OPEN.bat` shows when you started and ended.

| Type | For |
|---|---|
| `.tables` or `.tables v_%` | the names of the tables and views, or of those that fit a pattern |
| `.schema ticket_result` | how a table or view was made |
| `.read my_query.sql` | run a file of SQL. **Not all or nothing:** what ran before a fault stays |
| `.timer off`, `.timer on` | hide or show how long each statement took (it is shown from the start, in seconds) |
| `.timer off`, `.mode csv`, `.output my.csv` | send the answers to a file; `.output` alone brings them back |
| `BEGIN;` ... `COMMIT;` or `ROLLBACK;` | keep several changes together, or none of them |
| `.help` | everything else |

**Type `.timer off` before you send answers to a file.** The shell writes its `Run Time` line wherever the answers go,
so it would be the last line of your CSV. `DB_QUERY.bat ... --csv` never does that.

**sqldiff** shows how two databases differ, or one table of two. Example 12 calls both programs directly:

```text
examples\12_shell_and_sqldiff.bat first.sqlite second.sqlite
system\tools\sqldiff.exe --table my_watch first.sqlite second.sqlite
```

**A graphical program** such as DB Browser for SQLite can open the same files. Switch foreign keys on in its own
settings; it does not read the shell's. It may keep changes back until you press its "write" button, and holds the
file until then.

## 13. Sending your own files to the other trees: your list

DEV's `DB` folder is where your work is made. A release takes to the other trees only the files that two lists name:

| | `DB_INSTALL_PROJECT.ini` | `DB_INSTALL_OWNER.ini` |
|---|---|---|
| What it names | the database software | files and folders of yours |
| Who keeps it | the project; do not put yours there | you, in DEV; make it when you want it |
| Approval | `Make_Installable.bat DB` | none |
| Arriving in another tree | replaces whatever is at that path | replaces whatever is at that path |
| Taken off the list | removed from the other trees (left, and named, where it may be yours) | left where it is, and no longer sent |

Yours looks like this. A path is from the `DB` folder; a folder means everything under it. In a file's own name, never
in a folder's, `*` is any run of characters and `?` exactly one; capitals and small letters are the same.

```text
[Folders]
my_research_tools

[Files]
prize_analysis.py
notes\interesting_queries.sql
mywork\*.sql
```

- **A listed file replaces the other tree's copy, always,** one you edited there included. Edit in DEV.
- **A database whose name ends in `.sqlite` is never sent,** whatever lists it. Each tree builds its own.
- **A line with `*` or `?` sends the files that fit it when the release is made,** in that one folder and not deeper.
  `Make_Installable.bat DB` and the release name every one of them. One that finds nothing is only a warning, and one
  that also fits files of the project's passes over those and says how many. Keep such lines narrow: `*.html` would
  send your AV reports, which hold the draws, and would replace files of the same name in the other tree.
- **A mistake in either list stops the release,** and the message names the line: a file or a folder that is not there,
  a path that climbs out of `DB`, an entry that overlaps the project's, anything in a `__pycache__` folder. If your own
  list is not there, or is empty, that is no mistake: none of yours is sent. The project's list must be there.
- A file you make in another tree and never list in DEV stays in that tree, and no copy of software takes it along. A
  file that a release once put in a tree is named in that tree's record, and a copy from a backup made while it was
  named still brings it, even after you have taken it off DEV's list.

## 14. Updating the two SQLite programs (DEV)

`system\tools\sqlite3.exe` and `system\tools\sqldiff.exe` come from SQLite's own site. They need no installing.
Neither AI downloads them; you do, when you want a newer version:

1. On `https://sqlite.org/download.html`, under "Precompiled Binaries for Windows", take the "sqlite-tools-win-x64"
   ZIP.
2. Check it (recommended; no record is kept). From DEV's folder, this prints its SHA3-256, which should be the one the
   page gives beside the download:

```text
.venv\Scripts\python.exe -I -c "import hashlib as h, sys; print(h.sha3_256(open(sys.argv[1],'rb').read()).hexdigest())" <ZIP>
```

3. Put its `sqlite3.exe` and `sqldiff.exe` in `DB\system\tools`, in place of the ones there.
4. Run `Make_Installable.bat DB`, commit, and release as usual.

`DB_OPEN.bat` shows the shell's version beside the version in the tree's Python. They need not be the same. The
version that built a database is in its `build` table (`bld_sqlite_version`).

## 15. When something goes wrong

| What you see | What to do |
|---|---|
| "there is no database of" a game | build one, or give a file's name if you renamed yours |
| The tree is busy | a job or another build has the tree's lock; wait for it to end |
| `NOT BUILT` | read the `FAILED` report. Most often a research job is owed: run it, then build |
| The software is not as installed (QA, PROD) | install a release that carries `DB`. Your databases are still usable |
| "database is locked" | another program is writing in the file; close it |
| A ranking report is missing from the database | the box at the build's end and at an opening says what to do |
| `FOREIGN KEY constraint failed` | a row refers to a parent that is not there, or a parent still has children |
| Exit code 4 from `DB_QUERY.bat` | part 2: look at the database, any new copy and the CSV before you run it again |
| A database spoiled by mistake | `DB_SAVE.bat <it> ALL`, then `MINE`; build a new one; load your work into it (part 5) |
| You suspect that old ranking CSVs were left behind | part 4, "What a loaded report is worth" |

**A ranking CSV that was opened and saved in Excel** can have its numbers written another way (fewer digits, or
noughts at the end). The build may then find it out and leave it out, even where the figure is the same; it cannot
find every such change, since only certain figures are checked to the letter. Open a copy instead. If one was saved by
mistake, `Run_Reports.bat ALL --game <GAME>` makes the game's reports again; then build a new database.

## 16. For whoever changes the database software (DEV)

- The definitions (`system\definition_<GAME>.sql`), the check queries (`check_<GAME>.sql`) and the dictionary's
  sources (`dictionary_<GAME>.txt`) say what a database is. A changed definition gets a new version; the files it
  replaces go to `system\archive` with the old version in their names, in the same commit. No database is ever brought
  from one version to another: a current one is a new build.
- Two tools in `infrastructure\deploy`: `db_definitions.py` keeps the parts made from the ranking reports' columns;
  `db_documents.py` makes the field reports and the diagrams. Each has `CHECK` and `WRITE`, and the tests fail if
  anything is out of step.
- Any change to a file the project's list names needs `Make_Installable.bat DB` before a release carries the software.
  It touches no other approval, and nothing of it makes a forecast, a score or a report again.
