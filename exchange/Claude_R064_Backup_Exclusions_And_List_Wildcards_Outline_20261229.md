# R-064: leaving files out of backups, and wildcards in the install lists. A short outline (Claude)

29 December 2026. For the project owner's reaction, and for the reviewer's assessment of shared software under the
owner's standing rule. It follows his words of 20:15 and 20:21 and the reviewer's message of 21:44. **The owner has
answered its questions (22:00, below); nothing is coded, and his formal decision comes after the reviewer's
assessment.** The two parts stand apart: either can be taken without the other. Written on Opus, without Fable.

## How it is today (read in the code)

- A backup takes every file of a tree but `.venv`, the lock file and Python's caches. There is no list.
- What `Copy_From_Backup` brings back is the software, the accepted results and the calculations. It never brings back
  a database or a report. So leaving databases out of backups breaks no copy.
- An install takes only what the two lists of `DB` name. No wildcards. A database is never installed, whatever lists
  it.

## Part A. A list of what a backup leaves out

| | Proposal | Why; the alternative |
| :-- | :-- | :-- |
| A1 | **Each tree has a list of its own,** `BACKUP_EXCLUDE.ini`, beside its `ENVIRONMENT.ini`; the owner's own file: no approval, never in a release. It travels in one case only, A1c. No list: everything is backed up, as now | It is "whatever tree it is in" by its nature, and an edit works at once. The alternative is the sketch shown to him: one list in DEV with a part for each tree, which reaches the others only by a release |
| A1a | **An install cannot overwrite it** (his worry: "will get overwritten sooner or later"; "not installable not travel with prod into QA"). An install and a copy write and remove only files they know by name: the software under `src`, the named root files, the files the two lists of `DB` name. This file is none of them, just as `ENVIRONMENT.ini` and `REPORT_SETTINGS.ini` are not. Git ignores it, as it does those two. A test will hold it: after an install the file is byte for byte as it was, and no release holds one | read in `installer/planner.py` and `installer/copying.py`. An example, `BACKUP_EXCLUDE.example.ini`, does travel, as for the other two |
| A1c | **It travels with `Copy_From_Backup`** (the owner, 22:01, after first saying that it should not: "since QA is suposed to be like prod, the exlcude list shoudl progbaly travel with copt_from"): a copy of software, or of both, brings PROD's list and replaces the one there, and says so. If PROD's backup holds no list, the tree's own is left as it is, and that is said. A copy of data alone (into DEV or QA) does not touch it | A copy is meant to make QA what PROD is. Nothing is lost: the backup made just before the copy holds the old list. It is a change of `installer/copying.py`; the settings files still never travel |
| A1b | **If it is ever missing, everything is backed up,** and the backup says "no list: nothing left out" | losing it costs space and time, never safety, and shows at the next backup |
| A2 | **The form of the DB lists:** `[Folders]` and `[Files]`, a path from the tree's folder, `;` for a remark | one form to learn |
| A3 | **Wildcards in the file's name only:** `*` any characters, `?` exactly one, capitals the same as small letters | `DB\PCF\*.sqlite` catches dated databases. Wildcards in folder names could take far more than meant |
| A4 | **When in doubt, it goes in.** A line that is wrong leaves nothing out and is named on the screen; the backup is still made | no new stop; a mistake costs space and not safety |
| A5 | **Some things are never left out, whatever the list says:** what a copy can bring back (software, accepted results, calculations) and the tree's settings and records | a wide wildcard cannot spoil a backup |
| A6 | **A database takes its companion files with it** (`-journal`, `-wal`, `-shm`) | half of a database is of no use |
| A7 | **The backup says what it left out:** how many files, how large, by which line. The list itself is inside the backup | nobody is surprised when it is needed |

For example, in DEV:

```
[Folders]

[Files]
DB\PCF\*.sqlite
DB\DB_*.sqlite
```

**With it, R-054** (open since 25 December, and waiting for "the next engine change"): a backup three times as fast
for the same size, and its own progress lines.

**What it costs.** `src/research/backup.py` is part of the engine. So the ENGINE's fingerprint changes: every tree
makes everything again once (15 to 30 minutes in DEV at 10 workers; the i5 longer), DEV needs its SAME proof, and each
game's results database is built again at the next clean job. The manual changes with it (the ROOT files'
fingerprint). It needs `Make_Installable.bat INFRA`, a release and an install in each tree. The owner does not mind
the recalculation (21:44).

## Part B. Wildcards in the install lists

| | Proposal | Why |
| :-- | :-- | :-- |
| B1 | `*` and `?` in the file's name, under `[Files]`, by the same rules as A3. Both lists can; the project's stays as it is, every file by name | `MY_*.sql` sends each new query without an edit of the list |
| B2 | A wildcard that finds nothing is said, and the release goes on. A file named outright and missing stops it, as now | a pattern may rightly be empty |
| B3 | His wildcard passes over the project's own files. A plain entry that overlaps them stops, as now | else `*.bat` would clash with `DB_BUILD.bat` and stop the release |
| B4 | Never a database, a cache or his list itself, as now. The release already names every file of his that it sends | unfinished work caught by a wide pattern is seen there |

**What it costs.** Only `deploy/db_lists.py`, which lies in DEV alone, the guide `DB_README.md` and a remark in the
project's list. So the DB SOFTWARE's fingerprint alone changes: `Make_Installable.bat DB` and a release. No
recalculation.

**Is it worth it?** Yes, as a small convenience, and it can go out in the same release. Two things in fairness: his
list names no file today, and a folder entry already does much the same: everything put in that folder travels.

**One rule, written twice.** The matching is a few lines. I would write it once in the backup and once in the lists,
and test both against one table of examples. Shared code would tie DEV's lists to the engine, so that a change to them
would make every tree calculate everything again; and the backup must work in trees that have no `deploy` folder.

## The owner's answers (29 December 2026, 22:00)

1. **A list in each tree,** not installable: A1 and A1a. "OK to individual lists as long as they are not installable
   not travel with prod into QA ?" **Changed at 22:01: it does travel with a copy of software from PROD** (A1c).
2. **R-054, the faster backup, at the same time:** yes.
3. **Part B, the wildcards in the install lists:** yes.
4. **Room:** E: has 850 GB free, so PCF's databases (about 46 GB, 23 GB once one weighting is dropped) can lie in DEV,
   in `DB\PCF`. My note that E: was short of room is out of date.
5. **His own two backup scripts** copy the whole repository folder and know nothing of this list: "I'll keep track of
   large files like sqlite."

## For the reviewer

1. Part A: is anything a copy or a restore needs at risk from A4 and A5? Is the protected set right, and complete? And
   A1c: the list travelling with a copy of software, and left alone where PROD's backup has none?
2. Part A: the fingerprints and the cost as said above; is anything else worth joining to the one recalculation?
3. Part B: B2 and B3 above all; is the project's own list rightly left as it is?
4. One rule written twice, and tested against one table of examples: agreed?
5. Is anything here more than is needed, or narrowed from what he asked?

**Differences from what he was shown before:** a list in each tree and not one with parts (agreed 22:00); R-054 with
it (agreed); wildcards for the install lists, after he had said installs need no change (his later question; agreed);
new here, an example file that travels, a test that an install never touches his own list, and the list travelling
with a copy from PROD (his, 22:01).

**Next:** the reviewer's assessment; a short design with its tests; the owner's formal decision; only then code.
