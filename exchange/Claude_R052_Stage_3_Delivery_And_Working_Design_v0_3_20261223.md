# R-052 stage 3, paper B: delivery into each tree, and how the owner works in `DB` (v0.3, for the focused recheck)

The Claude web chat, 23 December 2026, 03:55. Written on Fable 5.2. For the reviewer's focused recheck, then the
project owner's ratification. **A design proposal: nothing here is built, installed or run in any tree, and no name
is settled.** It is the second of stage 3's two linked papers. Paper A (the data model and the loader) is
`exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_3_20261223.md`; the two are reviewed and ratified together.
**v0.3 replaces v0.2,** built from it by named replacements.

**What changed from v0.2: the reviewer's joint review** (`d5dec404`, CONDITIONAL PASS; B5 to B8 and its side of the
installer assessment bear on this paper), answered finding by finding in
`exchange/Claude_R052_Stage_3_Response_To_Joint_Review_20261223.md`, **and the owner's decisions since:**
- **the check of 75% of physical RAM before loading into memory** (his yes, entry 1384): section 4;
- **a header block in every supplied `.sql` file and four SQL practices** (his yes, entries 1386 and 1388): 10.1;
- **five comparisons at opening, not four** (B5): the reporting part's was missing here; section 4;
- **a read-only way to run SQL; no database made by a mistyped name; a file of SQL run all or nothing** (B5, B6);
- **saving back from memory** made exact (B6); **backups of a database being written** said plainly (B6);
- **one list of supplied files for everything; the owner's shell beside it, not inside it; a missing record
  confers nothing; a new failure report each time** (B7);
- **after a copy of software, the build checks that it fits** (B8);
- **two statements about the code corrected:** `enter_tree` does not check the Python running; `INSTALLED.json`
  keeps its form and reader, not its content;
- **two choices added for the owner, F2 and F3** (section 2). The route (section 6) is unchanged and is now
  supported by the reviewer's own reading.

**With it, under `exchange/CLAUDE_WEB_TOOLS/r052/`:** `check_single_database.py` (with paper A),
`check_gitignore_pattern.py` and `check_sql_practices.py`, each with its printed output; and
`check_working_arrangement.py`, v0.1's trial of the two-file arrangement, kept as history only.

**Basis:** the position v0.4, sections 8 to 10 (I1 to I9, F1 to F8); the owner's working concept for `DB` (the notes,
0.8); the roadmap's stage 3 and its added line about the second PC; a static reading of `a_p_r_i_r_DEV` at
`d59029c4`: `installer/layout.py`, `planner.py`, `receiver.py`, `release_check.py`, `copying.py`;
`deploy/release_tools.py`, `dev_tools.py`, `file_form.py`; `src/research/code_identity.py`, `installed_record.py`,
`backup.py`, `method_flags.py`, `tree_lock.py`; `src/research_command.py`; and the E_68 study's launcher and
program, which already do much of what this paper needs.

**This paper proposes a change to shared software (the installer).** Under the owner's rule of 14 December that
needs a joint assessment and his formal decision. Section 6 is Claude's side of that assessment.

## 1. In one page

- **The facility is a part of its own, outside `src`,** in the `DB` folder of each tree: a few supplied commands
  directly in `DB`, and supplied files in its `system` and `examples` folders, all named in one list. Everything
  else in `DB` is the owner's.
- **Recommended route: the installer learns one more part, and the engine is not touched.** No forecast, score or
  report is made again in any tree, on the first release or on any later change to the database software. Every
  installed record and backup that is valid today stays valid, because their form does not change.
- **The precedent is already in the tree:** the E_68 study's launcher starts a program outside the command
  program, which enters the tree, takes its lock and checks the installed software itself. The database's build
  does the same, and also makes the check of the Python running that the command program makes.
- **Asking a question is safe by construction when he wants it so:** `--readonly` opens the database so that no
  statement can change it; a mistyped name is an error, never a new empty database; a file of SQL is run all
  or nothing.
- **He works inside the game's database** (his direction): his tables and views beside the data, in one file. Each
  build is a new file, so his research is never overwritten and stays with the data it was made from. A supplied
  command saves the schema, a table, everything, or his own work alone, and his work loads into a newer build.
- **Supplied tools are Python, run by the tree's own Python:** nothing to obtain and nothing to install. The
  official SQLite shell is his to add if he wants it; a start-up file for it is supplied either way.
- **Backups carry `DB` whole** in the first version, his work included. Every database he keeps is in every
  backup, so this cost matters more than it did; it is measured at the trial.
- **The second PC joins the trial through a scratch copy,** with no early installation in its PROD.

## 2. What the owner is asked to weigh (each with a recommendation)

