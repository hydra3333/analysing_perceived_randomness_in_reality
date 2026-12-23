# R-052 stage 3, paper B: delivery into each tree, and how the owner works in `DB` (v0.8, RATIFIED as RAT-193)

**RATIFIED by the project owner on 24 December 2026 as RAT-193 (his "yes to all", 00:43; decision log entry 1411).**
This is `exchange/Claude_R052_Stage_3_Delivery_And_Working_Design_v0_7_20261224.md` (v0.7, passed by the reviewer:
`exchange/ChatGPT_R052_Stage_3_v0_7_Confirmation_20261224.md`, `ff1cb2f5`) with its status words changed and the
wording points of that confirmation taken in: in section 9, what the target keeps where a file of his arrives over a
project path in the same copy, what "not named" means, and a box that guesses no file name. No rule differs from v0.7.
**How to read it now:** every "lean" of his in it is his decision; every point put "for him to weigh" is decided as
recommended (P1 to P5; P6 was withdrawn); "proposed" and "for his ratification" mean ratified. The names in it stay
starting points, as he leant on E9. **Ratifying it authorised no build, install or run: stage 4, the build, needs his
separate GO.** The other paper is `doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md`; the two were
ratified together. **His formal decision on the change to shared software, the installer (6.5), is given with it,**
and so are the four lines for the local runner's rulebook (10.3) and the two lines of the roadmap (section 12).
**Still to be written and reviewed at stage 4, under this ratification:** the rulebook's next version carrying those
four lines; the file-form standard's amendment for `.sql` (10.1); the manual's lines (10.4).

**What v0.7 changes (the reviewer's check of v0.6; each point traced by Claude and found to hold;
`exchange/Claude_R052_Stage_3_Response_To_v0_6_Check_20261224.md`). The owner's word on it (00:33, 24 December):
"whatever is in the release (if "safe: to do) goes into the target and whatever admin needs to happen does happen":**
- **a file of his that takes over a project path, with no project set in the release, is installed; that tree's
  project `DB` software is then no longer the set that was approved,** and the tree does not build a database, nor
  does its project set travel in a copy, until a release brings the project's set (6.4, 7, 9);
- **in a copy, a path that was skipped is left wholly alone:** not written, and not removed as a file the project no
  longer supplies (9);
- **stated outcomes and words:** a source backup whose `DB` record cannot be read; "correct the list or restore what
  it names"; the temporary file a delivered file is written through; the boxed message's words (3.2, 6.4, 9).

**What v0.6 changed. The owner's directions of 23 December (his words:
`exchange/Owner_R052_Stage_3_Install_Release_And_Copy_Directions_20261223.md`); everything is listed in
`exchange/Claude_R052_Stage_3_Owner_Directions_And_v0_6_20261223.md`. They remove rules; they add one:**
- **one rule for a file that arrives in another tree, from either list:** it is put in place and replaces whatever is
  there, recorded or not, identical or not. v0.5 stopped an install at a different file its record did not name. **P6
  is withdrawn:** the rule answers it (6.4);
- **a list at fault stops the release:** nothing is made until the line is mended. v0.5 made the release and left that
  set out (3.2, 6.3);
- **a file of his over an installed project file replaces it,** and the tree's record gives the path to him, so that a
  later project release does not remove it. v0.5 held his whole set back (6.4, 7);
- **a copy of software from a backup carries what it can and says loudly what it could not:** a file of his missing
  from the backup is skipped and the rest are carried. v0.5 carried none of his (section 9);
- **from the reviewer's final confirmation, no change of design:** `--csv` goes through a temporary file and also
  refuses the database and the SQL file it was given; the wording of the save from memory; a listed file of his
  travels wherever it lies; the build reports' ending (sections 4, 9, 10.2).

**What v0.5 changed (its rules for a list at fault, for a file of his over a project file and for a file missing from
a backup, and its P6, are superseded by v0.6 above) (the reviewer's focused check of v0.4,
`exchange/ChatGPT_R052_Stage_3_Focused_Check_v0_4_20261223.md`, `6f7f44dd`, CONDITIONAL PASS; each finding checked
independently and answered in `exchange/Claude_R052_Stage_3_Response_To_Focused_Check_20261223.md`). The architecture
is unchanged; these are corrections:**
- **his files in the other trees (3.2, 6.3, 6.4, 7, 9):** the selection a release delivers, a selection of none
  included, becomes that tree's record of his files, so a file he has withdrawn stops travelling; a list at fault
  leaves the record alone; his file is never written over an installed project file; a copy records the bytes it
  actually delivered;
- **saving back from memory (P4; section 4):** over the original only for an ordinary closed database; in SQLite's WAL
  mode, or with any companion file beside it, to a new stamped file. The three signs of v0.4 are signs, not proof
  (shown);
- **promises corrected (sections 2, 4, 7):** what can go wrong when no file is named (P1); a build in DEV runs the
  working files; "all or nothing" is about the database, not a CSV; only views the file itself made are tried; `--csv`
  cannot write over a database;
- **Git (P5; 10.2):** one line by a new ending, `.build_report.txt`, tried in Git; v0.4's patterns also caught files
  of his;
- **P6, a new point for him:** taking as the project's a file already in place with exactly the release's bytes;
- **the approval's preview of his files is for information only** (section 2, 6.2).

**What v0.4 took in (unchanged unless listed above):**
- **the owner's leans on every open question** (entries 1390 to 1398), recorded as leans: section 2 lists each and
  what this paper now does with it;
- **`DB` approved by itself, apart from INFRA** (`Make_Installable.bat DB`): his idea of 22 December, which v0.3
  folded into INFRA's approval without saying so; he found it; the joint recommendation since entry 1392 (section 6);
- **what is installable is said by two lists directly in `DB`,** the project's and his own (his idea, the reviewer's
  addendum); his listed files ship as they stand, are replaced always, and are never removed (entries 1396 to 1398)
  (section 3.2);
- **Git, distribution and approval are three separate things** (the addendum, section 6);
- **the SQLite shell and its difference tool are shipped** (his lean, E3); **a copy of software from a backup carries
  the `DB` software too** (E5); **with no database named, the latest of the game is used** (E6); **the i5 is installed
  as any PROD** (E7);
- **the archive of earlier definitions, with the check SQL beside the create SQL** (his words of 20 December, lost by
  v0.3; he found it) (10.1);
- **the reviewer's second review** (`ae0a1842`): `--readonly` and "all or nothing" made exact; a save from memory that
  finds the file changed is written at once to a new stamped file; statements that claimed too much, narrowed. Every
  finding is answered in `exchange/Claude_R052_Stage_3_Response_To_Second_Review_20261223.md`;
- **Claude's reconciliation** against his earlier decisions:
  `exchange/Claude_R052_Stage_3_Reconciliation_v0_4_20261223.md`.

**With it, under `exchange/CLAUDE_WEB_TOOLS/r052/`:** paper A's files; **new for v0.5,** `check_save_indicators.py`
(what a file's size, time and change count can and cannot show) and `check_gitignore_v0_5.py` (the ignore lines, tried
in Git); `check_query_route.py` (v0.4: what section 4 relies on in SQLite and Python, tried); and, from v0.3,
`check_single_database.py` and `check_sql_practices.py`; each with its printed output. `check_gitignore_pattern.py`
(v0.3's ignore rules) and `check_working_arrangement.py` (v0.1's two-file arrangement) are kept as history only: both
arrangements are withdrawn.

**Basis:** the position v0.4, sections 8 to 12; the owner's working concept for `DB` (the notes, 0.8) and his words of
20 to 23 December (the notes, sections 1, 3 and 3A; entries 1356, 1381 to 1398); a static reading of `a_p_r_i_r_DEV`
at `ae018694`: `installer/layout.py`, `planner.py`, `receiver.py`, `release_check.py`, `copying.py`;
`deploy/release_tools.py`, `dev_tools.py`, `tree_parts.py`, `file_form.py`; `src/research/code_identity.py`,
`installed_record.py`, `backup.py`, `method_flags.py`, `tree_lock.py`; `src/research_command.py`; and the E_68 study's
launcher and program.

**This paper proposes a change to shared software (the installer).** Under the owner's rule of 14 December that needs
a joint assessment and his formal decision. Section 6 is Claude's side of that assessment. **The reviewer's side
supports it, `installer/copying.py` included** (its focused check). His formal decision, and a separate GO to build,
are still needed.

## 1. In one page

- **The facility is a part of its own, outside `src`,** in the `DB` folder of each tree: a few supplied commands
  directly in `DB`, and the project's files in its `system` and `examples` folders. Everything else in `DB` is the
  owner's, and he works right there.
- **The installer learns to deliver it; the engine is not touched.** No forecast, score or report is made again in any
  tree, on the first release or on any later change to the database software. Every installed record and backup that
  is valid today stays valid.
- **`DB` has an approval of its own.** After the first release, a change to a loader, an SQL file or an example needs
  `Make_Installable.bat DB` and nothing else. INFRA's approval is not disturbed by it, and a change to INFRA does not
  disturb `DB`'s.
- **Unapproved `DB` software never blocks a release:** it is left out, as a method is, and everything else ships. **A
  fault in one of the two lists does stop it:** a release is made whole or not at all (his direction).
- **Two short lists in `DB` say what is installed in the other trees:** the project's, which is part of `DB`'s
  approval, and his own, which needs no approval. **A file on either list is installed as it stands and replaces
  whatever is at that path.** A file he takes off his list is simply no longer sent, and the copies already out are
  left alone.
- **He works inside the game's database** (his direction): his tables and views beside the data, in one file. Each
  build is a new file, so his research is never overwritten.
- **With no database named, a command uses the latest of the game and says which.**
- **The SQLite shell and its difference tool travel with every release,** in `DB\system\tools`; nothing is installed
  in Windows.
- **Backups carry `DB` whole,** his work included; a copy of software from a backup carries the `DB` software too.
- **The second PC is installed as any PROD,** after QA and PROD on the 3900X.

## 2. The owner's leans, and what this paper does with each

**Leans, not decisions, until he ratifies.**

| # | The question | His lean | In this paper |
|---|---|---|---|
| E1 | Where the software lives | In the `DB` folder | Route B (section 6); needs his formal decision |
| E2 | DEV's approval of it | `Make_Installable.bat DB`, with its own processes | `DB`'s own approval (6.2) |
| E3 | The SQLite shell | Ship it; anything else portable? | `sqlite3.exe` and `sqldiff.exe` shipped (section 11) |
| E4 | Backups | As recommended | Carry `DB` whole; measured at the trial |
| E5 | A copy of software from a backup | Carries the `DB` software too, to keep in step | Done (section 9) |
| E6 | Which database a command uses | The latest if none is named; none is an error | As he leans (section 4; P1) |
| E7 | The second PC | Another PROD, installed after QA and PROD on the 3900X | Done (section 12) |
| E8 | The local runner | As Claude recommended (entry 1394) | No new access; four lines (10.3) |
| E9 | The names | As recommended | Section 3, a starting point |
| F2 | May `DB_QUERY.bat` change the database by default? | As recommended: yes | Unchanged; `--readonly` made exact |
| F3 | Saving from memory finds the file changed | Save as a new stamped file | Done, and at once (section 4; P4) |
| new | Unapproved `DB` changes and a release | It does not block; no "approved" folder; the archive | 6.2 and 10.1 |
| new | What is installable | Two lists in `DB`; his files as they stand, always replaced | 3.2 |
| new | Git | Everything in DEV's `DB` but the databases | 10.2 |

