# R-052 stage 3, paper B: delivery into each tree, and how the owner works in `DB` (v0.1, for review)

The Claude web chat, 23 December 2026, 00:39. Written on Fable 5.2. For the reviewer's review, then the project
owner's. **A design proposal: nothing here is built, installed or run in any tree, and no name is settled.**
It is the second of stage 3's two linked papers. Paper A (the data model and the loader) is
`exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_1_20261223.md`; the two are reviewed and ratified together.

**With it, under `exchange/CLAUDE_WEB_TOOLS/r052/`:** `check_working_arrangement.py` and `check_gitignore_pattern.py`,
each with its printed output.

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
  directly in `DB`, and managed `system` and `examples` folders. Everything else in `DB` is the owner's.
- **Recommended route: the installer learns one more part, and the engine is not touched.** No forecast, score or
  report is made again in any tree, on the first release or on any later change to the database software. Every
  installed record and backup that is valid today stays valid, because their form does not change.
- **The precedent is already in the tree:** the E_68 study's launcher starts a program outside the command
  program, which enters the tree, takes its lock and checks the installed software itself. The database's build
  does the same.
- **He works with his own research database as the main one, and the checked database attached read-only.** His
  tables go to his file and survive every rebuild; the checked file cannot be written. Shown by execution, with
  two limits SQLite imposes (section 5), which complete paper A's section 8.
- **Supplied tools are Python, run by the tree's own Python:** nothing to obtain and nothing to install. The
  official SQLite shell is his to add if he wants it; a start-up file for it is supplied either way.
- **Backups carry `DB` whole** in the first version, his work included; the cost is measured at the trial.
- **The second PC joins the trial through a scratch copy,** with no early installation in its PROD.

## 2. What the owner is asked to weigh (each with a recommendation)

| # | The question | Recommended |
|---|---|---|
| E1 | Where the software lives and how it travels | Route B: its own part in `DB`, its own small record |
| E2 | DEV's approval of it | Covered by the existing `Make_Installable.bat INFRA` |
| E3 | The interactive SQLite shell | Not shipped in the first version; his to add; decide after the trial |
| E4 | Backups | Carry `DB` whole; measure at the trial |
| E5 | A copy of software from a backup | Leaves `DB`'s software alone in the first version |
| E6 | A build that would hold less than the database in place | Stops, unless he adds the word `REPLACE` |
| E7 | The second PC at the trial | A scratch copy on the i5, read by PROD's Python as an interpreter only |
| E8 | The local runner's rulebook | Three lines, section 10.3, for his ratification |
| E9 | The names of the supplied and generated files | Section 3, as a starting point |

**The alternative to each, and why it is not recommended:**

