# R-064: the short design (v0.2): backups, the experiments' folder, wildcards in the install lists

30 December 2026, Claude, on Opus and without Fable. v0.1 with the reviewer's reading of it taken in (`0109e872`: part
A a pass on conditions, met here; part B a pass) and the owner's three choices of 09:10. **Nothing is coded. FOR THE
OWNER'S FORMAL DECISION: one on part A, one on part B.**

## PART A. Backups and settings: one engine change

### A1. The list

- `BACKUP_EXCLUDE.ini` at the top of a tree, beside `ENVIRONMENT.ini`: the owner's own, one in each tree, ignored by
  Git, never in a release, never written by an install. `BACKUP_EXCLUDE.example.ini` travels, as the other two
  examples do.
- The form of the DB lists: `[Folders]` and `[Files]`; a path from the tree's folder; `;` or `#` for a remark. In the
  last part of a `[Files]` line `*` is any run of characters and `?` exactly one; every other character means itself,
  brackets too; capitals and small letters are the same. No wildcard in a folder's name. A folder is left out with all
  under it.
- The example's own lines are remarks, with a warning beside the second:

```
[Files]
; DB\AV_*.sqlite
; The next line's databases can hold your own research tables: keep a copy of your own before you use it.
; DB\DB_*.sqlite
```

### A2. What it can leave out: one plain rule

**Only what lies in `DB`, and the reports (`results\research\<GAME>\reports`). All else in a tree always goes in,**
whatever the list says: so nothing has to be named as protected, and a new folder of a later version is safe by
itself.

**Within `DB`, three things more go in all the same:**