| # | The question | Recommended |
|---|---|---|
| E1 | Where the software lives and how it travels | Route B: its own part in `DB`, its own small record |
| E2 | DEV's approval of it | Covered by the existing `Make_Installable.bat INFRA` |
| E3 | The interactive SQLite shell | Not shipped in the first version; his to add beside the tools; decide later |
| E4 | Backups | Carry `DB` whole; measure at the trial |
| E5 | A copy of software from a backup | Leaves `DB`'s software alone in the first version |
| E6 | Which database a command works on | The file he names; nothing picks one for him |
| E7 | The second PC at the trial | A scratch copy on the i5, read by PROD's Python as an interpreter only |
| E8 | The local runner's rulebook | Three lines, section 10.3, for his ratification |
| E9 | The names of the supplied and generated files | Section 3, as a starting point |
| F2 | May `DB_QUERY.bat` change the database unless told otherwise? | Yes; `--readonly` for SQL he did not write |
| F3 | Saving back from memory finds the file changed on disk | Do not overwrite; he saves as a new file |

**The alternative to each, and why it is not recommended:**

1. **E1:** route C, a part under `src` (the position's P1): it needs an edit to an engine file, so every tree
   makes everything again once, and it changes the installed record's form. Route A, inside the reporting part
   (P2): no installer change at all, but every change to the database software makes every report stale.
   Section 6 compares the three.
2. **E2:** an approval word of its own, such as `Make_Installable.bat DB`. One more thing to remember, for no gain
   while every release carries every part anyway.
3. **E3: this changes the position's recommendation of a supplied shell, so it is his explicit choice.** The
   alternative: commit `sqlite3.exe` and ship it in every release. It gives him the same shell in every tree with
   nothing to place by hand, at the cost of a binary in Git, a file-form rule for it and a record of where it came
   from. Neither AI can obtain it for him. Better decided once he has used the facility (section 11).
4. **E4:** leave the databases out of backups. That needs an edit to `backup.py`, an engine file, so every tree
   makes everything again; and with his research now inside them it would leave that research with no backup
   but his own. If the trial shows the cost of carrying them is too high, the cheaper answer is his own: keep
   fewer databases in the tree.
5. **E5:** teach the copy to carry `DB`'s software too. More installer code for a rare operation; the build's own
   check says plainly when the software does not fit (section 9).
6. **E6:** take the newest build of the game when he names none. It saves typing, but the newest build is exactly
   the one that does not yet hold his research, so a tool could quietly put his work in the wrong file. (v0.1's
   E6, the `REPLACE` word, is gone with the replacement it guarded.)
7. **E7:** wait for the release to try the i5 at all. Then the first sign that a game does not fit in its memory
   would come after the release, not before.
8. **E8:** no lines: the runner's rule 5 would not name the one new place that holds draw values.
9. **E9:** his to change; names cost nothing to change before the build.
10. **F2 (new):** read-only unless he adds `--write`. Safer against a slip, but every step of his own research
    would need the extra word, and he has said the care of the file is his.
11. **F3 (new):** write over the file anyway. That could lose work done in another window meanwhile.

**F1** (one ranking CSV absent, stale or faulty: leave it out and load the rest) is in paper A, section 2.
**The reviewer's recommendations (its review, section 3):** yes to each of E1 to E9 as recommended here, E3 if the
owner agrees, E5 subject to the check of section 9, E8 with his explicit ratification and no implied permission
for personal data or scripts. **Only the shell's in-memory route was tabled (entry 1383);** shipping the shell
itself stays open for his later decision.

## 3. The `DB` folder as it would be delivered (names are proposals)

```text
<tree>\DB\
    DB_BUILD.bat                                  supplied    build a new database of a game
    DB_QUERY.bat                                  supplied    run one of his .sql files and show or save the answer
    DB_SAVE.bat                                   supplied    back up the schema, a table, everything, or his work
    DB_OPEN.bat                                   supplied    say how a database stands; start the SQLite shell
    DB_PYTHON.bat                                 supplied    run one of his .py files with the tree's own Python
    DB_README.md                                  supplied    the guide
    DB_POWERBALL_d1596_20261223_025612347.sqlite  generated   a database: the game's data, then his research too
    DB_POWERBALL_d1596_20261223_025612347.txt     generated   that build's validation report
    DB_POWERBALL_FAILED_20261223_031502118.txt    generated   the report of a build that failed: a new one each time
    sqlite3.exe                                   his         the SQLite shell, if he chooses to add it (E3)
    system\                                       supplied    the Python programs, the versioned SQL, the dictionary
    examples\                                     supplied    example .sql and .py files, to copy and adapt
    (anything else)                               his         my_query.sql, my_work.sql, archived\, as he likes
```

- **A database's name** is the game, `d` and the last draw it holds, and the PC's local time of the build to the
  millisecond (`yyyymmdd_hhmmssmmm`, his request). The stamp identifies the build; nothing is ordered by it.
- **A database is the facility's when it is built and his from then on.** No build, install or other supplied
  program ever overwrites, renames or removes one. He may rename, copy, move or delete them as he likes; the
  `build` row inside still says what the file is.
- **One list says what is supplied: `DB\system\SUPPLIED.txt`.** It names every supplied file, those in `system` and
  `examples` too. The release, DEV's approval, the installer and the file-form check all read that one list.
  The installer puts in, replaces and removes only files that list names. A file it does not name is the
  owner's wherever it lies, inside `system` and `examples` included, and is never touched. A match of `DB_*` is
  never taken as proof of ownership.
- **The list itself is checked:** a name that is absolute, climbs out of `DB`, passes through a link, or equals
  another apart from case is refused.
- **His shell, if he adds one, goes directly in `DB`,** never in `system`: Git ignores it there and no release names
  it. `DB_OPEN.bat` looks there and nowhere else, so an unrelated `sqlite3.exe` on the PATH is never picked up.
- **The worked examples supplied** (the reviewer's N4), each labelled exploration: missing history; draws in
  common between two tracks; unique picks; a ranking as it stood at a past draw; leaders against a
  complementary group; a selection made through a draw D and read on later draws only; the join that multiplies
  rows and how to avoid it. Mode H stays out. No example starts a study or asks for an approval.
- **A built database carries a mark inside it** (`PRAGMA application_id`, and its `build` row), by which the tools
  know a database of the facility from any other SQLite file he may keep in `DB`.
- **His own files** are never read, checked, moved or removed by any supplied program, except a file he names on
  a command line. No registration, no housekeeping, no filing rules.
- **No supplied command overwrites a file that exists,** with one exception he asks for by name: saving a session
  worked in memory back to its own database (`--save`). Every other output is made so that an existing name is
  an error: the working file, the database, both reports, and every `DB_SAVE` output.
- **An edit of his to a supplied file** is replaced at the next install that brings that file; the plan names it
  before anything changes. The guide says: copy an example, then edit the copy.
- **A release that brings a new supplied name where he already has a file of that name:** the install refuses at
  its plan, names the file and changes nothing. He renames his file and runs it again.
- **`DB` absent, empty or full changes no forecast** (C7): no engine, method or reporting program reads it.

## 4. The commands

Each BAT is thin, in the form of the existing launchers: it finds the tree as the folder above `DB`, uses
`.venv\Scripts\python.exe` of that tree with `-I -B -u`, refuses plainly if the settings, the Python or its program
is missing, and passes the exit code back.

1. **`DB_BUILD.bat POWERBALL | OZLOTTO | BOTH`** runs paper A's loader (its section 7) and makes a new database.
   - It enters the tree (`enter_tree`: the settings and the folders), checks that the Python running is the
     tree's own (the check `research_command.start` makes; `enter_tree` does not make it), takes the tree's lock
     for the whole build, and in a QA or a PROD checks the installed software against its record
     (`installed_record.check`), as the E_68 study's program does today. DEV has no record and needs none.
   - It then checks its own files against `DB`'s record (section 7), so that a build is always made by reviewed
     software; and that this software fits the tree's reporting part (section 9).
   - With `BOTH`, each game has its own outcome; a game that succeeded keeps its new database; the exit code is
     nonzero if either failed.
   - Before it starts it says what it will do and, from the trial's measurements, about how long.
   - A research job that starts while a build holds the lock is refused in the ordinary way, and the reverse. He
     starts builds by hand, so this is his to time around the scheduled jobs.
   - It writes nothing outside `DB`, apart from the tree's lock file while it runs. It writes no line to the job
     log: a database failure stays apart from the research job's outcome (F8).
   - It ends by naming the new file, and reminds him that his research in an earlier database is still there
     and how to carry it over (`DB_SAVE.bat ... MINE`).
2. **`DB_QUERY.bat <database> my_query.sql [--readonly] [--csv out.csv] [--memory [--save | --save-as new.sqlite]]`**
   runs the SQL in a file of his against the database he names, and prints the answer as a table or saves it as
   a CSV. The SQL may create and fill his own tables. Loading his saved work into a newer build is this command,
   with his `my_work.sql`.
   - **All or nothing.** The file is run as one transaction, with foreign keys checked at its end. If any
     statement fails, nothing of the file is kept and the database is as it was.
   - **`--readonly`** opens the database read-only by SQLite itself, so that no statement can change it: the way
     to run SQL he did not write, after reading it (F2 asks which is the default).
   - **A name that does not exist is an error.** No supplied tool ever makes an empty database by opening one.
   - **`--csv`** takes the result of exactly one statement that returns rows, and refuses otherwise. Text is
     quoted, numbers are not, and NULL is an empty field, so NULL and empty text can be told apart.
   - **`--memory`** works on the whole database in memory. **First the size check (his yes, entry 1384):** the
     file's size against 75% of the PC's installed physical RAM (four times the file against three times the
     RAM; equal passes). If it does not fit, or Windows cannot say how much RAM there is, memory is declined
     with both figures and the SQL can still be run on the file. It is a guard, not a guarantee: his queries'
     working memory comes on top. Stage 5 measures the real peak.
   - **Saving back from memory** happens only with `--save` or `--save-as`, only after every statement succeeded
     and was committed, and never after an error. `--save` first checks that the file on disk is as it was when
     loaded (size and modified time); if it is not, nothing is written over it and the tool says to use
     `--save-as` (F3). `--save-as` never writes over an existing file. With neither, the tool says at the end that
     the changes were not kept.
3. **`DB_SAVE.bat <database> SCHEMA | TABLE <name> | ALL | MINE [<file to write>]`** backs up, as paper A's section 8
   sets out: the schema as SQL; a table as a CSV; the whole database as a second file; or his own work alone as
   SQL. `ALL` is made by SQLite's own means and is a consistent copy even while the database is open. It never
   writes over a file that exists.
4. **`DB_OPEN.bat <database>`** prints the status lines below, then starts `DB\sqlite3.exe` on that database with the
   supplied start-up file, if he has put the shell there; if not, it says so and what the other commands do.
5. **`DB_PYTHON.bat my_script.py ...`** runs a script of his with the tree's Python. The examples show the three
   lines that give a script a ready connection from the supplied helper (`connect(file, memory=True)`, with the
   same size check), and the one that saves a session in memory back.

**Naming the database (E6).** Every command but the build takes the file he names; the command line completes the
name with the Tab key. Run with a game's name alone, a command lists that game's databases in `DB`, each with its
last draw, and does nothing more.

**The status lines, at every opening by a supplied tool** (F3). No lock is taken or held for a session (F1). The
comparison reads four small markers; if the tree's lock file shows the tree is busy, it says "not checked".

```text
DB_POWERBALL_d1596_20261223_025612347.sqlite: POWERBALL, built in DEV at E:\...\a_p_r_i_r_DEV, through draw 1596.
  accepted results     matches
  science identity     matches
  report inventory     differs
  reporting part       matches
  database software    matches
```

- **Five comparisons, as in paper A's 7.4** (v0.2 here had four: the reporting part's was missing). It is compared
  even where no CSV is loaded, because its code made the stored CALC values.
- The words are `matches`, `differs`, `not loaded` and `not checked`, as the position has them. Missing evidence
  is never called a match. "Differs" does not say why; a copy of a tree or a change to the installer alone moves
  no marker.
- It is a comparison at opening: not a guarantee that every file is intact, and no query is policed. It compares
  the `build` row with the tree; it does not inspect his research or whether he has changed the data.
- A database that differs can still be examined and worked in. A reviewed study must use a current one, as
  built (C7; paper A, section 8); that is the study's own check, when there is such a study.

## 5. How the owner works: in the game's database (paper A, section 8)

Paper A's section 8 has the arrangement, the backing up and the consequences. For delivery it means:

- **One file to open, one to load into memory.** The supplied helper and the start-up file set his foreign-key and
  trigger settings on every connection, since SQLite keeps them for a connection only.
- **A new build is a new file.** To go on with earlier research in it: `DB_SAVE.bat <old> MINE my_work.sql`, then
  `DB_QUERY.bat <new> my_work.sql`. Two commands, when he chooses; nothing does it for him. The second is all or
  nothing: if a name clashes or a row refers to a variant since retired, the new database is left as it was.
- **An old database stays usable** for as long as he keeps it. Its status lines say `differs` once the tree has
  moved on, which is true and is no fault.
- **v0.1's two-file arrangement is not offered.** It kept the data read-only, at the price of the two limits he
  declined (no foreign key and no stored view across the two files) and of loading two databases into memory.
  `check_working_arrangement_output.txt` is the record of those limits.

## 6. The routes compared (Claude's side of the joint assessment)

| | Route A: in the reporting part | Route B: its own part in `DB` | Route C: a part under `src` |
|---|---|---|---|
| The position's name | P2 | P3 | P1 |
| Engine files edited | none | none | `code_identity.py`, `installed_record.py` |
| Forecasts made again, once | no | no | yes, in every tree |
| Reports made stale by each change | yes, all | no | no |
| Installer and DEV tools changed | no | yes | yes |
| Installed record's form | same | same, plus `DB`'s own | changed |
| Commands at hand in `DB` | not delivered | delivered | only with B's work too |

**Recommended: route B.**

1. **Route A** is the smallest change: the software would lie in `src\reporting\`, as the E_68 study does, and
   travel with every release already. But the reporting part has one fingerprint over all its files, so every
   change to a loader or an SQL file would make every report in every tree stale, and the database is built from
   those reports. The position rejected that coupling, and the BATs in `DB` would still have no way to arrive.
2. **Route C** puts the software under `src`. `code_identity.infrastructure_files` walks everything under `src`
   but the method families, the updater and the reporting part, so a new folder there is part of the engine
   until `code_identity.py` is edited to set it apart, and that edit is itself a change to the engine: the tree's
   job then makes everything again in both games, in every tree. The installed record would need a fifth part,
   and `installed_record.read_record` accepts exactly four today, which is the transition F4 warns about. All of
   that buys one thing: the ordinary command start would check the database software too.
3. **Route B** changes the installer and DEV's tools, which are not the engine: a change to them makes no forecast
   or score again (`layout.approval_fingerprints`' own words). The build checks its own software when it runs,
   which is the only time it matters.

**What route B changes, file by file** (all to be built and reviewed at stage 4; none of it is engine):

- `installer/layout.py`: the part's files, from the one list `DB\system\SUPPLIED.txt`; its fingerprint made as the
  others are; its place in `layout.PARTS`, `part_files` and `approval_fingerprints`. (`layout.PARTS`, which
  includes the installer, is a different set from `installed_record.PARTS`, the four of the installed record;
  the second is left alone.)
- `deploy/release_tools.py` (`members_and_document`) and `installer/release_check.py` (`check_parts`, with its
  separate loop over files and its recomputed hashes): the part in the release's members, in `RELEASE.json` and in
  the release's own check. `RELEASE.json`'s form name moves on, so the two forms can be told apart.
- `deploy/tree_parts.py`: `infrastructure_paths` names four groups today; it and its callers take the fifth.
- `installer/planner.py`: the plan for the part (add, replace, remove, or refuse on a collision), counted in
  `Plan.anything`, shown, and carried out by named files only. Nothing in today's lists of infrastructure and
  removals establishes ownership of a file in `DB`; the part's own record does.
- `installer/receiver.py`: the part's plan and record are in the comparison made again under the lock; a change
  to the part alone is a change worth a backup first; the files are verified before `DB`'s record is written. A
  paused target holds nothing of `DB` until stage two.
- `deploy/dev_tools.py`: it passes the approval's keys on; the printed line names the part's fingerprint.
- `deploy/file_form.py` and the file-form standard: `.sql` (section 10.1). Adding the kind selects no file by
  itself: the check is given the supplied list.

**What it does not change:** any file under `src`; the launchers at the tree's root; `records\INSTALLED.json` and its
reader; the backup program; the copy programs (E5); any method.

**Effects on other methods and on existing science: none expected.** The engine's, every method's, the updater's
and the reporting part's fingerprints are computed over files this route does not touch
(`code_identity.infrastructure_files` walks `src` only, and passes the flag files over). Stage 4 proves it with a
test: all four kinds of fingerprint before and after are equal, and C7's test passes. **The reviewer's
independent reading agrees** (its review, section 2).

**What does change, and is meant to:** the installer's own fingerprint, the release's identity, and DEV's `INFRA`
approval, which fails until it is given again. **No promise of nothing to do:** the job that follows an install
still deals with anything already owed; a change to the database software alone adds nothing to what is owed.

**One thing read and found favourable:** DEV's approval is checked by comparing the fingerprints the checker is
given with those in the flag, key by key (`method_flags.installable_state`), so one more fingerprint in the
approval needs no edit to that engine file.

**Not yet confirmed, and said so:** that nothing in the receiver's handling of a fresh or paused folder is
disturbed by a `DB` folder arriving at stage two of an install (read: `find_target` treats an established tree by
its settings and `src`, so a further folder is accepted; a paused folder never holds `DB`). To be shown by test.

## 7. The installed record (F4): nothing valid today becomes unreadable

- **`records\INSTALLED.json` keeps its form, and the program that reads it is not changed.** (v0.2 said "in form or
  content", which was wrong: its content changes at every install, since it names the release.) So
  yesterday's record still reads, `check_older` still has its previous release to compare, and yesterday's
  backup still passes the copy's checks. The transition F4 asks for is met by not making one.
- **`DB` gets a record of its own, `records\INSTALLED_DB.json`,** written by the receiver after it has verified its
  work, as the main record is, and in the project's text form: the release's name, the part's fingerprint, and
  the supplied files it put in with the SHA-256 of each.
- **The first install into a tree that has no such record** treats the part as not yet there: every supplied file
  is added. It is not an error, and it is how every existing tree first receives the facility.
- **Later installs** replace a supplied file that differs, and remove a file only if the previous record names it
  and the release no longer brings it. A file the record does not name is never removed.
- **A previous record that is missing or damaged confers nothing.** A file already at a supplied name is then
  kept if its bytes are the release's own, and is otherwise a collision: the install refuses at its plan, names
  the file, changes nothing, and says how to recover (move the file aside, or restore `records\INSTALLED_DB.json`
  from a backup).
- **In a QA or a PROD, `DB_BUILD.bat` compares the supplied files with that record** and refuses on a difference,
  with the same remedy as the main check: the release's installer again. DEV has no record; its software is
  Git's.
- **Querying checks nothing of this:** a query can do no harm to evidence, and the status lines show whether the
  software that built the database is the software now present.

## 8. What makes what again (F5)

| A change to | Forecasts and scores | Reports | A current database |
|---|---|---|---|
| The database software (loader, SQL, tools) | not made again | not made again | a new build, at his command |
| The reporting part | not made again | made again | a new build, to follow the new reports |
| The engine | made again | follow the science, as today | a new build |
| A method | that method's, made again | follow the science, as today | a new build |
| The installer alone | not made again | not made again | no need |

- An install runs the tree's job afterwards, as it does today; after a change to the database software alone it
  finds nothing owed.
- No database is ever built by itself. After any line above, the databases he has say `differs` at opening; they
  stay as they are, and a current one is a new build when he wants it.
- A new column in a report is a change to the reporting part and to the database's definition together: one
  release carries both, and a test in DEV fails until they agree (paper A, 4.6).

## 9. Copies, backups and restores (F6)

- **A backup** is the whole tree in one ZIP (`backup.files_to_back_up` leaves out only the Python environment, the
  lock and Python's caches). So it carries `DB` whole: the supplied software and **every database he keeps there,
  his research in it, which is thereby protected** with no step of his. The cost is size and time on every backup,
  after every job, **for each database kept**. Stage 5 measures one database's share, and the staging space a
  copy from such a backup needs (E4). A database he moves out of the tree is out of its backups, and is his to
  look after.
- **What a tree backup cannot promise** (the reviewer's B6): it copies files as they are. A database that a
  session is writing at that moment can be copied half-changed, and that one copy may not open. Sessions hold no
  tree lock, and scheduled jobs back up after they run. So the guide says plainly: do not leave a write in
  progress when a job is due; the next backup is sound again; and for work that matters, `DB_SAVE.bat ... ALL`
  makes a consistent copy by SQLite's own means at any time. No engine change is made for this. Stage 5 restores
  a closed database from a real backup ZIP and opens it.
- **A restore of a tree from its own backup** brings `DB` back as it was, his work included.
- **A copy of data** (`copy_data`) replaces named results and records only. `DB` is not touched. The databases
  there are then out of date, and the next opening says so; he may still work in them, or build a new one.
- **A copy of software** (`copy_software`) replaces `src` whole and the named root files. `DB` is not touched (E5).
- **After such a copy, two records that each match do not show that the two fit** (the reviewer's B8). So the build
  checks what it depends on before it loads anything: the formats of the lists and the inventory it reads; the
  reporting functions it calls, by a small declared contract (their names and what they are given); and that
  the reports' columns are the definition's. On a mismatch it loads nothing and names the remedy: the release's
  installer, which brings the two together.
- **A tree made by a copy from before the facility has no database tools at all.** The same remedy applies.
- **None of this stands between him and an old database:** `DB_QUERY`, `DB_SAVE` and `DB_OPEN` do not depend on the
  reporting part, and work whatever the tree's software is.
- **No copy carries his personal work between trees,** and none restores it from a backup by itself. He copies his
  own files if he wants them elsewhere.

## 10. File form, Git, the runner's rulebook, the manual

### 10.1 File form and coding practices for SQL (F7; the owner's decisions of entries 1386 and 1388)

- **Supplied `.sql` files** are project text: UTF-8 without a signature, CRLF, like the Python files. The checker
  refuses any kind it does not know, so this needs one line in `deploy/file_form.py` and an amendment to the
  file-form standard in `doc/`, for the owner's ratification. **Adding the kind selects nothing by itself:** the
  check is given the supplied list (section 3), so it reads the supplied files of `DB` and nothing else there.
- **Generated databases are binary and are not software;** they and his own files are outside every file-form
  rule.
- **No `.exe` rule is proposed,** because none is shipped (E3).
- **Every supplied `.sql` file opens with a plain-English header** (his yes), on the pattern of the coding
  practices' section 1: what the file is for; which game and which version of the definition; which part of the
  design it carries out; what runs it, and after what; whether it is written by hand or made by a tool, and
  which. The sketch v0.2 has one.
- **Four practices for supplied SQL** (his yes; from a reading of common SQL guides and SQLite's own list of
  quirks, entry 1386):
  1. it always names its fields: every INSERT lists them, and no supplied view says `SELECT *`. With tables of
     600 fields, a changed order must fail loudly, never load into the wrong fields;
  2. text in single quotes only; and the supplied tools switch off SQLite's acceptance of double-quoted strings
     while they run supplied SQL, so that a misspelt name is an error and not a silent string. His own
     sessions are left at SQLite's default;
  3. the guide has a short page on where SQLite differs from Access, SQL Server and Oracle (foreign keys are per
     connection; no date type; true and false are 1 and 0; the number 1 is not the text '1'; a grouped query
     lets ungrouped columns through; names ignore case);
  4. one small test in DEV keeps these rules, and that no name is an SQLite keyword. No linter is added.
- **Coding practices** apply to the supplied Python and BAT files as they stand; for SQL, the header and the four
  practices above, and a statement of what each table and each field means (the dictionary).
- `check_sql_practices_output.txt` and `check_sql_practices_v0_2_output.txt` show the two sketches against these.

### 10.2 Git in DEV

DEV's own `.gitignore` (inside `a_p_r_i_r_DEV`, not the frozen top level) gains rules that ignore everything in `DB`
except `system`, `examples` and the named supplied files:

```text
/DB/*
!/DB/system/
!/DB/examples/
!/DB/DB_BUILD.bat        (and one such line for each supplied file directly in DB)
```

Tried in a temporary repository with invented names: Git kept only the supplied files, and ignored his files,
the generated databases, the reports and `archived\` (`check_gitignore_pattern_output.txt`). His shell, if he adds
it in `DB`, is ignored by the first rule. A test in DEV keeps Git's files under `DB` and `SUPPLIED.txt` the same, so
a personal file strayed into `system` or `examples` is caught before a release.

### 10.3 The local runner's rulebook (I8): three lines proposed, for the owner's ratification

1. **Rule 5 (never read):** add every `DB` folder of the main repository, of a clone and of the real DEV tree,
   except the supplied software Git holds there. A database holds draw values, and his own work.
2. **Rule 7(b) (never against a real tree):** add `DB_BUILD.bat`, `DB_QUERY.bat`, `DB_SAVE.bat`, `DB_OPEN.bat` and
   `DB_PYTHON.bat`.
3. **Rule 7(c) and section 2A:** those five may be run in a scratch tree under `D:\DELETE_ME\`, each only when a task
   file names it with its arguments. What they compute there is a rehearsal.

No change to the permission settings in the frozen top level is proposed, and no new access.

### 10.4 The manual (I7)

`DB_README.md` is the guide: the commands, the status lines, what a database holds and lacks, old databases, his
own work and how to save and carry it, memory, and worked examples. The operations manual gains one short section
that points to it. The manual is a root file of the release and is no part of the engine; its three stale lines
noted earlier are put right in the same change.

## 11. Portability, and the SQLite in use (F8)

- **Nothing is installed.** The supplied tools are Python programs run by the tree's own Python, which already has
  SQLite built in. They need no package beyond those the tree has.
- **The SQLite version is said at every build** and stored in the `build` row. STRICT tables need 3.37 or later;
  the build refuses an older one plainly. The version in each tree's Python is read on both PCs at the trial.
- **The official shell (`sqlite3.exe`)** is one file with nothing to install. In the first version it is his to
  place, directly in `DB`, if he wants an interactive prompt; `DB_OPEN.bat` then starts it
  with the supplied start-up file (his foreign-key and trigger settings, headers on). Its own SQLite version is
  shown and compared with Python's when it starts. **Not tried here:** the shell itself; that is for the trial.
- **A graphical tool** of his choice can open the same files. It adds no obligation of delivery.
- **The RAM a PC has** is read from Windows by Python's standard library: the installed RAM
  (`GetPhysicallyInstalledSystemMemory`); if Windows cannot give that, the RAM it reports as usable; if neither,
  memory mode is declined and work on the file goes on. First tried at stage 4.

## 12. The trial (stage 5) and the release (stage 6), as this design sees them

- **In DEV, on the 3900X:** the first real build of each game; times, sizes, the backup's growth for each
  database kept; the status lines; the questions behind O2 to O5; a database loaded into memory, shown faithful
  (row counts of every table against the file's; SQLite's own integrity check), worked in and saved back, with
  the peak memory measured through loading, querying and saving, and the size check tried below, at and above
  the limit;
  research tables, a foreign key and a stored view of his made; each kind of `DB_SAVE`; a second build, the
  first still there untouched, and his work carried into the second; a closed database restored from a real
  backup ZIP and opened.
- **On the i5, without an installation (E7):** he copies one database of each game, the timing example and
  `DB\system` from DEV to a
  scratch folder on that PC (under `D:\DELETE_ME\` if it has that drive, by his standing direction), and runs a
  supplied timing example there with the i5 tree's `python.exe` by its full path, with `-I -B`, as an interpreter
  only. It reads and writes only the scratch
  folder: nothing of that PROD is read or changed. The helper has a mode that needs no tree for this. That shows
  whether each game fits in 75% of that PC's RAM, the real peak, and how long a cold load and the same queries
  take. If the size check declines, that is the finding, and it is reported, not got round.
- **What that leaves untried until the release:** a build on the i5 from its own tree's evidence. DEV's time is
  the guide until then.
- **Release:** one release carries the installer's change and the new part. QA first, then each PROD, on the
  owner's ordinary authority. Each tree's first build is his command, after the install.

## 13. Tests at stage 4 for this paper's part (invented data, in DEV)

- **Installs:** a first install into a tree with no `DB` record; a later one; a repeat; an older release; a
  repair; `--show`; a fresh tree paused and resumed (nothing of `DB` before stage two); a plan that changed
  under the lock; a failed backup; recovery after a part-finished install.
- **Ownership:** a supplied file removed only when the previous record names it; a collision with a personal
  file refused with nothing changed, inside `system` too; a missing and a damaged previous record; an unsafe
  name in the list refused; his files, every database and `archived\` byte for byte the same after an install;
  no personal file ever in a release.
- **Approval and release:** the old approval fails until `INFRA` is given again; a changed SQL file fails the
  release's verification.
- **Nothing else moves:** a record and a backup made before the change still accepted after it; the engine's,
  every method's, the updater's and the reporting part's fingerprints equal before and after; C7: forecasts
  byte for byte the same with `DB` absent, empty, and holding arbitrary files; a research job with nothing owed
  after a change to the database software alone.
- **Copies:** of software, of data and of both, from backups made before the facility and after it; the staging
  space measured; a mixed pair of releases refused by the build's own check, with the remedy named.
- **Builds:** refused when the database software differs from its record; the tree's lock released on every
  ending; the installed check in a QA and a PROD and none needed in DEV; a second build beside a first, a new
  name, the first byte for byte the same; a failed build leaving a new failure report and no database; `BOTH`
  with one game failing.
- **Opening:** each of the five comparisons in each of the four words; a name that does not exist is an error.
- **Working:** `--readonly` refusing every kind of change; a file of SQL that fails part way leaving the database
  as it was; each kind of `DB_SAVE`, never over an existing file; his work carried to a newer build, with
  changed values, a foreign key, a trigger and a view checked after reopening, not only row counts; memory
  kept only with `--save` or `--save-as`, never after an error, never over a file changed meanwhile; the size
  check below, at and above the limit and when Windows cannot say.

## 14. What was executed, and what was not

- **Executed, on invented rows in temporary folders, on Linux with SQLite 3.53.1 and Python 3.13:**
  - `check_single_database.py`: his table, index and view inside the data database; his foreign key enforced; the
    schema, a table, the whole database and his own work each written out; his work loaded into a newer build;
    one database worked in in memory and saved back. Nine checks, all as expected (after the correction of the
    check itself that paper A's section 11 and entry 1381 record).
  - `check_working_arrangement.py` (for v0.1): the two-file arrangement and its two limits.
  - `check_sql_practices.py` (entry 1386): the sketch against common SQL practice and SQLite's quirks.
  - `check_gitignore_pattern.py`: section 10.2's rules in a temporary repository.
- **Read, not executed:** every statement here about the installer, the release, the backup and the copy programs.
- **Not executed:** anything on Windows or in a tree; the SQLite shell; any timing, size or memory figure.

## 15. Differences from what the owner decided or was shown before (one line each)

- The position's sketch showed `DB_QUERY.py` directly in `DB`; here the supplied files in `DB` are BATs and the
  guide, and the Python lies in `system`.
- A fourth supplied command, `DB_PYTHON.bat`, is added, to run his own scripts with the tree's Python.
- His research lives in the game's database, and each build is a new file that is never overwritten (his
  direction, entry 1381, and his "yes"). The position had a research area apart from a checked database that a
  rebuild replaces, and its A-4 had no supplied tool writing to a checked database.
- The file's name carries the build's time with milliseconds (his request); backups and releases keep theirs.
- Commands take the database file he names; nothing chooses the newest for him (E6).
- A further supplied command, `DB_SAVE.bat`, for backing up the schema, a table, everything, or his work.
- (v0.3) `DB_QUERY.bat` gains `--readonly` and `--save-as`, runs a file all or nothing, and can change the database
  unless told otherwise (F2, for his decision); the position asked for a read-only route.
- (v0.3) His shell, if he adds one, goes directly in `DB`; v0.2 had it in `system` or on the PATH.
- (v0.3) One list names every supplied file, in `system` and `examples` too; v0.2 treated those two folders as
  wholly supplied.
- (v0.3) A failure report is a new stamped file each time; v0.2 had one fixed name.
- (v0.3) A header block in every supplied `.sql` file, and four SQL practices (his yes, entries 1386 and 1388).
- (v0.3) The size check before loading into memory (his yes, entry 1384), with the usable-RAM fallback, which
  is Claude's addition to the reviewer's wording.
- The interactive shell is not shipped in the first version (E3); his note asked that a start-up file be
  considered, and one is supplied.
- `DB` gets its own installed record rather than a fifth part in the main one.
- A copy of software from a backup does not carry the database software in the first version (E5).
- Backups carry every database kept in `DB` (E4). With his research inside them they can no longer simply be
  rebuilt, which is a reason to carry them as well as a cost.
- Three lines are proposed for the runner's rulebook (E8); the position said "if needed".

## 16. How the process went (Claude's note)

Reading the installer before choosing a route changed the answer: the E_68 study had already solved the two
things that seemed to need engine changes (a launcher outside the root, and a program that enters the tree by
itself). Running SQLite on the two-file arrangement, before recommending it, found two limits that the
recommendation in paper A did not mention.

For v0.2: stating those limits plainly to the owner is what let him choose. He preferred one file and his own
care of it to a protection with conditions, and the design lost a replacement step, a confirmation word and a
second database in memory.

For v0.3: the reviewer read the installer independently and reached the same route, which is worth more than
Claude's reading alone. Its corrections here were of the same kind as before: a sentence that claimed a little
more than the code does ("in form or content"; `enter_tree` checking the Python). Each is now tied to the
function that does the thing.

END.
