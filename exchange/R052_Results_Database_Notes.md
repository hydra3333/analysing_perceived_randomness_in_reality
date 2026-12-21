# R-052: a throw-away relational database of the results (living notes)

**What this is.** The one evolving place for R-052 (`exchange/OWNER_REMINDERS.md`): the owner's idea of a relational
database built from the trees' results, to query by hand and to help a joint view on choosing the current "best" 3
methods. Updated in place by the Claude web chat as the idea develops; Git keeps the history. **Status: PARKED** (the
owner, 20 December 2026, 21:30). Nothing is installed, built or run, and nothing here is a decision or part of the
living system.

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

A joint discussion (Claude and the reviewer) toward a recommendation for the owner's decision, on his word, after
RAT-187 B is settled.

## Change log

- 20 December 2026: written (entry 1330), from the chat of 21:10 to 21:35 and R-052 (entry 1329).
- 20 December 2026: section 3A added, the owner's settings of 21:40 (entry 1331).
- 20 December 2026: section 3A extended: data types and the start-up file (entry 1332).
- 21 December 2026: section 4A, the owner's draft data model (entry 1341).