1. **E1:** route C, a part under `src` (the position's P1): it needs an edit to an engine file, so every tree
   makes everything again once, and it changes the installed record's form. Route A, inside the reporting part
   (P2): no installer change at all, but every change to the database software makes every report stale.
   Section 6 compares the three.
2. **E2:** an approval word of its own, such as `Make_Installable.bat DB`. One more thing to remember, for no gain
   while every release carries every part anyway.
3. **E3:** commit `sqlite3.exe` and ship it in every release. It gives him the same shell in every tree with
   nothing to place by hand, at the cost of a binary in Git, a file-form rule for it and a record of where it came
   from. Neither AI can obtain it for him. Better decided once he has used the facility (section 11).
4. **E4:** leave the generated databases out of backups. They can always be built again, but leaving them out
   needs an edit to `backup.py`, an engine file: every tree makes everything again. Not worth it unless the trial
   shows the cost of carrying them is real.
5. **E5:** teach the copy to carry `DB`'s software too. More installer code for a rare operation; the build's own
   check says plainly when the software does not fit (section 9).
6. **E6:** replace silently (a fuller database could be lost to a thinner one without his knowing), or never
   replace (he could not choose a thinner current one over a fuller stale one).
7. **E7:** wait for the release to try the i5 at all. Then the first sign that a game does not fit in its memory
   would come after the release, not before.
8. **E8:** no lines: the runner's rule 5 would not name the one new place that holds draw values.
9. **E9:** his to change; names cost nothing to change before the build.

## 3. The `DB` folder as it would be delivered (names are proposals)

```text
<tree>\DB\
    DB_BUILD.bat                 supplied    build or rebuild a game's checked database
    DB_QUERY.bat                 supplied    run one of his .sql files and show or save the answer
    DB_OPEN.bat                  supplied    say how the database stands, then start the SQLite shell if he has it
    DB_PYTHON.bat                supplied    run one of his .py files with the tree's own Python
    DB_README.md                 supplied    the guide
    DB_POWERBALL.sqlite          generated   the checked database of a game (DB_OZLOTTO.sqlite likewise)
    DB_POWERBALL_BUILD.txt       generated   the validation report of the database in place
    DB_POWERBALL_FAILED.txt      generated   the report of the last build that failed, if any
    system\                      managed     the Python programs, the versioned SQL, the dictionary, start-up SQL
    examples\                    managed     example .sql and .py files, to copy and adapt
    (anything else)              his         my_query.sql, my_POWERBALL.sqlite, archived\, whatever he likes
```

- **What "managed" means:** the installer puts in, replaces and removes only the files a release names: every file
  under `system` and `examples`, and the supplied files directly in `DB` named in one list,
  `DB\system\SUPPLIED.txt`. A match of `DB_*` is never taken as proof of ownership (the position's preservation
  rule).
- **Generated files** are made only by `DB_BUILD.bat`. A checked database carries a mark inside it
  (`PRAGMA application_id`, and its `build` row). A file of that name without the mark is not the facility's: the
  build refuses, names it and changes nothing.
- **His own files** are never read, listed, checked, moved or removed by any supplied program, except a file he
  names on a command line. No registration, no housekeeping, no filing rules.
- **An edit of his to a supplied file** is replaced at the next install that brings that file; the plan names it
  before anything changes. The guide says: copy an example, then edit the copy.
- **A release that brings a new supplied name where he already has a file of that name:** the install refuses at
  its plan, names the file and changes nothing. He renames his file and runs it again.
- **`DB` absent, empty or full changes no forecast** (C7): no engine, method or reporting program reads it.

## 4. The commands

Each BAT is thin, in the form of the existing launchers: it finds the tree as the folder above `DB`, uses
`.venv\Scripts\python.exe` of that tree with `-I -B -u`, refuses plainly if the settings, the Python or its program
is missing, and passes the exit code back.

1. **`DB_BUILD.bat POWERBALL | OZLOTTO | BOTH [REPLACE]`** runs paper A's loader (its section 7).
   - It enters the tree as every command does (`enter_tree`, the check that the Python running is the tree's own),
     takes the tree's lock for the whole build, and in a QA or a PROD checks the installed software against its
     record (`installed_record.check`), exactly as the E_68 study's program does today.
   - It then checks its own files against `DB`'s record (section 7), so that a build is always made by reviewed
     software.
   - Before it starts it says what it will do and, from the trial's measurements, about how long.
   - It checks first that the database in place is not open in another program (on Windows an open file cannot
     be replaced), so that minutes are not spent on a build that cannot be put in place.
   - A research job that starts while a build holds the lock is refused in the ordinary way, and the reverse. He
     starts builds by hand, so this is his to time around the scheduled jobs.
   - It writes nothing outside `DB`, apart from the tree's lock file while it runs. It writes no line to the job
     log: a database failure stays apart from the research job's outcome (F8).
   - **`REPLACE` (E6).** If the new database would hold less than the one in place (an earlier last draw, or fewer
     draws of ranking history of any kind), the build stops before replacing, says what each holds, and keeps
     the one in place. The same command with `REPLACE` puts the new one in. Nothing is decided for him.
2. **`DB_QUERY.bat POWERBALL my_query.sql [--csv out.csv] [--memory] [--mine my_file.sqlite]`** runs the SQL in a
   file of his and prints the answer as a table, or saves it as a CSV.
3. **`DB_OPEN.bat POWERBALL`** prints the status lines below, then starts `sqlite3.exe` with the supplied start-up
   file if it finds one in `DB\system` or on the PATH; if not, it says so and what to use instead.
4. **`DB_PYTHON.bat my_script.py ...`** runs a script of his with the tree's Python. The examples show the three
   lines that give a script a ready connection from the supplied helper (`connect('POWERBALL', memory=True)`).

**The status lines, at every opening by a supplied tool** (F3). No lock is taken or held for a session (F1). The
comparison reads four small markers; if the tree's lock file shows the tree is busy, it says "not checked".

```text
Database: POWERBALL, built in DEV at E:\...\a_p_r_i_r_DEV, through draw 1596.
  accepted results     matches
  science identity     matches
  report inventory     differs      (reports have been made or removed since this database was built)
  database software    matches
```

- The words are `matches`, `differs`, `not loaded` and `not checked`, as the position has them. Missing evidence
  is never called a match.
- It is a comparison at opening: not a guarantee that every file is intact, and no query is policed.
- A database that differs can still be examined. A reviewed study must use a current one (C7); that is the
  study's own check, when there is such a study.

## 5. How the owner works: two files, one session (this completes paper A's section 8)

**The arrangement (K-2, recommended).** For each game he has a research database of his own, by default
`DB\my_<GAME>.sqlite`, made the first time a supplied tool opens it. The tools open **his file as the main
database** and attach the checked database read-only beside it.

- A table name with no prefix finds the checked table: `SELECT ... FROM track_result` just works.
- A table he creates goes to his own file, with no prefix needed.
- The checked database refuses every write: SQLite's own refusal, not a convention.
- His tables join freely to the checked data, by draw number and `var_identity`.
- A rebuild replaces the checked file only. His file is not opened, read or touched by the build.

**Two limits that SQLite imposes across two files** (found by running it; they are not choices):

1. **No foreign key from his table to a checked table.** With foreign keys on, SQLite looks for the parent table
   in his own file only, and then refuses every row. His tables therefore declare no foreign key to checked
   tables; a join shows any stray key. Foreign keys among his own tables work normally.
2. **A stored view of his cannot name a checked table.** A `TEMP` view can. So his cross-file views are kept as SQL
   in a file of his, which a tool runs at the start of a session (`--init my_views.sql`). The supplied views are
   inside the checked database and are not affected.

**In memory.** With `--memory` (or `memory=True`): his file is copied into memory as the main database, and the
checked database is copied into memory beside it. He works there; at the end, or when he says, **his database
alone** is saved back to his file. A whole game in memory, his own tables small on disk.

- The copy of the checked data in memory can be changed by his own statements, since memory has no read-only
  mode of that kind. It is never saved by a supplied tool, and the checked file is untouched.
- The copy is shown faithful when it is made (row counts of every table against the file's; SQLite's own
  integrity check in memory), as the roadmap's stage 5 asks.
- Loading reads the file once, and for a moment holds it twice. Stage 5 measures the peak against 75% of
  physical RAM on each PC, and says so if a game does not fit.

**The whole-copy way (K-1), kept and shown at the trial.** He copies the checked database to a file of his own and
works in that one file. Stored views and foreign keys to the copied tables then work. It is a full copy each time,
and it does not follow the next build. No tool is needed beyond a file copy, and `--mine` opens it.

**In every case** no supplied tool writes to a checked database after it has passed, or writes any working copy
over it (the position's A-4).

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

- `installer/layout.py`: the part's files (from `DB\system\SUPPLIED.txt` and the two managed folders), its
  fingerprint made as the others are, and its place in `PARTS`, `part_files` and `approval_fingerprints`.
- `deploy/release_tools.py` and `installer/release_check.py`: the part in the release's members, in `RELEASE.json`
  and in the release's own check. `RELEASE.json`'s form name moves on, so the two forms can be told apart.
- `installer/planner.py`: the plan for the part (add, replace, remove, or refuse on a collision), and carrying
  it out by named files only.
- `installer/receiver.py`: the part counted as a change worth a backup first; verified after; `DB`'s record written.
- `deploy/dev_tools.py`: the approval's printed line names the part's fingerprint.
- `deploy/file_form.py` and the file-form standard: `.sql` (section 10.1).

**What it does not change:** any file under `src`; the launchers at the tree's root; `records\INSTALLED.json` and its
reader; the backup program; the copy programs (E5); any method.

**Effects on other methods and on existing science: none expected.** The engine's fingerprint, every method's
fingerprint and the reporting part's fingerprint are computed over files this route does not touch. Stage 4
proves it with a test: the three kinds of fingerprint before and after are equal, and C7's test passes.

**One thing read and found favourable:** DEV's approval is checked by comparing the fingerprints the checker is
given with those in the flag, key by key (`method_flags.installable_state`), so one more fingerprint in the
approval needs no edit to that engine file.

**Not yet confirmed, and said so:** that nothing in the receiver's handling of a fresh or paused folder is
disturbed by a `DB` folder arriving at stage two of an install (read: `find_target` treats an established tree by
its settings and `src`, so a further folder is accepted; a paused folder never holds `DB`). To be shown by test.

## 7. The installed record (F4): nothing valid today becomes unreadable

- **`records\INSTALLED.json` is not changed**, in form or content, and neither is the program that reads it. So
  yesterday's record still reads, `check_older` still has its previous release to compare, and yesterday's
  backup still passes the copy's checks. The transition F4 asks for is met by not making one.
- **`DB` gets a record of its own, `records\INSTALLED_DB.json`,** written by the receiver after it has verified its
  work, as the main record is, and in the project's text form: the release's name, the part's fingerprint, and
  the supplied files it put in with the SHA-256 of each.
- **The first install into a tree that has no such record** treats the part as not yet there: every supplied file
  is added. It is not an error, and it is how every existing tree first receives the facility.
- **Later installs** replace a supplied file that differs, and remove a file only if the previous record names it
  and the release no longer brings it. A file the record does not name is never removed.
- **In a QA or a PROD, `DB_BUILD.bat` compares the supplied files with that record** and refuses on a difference,
  with the same remedy as the main check: the release's installer again. DEV has no record; its software is
  Git's.
- **Querying checks nothing of this:** a query can do no harm to evidence, and the status lines show whether the
  software that built the database is the software now present.

## 8. What makes what again (F5)

| A change to | Forecasts and scores | Reports | The databases |
|---|---|---|---|
| The database software (loader, SQL, tools) | not made again | not made again | built again, by his command |
| The reporting part | not made again | made again | built again, to follow the new reports |
| The engine | made again | follow the science, as today | built again |
| A method | that method's, made again | follow the science, as today | built again |
| The installer alone | not made again | not made again | no need |

- An install runs the tree's job afterwards, as it does today; after a change to the database software alone it
  finds nothing owed.
- A database is never rebuilt by itself. After any line above, the status lines say `differs` until he builds.
- A new column in a report is a change to the reporting part and to the database's definition together: one
  release carries both, and a test in DEV fails until they agree (paper A, 4.6).

## 9. Copies, backups and restores (F6)

- **A backup** is the whole tree in one ZIP (`backup.files_to_back_up` leaves out only the Python environment, the
  lock and Python's caches). So it carries `DB` whole: the supplied software, the checked databases, and **his own
  work, which is thereby protected** with no step of his. The cost is size and time on every backup, after every
  job. Stage 5 measures both, and the staging space a copy from such a backup needs (E4).
- **A restore of a tree from its own backup** brings `DB` back as it was, his work included.
- **A copy of data** (`copy_data`) replaces named results and records only. `DB` is not touched. The checked
  database there is then out of date, and the next opening says so; he may still look at it, or build again.
- **A copy of software** (`copy_software`) replaces `src` whole and the named root files. `DB` is not touched (E5).
  If the copied software and the database software no longer fit, the build says so and names the remedy, the
  release's installer; nothing is loaded by software that does not fit.
- **No copy carries his personal work between trees,** and none restores it from a backup by itself. He copies his
  own files if he wants them elsewhere.

## 10. File form, Git, the runner's rulebook, the manual

### 10.1 File form (F7)

- **Supplied `.sql` files** are project text: UTF-8 without a signature, CRLF, like the Python files. The checker
  refuses any kind it does not know, so this needs one line in `deploy/file_form.py` and an amendment to the
  file-form standard in `doc/`, for the owner's ratification.
- **Generated databases are binary and are not software.** The checker walks named folders; `DB`'s generated files
  are not among them, and the design says so explicitly rather than adding a blanket exception.
- **His own files are outside every file-form rule.**
- **No `.exe` rule is proposed,** because none is shipped (E3).
- **Coding practices** apply to the supplied Python and BAT files as they stand. For SQL: one statement of what
  each table and each difficult field means, beside it, as the sketch has.

### 10.2 Git in DEV

DEV's own `.gitignore` (inside `a_p_r_i_r_DEV`, not the frozen top level) gains rules that ignore everything in `DB`
except the managed folders and the named supplied files:

```text
/DB/*
!/DB/system/
!/DB/examples/
!/DB/DB_BUILD.bat        (and one such line for each supplied file directly in DB)
```

Tried in a temporary repository with invented names: Git kept only the supplied files, and ignored his files,
the generated databases, the reports and `archived\` (`check_gitignore_pattern_output.txt`). A test in DEV keeps
this list and `SUPPLIED.txt` the same.

### 10.3 The local runner's rulebook (I8): three lines proposed, for the owner's ratification

1. **Rule 5 (never read):** add every `DB` folder of the main repository, of a clone and of the real DEV tree,
   except the supplied software Git holds there. A checked database holds draw values.
2. **Rule 7(b) (never against a real tree):** add `DB_BUILD.bat`, `DB_QUERY.bat`, `DB_OPEN.bat` and `DB_PYTHON.bat`.
3. **Rule 7(c) and section 2A:** those four may be run in a scratch tree under `D:\DELETE_ME\`, each only when a task
   file names it with its arguments. What they compute there is a rehearsal.

No change to the permission settings in the frozen top level is proposed, and no new access.

### 10.4 The manual (I7)

`DB_README.md` is the guide: the commands, the status lines, what a database holds and lacks, old snapshots, his
own files, memory, and worked examples. The operations manual gains one short section that points to it. The
manual is a root file of the release and is no part of the engine; its three stale lines noted earlier are put
right in the same change.

## 11. Portability, and the SQLite in use (F8)

- **Nothing is installed.** The supplied tools are Python programs run by the tree's own Python, which already has
  SQLite built in. They need no package beyond those the tree has.
- **The SQLite version is said at every build** and stored in the `build` row. STRICT tables need 3.37 or later;
  the build refuses an older one plainly. The version in each tree's Python is read on both PCs at the trial.
- **The official shell (`sqlite3.exe`)** is one file with nothing to install. In the first version it is his to
  place, in `DB\system` or anywhere on the PATH, if he wants an interactive prompt; `DB_OPEN.bat` then starts it
  with the supplied start-up file (his foreign-key and trigger settings, the attach, headers on). Its own SQLite
  version is shown and compared with Python's when it starts. **Not confirmed here:** that the shell on his PC
  takes the read-only attach as written; that is tried at the trial.
- **A graphical tool** of his choice can open the same files. It adds no obligation of delivery.

## 12. The trial (stage 5) and the release (stage 6), as this design sees them

- **In DEV, on the 3900X:** the first real build of each game; times, sizes, the backup's growth; the status
  lines; the questions behind O2 to O5; a clone into memory, shown faithful; research tables made, saved,
  reopened and found; a rebuild, and his tables still there.
- **On the i5, without an installation (E7):** he copies the two checked databases and `DB\system` from DEV to a
  scratch folder on that PC (under `D:\DELETE_ME\` if it has that drive, by his standing direction), and runs a
  supplied timing example there with the i5 tree's `python.exe` by its full path, with `-I -B`, as an interpreter
  only. It reads and writes only the scratch
  folder: nothing of that PROD is read or changed. That shows whether each game fits in 75% of its RAM, and how
  long loading and the same queries take.
- **What that leaves untried until the release:** a build on the i5 from its own tree's evidence. DEV's time is
  the guide until then.
- **Release:** one release carries the installer's change and the new part. QA first, then each PROD, on the
  owner's ordinary authority. Each tree's first build is his command, after the install.

## 13. Tests at stage 4 for this paper's part (invented data, in DEV)

- A first install into a tree with no `DB` record; a later install; a supplied file removed only when the
  previous record names it; a collision with a personal file refused with nothing changed; his files, his
  research database and `archived\` byte for byte the same after an install.
- A record and a backup made before the change still accepted after it.
- The engine's, every method's and the reporting part's fingerprints equal before and after the change.
- C7: forecasts byte for byte the same with `DB` absent, empty, and holding arbitrary files.
- A build refused when the database software differs from its record, when the database in place is open, when
  a file of a generated name is not the facility's, and when the new database would hold less (without `REPLACE`).
- The status lines for each of the four words.
- The two-file arrangement and the in-memory way, as executed here, in the supplied helper itself.

## 14. What was executed, and what was not

- **Executed, on invented rows in temporary folders, on Linux with SQLite 3.53.1 and Python 3.13:**
  - `check_working_arrangement.py`: his file as main with the checked file attached read-only; unprefixed names
    found; four kinds of write to the checked database refused; his table joined; the two limits of section 5
    seen; the in-memory way, with his file alone saved and found again; the whole-copy way; and the checked
    file's SHA-256 the same after all of it as before.
  - `check_gitignore_pattern.py`: section 10.2's rules in a temporary repository.
- **Read, not executed:** every statement here about the installer, the release, the backup and the copy programs.
- **Not executed:** anything on Windows or in a tree; the SQLite shell; any timing, size or memory figure.

## 15. Differences from what the owner decided or was shown before (one line each)

- The position's sketch showed `DB_QUERY.py` directly in `DB`; here the supplied files in `DB` are BATs and the
  guide, and the Python lies in `system`.
- A fourth supplied command, `DB_PYTHON.bat`, is added, to run his own scripts with the tree's Python.
- His research database is the main database and the checked one is attached; paper A's D7 line read the other
  way round. The limits on foreign keys and stored views across two files are new here.
- The copy of a game in memory can be changed by his statements; only the file on disk is protected.
- The interactive shell is not shipped in the first version (E3); his note asked that a start-up file be
  considered, and one is supplied.
- `DB` gets its own installed record rather than a fifth part in the main one.
- A copy of software from a backup does not carry the database software in the first version (E5).
- Backups carry the generated databases (E4), though they can be rebuilt.
- A build that would hold less than the database in place stops unless he says `REPLACE` (E6).
- Three lines are proposed for the runner's rulebook (E8); the position said "if needed".

## 16. How the process went (Claude's note)

Reading the installer before choosing a route changed the answer: the E_68 study had already solved the two
things that seemed to need engine changes (a launcher outside the root, and a program that enters the tree by
itself). Running SQLite on the two-file arrangement, before recommending it, found two limits that the
recommendation in paper A did not mention.

END.