**Five points remain for him to weigh, each with a recommendation** (P1 to P5; with paper A's three, eight). **P6 of
v0.5 is withdrawn:** his one rule for a file that arrives (6.4) answers it, and more simply. At ratification each
point is put to him with an example, as he asked (entry 1401).

1. **P1. With no database named, the latest is used for every command, those that write too (his lean, E6).
   (recommended; the reviewer now agrees, with the warning said)** A game's name is his request for the latest
   database of that game; no extra word is asked for. **What can go wrong, said plainly.** v0.4 argued here that
   nothing is ever overwritten and that the worst outcome was new work in the newer file. That was wrong, and the
   reviewer caught it. Once his work has been carried into a newer build, or a copy saved tonight from an older draw's
   database has become the latest by its stamp, two databases hold tables of the same name. A `DELETE FROM my_notes`
   or a `DROP TABLE` meant for one then succeeds on the other, and `DB_SAVE ... MINE` cannot bring back rows that were
   deleted. **What the design does about it:** the tool names the file it has chosen before it does anything, and the
   guide's examples of work that changes or removes things, or that must be repeatable, give the file's name. No
   prompt and no extra word. **The alternative:** a command that can write must be given a file's name. Safer against
   that slip; a long name to type at every step of his research.
2. **P2. His listed files travel in a copy of software from a backup, as the project's `DB` files do. (recommended;
   the reviewer agrees)** They were installed there by a release, the record says which they are, and "to keep them in
   step" (his words on E5) is the purpose. They travel as they stand in the backup: if one was edited in that tree,
   the edited bytes travel, and the target's record says they came from that backup. **If one that the record names is
   no longer in the backup, the others still travel and a boxed message names it** (his direction; section 9). A tree
   whose record names none of his files sends none. A copy of data alone leaves them untouched. **The alternative:**
   they travel by release only. One rule fewer in the copy; QA after a copy from PROD could then lack a script PROD
   has.
3. **P3. His listed files ship even when the project's `DB` software is left out of a release as unapproved.
   (recommended; the reviewer's proposal, and Claude's)** The two sets are independent: an unfinished loader should
   not hold back a finished query, nor the reverse. Said when it happens: his script may then arrive beside an older
   loader, or in a tree that has never had the database software at all. (A list at fault is another matter: it stops
   the release, 3.2.) **The alternative:** when the project's set is left out, his is left out too. Simpler to state;
   it couples what he asked to be uncoupled.