1. **a file an install or a copy brought** (named in the tree's `records\INSTALLED_DB.json`), so that a backup can
   still be the source of a copy. If that record cannot be read, only databases and reports are left out this time.
   (DEV has no such record and is no source of a copy of software; what is committed is in Git. But work of yours in
   `DB` not yet committed is in no other place: a line that leaves out all of `DB` leaves that out too.)
2. **in DEV, the two install lists;**
3. **before an install or a copy, every file but databases and reports.** This is the reviewer's finding, and he is
   right: an install can write over a file in `DB` that no record names, and the backup made just before must hold the
   old one. An install or a copy never touches a database, so databases may stay out. (A database is a `.sqlite` file
   with its companions; `notes.db`, a page or a CSV is an ordinary file.)

The reviewer would work out which files are about to be replaced, or keep a longer list of what is protected. This
rule needs neither.

### A3. The rest of the list's behaviour

- **A line that is wrong leaves nothing out,** and is named. A section that is neither of the two: the lines under it
  are named and not used. A list that cannot be read: nothing is left out. The list never stops a backup. (A file that
  must go in and cannot be read stops it, as now, and the install with it.)
- **A database and its companion files (`-journal`, `-wal`, `-shm`) are one:** a companion is judged by its database's
  name.
- **Every backup says what it left out:** "left out by BACKUP_EXCLUDE.ini: 6 files, 3,412 MB", and each line of the
  list with its count, a line that matched nothing too. Without a list: "no BACKUP_EXCLUDE.ini: nothing left out".
- A change of the list is no change of software: no fingerprint moves and nothing is made again.

### A4. The list goes with a copy into QA (the owner, 29 December, 22:01)

| Route | The list |
| :-- | :-- |
| `Copy_From_Backup`, software or both, PROD's backup into QA | PROD's replaces QA's, an empty one too; the plan says so beforehand |
| the same, and PROD's backup holds no list | QA keeps its own, and the plan says so |
| a copy of data alone; an install; both, PROD into another PROD | the tree keeps its own |

The backup made just before obeys QA's OLD list and holds it. PROD into PROD: the owner's reason was that QA should be
like PROD, and the i5 has drives and databases of its own; if he wants it to travel there too, it is one word in the
code.

### A5. The faster backup (R-054)

Compression at level 6 in place of 9 (on the one database tried: 1.0 s and not 3.3, for 22.9 MB and not 22.7). The
words on how far it has come move from the installer into the backup itself, so that a job's own backup speaks too and
nothing is said twice. A backup that fails still leaves no file that looks whole.

### A6. The experiments' folder (the owner's agreement, relayed 30 December)

- A new line in `ENVIRONMENT.ini`, which he writes in each tree: `experiment_db_root = D:\a_p_r_i_r\EXPERIMENT_DB\DEV`
  (QA and PROD alike; the i5: `E:\a_p_r_i_r\EXPERIMENT_DB\PROD`). Under it a folder for each experiment, made when
  first needed: `R_062_PCF`, `R_063_ONE_LOTTERY`. Its databases and its reports lie there together; its programs stay
  in the tree's `DB\PCF`; whether they are installed as AV is, is for PCF's design.
- **Optional, and never in the way:** the settings reader keeps the line as written. Only an experiment that needs the
  folder checks it: a full local path, no link, outside the tree and its backups. Missing or wrong: the experiment
  refuses and says what to write. So a wrong folder in this line never stops the weekly job. (A settings file that
  cannot be read at all, or names one setting twice, stops every command, as now.) Today's reader already accepts the
  line, so he may write it whenever he likes.
- It lies outside the tree, so no backup of a tree holds it, list or no list. **Its safe-keeping is the owner's own.**
- How `DB_OPEN.bat`, `DB_QUERY.bat` and `DB_PYTHON.bat` find such a database, on disk or in memory, belongs to PCF's
  design.
- **The runner's rulebook gives no access to it today** (it works in the repository and `D:\DELETE_ME\` only). Its
  next version is to say so outright, before the first runner task after this: never read, listed or written; and a
  scratch tree's settings name such a folder only under `D:\DELETE_ME\`.

### A7. What changes, and what it costs

| Part | Files | What follows |
| :-- | :-- | :-- |
| Engine | `backup.py`, `settings.py`; words in `research_job.py`, `research_command.py` | every tree calculates everything again once (15 to 30 minutes in DEV at 10 workers; the i5 longer); DEV's SAME proof; the games' databases are then built again |
| Root | the manual, `ENVIRONMENT.example.ini`, the new example | nothing more |
| Installer | `layout.py`, `copying.py`, `receiver.py` | the owner is hereby told, as he asked |
| | | `Make_Installable.bat INFRA`, a release, an install in QA and both PRODs |

## PART B. Wildcards in the install lists: DEV's own tool

- `*` and `?` in the last part of a `[Files]` line, in either list, by the rules of A1. The project's list goes on
  naming every file outright.
- **A pattern that finds nothing is a warning,** and the release goes on. A file or folder named outright and missing
  stops it, as now; so does a pattern whose folder is not there or cannot be listed.
- **His pattern passes over every file the project's list covers,** and says how many. An outright line of his that
  overlaps the project's list stops the release, as now.
- Never carried, as now: databases and their companions, caches, half-written files, links, his list itself. **New:
  nothing from inside a `__pycache__` folder, however it is named.** The reviewer found that a line could name such a
  file, which no backup holds; tried, he is right (no list in use names one, and no release ever has).
- `Make_Installable.bat DB` and the release name every file his list sends, patterns opened out; a release holds names
  and never patterns, so nothing changes in the receiver.
- **Changes:** `deploy/db_lists.py`, two lines of words in `dev_tools.py` and `release_tools.py`, `DB_README.md`, a
  remark in `DB_INSTALL_PROJECT.ini`. The last two change DB's approval: `Make_Installable.bat DB`. No forecast is
  made again; each game's database is built again once, since its software is one of the things compared.
- The matching is written twice, a few lines each, and tested against one table of examples (agreed by the reviewer).

## The tests, all on invented trees

1. The table of patterns, for both programs: `*.sqlite`, capitals, `?`, brackets, `*.*`, a companion file.
2. No list; an empty one; a wrong line; a wrong section; one that cannot be read; a whole folder; `DB\*`.
3. A2 above all: a file no record names is in the backup before an install that replaces it, though the list leaves it
   out.
4. A backup made under a wide list is still a sound source of a copy, software and both; a damaged record; a file of
   his that he changed since.
5. A4's three rows; QA's old list in the backup before; the new one in force at the next. An install leaves the list
   alone.
6. The setting: absent, wrong, right; the weekly job runs with a wrong one.
7. Part B: nothing found; a missing folder; a `__pycache__` folder on the way; `*.bat` beside the project's; the names
   shown are the names released.
8. DEV's suite once, since the engine changes; then DEV's SAME proof on the owner's PC.

## The owner's choices, made (09:10), and what is left

1. The list can leave out anything in `DB` but installed files, and the reports. **Yes.**
2. It travels into QA only. **Yes.**
3. The experiments' folder goes in with the same engine change. **Yes.**
4. The faster backup goes in too. **Yes.**
5. **LEFT: his formal decision on PART A, and on PART B.** A yes lets Claude write the code and its tests into DEV's
   software on main, and the reviewer read it. It allows no approval, release, install or run: each of those stays his
   own.

**When he pulls the code of part A,** DEV's next research job makes everything again (15 to 30 minutes), and a release
is refused until he runs `Make_Installable.bat INFRA` (and `DB`). QA and both PRODs go on as they are until he
installs.

## Differences from what he was shown before

1. PCF's databases go to the experiments' folder on an SSD, and not in `DB\PCF` (his agreement; my note of 29 December
   said DB). So PCF no longer needs the list; the list serves the games' and AV's databases.
2. The list can touch only `DB` and the reports; the outline said "anything but a protected set".
3. Before an install or a copy only databases and reports stay out (new; from the reviewer's finding).
4. The list travels into QA only; the outline said wherever software is copied.
5. New in part A: `experiment_db_root`.
6. Since v0.1: DEV's two install lists always go into a backup; nothing from a `__pycache__` folder is ever sent.

**Where I differ from the reviewer:** one rule in place of a list of protected things and of a reckoning of incoming
files (he now prefers it too); a file inside a `__pycache__` folder is refused by the lists, and not also looked for
in every backup, since none was ever sent. **For the manual,** from him: a tree put back by hand from a backup without
its reports needs `Run_Reports.bat ALL` before its databases are built; and the owner's own `DB_INSTALL_OWNER.ini`
still has the remark "No wildcards", which is his to change.
