# R-052: a relational database of the results "as at" a draw (living notes)

**What this is.** The one evolving place for R-052 (`exchange/OWNER_REMINDERS.md`): the owner's idea of a relational
database built from the trees' results, to query by hand and to help a joint view on choosing the current "best" 3
methods. Updated in place by the Claude web chat as the idea develops; Git keeps the history. **Status: STARTED**
(the owner, 21 December 2026, 23:15; parked from 20 December, 21:30). Nothing is installed, built or run, and nothing
here is a decision or part of the living system. **Section 0 is the current statement; sections 1 to 4A are its
history and notes.**

## 0. Objectives and what must be in place (21 December 2026; for the reviewer's additions, then the owner)

**The owner's objectives (23:30, his words):** "have a fully-filled-in consistent relational db "as at" a draw
number which can be used for data mining and answering questions like
- (a) 'choosing the current "best" 3 methods'
- (b) informing method/variant development by having a db handy, without having to parse a large set of disk files,
  to make queried data susceptible to pre-development development analysis
- (c) make holes and inconsistencies visible so these can be rectified
- (d) make it queryable not only via python by also by user specified sql queries
- (e) making the available data understandable by having an up to date data model with a data model diagram and
  related brief documentation
- (f) potentially make queries very fast by having a cloned in-memory db
- (g) (eventually) having a spec for the db loader which maps records and fields to existing data files"

**Also the owner's (23:30):**
- (a) is "only a current focus, we may find other uses for the db".
- **Mode H is excluded: "dead to me never to arise again, not in the DB".** The sealed Mode H records are not loaded
  and not modelled.
- **Its lifetime (revised from "throw-away"):** "once safely built for a draw and confirmed safe, it can stay for
  late querying for that draw and prior, the next draw it all gets rebuilt". It is always rebuilt from nothing (the
  schema files of section 3), never altered in place.