4. **P4. Saving back from memory: over the file it came from only when that file is an ordinary closed database
   showing no sign of change; in every other case, at once, to a new stamped file beside it. (recommended; the
   reviewer agrees, as narrowed here)** His lean on F3 was "I save as a new file". The reviewer showed earlier that a
   tool which only says "use --save-as" and ends has already lost the work, because the memory goes when the program
   does. So the tool writes the new file itself, then and there, and prints both names. **Narrowed in v0.5.** v0.4
   took the file's size, its modified time and the change count in its header as showing it unchanged. They are signs,
   not proof: in SQLite's WAL mode a committed change can lie in a companion file while the main file keeps its size,
   its change count and every byte (the reviewer's finding; shown by execution). So the original is written over only
   if, at loading and again at saving, its header says the ordinary mode, no companion file lies beside it, and the
   three signs are as they were. **The alternative, simpler and absolute:** every save from memory makes a new stamped
   file; nothing is ever written over and nothing needs checking. Each save then adds a file the size of the database
   to `DB`, and to every backup of the tree, until he deletes the older ones.
5. **P5. One more line in DEV's ignore file, for the build's own reports, which get an ending of their own.
   (recommended; the reviewer agrees to ignoring generated reports only)** He asked that Git take everything in DEV's
   `DB` but the databases "and generated working artefacts". The four lines agreed cover the databases. A build's
   validation report and a failed build's report are generated too. v0.4 proposed two patterns by their names; the
   reviewer showed that they would also have ignored a file of his such as `DB_my_draft_notes.txt`, and Git confirms
   it. So the build's two reports now end `.build_report.txt`, and one line, `/DB/*.build_report.txt`, ignores exactly
   those (tried in Git: 10.2). His own exports, notes and outputs are his, to commit or not.

**What his leans mean that should be said before he ratifies (the reviewer's request):**
- **Git.** Whatever he adds and commits in DEV's `DB` is in the repository's history from then on, readable by both
  AIs and by anyone who can read the repository. Taking a file off a list, or out of Git later, does not take it out
  of the history, of releases already made, or of backups.
- **Replacement downstream (his direction of 23 December, for both lists).** A file on either list replaces whatever
  lies at its path in QA and PROD: a copy an earlier install put there, a copy edited there since, or a file of his
  own that no install put there. The install's plan names every file it will replace and marks those the tree's record
  did not know; the install's own backup, taken before any change, holds what was replaced. There is no prompt. His
  words: "the user knows the consequence and should do their own backups of their own stuff". **Only a path that a
  list names is ever written:** a database can be on no list, and his other files under other names are never
  candidates.
- **If a file of his takes the name of a project file** (the project dropped it in DEV and he listed his own under
  that name), **and the release goes out before `Make_Installable.bat DB` has approved the project's new set,** his
  file is installed and that tree stops building databases until a release brings the project's set (6.4). Running
  `Make_Installable.bat DB` before the release avoids it: both then arrive together.
- **A fault in either list stops the release** (his direction): none is made until the list is corrected or what it
  names is restored, a release he wants for methods alone included. His reason: "I prefer a good known release without
  potential issues in it".
- **A listed folder** sends everything in it but databases and Python's caches, including a file dropped there
  yesterday. His files have no approval, so nothing holds that back; the release prints every name it carries.
- **The approval's preview of his files is for information only** (the reviewer's request). `Make_Installable.bat DB`
  prints what his list would send at that moment. It approves nothing of his and fixes nothing: what is sent is worked
  out afresh at each release, from his list and his files as they then stand.
- **Taking a file off his list stops it travelling, by a release and by a copy alike** (v0.5). The copies already out
  stay on disk, as his rule says; the other trees' records stop naming them, also when his list becomes empty.

**The alternatives to his leans, and why each was not recommended** (kept from v0.3 where still true):

1. **E1:** route C, a part under `src`: it needs an edit to an engine file, so every tree makes everything again once,
   and it changes the installed record's form. Route A, inside the reporting part: no installer change, but every
   change to the database software makes every report stale. Section 6.1.
2. **E2:** `DB`'s approval inside INFRA's (v0.3). One word fewer to remember; but then a changed example invalidates
   INFRA's approval and an unfinished loader blocks every release. He found this; the joint recommendation is his.
3. **E3:** no shell shipped (v0.3). Nothing binary in Git; but he would place it by hand in each tree, and the
   position had recommended a supplied shell.
4. **E4:** leave the databases out of backups. That needs an edit to `backup.py`, an engine file; and with his
   research inside them it would leave that research with no backup but his own.
5. **E5:** the copy leaves `DB`'s software alone (v0.3). Less installer code; a tree made by a copy could then hold
   engine and reporting software that the `DB` software there does not fit.
6. **E6:** only a database he names (v0.3). No surprise is possible; every command needs a long name typed or
   completed with Tab.
7. **E7:** a scratch copy on the i5 before any installation there (v0.3, and the roadmap). The memory question would
   be answered before the release; at the cost of a hand-made arrangement on a PROD machine.
8. **E8:** read access to the real trees for the local runner (his first lean). It relaxes three rules he set
   deliberately, and Windows would not enforce "read only". His purpose, a real final test of the loader, is met by a
   scratch tree (10.3).
9. **F2:** read-only unless he adds `--write`. Safer against a slip; every step of his own research would need the
   extra word.
10. **F3:** write over the file anyway. That could lose work done in another window meanwhile.

## 3. The `DB` folder

### 3.1 As it would be delivered (names are proposals)

```text
<tree>\DB\
    DB_BUILD.bat                                  project    build a new database of a game
    DB_QUERY.bat                                  project    run one of his .sql files; show or save the answer
    DB_SAVE.bat                                   project    back up the schema, a table, everything, or his work
    DB_OPEN.bat                                   project    say how a database stands; start the SQLite shell
    DB_PYTHON.bat                                 project    run one of his .py files with the tree's own Python
    DB_README.md                                  project    the guide
    DB_FIELD_REPORT_POWERBALL.md                  project    the dictionary to read (and one for OZLOTTO)
    DB_DIAGRAMS_POWERBALL.md                      project    the data model's diagrams and keys (and OZLOTTO's)
    DB_INSTALL_PROJECT.ini                        project    the list: what the project installs from DB
    DB_INSTALL_OWNER.ini                          his        the list: what of his own is installed (DEV only)
    DB_POWERBALL_d1596_20261223_025612347.sqlite  generated  a database: the game's data, then his research too
    DB_POWERBALL_d1596_<stamp>.build_report.txt   generated  that build's validation report
    DB_POWERBALL_FAILED_<stamp>.build_report.txt  generated  the report of a build that failed
    system\                                       project    reserved: see below
    examples\                                     project    reserved: example .sql and .py files, to copy
    (anything else)                               his        my_query.sql, my_work.sql, archived\, as he likes

<tree>\DB\system\
    (the Python programs)                         the loader, the query and save tools, the helper for his scripts
    definition_POWERBALL.sql, _OZLOTTO.sql        the CURRENT definition of each game, its version inside
    check_POWERBALL.sql, _OZLOTTO.sql             the CURRENT check queries of each game, versioned likewise
    dictionary_POWERBALL.txt, _OZLOTTO.txt        the dictionary's one source (paper A, 5.4)
    shell_start.sql                               the shell's start-up file
    archive\                                      earlier definitions, checks and dictionaries, by version (10.1)
    tools\sqlite3.exe, tools\sqldiff.exe          the SQLite shell and its difference tool (section 11)
    tools\TOOLS_SOURCE.txt                        where those two came from: version, address, digests
    I_AM_INSTALLABLE                              DEV's approval of the project's DB files (6.2)
```

- **A database's name** is the game, `d` and the last draw it holds, and the PC's local time to the millisecond
  (`yyyymmdd_hhmmssmmm`, his request). For a built database that is the build's time. Nothing is ordered
  scientifically by it.
- **A database is the facility's when it is built and his from then on.** No build, install or other supplied program
  ever overwrites, renames or removes one, with the one exception he asks for by name (`--save`, section 4). He may
  rename, copy, move or delete them as he likes; the `build` row inside still says what the file is.
- **`system` and `examples` are reserved for the project in DEV:** everything in them is the project's and is
  delivered. In the other trees the installer still acts file by file from its record, and never replaces or empties a
  folder.
- **`DB` itself is his work area,** as he agreed in concept on 22 December: he types `cd DB` once and works there. No
  compulsory folder for his files, no registration, no housekeeping, no rule for names. A match of `DB_*` is never
  taken as proof of ownership. An `archived\` folder, if he makes one, is his; it is not the project's
  `system\archive`.
- **His own files are never read, checked, moved or removed by any supplied program,** except a file he names on a
  command line or in his list. **One thing an install does do** (6.4): a file lying at a path that a release delivers
  is replaced by it, whoever put it there. Project coding practices and file-form rules do not apply to them.
- **The worked examples supplied,** each labelled exploration: missing history; draws in common between two tracks;
  unique picks, and joint successes and failures; a ranking as it stood at a past draw; leaders against a
  complementary group; a selection made through a draw D and read on later draws only, **beside the same question
  asked wrongly, so that later wins leak in, to show the difference**; a comparison on common draws against one on
  each track's whole history, with the draws left out and why; the join that multiplies rows and how to avoid it;
  **one row of every table and view, from his own database** (the position's R4 asks for an example of each; this
  gives a real one on demand, and none is printed in any document); the shell and `sqldiff.exe` called directly. Mode
  H stays out. No example starts a study or asks for an approval.
- **A built database carries a mark inside it** (`PRAGMA application_id`, and its `build` row), by which the tools
  know a database of the facility from any other SQLite file he may keep in `DB`.
- **`DB` absent, empty or full changes no forecast** (C7): no engine, method or reporting program reads it.

### 3.2 The two lists: what is installed in the other trees

**His words:** "there probably needs to be a known fixed-filename list of folder names and filenames in DB folder ...
otherwise the installer has no way of knowing what is to be installed vs my own test stuff in dev"; and "maybe even 2
.ini files so i do not muck up the system et al one."

```text
DB_INSTALL_PROJECT.ini  (the project's; part of DB's approval)      DB_INSTALL_OWNER.ini  (his; no approval)

[Folders]                                                           [Folders]
system                                                              my_research_tools
examples                                                            a\b\another_folder

[Files]                                                             [Files]
DB_BUILD.bat                                                        prize_analysis.py
DB_QUERY.bat                                                        interesting_queries.sql
DB_SAVE.bat                                                         a\b\c.d.sql
DB_OPEN.bat
DB_PYTHON.bat
DB_README.md
DB_FIELD_REPORT_POWERBALL.md
DB_FIELD_REPORT_OZLOTTO.md
DB_DIAGRAMS_POWERBALL.md
DB_DIAGRAMS_OZLOTTO.md
DB_INSTALL_PROJECT.ini
```

**Both lists, read by one small reader:**
- **A path is from `DB`,** with either slash. A file entry is that one file, at any depth, without its folder being
  listed; a name may have several dots. A folder entry is everything under it, to any depth. No wildcards.
- **Refused as an entry:** an absolute path; one that climbs out of `DB`; `DB` itself; one that passes through a link
  or a junction; one equal to another apart from case; a name Windows treats specially or ambiguously; a database.
- **Never part of a set, whichever list a folder is on:** databases (`*.sqlite` and SQLite's three companion files),
  Python's caches, and a file still being written. **A file renamed to hide what it is cannot be recognised;** no
  promise is made to detect private content.
- **The two must not overlap.** An entry of his that is, lies inside or contains one of the project's is a fault of
  his list. That also keeps a file of his from standing in for a supplied program.
- **A new file in a listed folder is in the set from then on,** with no further step: a new definition, an archived
  one, a new example; or, in a folder of his, whatever he puts there.

**What is different between them:**

| | The project's list and files | His list and files |
|---|---|---|
| Kept up by | the project, as software | him, in DEV |
| Approval | `Make_Installable.bat DB` (6.2) | none; touches neither approval |
| Coding practices, file form | apply | do not apply |
| In a release | only when approved as they stand | as they stand at that moment |
| Arriving in another tree | **replaces whatever is at that path** (6.4) | **replaces whatever is at that path** (6.4) |
| Taken off the list | **removed** from the other trees (6.4) | **left where it is;** no longer sent or named |
| Listed again later | as any arriving file | replaced, whatever became of the copy |
| The list itself | travels: it is a project file | stays in DEV: it is DEV's input to a release |

- **"Installed or replaced, always" is his rule (entry 1398):** "the user knows it is replaceable by an upgraded
  version." No register of his files' history, no special rule for a clash, no prompt. Claude's narrower proposal of
  entry 1397 is withdrawn. **From 23 December it is the rule for the project's files too** (his direction; 6.4).
- **A list at fault stops the release. A list is never read as empty, and a release never carries part of a set** (his
  direction of 23 December: "I prefer a good known release without potential issues in it").
  - **Either list** that cannot be read, has a bad entry or an overlap, or names a file or folder that is not there:
    `Make_Release.bat` refuses, names the list and the entry, and makes nothing. He corrects the list, or restores
    what it names, and runs it again. (A project file that is required is not dropped from the list merely to ship.)
    (For the project's list, `Make_Installable.bat DB` has by then said the same and written no approval.) v0.5 made
    the release and left that set out.
  - **What that costs, said plainly:** a wrong line in either `DB` list holds up every release, one he wants for
    methods alone included, until it is mended.
  - **Not a fault: the project's `DB` files changed and not yet approved, under a sound list.** They are left out and
    said, and the release is made (his lean of 23 December, unchanged; 6.3).
  - **Not a fault: his list absent, with no entry, or naming only an empty folder.** That is a selection of none, and
    it is delivered as one: the release says "his files: none selected". A tree that installs it stops naming any file
    of his in its record; nothing is removed from any disk.
  - **So every release made with the facility carries his selection,** which may be none. A release made before the
    facility carries nothing of `DB` and changes nothing of it.
- **What a tree other than DEV shows as "installed":** its own record of what arrived (section 7), never DEV's list.

## 4. The commands

Each BAT is thin, in the form of the existing launchers: it finds the tree as the folder above `DB`, uses
`.venv\Scripts\python.exe` of that tree with `-I -B -u`, refuses plainly if the settings, the Python or its program is
missing, and passes the exit code back.

**Naming the database (his lean, E6).** Where a command takes `<database>`, he gives a file's name (or path), or a
game's name. **A game's name means the latest database of that game in `DB`.**
- **"Latest" is by the stamp in the file's name,** among files directly in `DB` whose names have exactly the built
  form `DB_<GAME>_d<draw>_<stamp>.sqlite`. Failure reports, files in subfolders and files he has renamed are not
  candidates; a renamed file is still reached by its name.
- **None is an error,** and so is a candidate whose inside does not say that game. Nothing falls back silently.
- **It says which before it does anything:** the file, the game, the draw it runs through, the stamp in its name and
  the stamp of the build that made it.
- **Two different "latest"s, said when they differ.** A copy saved today from an older build has a newer stamp than a
  database built yesterday through a later draw. The stamp wins, because the file he saved last is where his work is;
  and one line says that a database through a later draw exists.
- The same choice is offered to his Python scripts: the helper takes a file or a game's name.

1. **`DB_BUILD.bat POWERBALL | OZLOTTO | BOTH`** runs paper A's loader (its section 7) and makes a new database.
   - It enters the tree (`enter_tree`: the settings and the folders), checks that the Python running is the tree's own
     (the check `research_command.start` makes; `enter_tree` does not make it), takes the tree's lock for the whole
     build, and in a QA or a PROD checks the installed software against its record (`installed_record.check`), as the
     E_68 study's program does today. DEV has no record and needs none.
   - **In a QA or a PROD** it then checks the project's `DB` files against `DB`'s record (section 7), so that a build
     there is made by the software that was installed. **In DEV there is no installed record:** the build runs the
     project's working files as they stand, approved or not, and records the fingerprint of exactly those files in the
     database. (v0.4 said a build "is always made by approved software"; in DEV that was never so. Approval governs
     what a release carries, not what DEV may build.) The project's list says which files those are; if it is at fault
     in DEV, the build says so and stops. In every tree the build checks that this software fits the tree's reporting
     part (section 9). **His own files, and his list, are not looked at:** an edit of his in a PROD never stops a
     build.
   - With `BOTH`, each game has its own outcome; a game that succeeded keeps its new database; the exit code is
     nonzero if either failed.
   - Before it starts it says what it will do and, from the trial's measurements, about how long.
   - A research job that starts while a build holds the lock is refused in the ordinary way, and the reverse.
   - It writes nothing outside `DB`, apart from the tree's lock file while it runs. It writes no line to the job log:
     a database failure stays apart from the research job's outcome (F8).
   - It ends by naming the new file, and reminds him that his research in an earlier database is still there and how
     to carry it over (`DB_SAVE.bat ... MINE`).
2. **`DB_QUERY.bat <database> my_query.sql [--readonly] [--csv out.csv] [--memory [--save | --save-as new.sqlite]]`**
   runs the SQL in a file of his against a database, and prints the answer as a table or saves it as a CSV. The SQL
   may create and fill his own tables. Loading his saved work into a newer build is this command, with his
   `my_work.sql`. **This is the answer to his D7 question:** any `.sql` file he keeps can be run this way, or with
   `.read` in the shell.
   - **All or nothing, defined.** The tool itself begins one transaction, runs the file's statements one by one inside
     it, and ends it. While the file runs, SQLite is told to refuse any statement that would begin, commit or roll
     back a transaction, set a savepoint, attach or detach a database, or change a setting that cannot change inside a
     transaction; such a file is refused at that statement and nothing of it is kept. (Python's own "run a script"
     call commits first, and is not used for this. Both facts are shown by execution: `check_query_route_output.txt`.)
     Before the commit: no foreign key is broken, and **each view that the file itself made is tried,** so that
     carried work naming a table or a field the new build lacks stops the load by name. Views of his already in the
     database are not tried: one unfinished experiment does not stop an everyday query (v0.4 tried them all). **What
     this catches is what SQLite can see:** a name that does not resolve, a reference with no parent, a name already
     taken. A supplied table that keeps its names and changes its meaning passes; the definition's version is how he
     sees that (paper A, section 8). **The promise is about the database, not about a file.** With `--csv` the answer
     is written to a temporary file before the commit and given its name only after it, as a release ZIP is. If the
     answer cannot be written, nothing is kept in the database. If the commit fails, the database is as it was and no
     CSV is made or replaced. If the commit succeeds and the file cannot then be given its name (the earlier CSV is
     held open by another program, say), the tool says so plainly: the change to the database is kept, and the answer
     is in the temporary file it names. Work that needs its own transactions, a `VACUUM` or an `ATTACH` is done in the
     shell or in a script of his, where he has full control.
   - **`--readonly`, and what it is not.** The named database is opened read-only by SQLite itself, so statements that
     change it are refused; attaching another database is refused; and extensions cannot be loaded (shown by execution
     for the first two). `--save` and `--save-as` are refused with it, in memory too. **It is for running SQL he did
     not write, after reading it. It is not a sandbox:** it covers what is run through `DB_QUERY.bat`, not the shell
     (`DB_OPEN.bat`), which has commands of its own that write files, and not a Python script. Neither AI's SQL is
     ever run automatically: he reads it, runs it and returns what he chooses.
   - **A name that does not exist is an error.** No supplied tool ever makes an empty database by opening one.
   - **`--csv`** takes the result of exactly one statement that returns rows, and refuses otherwise. Text is quoted,
     numbers are not, and NULL is an empty field, so NULL and empty text can be told apart. **It writes a new file, or
     replaces an earlier file whose name ends `.csv`; any other existing file is refused, and so are the database and
     the SQL file it was given, under any name or ending.** So a slip in the name cannot write over a database or his
     saved work. An earlier CSV that he names is his to replace; that is not guarded against.
   - **`--memory`** works on the whole database in memory. **First the size check (his yes, entry 1384):** the
     database's size (the larger of the file's size and its page size times its page count) against 75% of the PC's
     installed physical RAM; equal passes. **It says which figure it used:** installed RAM; or, if Windows cannot give
     that, the RAM Windows reports as usable to it, named as such; never free RAM. If neither can be read, memory is
     declined, with the reason, and the SQL can still be run on the file. It is a guard, not a guarantee: his queries'
     working memory comes on top. The trial measures the real peak. The load is made by SQLite's own copy route, so it
     holds every committed change wherever that lay (shown).
   - **Saving back from memory (P4)** happens only with `--save` or `--save-as`, only after every statement succeeded
     and was committed, and never after an error. With neither, the tool says at the end that the changes were not
     kept.
     - **`--save`:** the memory copy is written by SQLite's own copy route to a new file beside the original, checked
       sound, and then put in the original's place in one step, so a save that fails part way leaves the original as
       it was. **That is done only for an ordinary closed database that shows no sign of change** (narrowed in v0.5).
       At loading and again at saving: its header says the ordinary journal mode, not WAL; no companion file
       (`-journal`, `-wal`, `-shm`) lies beside it; and its size, its modified time and the change count in its header
       are at saving what they were at loading. **If any of that is not so, or cannot be read, the save goes at once
       to a new stamped file** `DB_<GAME>_d<N>_<stamp now>.sqlite`. The saver then neither replaces the original nor
       touches its companion files, and both names are printed. (The header says which mode a file is in; it cannot
       say whether another program has the file open.) The `build` row inside keeps the stamp of the build that made
       the data.
     - **Those are signs, not proof** (the reviewer's finding; `check_save_indicators_output.txt`). Tried: with the
       file in WAL mode, a committed change lay in the companion file while the main file kept its size, its change
       count and every byte. That is why WAL mode, or any companion file, sends the save to a new name whatever the
       three signs say. No supplied tool sets WAL mode; the shell or another program of his can.
     - **What this does not promise.** It cannot see a writer that changes the file in the instant between the check
       and the replacement. Single access is his own working convention (his words: "our db is single access"); no
       lock is put on his work. If he wants no doubt at all, `--save-as` always makes a new file.
     - **`--save-as`** never writes over an existing file.
     - **If the save itself fails** (a full disk), the tool says so plainly, the original is untouched, and the exit
       is nonzero. A one-shot command cannot then offer another place while the memory still holds the work. For a
       long session whose work must not be lost, a script of his through the helper can catch the failure and save
       elsewhere; the guide says so.
3. **`DB_SAVE.bat <database> SCHEMA | TABLE <name> | ALL | MINE [<file to write>]`** backs up, as paper A's section 8
   sets out: the schema as SQL; a table as a CSV; the whole database as a second file; or his own work alone as SQL.
   `ALL` is made by SQLite's own means and is a consistent copy even while the database is open. It never writes over
   a file that exists.
4. **`DB_OPEN.bat <database>`** prints the status lines below, then starts the shipped shell,
   `system\tools\sqlite3.exe`, on that database with the supplied start-up file (his foreign-key and trigger settings;
   box mode with headings, as he prefers; NULL shown as a word). It shows the shell's own SQLite version beside
   Python's. Only that file is started, by its full path: a `sqlite3.exe` elsewhere on the PATH is never picked up.
   **An in-memory route for the shell stays tabled until after the trial** (his word, entry 1383): not designed here,
   not rejected.
5. **`DB_PYTHON.bat my_script.py ...`** runs a script of his with the tree's Python. The examples show the three lines
   that give a script a ready connection from the supplied helper (`connect(database, memory=True)`, with the same
   size check, and `readonly=True`), and the lines that save a session in memory back. The supplied modules are found
   before anything in his own folder, so a file of his with the same name as one of them cannot take its place.

**The status lines, at every opening by a supplied tool** (F3 of the position). No lock is taken or held for a session
(F1). If the tree's lock file shows the tree is busy, the comparison says "not checked".

```text
DB_POWERBALL_d1596_20261223_025612347.sqlite   (the latest POWERBALL database in DB, by the stamp in its name)
  built 20261223_025612347 in DEV at E:\...\a_p_r_i_r_DEV: POWERBALL through draw 1596
  accepted results     matches
  science identity     matches
  report inventory     differs
  reporting part       matches
  database software    matches
```

- **Five comparisons, as in paper A's 7.4.** (One sentence of v0.3 here still said "four small markers"; removed.) The
  reporting part is compared even where no CSV is loaded, because its code made the stored CALC values.
- The words are `matches`, `differs`, `not loaded` and `not checked`. Each is what the comparison of that one marker
  found. Missing evidence is never called a match. "Differs" does not say why.
- **The first two lines are two different things:** the file that was chosen, and the build that made its data.
- It is a comparison at opening: not a guarantee that every file is intact, and no query is policed. It compares the
  `build` row with the tree; it does not inspect his research or whether he has changed the data.
- A database that differs can still be examined and worked in. A reviewed study must use a current one, as built (C7;
  paper A, section 8); that is the study's own check, when there is such a study.

## 5. How the owner works: in the game's database (paper A, section 8)

Paper A's section 8 has the arrangement, the backing up and the consequences. For delivery it means:

- **One file to open, one to load into memory.** The supplied helper and the start-up file set his foreign-key and
  trigger settings on every connection, since SQLite keeps them for a connection only.
- **A new build is a new file.** To go on with earlier research in it: `DB_SAVE.bat <old> MINE my_work.sql`, then
  `DB_QUERY.bat <new> my_work.sql`. Two commands, when he chooses; nothing does it for him. The second is all or
  nothing.
- **An old database stays usable** for as long as he keeps it, whatever the tree's software has become since:
  `DB_QUERY`, `DB_SAVE` and `DB_OPEN` need nothing of the reporting part.
- **v0.1's two-file arrangement is not offered** (his direction, entry 1381).

## 6. Delivery: the route, the approval, the release and the install (Claude's side of the joint assessment)

### 6.1 The routes compared

| | Route A: in the reporting part | Route B: its own part in `DB` | Route C: a part under `src` |
|---|---|---|---|
| The position's name | P2 | P3 | P1 |
| Engine files edited | none | none | `code_identity.py`, `installed_record.py` |
| Forecasts made again, once | no | no | yes, in every tree |
| Reports made stale by each change | yes, all | no | no |
| Installer and DEV tools changed | no | yes | yes |
| Installed record's form | same | same, plus `DB`'s own | changed |
| Commands at hand in `DB` | not delivered | delivered | only with B's work too |
| An approval of its own | no | **yes** | possible |

**Recommended: route B** (his lean, E1; the reviewer's independent reading agrees).

1. **Route A** is the smallest change, but the reporting part has one fingerprint over all its files, so every change
   to a loader or an SQL file would make every report in every tree stale, and the database is built from those
   reports.
2. **Route C** puts the software under `src`. `code_identity.infrastructure_files` walks everything under `src` but
   the method families, the updater and the reporting part, so a new folder there is part of the engine until
   `code_identity.py` is edited to set it apart, and that edit is itself a change to the engine: every tree makes
   everything again. The installed record would need a fifth part, and `installed_record.read_record` accepts exactly
   four today.
3. **Route B** changes the installer and DEV's tools, which are not the engine. The build checks its own software when
   it runs, which is the only time it matters.

### 6.2 An approval of `DB`'s own, apart from INFRA (his idea of 22 December; the joint recommendation)

**His words (16:58, 22 December):** "a separate category for DB stuff maybe "DB" or something, similar in some ways to
INFRA ... which the installer recognises as separate and does separate things with". **And on 23 December,** on
whether unapproved `DB` changes should block a release: "No it should not block, it is a bit free-form."

- **`Make_Installable.bat DB`** in DEV reads the project's list, works out one fingerprint over the files it resolves
  to (each file's path and bytes, the list itself among them), and writes it into `DB\system\I_AM_INSTALLABLE`. The
  flag is not part of its own fingerprint. It prints what it has approved and, for his information only, what his own
  list would send now: that preview approves nothing of his and fixes nothing (section 2).
- **INFRA's approval is left exactly as it is:** the same five fingerprints (`layout.approval_fingerprints`), the same
  flag in `src`, the same word. `DB` is not added to it, nor to the four parts of the installed record, nor to
  `tree_parts.infrastructure_paths`.
- **Three separate tests, each to be shown at stage 4** (the reviewer's wording): the two approvals do not disturb one
  another; `DB`'s delivery is optional in any release; nothing of `DB` makes a forecast again.

| What changes in DEV | INFRA's approval | `DB`'s approval | A release then |
|---|---|---|---|
| The installer learns to deliver `DB` (once) | given again | given first | carries both, each verified apart |
| Project `DB` software, or the project's list | unchanged | given again | leaves it out until then; all else ships |
| His list, or a file it names | unchanged | unchanged | carries his set as it stands |
| His unlisted files; generated databases | unchanged | unchanged | not affected |
| The installer alone, later | given again | unchanged | carries both |

- **"Project `DB` software"** is any file of the project's set: SQL, a program, an example, a tool, the archive.
- **Forecasts and scores are made again in none of these cases.**
- **No "approved" folder** (his question of 23 December): a flag fixes which bytes are approved, and anything else in
  the folder that differs is simply not approved yet; a second copy of everything would be one more thing to keep in
  step.
- **The first release is the one exception to "INFRA is not disturbed":** it changes the installer, and the
  installer's fingerprint is one of INFRA's five. So INFRA is approved once more at that release, as for any installer
  change.

### 6.3 What a release holds, and its own check

- **`Make_Release.bat` refuses as it does today** (INFRA not approved as it stands; the environment), **and for one
  new reason: a `DB` list at fault** (3.2; his direction). v0.5 had `DB` add no refusal.
- **The project's `DB` files:** included, with their flag, if the flag's fingerprint is that of the files as they
  stand; otherwise **left out and said**, as an unapproved method is: "left out: the database software (not approved
  as it stands; Make_Installable.bat DB)". Every other approved part ships.
- **His files:** his selection, each file named in the release's printed lines. It may be a selection of none (3.2).
- **`RELEASE.json` says what it carries of each:** the project's set or not, with each file's SHA-256 and the set's
  fingerprint; and his selection, each file with its SHA-256. Its form name moves on, so that the two forms can be
  told apart. A release with no project set and no file of his is an ordinary release.
- **The release's own check** (`installer/release_check.py`) verifies each set it carries, bytes against digests, and
  the project's fingerprint against its flag. A release whose `DB` files fail that check is refused whole, as for any
  other part.

### 6.4 What an install does with them

- **It acts on named files only,** from the release's lists and the tree's own record (section 7). It never replaces,
  empties or removes a folder, and never touches a file that neither names.
- **The project's files:** a file not there is added; one that differs is replaced; one the previous record names and
  this release's set no longer brings is removed (unless his selection in the same release brings that path: it is
  then his, below). **A release that carries no project set changes none of them and leaves that part of the record
  alone,** but for a path that a file of his takes over (below): absence is never read as removal.
- **One rule for a file that arrives, from either list (his direction of 23 December):** it is put in place, and
  whatever lies at that path is replaced, whether or not this tree's record names it and whether or not it differs.
  The plan names every file it will replace and marks those the record did not name; that is information, not a
  prompt. So a first install, an install over a lost record, and an install run again after it was stopped between its
  files and its record all go through without a stop. (v0.5 stopped at a different file the record did not name, and
  made a separate point, P6, of an identical one.)
- **What keeps that safe:** only a path that a list names is ever written (each file is written through a temporary
  file with a fresh name of its own beside it, never a fixed name that a file of his could already bear;
  `planner.copy_file`'s `<name>.writing` is not used for `DB`); a database can be on no list; and an established tree
  is backed up before any change, so what was replaced can be had back. **A folder is never removed to make way for a
  file, nor a file for a folder:** the install refuses at its plan and names it.
- **His files:** each is installed or replaced, always, and the plan names every replacement. None is ever removed by
  an install.
- **His selection becomes that tree's record of his files, exactly:** the names this release brought; none, if it
  brought none. A file of his no longer among them stays on disk and is no longer named. **A change of those names
  alone is work for the plan,** shown and carried out as any other, even when no file's bytes change.
- **Each path has one owner in the record: the list that last delivered it** (the replacement is his direction; the
  record's part is Claude's addition, which he accepted). If a file of his arrives at a path the record gives to the
  project (the path passed to him in DEV, and the project's set did not come in this release), it replaces the
  project's file, and the record moves that path from the project's section to his. A later project release therefore
  does not remove it as a file the project no longer supplies. The reverse is the same: a project file arriving at a
  path the record gives to him takes the path over. The plan names each such change ("now the owner's; was the
  project's"). No path is ever in both sections. (v0.5 held his whole set back in the first case.) **A file an install
  delivers is in exactly one section. A file merely left on disk may be in neither: that is a local file, and
  intended.**
- **When his file takes a project path and no project set comes with it, the tree no longer holds the set that was
  approved** (the reviewer's finding; v0.7), though every remaining file still matches its digest, and the same when
  his bytes happen to be the project's. His file is installed all the same. The record keeps the approved set's
  fingerprint and does not work out a new one for the remainder. The plan says, in the boxed form, that the takeover
  breaks the approved set and what follows: **`DB_BUILD.bat` refuses in that tree** (section 7), **and a copy from its
  backup does not carry the remainder as the project's software** (section 9), until a release brings the project's
  set. A project set that then arrives without that path puts things right and does not remove his file. His files
  travel throughout. No science is touched.
- **Before any change** the plan is shown, the comparison is made again under the tree's lock, and the tree's ordinary
  backup is taken, as for any install. A change to either `DB` set alone is a change worth that backup. The files are
  verified before the record is written.
- **A fresh tree that is paused** for its environment holds nothing of `DB` until stage two.
- **After it,** the tree's job runs as after any install and finds nothing owed on `DB`'s account.

### 6.5 What changes, file by file (all to be built and reviewed at stage 4; none of it is engine)

- **One small reader of the two lists,** used by DEV's approval and release tools, and by the build in DEV, where
  there is no installed record (the project's list only: a build never reads his).
- `deploy/dev_tools.py` and `deploy/dev_command.py`: the word `DB` for `Make_Installable.bat`.
- `deploy/release_tools.py` (`members_and_document`): the two sets in the release's members and in `RELEASE.json`; the
  lines that say what was left out. `refusals` gains one reason: a `DB` list at fault (3.2).
- `installer/layout.py`: the release form's new name; the names of `DB`'s flag and record. **`PARTS`, `part_files` and
  `approval_fingerprints` are not changed.**
- `installer/release_check.py` (`form_problems`, `expected_files`, and a check of each set carried).
- `installer/planner.py`: the plan for each set (add, replace, remove; refuse only a folder in a file's way), counted
  in `Plan.anything`, shown, and carried out by named files only. A `DB` file is written through a fresh, exclusively
  made temporary file beside its target.
- `installer/receiver.py`: the two sets in the comparison made again under the lock; a change to either alone worth a
  backup first; verification; `DB`'s record written after it.
- `installer/copying.py` (**added by his lean on E5**): `software_record_problems`, `plan_copy`, `plan_lines`,
  `copy_software` and the checks before and after, for a copy of software from a backup (section 9).
- `deploy/file_form.py` and the file-form standard: `.sql` as project text; the two shipped tools as binary, by their
  exact paths (10.1).
- DEV's own `.gitignore` (10.2). The operations manual (10.4).

**What it does not change:** any file under `src`; the launchers at the tree's root; `records\INSTALLED.json` and its
reader; the backup program; any method.

**Effects on other methods and on existing science: none expected.** The engine's, every method's, the updater's and
the reporting part's fingerprints are computed over files this route does not touch
(`code_identity.infrastructure_files` walks `src` only, and passes the flag files over). Stage 4 proves it with a
test: all four kinds of fingerprint before and after are equal, and C7's test passes. **The reviewer's independent
reading agrees** (both reviews), and its focused check gives its side of the joint assessment in support of this
section, `installer/copying.py` included.

**What does change, and is meant to:** the installer's own fingerprint, the release's identity, and INFRA's approval
once (6.2). **No promise of nothing to do:** the job that follows an install still deals with anything already owed.

**Not yet confirmed, and said so:** that nothing in the receiver's handling of a fresh or paused folder is disturbed
by a `DB` folder arriving at stage two (read: `find_target` treats an established tree by its settings and `src`, so a
further folder is accepted). To be shown by test.

## 7. The installed record (F4): nothing valid today becomes unreadable

- **`records\INSTALLED.json` keeps its form, and the program that reads it is not changed.** So yesterday's record
  still reads, `check_older` still has its previous release to compare, and yesterday's backup still passes the copy's
  checks.
- **`DB` gets a record of its own, `records\INSTALLED_DB.json`,** written by the receiver after it has verified its
  work, in the project's text form. **Two sections, each with its own origin,** because one release may bring one set
  and not the other: the project's (the release it came from, its fingerprint, each file with its SHA-256) and his
  (where they came from, a release or a copy from a named backup; each file with the SHA-256 of the bytes actually put
  there). **His section is exactly his last delivered selection** (6.4): it may name no file. **No path is in both
  sections.** The record is the installer's own, in the tree's `records` folder, outside `DB`: no list can name it,
  and he never has to keep it.
- **The first install into a tree that has no such record** treats both sets as not yet there. It is not an error, and
  it is how every existing tree first receives the facility.
- **A previous record that is missing or damaged stops nothing:** every arriving file is put in place and the record
  is written afresh from what was delivered. What cannot then be done is the removal of a project file that the
  release no longer supplies, since nothing says it was the project's: such a file stays, as a local file, and the
  plan says that nothing could be removed. (This is the receiving tree's record. A source backup whose record cannot
  be read is section 9's.)
- **In a QA or a PROD, `DB_BUILD.bat` checks the whole recorded project set, its membership and its bytes, against the
  fingerprint that was approved** (the flag itself left out), and refuses on a difference: a file changed, a file
  missing, or a path since taken over by a file of his; with the remedy: a release that carries `DB`, installed. **DEV
  has no record:** the build there runs the working files and records their fingerprint (section 4). **"Built by the
  software that was installed and verified" is therefore said of a QA or a PROD only.** His section is never used to
  refuse anything, and no build reads it or his list.
- **What his section is for:** it says what arrived and from which release, and it is how a copy of software from a
  backup knows which files of `DB` are installed things and which are local to that tree (P2). It decides no
  replacement.
- **Querying checks nothing of this.** The status lines show whether the software that built the database is the
  software now present.

## 8. What makes what again (F5)

| A change to | Forecasts and scores | Reports | The marker that then differs at opening |
|---|---|---|---|
| The project's database software | not made again | not made again | database software |
| The reporting part | not made again | made again | reporting part; then the report inventory |
| The engine | made again | follow the science, as today | science identity; then the inventory |
| A method | that method's, made again | follow the science, as today | science identity; then the inventory |
| The accepted results (a new draw) | the new draw's, made | the new draw's, made | accepted results, and the others |
| The installer alone | not made again | not made again | none |
| His own files, delivered | not made again | not made again | none |

- An install runs the tree's job afterwards, as it does today; after a change to the database software alone it finds
  nothing owed.
- **No database is ever built by itself, and none is changed by any of these.** v0.3 said that after any change "the
  databases he has say `differs`"; that is not so for the last two lines, and each marker is in any case compared
  afresh at opening, not predicted here.
- A new column in a report is a change to the reporting part and to the database's definition together: one release
  carries both, and a test in DEV fails until they agree (paper A, 4.6).

## 9. Copies, backups and restores (F6)

- **A backup** is the whole tree in one ZIP (`backup.files_to_back_up` leaves out only the Python environment, the
  lock and Python's caches). So it carries `DB` whole: the software, his files, and **every database he keeps there,
  his research in it, which is thereby protected** with no step of his (his lean, E4). The cost is size and time on
  every backup, after every job, **for each database kept**. Stage 5 measures one database's share, the staging space
  a copy from such a backup needs, and a restore.
- **What a tree backup cannot promise** (the reviewer's B6): it copies files as they are. A database that a session is
  writing at that moment can be copied half-changed. So the guide says plainly: close what is writing before a job is
  due; a later backup is sound only under the same condition; and for work that matters, `DB_SAVE.bat ... ALL` makes a
  consistent copy by SQLite's own means at any time. No engine change is made for this.
- **A restore of a tree from its own backup** (the whole backup unpacked into an empty folder, his last-resort case)
  brings `DB` back as it was: software, his files and his databases.
- **A copy of data** (`copy_data`) replaces named results and records only. `DB` is not touched. The databases there
  are then out of date, and the next opening says so.
- **A copy of software, or of both, now carries the installed `DB` files too (his lean, E5; `copying.py`).**
  - **Which files:** those the backup's own `records\INSTALLED_DB.json` names: the project's section, and his (P2).
    **A record that names none of his sends none, and the target's record then names none** (its files stay on disk):
    a selection of none travels as any other. A backup carries the selection of its own day, never DEV's list of
    today. The backup's `DB` folder is never walked: a database, a report or a local file of that tree is never taken
    for software.
  - **Checked in the staged backup before anything changes** (his direction of 23 December: the target is expected to
    become a software clone of the source, and where it cannot, a message that cannot be missed says so):
    - **the project's `DB` files, as one set:** the whole recorded set, its membership and its bytes, against the
      fingerprint its record holds. If a file is missing or differs, or a path of the set has since been taken over by
      a file of his, the project's `DB` software is not carried, and the target keeps what it has, and its record of
      it, **subject to any file of his that actually arrives over one of its paths in this same copy:** 6.4 then
      applies, the target's set is no longer the approved one either, and the one box says both. Where a member of the
      set is missing and its path cannot be told from the fingerprint, the box says that the set is incomplete and
      guesses no name. The programs work only as a matching set. (For the main software the copy goes further and
      refuses outright when a file does not match its record: `copying.copy_from_staged`);
    - **his files, one by one:** each is carried as it stands in the backup, edited there or not, and the plan says
      which differ from what was installed there. **One that the record names and the backup no longer holds is
      skipped, and all the others are carried** (v0.5 carried none). A copy of it already in the target is left as it
      is;
    - **a skipped path is left wholly alone by that copy** (the reviewer's finding; v0.7): it is not written, **and it
      is not removed as a file the project no longer supplies, even where a new project set arrives without it.** Its
      entry in his section goes. An entry the target's own project section still has for it stays only where no new
      project set arrived. Nothing changes hands without a delivery. The file may then be in neither section. A copy
      that skips every file of his still brings his section up to date;
    - **the target's record then says what was actually put there:** each of his files with the SHA-256 of the bytes
      delivered and, as their origin, this backup by its name, with the release the source tree had them from. A file
      that was skipped is not named in his section. A digest from the original release is never written against bytes
      edited since.
  - **The message, whenever the target's `DB` software will not be a full clone of the source's:** in the plan, before
    anything changes, and again at the end, as one box however many things it has to say. The words are an example of
    the end's; the plan's say what will be copied, and neither says "everything else" where the project's set was
    withheld too; the other case says that the project's `DB` software was left out, which file was missing or
    changed, and that the tree keeps the `DB` software it had.

```text
*****************************************************************************
  NOT A COMPLETE CLONE of the DB software in this backup
    1 of the owner's files is named by the backup's record and is not in it:
        old_query.sql
    Everything else was copied. A copy of it already in this tree is left
    as it is.
*****************************************************************************
```

  - **What "clone" does not reach:** only files that arrived by a release or by an earlier copy are known as software.
    A file he made directly in the source tree and never listed in DEV stays behind; listing it in DEV is how it
    travels.
  - **A backup from before the facility** has no such record: the copy carries no `DB` software, leaves the target's
    `DB` as it is, and says how a tree gets it (a release that carries `DB`). **A record that is there and cannot be
    read** is a fault of that backup and is not taken for "no record", nor for a selection of none: the boxed message
    says so before any change; no `DB` software is moved; both sections of the target's record stay as they were; and
    the main software, if it passes its own checks, is copied.
  - **Older and newer:** the `DB` software's release is compared with the target's as the main software's is, under
    the same `--older` rule, even when the main software is the newer; an older one may lack later archived
    definitions, and the plan says so.
  - **At the target** the same rules as an install apply (6.4): named files only; the plan shown, made again under the
    lock, the backup first, verification, the record written.
- **Nothing else of `DB` moves in any copy:** his unlisted files, every database, reports and his `archived\` stay
  where they are. (A file he has listed travels wherever it lies, under `archived\` too.)
- **After any copy, two records that each match do not show that the two fit** (the reviewer's B8). So the build
  checks what it depends on before it loads anything: the formats of the lists and the inventory it reads; that the
  reports' columns are the definition's; and **what the reviewed functions it calls actually answer:** each is tried
  on a small invented input with a known answer, since a function can keep its name and arguments and change what it
  returns. On a mismatch it loads nothing and names the remedy: **a release that carries a matching `DB`**, installed.
  (v0.3 said "the release's installer"; a release that left `DB` out could not be that remedy.)
- **None of this stands between him and an old database.**

## 10. File form, Git, the runner's rulebook, the manual

### 10.1 The project's SQL: its form, its practices, its versions and their archive

- **The project's `.sql` files** are project text: UTF-8 without a signature, CRLF, like the Python files. The checker
  refuses any kind it does not know, so this needs one line in `deploy/file_form.py` and an amendment to the file-form
  standard in `doc/`, for the owner's ratification. The check is given the project's set (3.2), so it reads those
  files of `DB` and nothing else there.
- **The two shipped tools are binary,** allowed by their exact paths (`DB\system\tools\sqlite3.exe`, `sqldiff.exe`),
  not by a general rule for `.exe`.
- **Generated databases are binary and are not software;** they and his own files are outside every file-form rule.
- **Every project `.sql` file opens with a plain-English header** (his yes, entry 1386): what the file is for; which
  game and which version; which part of the design it carries out; what runs it, and after what; whether it is written
  by hand or made by a tool, and which. The files a tool makes carry it too. The sketch v0.3 has one.
- **Four practices for the project's SQL** (his yes, entry 1388):
  1. it always names its fields: every INSERT lists them, and no supplied view says `SELECT *`;
  2. text in single quotes only; and the supplied tools switch off SQLite's acceptance of double-quoted strings while
     they run the project's SQL, so that a misspelt name is an error and not a silent string. His own sessions are
     left at SQLite's default. **To be confirmed in the trees:** that the Python there can switch it off (it needs
     Python 3.12 or later) and that the shipped shell can; where a route cannot, the test of point 4 is what holds the
     rule;
  3. the guide has a short page on where SQLite differs from Access, SQL Server and Oracle;
  4. one small test in DEV keeps these rules, and that no name is an SQLite keyword. No linter is added.
- **Versioned create AND check files, and an archive of their predecessors (his words, 20 December; lost by v0.3,
  found by him):** "we keep a file of table/view/constraint/etc and other sql commands we use to recreate the db and
  check it for integrity and if we need to fix anything we update and use that (versioned perhaps internally and move
  the predecessors to an archive subfolder with the old version number in the filename)".
  - **Current files, under fixed names, in `system`:** each game's `definition_<GAME>.sql` (tables, constraints,
    views) and `check_<GAME>.sql` (the check queries the loader runs, each saying what it must return), with the
    version inside: in the header, and written into every database as `PRAGMA user_version`.
  - **When a version is replaced, its files move to `system\archive`** with the game and the version in their names
    (`definition_POWERBALL_v0003.sql`, `check_POWERBALL_v0003.sql`, `dictionary_POWERBALL_v0003.txt`), in the same
    commit that brings the new version.
  - **The archive is delivered and never run.** It is there so that an old database he keeps can be understood without
    Git: its tables and views, what each field meant, and what its checks checked. A database's own `user_version`
    says which archived files are its own.
  - **No migration.** A database is never brought from one version to another; a current one is a new build.
  - It is the project's `system\archive`, part of the project's set. His own `archived\` folder, if he keeps one, is
    his.
- **Coding practices** apply to the project's Python and BAT files as they stand; for SQL, the header and the four
  practices, and a statement of what each table and each field means (the dictionary).

### 10.2 Git in DEV: everything in `DB` but what is generated (his lean; the reviewer's addendum)

DEV's own `.gitignore` (inside `a_p_r_i_r_DEV`, not the frozen top level) gains:

```text
*.sqlite
*.sqlite-journal
*.sqlite-wal
*.sqlite-shm
/DB/*.build_report.txt
```

- **The first four** ignore every database and SQLite's three companion files, wherever they lie. **The fifth (P5)**
  ignores the two reports a build writes directly in `DB`, by the ending that only they have.
- **Tried in Git itself, in a temporary repository** (`check_gitignore_v0_5.py` and its output; Git 2.43.0): all seven
  generated names are ignored; all seventeen names of the project's and of his stay eligible, `DB_my_draft_notes.txt`,
  a notes file named after a database, his own CSV and a plain `build_report.txt` among them. The same run shows
  v0.4's two patterns ignoring the first two of those: the reviewer's finding, confirmed.
- **That ending is the build's, directly in `DB`:** a file of his given the ending `.build_report.txt` there would be
  ignored by Git too, whoever made it.

- **Everything else in DEV's `DB` is eligible for Git by default,** his research, queries, experiments and `archived\`
  included. The ordinary Git work is his; no program adds, stages or commits anything for him.
- **Git, distribution and approval are three independent things.** Whether a file is in Git has no bearing on whether
  it is sent (the lists say that) or approved (the flag says that). A file of his is sent as it stands on disk whether
  or not it is committed.
- **v0.3's arrangement is withdrawn:** it ignored everything in `DB` but the supplied files, and had a test holding
  Git's files and the supplied list equal. `check_gitignore_pattern_output.txt` is the record of it.
- **The repository converts no line ending** (`* -text` in its attributes file), so a checkout gives his files and the
  two tools back byte for byte.
- **What this means for him is said in section 2** (history is permanent; both AIs can read what he commits).

### 10.3 The local runner's rulebook (I8, E8): four lines proposed, for the owner's ratification

**His question:** "How can claude code properly final-test-run a loader without it reading a real tree?" **The answer
in the rulebook as it stands:** a task may already copy DEV's `source_data`, `results\research` and job log into a
scratch tree under `D:\DELETE_ME\` and run the system there (section 2A, item 3). So a loader is tried on a copy of
live data, with all its foibles, and the real tree is never the target. His later lean: no new read access (entry
1394).

1. **Rule 5 (never read):** add every SQLite database and build report under a `DB` folder of the main repository, of
   a clone and of the real DEV tree; and the owner's own files there, unless a task file names one. A database holds
   draw values and his research. The project's `DB` files are read as the software they are.
2. **Rule 7(b) (never against a real tree):** add `DB_BUILD.bat`, `DB_QUERY.bat`, `DB_SAVE.bat`, `DB_OPEN.bat` and
   `DB_PYTHON.bat`, and the programs behind them.
3. **Rule 7(c) and section 2A, item 5:** those five may be run in a scratch tree under `D:\DELETE_ME\`, each only when
   a task file names it with its arguments. `DB_OPEN.bat` and `DB_PYTHON.bat` are run only with the file or script the
   task names; neither gives a free session. What they compute there is a rehearsal.
4. **Section 2A, item 3, one sentence more (QA and PROD):** a backup ZIP of a real tree that the owner himself has
   placed under `D:\DELETE_ME\` may be unpacked there into a scratch tree. Its settings file is written afresh, in
   full, for the scratch tree before any command (item 5 already requires it); nothing in it is run because it is
   there, his own scripts least of all; the rules on draw values and on reports stand.

No change to the permission settings in the frozen top level is proposed, and no new access to any real tree. **To be
checked before relying on line 3:** that the permission settings as they stand allow those five commands under
`D:\DELETE_ME\`. The reviewer supports line 4 as written: for a backup the owner himself has placed there, with fresh
scratch settings before anything is run.

### 10.4 The manual (I7)

`DB_README.md` is the guide: the commands, the status lines, what a database holds and lacks, old databases, his own
work and how to save and carry it, memory, the two lists, the shell and `sqldiff.exe`, the page on SQLite's
differences, and worked examples. The operations manual gains one short section that points to it, the word `DB` for
`Make_Installable.bat`, and what a copy of software now carries. The manual is a root file of the release and is no
part of the engine; its three stale lines noted earlier are put right in the same change.

## 11. Portability, and the SQLite in use (F8; E3)

- **Nothing is installed in Windows.** The supplied tools are Python programs run by the tree's own Python, which
  already has SQLite built in, and two small programs that travel with the release.
- **The two shipped tools (his lean, E3).** `sqlite3.exe`, the official command-line shell, and `sqldiff.exe`, which
  shows the differences between two databases or two tables. Both are in the official "tools for Windows x64" ZIP on
  sqlite.org's download page (version 3.55.0 when read on 23 December). That ZIP's third program, `sqlite3_rsync.exe`
  (copying a database between machines), is not shipped; nor is DB Browser, a folder of many files that he can keep
  his own copy of. **His question, "were there other things we could ship too":** `sqldiff.exe` is the one other worth
  it; nothing else in that ZIP serves this use.
- **How they get there.** Neither AI can fetch a program. He downloads the ZIP once from sqlite.org, checks it against
  the SHA3-256 the page publishes (a one-line Python command in the guide), and puts the two files in DEV's
  `DB\system\tools`. `TOOLS_SOURCE.txt` beside them records the version, the address, the ZIP's digest as published
  and as found, and the SHA-256 of each file. They are project files from then on: committed, approved with `DB`,
  verified by every release and install. A newer version is the same steps and `Make_Installable.bat DB`. Nothing is
  downloaded at an install.
- **The SQLite version is said at every build** and stored in the `build` row. STRICT tables need 3.37 or later; the
  build refuses an older one plainly. The shell's version and Python's are shown side by side at `DB_OPEN.bat`, and
  both are recorded on each PC at the trial and the release.
- **A graphical tool** of his choice (DB Browser, say) can open the same files. It adds no obligation of delivery. It
  keeps its own settings, foreign keys among them, and does not read the supplied start-up file; the guide says to
  switch them on there.
- **To be confirmed at the trial and the release:** that each of the two tools starts on each PC with nothing else
  installed.
- **The RAM a PC has** is read from Windows by Python's standard library: the installed RAM
  (`GetPhysicallyInstalledSystemMemory`); if Windows cannot give that, the RAM it reports as usable, named as such in
  the message; if neither, memory is declined and work on the file goes on. First tried at stage 4.

## 12. The trial (stage 5) and the release (stage 6), as this design sees them

- **Stage 5, in DEV, on the 3900X.** The first real build of each game; times, sizes, the backup's growth for each
  database kept; the status lines; the questions behind O2 to O5 (a lookup, a comparison on common draws, a ranking
  question at a past draw), each timed on disk and in memory. **The in-memory work is a required part of the trial,
  not an option** (his direction of 22 December): a database loaded into memory within the 75% limit, shown faithful
  (row counts of every table against the file's; SQLite's own integrity check), research tables made and filled there,
  saved back, reopened and found; the peak memory measured through loading, querying and saving; the size check tried
  below, at and above the limit. Then: a foreign key and a stored view of his; each kind of `DB_SAVE`; a second build,
  the first still there untouched, and his work carried into the second; a closed database restored from a real backup
  ZIP and opened; the dictionary's size; a five-year projection from the measured figures. **Whether memory becomes
  his routine way of working is decided after the trial.**
- **Stage 6, the release: QA, then PROD on the 3900X, then PROD on the i5** (his lean, E7), each on his ordinary
  authority. One release carries the installer's change and both sets. Each tree's first build is his command, after
  the install. No installer code goes out that stage 4 did not review.
- **On the i5 the measurements move from stage 5 to stage 6; they are not dropped.** At its first build: the time;
  each game's size against 75% of that PC's RAM; the peak; the same timed questions; both SQLite versions; the two
  tools started. If the size check declines memory there, that is the finding: work goes on with the file on disk,
  which needs no memory to speak of.
- **What his lean on E7 forgoes:** knowing before the release whether a game fits in the i5's memory. It is harmless:
  the check declines, and disk still works.
- **Two lines of the jointly agreed roadmap change with it** (the notes, 0.9), which the reviewer has agreed
  (`6f7f44dd`), for his ratification: stage 3's added line ("how the second PC takes part in the stage 5 trial without
  an early PROD installation") is superseded; stage 5's "on each machine" becomes "in DEV", with the i5's measurements
  at stage 6.

## 13. Tests at stage 4 for this paper's part (invented data, in DEV)

- **Installs:** a first install into a tree with no `DB` record; a later one; a repeat; an older release; a repair;
  `--show`; a fresh tree paused and resumed (nothing of `DB` before stage two); a plan that changed under the lock; a
  failed backup; recovery after a part-finished install.
- **The two approvals:** a change to a project `DB` file leaves INFRA approved and `DB` not; a change to an engine
  file the reverse; an unapproved `DB` left out of a release that is still made; a release with no `DB` set installed
  over a tree that has one, which keeps it whole.
- **The two lists:** in each list, a refused entry, an overlap, a list that cannot be read and a named file or folder
  that is not there: the release refused, the list and the entry named, nothing made; his list absent, empty, and
  naming an empty folder: a release made, with a selection of none; a new file in a listed folder carried; a database
  and a cache in a listed folder not carried; names with several dots and deep paths.
- **Ownership and replacement:** a project file removed only when the previous record names it and the release brings
  a project set; a project file arriving over a different file the record does not name, and over an identical one:
  put in place, marked in the plan, recorded as the project's, the earlier bytes in the install's backup; an install
  stopped after its files and before its record, then run again to its end; a missing and a damaged record (everything
  put in place, nothing removed, and said); a folder in a file's way refused at the plan with nothing changed; **a
  file of his replaced over a local edit, and over a file no record names; a file of his taken off the list left
  untouched in the other tree, and replaced again when listed again;** his unlisted files (those under `archived\`
  among them) and every database byte for byte the same after an install; a change to his list alone moving neither
  approval.
- **Nothing else moves:** a record and a backup made before the change still accepted after it; the engine's, every
  method's, the updater's and the reporting part's fingerprints equal before and after; C7: forecasts byte for byte
  the same with `DB` absent, empty, and holding arbitrary files; a research job with nothing owed after a change to
  the database software alone.
- **Copies (E5):** of software, of data and of both, from backups made before the facility and after it; a backup
  whose `DB` record cannot be read; a project file changed in the source after its install; his files carried; an
  older `DB` under a newer main software; an existing and an empty target; the staging space measured; a mixed pair
  refused by the build's own check, with the remedy named.
- **Builds:** refused when the project's `DB` files differ from their record, and not when only a file of his does;
  the tree's lock released on every ending; a second build beside a first, a new name, the first byte for byte the
  same; a failed build leaving a new failure report and no database; `BOTH` with one game failing; a reviewed function
  that keeps its name and changes its answer, caught before loading.
- **Naming the database:** the latest by stamp; none; a file of another game under a game's name; a saved copy newer
  than a later draw's build, with its line said.
- **Opening:** each of the five comparisons in each of the four words; a name that does not exist is an error.
- **Working:** `--readonly` refusing every kind of change, an attach and both save options; a file of SQL that fails
  part way, and one with its own COMMIT, each leaving the database as it was; a view of his that no longer resolves
  stopping the load by name; each kind of `DB_SAVE`, never over an existing file; his work carried to a newer build,
  with changed values, a foreign key, a trigger and a view checked after reopening, not only row counts; memory kept
  only with `--save` or `--save-as`, never after an error; **a save that finds the file changed, and one that finds it
  the same size but changed, each going to a new stamped file that is then reopened and holds the work;** a save that
  fails leaving the original whole; the size check below, at and above the limit, when Windows gives only the usable
  figure, and when it gives none.
- **Added by the focused check (each on invented data, and on the tools as built, not their parts):**
  - **his selection:** the last file withdrawn, and a listed folder emptied: the other tree's record then names none,
    the file is still on disk, and a later copy of software does not carry it; a change of names alone carried out as
    plan work; a file of his named again later;
  - **one owner for each path:** a path passed from the project to him with the project's set left out: his file in
    place, the path in his section and no longer in the project's, and a later project release leaving it there; the
    reverse; no path in both sections at any point; his files delivered beside older project software, and into a tree
    that has none;
  - **copies:** `--check` and `--show`; DATA, SOFTWARE and BOTH; a file of his edited in the source tree, carried with
    the delivered bytes' digest and the backup named; a named file of his missing from the backup: the others carried,
    the boxed message naming it in the plan and at the end, the target's own copy untouched and no longer named; a
    project `DB` file missing or changed in the backup: no project `DB` software carried, the boxed message, the
    target's kept; a selection of none carried; a listed file of his under `archived\` carried; old and damaged
    records; a changed member of the backup;
  - **the installer:** each set optional in the release's own check and in `Plan.anything`; the same plan found again
    under the lock; the backup before any change and the verification before the record; fresh, paused and established
    trees; the separate comparison for an older `DB`; no operation on a whole folder anywhere;
  - **saving back:** the original in WAL mode at loading; a companion file there by saving; each going to a new
    stamped file, with the original and its companions byte for byte untouched; a change still lying in a WAL
    companion while the copy is made, and the saved work reopened and found; the journal setting actually in force on
    each route read back, the database in memory among them;
  - **the query route:** a file whose own new view does not resolve, stopped by name; an unfinished view of his
    elsewhere, not stopping it; `--csv` refused over anything but a `.csv`, and over the database and the SQL file it
    was given, under another name too; an earlier CSV still whole after an answer that could not be written and after
    a commit made to fail; the answer left under its temporary name, and said, when it cannot be given its own; a
    read-only copy in memory;
  - **DEV and the others:** a build in DEV from unapproved working files, which succeeds and records their
    fingerprint; the same difference in a QA refused;
  - **Git:** the five ignore lines in DEV's real ignore file, against the names a build really writes.
- **Added by the check of v0.6:**
  - **a takeover with no project set:** his file installed, the boxed lines in the plan, the build refused in that
    tree, a later project set without the path putting things right and leaving his file; the same where his bytes are
    the project's; a backup of such a tree: the remainder not carried as the project's software, his files carried;
  - **a skipped path that the project no longer supplies:** left on disk, in neither section, by a copy of SOFTWARE
    and of BOTH; followed through a second backup and an onward copy; a copy that skips every file of his bringing his
    section up to date; one way of comparing Windows paths throughout;
  - **nothing unlisted written:** an unlisted `x.sql.writing` beside a delivered `x.sql` untouched; no path leaving
    the target's `DB`, for a write or for a removal; a folder in a file's way and a file in a folder's way;
  - **an install stopped between its files and its record, with a takeover in it:** finished by the same delivery
    under the existing recovery, or the backup restored, before any different plan; completion never inferred from the
    files being there;
  - **a source backup whose `DB` record cannot be read:** the boxed message, no `DB` software moved, the target's
    record as it was, the main software copied.
  - **(from the confirmation of v0.7)** a copy whose source project set is incomplete while a file of his arrives over
    a project path of the target: his file installed, the target's set no longer the approved one, both said in the
    one box; a missing member whose path cannot be told: "incomplete", and no name guessed.

## 14. What was executed, and what was not

- **Executed for this paper, on invented rows in temporary folders, on Linux with SQLite 3.53.1 and Python 3.13:**
  `check_single_database.py` (v0.2: his work inside the data database; the schema, a table, the whole database and his
  own work each written out; his work loaded into a newer build; one database worked in in memory and saved back; nine
  checks) and `check_sql_practices.py` (now on the sketch v0.3 as well). Paper A's section 11 has the model's checks.
- **Executed for v0.4:** `check_query_route.py`, 13 lines, every one yes: Python's own "run a script" call keeps what
  went before a failure, so it is not the all-or-nothing route; under one transaction with SQLite's authoriser on, a
  file's own COMMIT, BEGIN, SAVEPOINT or ATTACH is refused before it acts and nothing of the file is kept, while a
  trigger's BEGIN ... END is accepted; a database opened read-only refuses every change, and an attach; a missing name
  is an error and makes no file; the header's change count rises at a change that leaves the size the same. **One line
  first said no, and taught something:** with Python's hidden transactions left on, an INSERT into a read-only
  database was refused for the wrong stated reason, because Python's own BEGIN met the authoriser first. The tools
  therefore run with Python's hidden transactions off.
- **Executed for v0.5, on Linux with SQLite 3.53.1, Python 3.13 and Git 2.43.0, in temporary folders:**
  `check_save_indicators.py`, 7 lines, every one yes: an ordinary closed file's header says so and nothing lies beside
  it; a write in progress leaves a `-journal` companion; in WAL mode a committed change, seen by a second connection,
  left the main file with the same size, the same change count and the same digest, with `-wal` and `-shm` beside it;
  a database in memory reports the journal mode `memory`; and a load by SQLite's copy route holds the committed
  change. `check_gitignore_v0_5.py`, 3 lines, every one yes (10.2). **Neither shows anything about Windows,** where
  the companions' behaviour and Git's are to be confirmed at stage 4.
- **For v0.6 nothing new was executed.** The owner's directions change rules of the installer design, none of which
  has been run in any version; they are stage 4's tests (section 13). **One thing was read for them:**
  `installer/receiver.carry_out` copies the files, verifies them and writes the record last, so an install stopped in
  between leaves files that no record names, which is the case the one rule now passes without a stop.
- **What the reviewer rightly says v0.4's probe does not show:** `check_query_route.py` tries separate statements and
  a read-only connection to a file on disk; it is not the finished tool, and it does not try a read-only copy in
  memory, a failure late in a file, or a save that meets a changed original. Those are stage 4 tests on the tools as
  built, on Windows (section 13).
- **Not executed for v0.4's delivery design:** the two lists, the separate approval, the release and install rules and
  the copy. They are design, to be shown by the tests of section 13.
- **Read, not executed:** every statement here about the installer, the release, the approval, the backup and the copy
  programs, each tied to its function; that the repository converts no line ending (its attributes file); that `.ini`
  is already a known kind to the file-form checker and `.sql` and `.exe` are not.
- **Read on the web, 23 December (entry 1393):** sqlite.org's download page, for the version and the three programs of
  the Windows x64 tools ZIP.
- **Not executed:** anything on Windows or in a tree; the SQLite shell or `sqldiff.exe`; any timing, size or memory
  figure; reading a PC's RAM.

## 15. Differences from what the owner decided or was shown before (one line each)

**New in v0.8, the ratified text (words only, from the reviewer's confirmation of v0.7):**
- In a copy, "the target keeps its project set" is subject to a file of his that arrives over one of its paths in the
  same copy; the box then says both, and guesses no file name where it cannot tell one. A skipped file is "not named
  in his section".

**New in v0.7:**
- **A takeover with no project set in the release stops database builds in that tree, and its project set's travel in
  a copy, until the project's set arrives** (the reviewer's finding; the owner's word of 00:33, 24 December). His file
  is still installed. v0.6 moved the path to him and let the remainder stand as the project's set.
- In a copy, a skipped path is not removed as a file the project no longer supplies; v0.6's two rules disagreed about
  it.
- A source backup whose `DB` record cannot be read: no `DB` software is moved, the target's record stays, the main
  software is copied; v0.6 named the fault and not the outcome.
- A delivered `DB` file is written through a fresh temporary file, not the installer's fixed `<name>.writing`, which
  could have destroyed an unlisted file of that name.
- Words: "correct the list or restore what it names"; the boxed message is one box and does not say "everything else"
  where it would be untrue.

**New in v0.6:**
- **One rule for a file that arrives from either list: it replaces whatever is at that path** (his direction, 23
  December). v0.5, and entry 1398's last line ("the project's own files keep their rule"), stopped an install at a
  different file its record did not name. **P6 is withdrawn.**
- **A list at fault stops the release** (his direction). v0.5 made the release and left that set out, and held his set
  back when the project's list could not be read. His earlier lean stands for a sound list: unapproved project `DB`
  files are left out and the release is made.
- **A file of his over an installed project file replaces it, and the record gives the path to him** (his direction;
  the record's part is Claude's, accepted by him). v0.5 held his whole set back.
- **In a copy of software, a file of his missing from the backup is skipped, the rest are carried, and a boxed message
  says so** (his direction: the target is expected to be a clone). v0.5 carried none of his. The project's `DB` set
  stays all or none in a copy, with the same message: his "yes" to that table.
- `refusals` in `deploy/release_tools.py` gains a reason; v0.5 said it was not changed. The planner refuses only a
  folder in a file's way; that refusal is new, and small.
- A missing or damaged `DB` record stops nothing and removes nothing; v0.5 refused at any different file.
- After a copy, a file of his that was skipped is no longer named in the target's record (Claude's; new here). An
  overlap between the two lists in DEV, a fault as before, now stops the release with the other faults.
- `--csv` goes through a temporary file, and also refuses the database and the SQL file it was given (the reviewer's
  final confirmation). v0.5 wrote the CSV directly and removed it on a failed commit.
- Words only, from the same review: the saver "neither replaces the original nor touches its companion files"; a
  listed file of his travels wherever it lies; the ending `.build_report.txt` directly in `DB` is the build's.

**New in v0.5 (history: its lines on P6, on a file of his over a project file, on a list at fault and on a file
missing from a backup were superseded by v0.6, above):**
- **P1:** a command that changes or removes things, with no file named, can succeed on a database he did not mean;
  v0.4 said nothing could be overwritten. The lean itself (the latest, for every command) is unchanged.
- **P4:** over the original only for an ordinary closed database (not WAL, no companion file) whose three signs are
  unchanged; v0.4 relied on the three signs alone.
- **P5:** one ignore line by a new ending, `.build_report.txt`; v0.4 had two patterns by name, which also caught files
  of his. (His lean on E9 was for the names as recommended, as a starting point; this changes the two reports' names.)
- **P6:** taking identical bytes as the project's is now a point for his decision; v0.4 stated it as a rule.
- His selection, a selection of none included, becomes the other tree's record of his files; v0.4 left the earlier
  record standing when his list became empty. His rule that the files themselves are never removed is unchanged.
- A file of his is not written over a path that the other tree's record of the project's files still names; his rule
  (entry 1401) is "replaced, always", which was said of local files and of his own earlier copies, never of an
  installed project file. His set is then not installed by that install, and the reason is said.
- If the project's list cannot be read whole, his set is left out of that release too; under P3 as v0.4 put it, his
  set would have shipped.
- A copy of software records his files by the bytes it delivered and names the backup; if a named file of his is
  missing from the backup, none of his are carried. v0.4 did not say.
- A build in DEV runs the working files and records their fingerprint; v0.4 said every build was made by approved
  software.
- "All or nothing" is said of the database; what became of a CSV is reported, not promised. Only views the file itself
  made are tried; v0.4 tried every view of his.
- `--csv` writes a new file or replaces an earlier `.csv`; any other existing file is refused. v0.4 did not say.
- The approval's preview of his files is said to be for information only.

**New in v0.4:**
- `DB` has an approval of its own, `Make_Installable.bat DB` (his idea; the joint recommendation); v0.3 put it inside
  INFRA's and did not list that as a difference.
- Unapproved project `DB` files are left out of a release, which is still made (his lean); v0.3 would have refused the
  release.
- Two lists in `DB` say what is installed, the project's and his; v0.3 had one list, `system\SUPPLIED.txt`, of the
  project's files only.
- A file of his that he lists is installed in the other trees, replaced always and never removed (his rule, entry
  1398); the position and v0.3 had no copy carrying his personal work between trees.
- `system` and `examples` are wholly the project's in DEV; v0.3 allowed a personal file anywhere, inside them too.
- Git takes everything in DEV's `DB` but databases and build reports (his lean; P5 adds the reports); v0.3 ignored
  everything but the supplied files.
- The SQLite shell and `sqldiff.exe` are shipped, in `system\tools` (his lean, E3); v0.3 shipped neither and had a
  shell of his own directly in `DB`.
- A copy of software from a backup carries the installed `DB` files (his lean, E5); v0.3 left them.
  `installer/copying.py` joins the shared-software assessment.
- With no database named, a command uses the latest of the game (his lean, E6); v0.3 required a name. **P1:** for
  writing commands too, where the reviewer would require a name or the word `LATEST`.
- The i5 is installed as any PROD at stage 6 and measured there (his lean, E7); v0.3 and the roadmap tried it at stage
  5 from a scratch copy.
- The runner's rulebook: four lines, the fourth for a backup ZIP he places in the scratch folder; v0.3 had three.
- **P4:** a save from memory that finds the file changed goes at once to a new stamped file, by the tool; his lean had
  him saving it. The unchanged test adds the file's own change count to size and time.
- "All or nothing" forbids a file's own transaction control and names what cannot run that way; v0.3 did not say.
- `--readonly` also refuses attaching and both save options, and is said not to be a sandbox for the shell or for
  scripts.
- The archive of earlier definitions, checks and dictionaries is restored, and the check SQL is a versioned file
  beside the create SQL (his words of 20 December).
- The remedy for software that does not fit is "a release that carries a matching `DB`"; v0.3 said "the release's
  installer".
- A project file found already in place with the release's own bytes is taken as the project's and named in the plan;
  the reviewer would refuse it.
- `DB_FIELD_REPORT_<GAME>.md`, the readable dictionary, is a supplied file (his lean, D9).

**Found by the reconciliation, and put right here:**
- The notes' section 3 has a check file beside the create file, each versioned; v0.3 had only "versioned SQL files"
  (10.1).
- The position's R4 asks for an example with each table; none was promised. A supplied example now shows one row of
  each from his own database (3.1).
- The diagrams were not among the delivered files; `DB_DIAGRAMS_<GAME>.md` is (3.1).
- The notes' 3A says a graphical tool keeps its own settings; the papers had lost the warning (section 11).
- His preference for the shell's box mode (3A) was not in the start-up file's description (section 4).
- The roadmap's rule that no installer code goes out unreviewed by stage 4 was not repeated (section 12).

**Carried from v0.3 (unchanged):**
- The position's sketch showed `DB_QUERY.py` directly in `DB`; here the supplied files in `DB` are BATs, the guide and
  the lists, and the Python lies in `system`.
- `DB_PYTHON.bat` and `DB_SAVE.bat` are supplied commands beyond the position's.
- His research lives in the game's database, and each build is a new file that is never overwritten (his direction and
  his "yes").
- The file's name carries the time with milliseconds (his request); backups and releases keep theirs.
- `DB_QUERY.bat` can change the database unless told otherwise (F2, his lean); the position asked for a read-only
  route, which `--readonly` is.
- A failure report is a new stamped file each time.
- A header block in every project `.sql` file, and four SQL practices (his yes, entries 1386 and 1388).
- The size check before loading into memory (his yes, entry 1384), with the usable-RAM fallback, which is Claude's
  addition to the reviewer's wording and is now named in the message.
- `DB` gets its own installed record rather than a fifth part in the main one.
- Backups carry every database kept in `DB` (E4).

## 16. How the process went (Claude's note)

Reading the installer before choosing a route changed the answer: the E_68 study had already solved the two things
that seemed to need engine changes.

For v0.2: stating the two-file arrangement's limits plainly to the owner is what let him choose one file and his own
care of it.

For v0.3: the reviewer read the installer independently and reached the same route, which is worth more than Claude's
reading alone.

For v0.4: the two largest changes in this paper are things the owner had already asked for and that had dropped out on
the way: the separate approval and the archive. Neither AI's review of the other found them; he did, from memory. When
he asked about the first, Claude searched the record for the command's name, found none, and said there was no
decision, when his own words of the day before were in the notes. The reconciliation that goes with this paper is the
answer to that: every earlier decision, lean and open option read in his words and marked against the papers. It found
ten more, smaller, most of them a sentence. On P1 this paper changes a position Claude took a day ago, and says so;
the owner asked for the reasoning to be shown, and it is his to weigh.

For v0.5: every one of the focused check's findings on this paper held when checked, and three of them were sentences
of Claude's own that claimed more than the design delivers: "nothing is ever overwritten", "always made by approved
software", "a CSV that cannot be written keeps nothing either". Each read well and was not true in a case nobody had
tried. Two were then tried and are now shown: the ignore patterns in Git, and the three signs in WAL mode. The rule
taken from it: a sentence that says "always", "never" or "nothing" in a design paper is a claim to be executed or
weakened before it is sent. On one point the amendment goes a little further than the reviewer asked (his set is left
out when the project's list cannot be read), and on one it chooses the simpler of two readings (a missing file of his
in a backup carries none of his); both are listed as differences for the owner.

For v0.6: after the reviewer's PASS the owner asked two plain questions, about P6 and about one line of the
differences, and his answers took out more rules than any review had: one rule for an arriving file in place of three,
a release that is whole or is not made, and a copy that says loudly when it is not a clone. A day earlier he had said
"the user knows it is replaceable" (entry 1398); both AIs heard it for his files only and kept a stop for the
project's. The all-or-nothing rule for his set was the two AIs' own, never his, and setting it out for him as a table
of four cases is what showed it was too strict. The lesson is one he has given before: a rule that protects him from
something he has said he accepts is one rule too many.

For v0.7: the reviewer supported every direction of the owner's and found the two places where the new rules met each
other. Both were real, and both came from Claude writing each new rule beside the old text without walking a single
file through all of them. The owner's answer to the first was one sentence of principle, and it was enough to settle
it.

END.