**Claude's notes on them (to weigh, not decisions):**
- "As at" a draw is per game: one database a game (the owner's draft), each knowing its own last draw.
- One-way: it never writes into a tree, and the trees' text records stay the truth.
- A load report: what was read, the counts, and every hole or inconsistency found, with what to do about it.
- For (a), the project's guards belong to how a choice is made and tested, not to the database: the game
  yardstick, TOP and WORST from one ranking, games never pooled, the draw number as the only time axis, a choice
  checked on later draws.

**What must be in place for a good fill (Claude's checklist, 23:15):**
- **A. A consistent source:** the latest "after job" backup ZIP of one PROD, a snapshot taken as a clean job ended;
  reading it touches no tree and needs no lock.
- **B. All results processed:** a clean job with nothing owed (the after-job backup gives it); the loader checks
  that every list was made by the installed software and that the last draw is the same everywhere.
- **C. No holes, defined:**
  - the draws are consecutive by draw number;
  - each variant forecasts one per draw from its first target to the next undrawn draw (a NO_FORECAST record
    counts as present);
  - every drawn target is scored;
  - a retired variant ends at its retirement draw;
  - the inner-against-outer join counts are the cross-check.
- **D. Descriptions:** each `VARIANT.json` (title, description, games, minimum, view), the manual's Appendix B, each
  start file (`IN_PLACE_SINCE`) and retirement, and each family's specification.
- **E. A field inventory:** what each forecast and score line holds (per-number scores, ranking, TOP and WORST,
  matches by measure), and what the workbook's "At a glance" columns come from. Claude recommends loading the
  reports' figures as they stand, since they are the reviewed numbers, and recomputing in SQL only for labelled
  exploration.
- **F. Sizing:**
  - A rough estimate: Powerball about 106 variants x 400 targets, so about 42,000 forecasts; about 2.3 million rows
    if every number's score is kept; Oz Lotto about 0.9 million. Five more years of weekly draws adds about 260
    draws a game. So likely tens to a few hundred MB.
  - Then measure: count a backup ZIP's lines and bytes (read-only), load once on disk (time and size), extrapolate.
  - Then decide between in memory and on disk.
- **G. Practicalities:**
  - the database and loader runs under `D:\DELETE_ME\`, the schema and check files in the repository;
  - `sqlite3.sqlite_version` 3.37 or later for STRICT tables;
  - the loader reads the files itself, importing no project code, so no shared code changes.

## 1. The owner's idea, in his words

- 21:30: "querying (potentially throw-away perhaps all data reloaded after every run_research) a relational db and
  asking for your joint thoughts on uses of that eg in regard to *somehow* analysing all of the rankings results (eg
  columns in the latest workbook for at-a-glance tab and/or others of better) to *somehow* recommend the current
  "best" top 3 methods."
- 21:35, on SQLite's limited ALTER TABLE: "we keep a file of table/view/constraint/etc and other sql commands we use
  to recreate the db and check it for integrity and if we need to fix anything we update and use that (versioned
  perhaps internally and move the predecessors to an archive subfolder with the old version number in the
  filename)".

## 2. The database engines (Claude's notes of 20 December; from the chat)

- **SQLite, first.** Part of Python (`import sqlite3`), so nothing is installed. One file, no server, public domain.
  - Views: yes (read-only, which the owner accepts).
  - Constraints: primary keys, UNIQUE, NOT NULL, CHECK and foreign keys. Foreign keys are enforced only after
    `PRAGMA foreign_keys = ON` on each connection; `PRAGMA foreign_key_check` lists violations already in the data.
  - ALTER TABLE: rename a table, rename, add or drop a column. A column's type or constraints cannot be changed;
    the table is rebuilt instead (section 3 makes that the normal way).
  - Speed: about a million rows is comfortable (indexed lookups in microseconds; a full scan or GROUP BY well
    under a second to about a second). One writer at a time, one core a query.
- **DuckDB, second.** `pip install duckdb` (a new dependency). Analytical, one file, can query the CSVs in place.
- **chDB, a distant third.** Large and newer; nothing DuckDB does not cover at this size.
- **Tools the owner likes:** the official `sqlite3.exe` shell (one download from sqlite.org, no install; `.tables`,
  `.schema`, `.mode box`, `.import`), and the portable "DB Browser for SQLite" (no install). Also
  `python -m sqlite3` (Python 3.12 on).

## 3. The schema kept as files, the database rebuilt from them (the owner's approach, 21:35)

**Claude's comment: agreed; it is the right shape, and the database's throw-away nature makes it simpler still.**
- **The SQL files are the source of truth; the database is only derived from them.**
  - One file creates everything: tables, constraints, indexes and views.
  - One file checks the result.
  - A small loader reads the tree's reports into the new database.
- **No changes are ever made to a database in place.** To fix or extend anything, edit the files and rebuild from
  nothing. SQLite's limited ALTER TABLE then never matters, and no migration scripts are needed.
- **A version number inside each file** (a comment at the top), written into the database by the create file as
  `PRAGMA user_version = <n>`, so that `PRAGMA user_version;` tells which version built any database.
- **The check file:**
  - `PRAGMA integrity_check;` (the file itself is sound);
  - `PRAGMA foreign_key_check;` (no row without its parent key);
  - a few count queries the loader compares with the source reports (every row loaded, none twice).
  - It prints PASS or the first failure, in the project's usual way.
- **Predecessors to an archive subfolder with the old version in the name, as the owner suggests:** fine and cheap.
  Git keeps every version anyway, so the archive is for seeing old versions without Git; the precedent is
  `exchange/CONTINUITY_HISTORY/`.
- **Where things would live:** to be decided when it is taken up.
  - The SQL files and the loader would be text in Git, beside the trees, not in a release.
  - The database itself would be scratch, rebuilt after each Run_Research, so under `D:\DELETE_ME` by the owner's
    standing direction.
- **Two alternatives considered:**
  - Migration scripts applied in order to a database kept from run to run. This is more complex, and needed only if
    the data could not be reloaded; here it always can.
  - No schema files, with tables made on the fly by the loader. This loses the constraints and the record of what
    the database promises.
  - Neither is recommended.

## 3A. Settings the owner wants (21:40; his preferences for when this is taken up, not a build decision)

- **In the create file:** `PRAGMA foreign_keys = ON;`, `PRAGMA recursive_triggers = ON;`, and **`STRICT` on every
  table**, for enforcement.
- **While loading:** `PRAGMA journal_mode = OFF;` and `PRAGMA synchronous = OFF;`. The owner: "our db is single
  access". It is safe here because a failed load is rebuilt from nothing. Then `PRAGMA optimize;` at the end of the
  load.
- **Not used:** WAL mode, and changes to the cache or memory settings. The database is loaded once and then only
  read, by one user.
- **One thing to keep in mind.** `foreign_keys` and `recursive_triggers` last only for the connection that sets
  them; `STRICT`, `user_version` and the journal mode are stored in the file.
  - So the loader, the check file and every session by hand (`sqlite3.exe`; DB Browser does it itself, as far as is
    known) each start with `PRAGMA foreign_keys = ON;`.
  - The create file's own setting covers only its own run.
- **Data types are to be agreed and chosen with care** (the owner). STRICT tables allow only INTEGER, REAL, TEXT,
  BLOB and ANY. Claude's first notes, to be agreed:
  - draw numbers and counts: INTEGER, with CHECK (> 0) or (>= 0);
  - game, method, variant and barrel names: TEXT, with CHECK against their known values or a foreign key to a small
    table of them;
  - SHA-256 values: TEXT, with CHECK (length 64, lower-case hex);
  - yes/no values: INTEGER, with CHECK (IN (0, 1));
  - figures the reports print as decimals: REAL, or TEXT where the exact printed form must survive (decided column by
    column against the reports);
  - no date columns that anything is ordered by: the draw number is the only time axis.
  - exact fractions (if a column must keep one): two INTEGER columns, numerator and denominator, or TEXT "p/q".
- **SQLite's types are not as narrow as they look** (21:45, the owner's question).
  - INTEGER is a signed 64-bit integer, stored in 0 to 8 bytes as the value needs. Small values take one byte or
    none.
  - REAL is an 8-byte IEEE double.
  - So "double INT" and "double float" are what you get anyway. An unsigned byte is INTEGER with
    CHECK (x BETWEEN 0 AND 255), and it takes one byte or less.
  - What is truly missing: unsigned 64-bit integers, an exact DECIMAL type (NUMERIC is not allowed in STRICT
    tables), and a native date type. None of them is needed here.
- **Start-up settings for sessions by hand** (the owner, 21:45: a `.sqliterc` beside the database, copied from a
  master kept with the SQL definition files).
  - `sqlite3.exe` reads `.sqliterc` only from the user's home folder (`%USERPROFILE%` on Windows), not from the
    database's folder.
  - So the master is used through the shell's `-init` option. A two-line launcher `.bat` beside the database would
    run `sqlite3.exe -init "%~dp0project.sqliterc" "%~dp0results.db"` from that folder.
  - That gives what the owner wants: the same start-up commands (`PRAGMA foreign_keys = ON;`, `.mode box`, and so
    on) and the database's folder as the starting folder.
  - DB Browser does not read `.sqliterc`. It has its own preferences: foreign keys on, and, as far as is known, a
    box for SQL to run after opening a database.

## 4. Choosing the current "best" 3 methods: first notes to weigh (Claude's; not decisions)

- **A selection from many has a winner's curse.** Picking the best 3 of 104 from the same results flatters them.
  Any such list needs the project's own guards:
  - the game yardstick;
  - TOP and WORST from one ranking;
  - games never pooled;
  - the draw number as the only time axis;
  - the sealed Mode H records untouched.
- **It is best checked forward,** on draws after the choice, as E_68's forward test is.
- **The database would be a tool for asking questions,** not the judge. What would count as "best" (which columns of
  the workbook's at-a-glance tab, or others), and how a choice would be tested, is for the joint discussion.
- **Changes to the shared code need the joint assessment** and the owner's decision (his rule of 14 December). That
  covers any change to the reports, or a new dependency in a tree.

## 4A. The owner's draft data model (21 December 2026)

`doc/draft_data_model_thoughts` (`b1eb20e3`): his discussion starter, "not actual rules or determinations":
separate databases for Powerball and Oz Lotto; the draw number as the major key; a draw table (drawn or not,
the numbers in the order drawn), a table of method variants, and a table of their TOP and WORST predictions
(draw number, variant, type); outer joins and holes; an in-memory clone; estimates for five years of data. For
the joint discussion when R-052 is taken up.

## 5. Next

1. The reviewer's additions to section 0.
2. On Opus: the field inventory (E) and a read-only counting script (F); the script runs on the owner's PC against a
   backup ZIP, on his go.
3. On Fable, after R-051's turn 2: the data model draft, from the owner's note (section 4A), with its list of
   differences; then the reviewer; then the owner's decision.

## Change log

- 20 December 2026: written (entry 1330), from the chat of 21:10 to 21:35 and R-052 (entry 1329).
- 20 December 2026: section 3A added, the owner's settings of 21:40 (entry 1331).
- 20 December 2026: section 3A extended: data types and the start-up file (entry 1332).
- 21 December 2026: section 4A, the owner's draft data model (entry 1341).
- 21 December 2026: R-052 started; section 0, the owner's objectives and the prerequisites; Mode H excluded; the
  lifetime revised; the title and section 5 updated (entry 1344).
