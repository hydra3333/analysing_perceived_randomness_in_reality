# Infrastructure and research | Joint turn 2 (Claude) | 30 December 2026

**Read with its addendum of the same day, which replaces the recommendation (sections 1, 2, 3 and 9) and some rows:**
`exchange/Claude_Infrastructure_And_Research_Joint_Turn_2_Addendum_20261230.md`.

Answers `exchange/ChatGPT_Infrastructure_And_Research_Joint_Turn_1_20261230.md` (`34691602`). Read at the baseline
`3050a56f`. Written on Opus 5.6, without Fable. Discussion only: no file of the living system is changed. Nothing here
is approved.

Marks: **[run]** came out of a program run on the code (`exchange/CLAUDE_WEB_TOOLS/infra_map/`); **[read]** is my
reading of the code; **[view]** is an opinion to be challenged.

## 1. The short answer

1. **The owner is right.** `src/research` holds two kinds of thing: the science, and the running of a tree (backups,
   settings, the lock, the records of what is installed). They can be told apart cleanly: **none of the fourteen
   science modules I traced reaches any of the nine running-of-a-tree modules, directly or through others [run]**.
   Only the job (`research_job.py`) and the front door (`research_command.py`) use both.
2. **Recommended [view]:** one new folder, `src\infrastructure\`, beside `src\updater` and `src\reporting`, with a
   fingerprint of its own as those two have. A change there is still approved, checked and installed as now, and no
   longer makes every forecast again. `installer\`, `deploy\` and `DB\` stay where they are.
3. **It costs one full recalculation in each tree, once,** and R-064 needs that anyway. So both go in together, in one
   release.
4. **What it would have saved [run]:** from 28 November to today 49 commits changed the engine. Most were real work on
   the science or the job. But of the **eight since 13 December
   (four of them today's R-064), not one changed the science**: they were environment scripts, the list of launchers,
   the package list and backups. Every release that carried one made every tree recalculate everything.
5. **Two misplaced things that are in neither your list nor `src/research`:** the clock behind the START and END lines
   of ten root commands lies in `DB\system\db_times.py`; and the list of root launchers sits in the engine's own file,
   so adding a launcher recalculates everything.

## 2. The map I propose

What a person would be told: *look in the folder named for the job.*

| Look here | For | In which trees | A change there |
| --- | --- | --- | --- |
| the root | the commands (`.bat`), your settings (`.ini`) and the manual | all | approval; nothing made again |
| `src\research`, `src\methods`, `src\evaluation` | the science: reading results, forecasting, scoring, the job | all | everything made again |
| `src\infrastructure` (NEW) | running a tree: backups, settings, the lock, what is installed, retiring a method, the clock | all | approval; nothing made again |
| `src\reporting`, `src\updater` | reports and studies; fetching results | all | as now |
| `installer` | putting a release or a backup into a tree | DEV and each release, never an installed tree | approval; nothing made again |
| `deploy` | DEV's own tools: approving, making a release, the SAME proof | DEV only | nothing |
| `DB` | the results databases and your own work with them | all, optional | DB's own approval |
| `records` | what the programs write about a tree | each tree's own | never software |

**Where a new thing goes, one rule:** if it can change a forecast, a score or the decision to reuse them, it is
science; if it is needed to run a tree, `infrastructure`; if only DEV needs it, `deploy`; if only an install needs it,
`installer`.

**One ordinary backup, traced:** `Backup.bat` -> `src\research_command.py backup` -> `infrastructure.settings`,
`infrastructure.tree_lock`, `infrastructure.backup` -> `infrastructure.backup_exclude` -> `infrastructure.db_record`.
The same path in DEV, in a release (`tree\src\...`) and in an installed tree.

## 3. The options

| | 1. Regroup only | 2a. `src\infrastructure`, its own fingerprint | 2b. One top folder `infrastructure\` holding backup, installer, deploy, shared | 0. As it is |
| --- | --- | --- | --- | --- |
| Easy to find | yes | yes | most, in DEV; but the folder would mean three different things in DEV, a release and a tree | no |
| A later backup change recalculates | **yes, every time** | no | no | yes |
| Search paths to change | none: `src` is already on every one | **none** | every start file, both installer programs, DB's and AV's programs, the proof, the template | none |
| Copy, install and backup | carried by `src` as now | carried by `src` as now; the install names its files | needs new code to carry, remove and check a folder outside `src` | - |
| Risk of DEV-only code in an installed tree | none | none | real, and needs a rule to prevent it | none |
| Recalculations to get there | one | one | one | R-064's own |

**2a is recommended [view].** 1 leaves the cost the owner is complaining of. 2b looks tidiest in DEV, but `installer`
is wanted only in a release and `deploy` only in DEV, so one parent would hide that difference and need new delivery
code, which is where faults could strand or drop a file. The updater and reporting set the precedent for 2a (entry
356; RAT-74).

## 4. The programs: what each is, and what happens to it

Complete for `src` outside the method families, `installer`, `deploy` and the root. "Used by" counts files outside the
tests, then test files [run]; full lists are in `who_uses_what.out.txt`.

| Row | File now | Used by | Disposition |
| --- | --- | --- | --- |
| M01 | `src/research/backup.py` | 5, 5 | MOVE to `src/infrastructure/` |
| M02 | `src/research/backup_exclude.py` | 3, 2 | MOVE |
| M03 | `src/research/db_record.py` | 3, 1 | MOVE |
| M04 | `src/research/settings.py` | 16, 12 | MOVE. It chooses how many workers run, never what they compute |
| M05 | `src/research/tree_lock.py` | 14, 12 | MOVE |
| M06 | `src/research/package_list.py` | 4, 3 | MOVE |
| M07 | `src/research/installed_record.py` | 6, 5 | MOVE; its form gains a part (section 6) |
| M08 | `src/research/method_status.py` | 2, 2 | MOVE. It writes a method's retirement mark; what the mark means is read by science files that stay. A fault in it would be a wrong mark, which recalculating would not repair |
| M09 | `src/research/code_identity.py` | 12, 10 | SPLIT [view]. The engine's fingerprint and its marker stay. `LAUNCHER_FILES` and the fingerprints of the other parts go to a new `src/infrastructure/parts.py` |
| M10 | `DB/system/db_times.py` | 10 root BATs, the installer, 7 DB and AV programs | MOVE to `src/infrastructure/` [view]; can be left out to keep the change smaller |
| M11 | `src/research_command.py` | 6 root BATs, 5 tests | STAYS where it is; counted with infrastructure by name [view, please challenge] |
| S01 | `src/research/research_job.py` | 4, 13 | STAYS, counted as science. It is mixed: it decides what is made again and also ends with the backup. Splitting 1,363 lines is a larger risk than it is worth now |
| S02 | `windows_text.py`, `method_flags.py`, `variant_folders.py`, `variant_lists.py` (all in `src/research`) | many | STAY, counted as science: they read the marks, declarations and lists that decide a method's standing. Everything uses them, so the map must name them |
| S03 | `work_pool.py`, `processor_layout.py` | 8 and 3 | STAY, science: they carry the calculations |
| S04 | `forecast_engine`, `scoring`, `readout`, `reader`, `game_state`, `look_first`, `method_api`, `ov1_ledger`, `ov1_numeric`, `science_identity`, `__init__` (`src/research`); `src/evaluation/`; `src/methods/_common/` | - | STAY |
| S05 | `src/reporting/` (17 files and study E_068), `src/updater/` (2) | - | STAY; import lines change |
| S06 | `installer/` (9 files, and 4 start files) | - | STAY; import lines, `layout.py`, `planner.py`, `release_check.py`, `receiver.py`, `copying.py`, `start_programs.py` change |
| S07 | `deploy/` (9 files) | - | STAY; import lines change. `compare_science_with_backup.py` is the SAME proof: it must be right before it is relied on |
| S08 | `DB/system`, `DB/AV`, `DB/examples` | - | STAY; import lines change |
| S09 | `method_template/`, `tests/` | - | STAY; import lines change |
| S10 | `cpu_topology_tester/` (6 files) | none; named in a comment | UNRESOLVED. A finished experiment lying among DEV's working folders. It could go to `exchange/`; not needed for this |
| S11 | `DB/e.py` and two AV reports of 28 December in `DB` | - | The owner's own files; left alone. The two reports are in Git, which `.gitignore` meant to avoid (their names begin with a date) |

**Size [run]:** 27 program files and 28 test files import something that moves. Most changes are one import line.

## 5. The settings, lists and records (`.ini`, `.json` and the rest)

The owner asked for these by name. **Recommendation [view]: none of them moves.** Files a person edits lie at the root
or in `DB`; files the programs write lie in `records` or beside what they describe. Moving a settings file would mean
a change by hand in all four trees, since no program writes them, for little gain. What is missing is a table like
this one in the manual.

| Row | File | Written by | Read by | Travels |
| --- | --- | --- | --- | --- |
| F01 | `ENVIRONMENT.ini` | the owner | `settings.py`; every root and DB `.bat` checks that it is there | never, but it is in every backup |
| F02 | `REPORT_SETTINGS.ini` | the owner | `reporting/report_settings.py` | never |
| F03 | `BACKUP_EXCLUDE.ini` | the owner | `backup_exclude.py`; `installer/copying.py` | PROD into QA with software only (RAT-200) |
| F04 | the three `*.example.ini` | Git | the owner; put in at a fresh folder's pause | every release |
| F05 | `DB/DB_INSTALL_PROJECT.ini` | Git | `deploy/db_lists.py`; in DEV also `DB/system/db_software.py` | with DB's files |
| F06 | `DB/DB_INSTALL_OWNER.ini` | the owner | `deploy/db_lists.py` | never |
| F07 | `requirements.txt` | the dependency `.bat` | `package_list.py`, installer, release tools | every release |
| F08 | `src/I_AM_INSTALLABLE` | `Make_Installable.bat INFRA` | release tools, `release_check.py` | every release; gains a line |
| F09 | `DB/system/I_AM_INSTALLABLE`; one beside each method | `Make_Installable.bat` | as F08 | with what it approves |
| F10 | `RELEASE.json` | `Make_Release.bat` | only the installer in the same release | it is the release's own list |
| F11 | `records/INSTALLED.json` | installer | `installed_record.py` at every start in QA and PROD; DB's build | made afresh by an install; goes with a copy of software |
| F12 | `records/INSTALLED_DB.json` | installer | `db_record.py`; **a second reader in `DB/system/db_software.py`** | as F11 |
| F13 | `records/JOB_LOG.jsonl` | `research_job.py` | the proof, study E_068, DB | never |
| F14 | `records/TREE.lock` | `tree_lock.py` | every command, installer | never; in no backup |
| F15 | `results/research/INFRASTRUCTURE` | the job | job, reports, copy | with data. **Misnamed: it holds the engine's fingerprint** |
| F16 | `SCIENCE_IDENTITY.json` of each game | the job | reports, DB, copy, proof | with data |
| F17 | `REPORT_INVENTORY.json` of each game | reporting | reporting, DB | stays with the tree's reports |
| F18 | `VARIANT.json` of each method; `src/methods/_common/GAME_DEFINITIONS.json` | Git | science | with the software; science, both |
| F19 | `transitory_data` in a tree | the dependency `.bat` | nobody; the installer allows it at the pause | never |

## 6. The consequences that need care

| Row | What | Why it matters | Proposal |
| --- | --- | --- | --- |
| C01 | `INSTALLED.json` names exactly four parts, and `read_record` refuses any other set | With a fifth part, the new installer would call **every present QA and PROD, and every present PROD backup, unreadable** | Read both: four parts are sound only for software that has no `src/infrastructure`. Write five. Alternative: keep four and count the new files with the launchers; no change of form, but a hidden meaning, which is the very complaint |
| C02 | A new release into a tree of today | The old `src/research/backup.py` and the others must go | `planner.py` already removes engine files that the release lacks; it must also list `src/infrastructure`. Test with a tree of the present release |
| C03 | A copy of software from an old backup into a new tree | `copy_software` replaces `src` whole, so the old layout returns complete, with its old record | Must work; test it. The tree is then on the old software and recalculates |
| C04 | An older release into a new tree | The older installer cannot know a fifth part. By reading, it sees the record as unreadable and `src/infrastructure` as engine files to remove | Unproved. Either test it or say plainly: go back by a backup, not by an older release |
| C05 | The engine's fingerprint covers all of `src` but two named folders | `src/infrastructure` and `src/research_command.py` must be named as exceptions, and as a part of their own | One place decides it; a test that every file under `src` belongs to exactly one part or one method, so none is unowned |
| C06 | The word "infrastructure" already means the engine in the code: `infrastructure_fingerprint` and `infrastructure_files`, used in 8 program files and 8 test files outside `code_identity.py`; and it means all software in "INFRA" | A new folder of that name would make the code read wrongly | Rename the two functions to `engine_...`. Keep `INFRA` and the marker file F15 as they are |
| C07 | `settings.py` and `tree_lock.py` import from `work_pool.py` | So a backup loads the workers' code; a fault there could stop a backup | Move the two small things they need, or leave. Not required for the move |
| C08 | Isolation: every program puts `src` on the path itself (`-I`) | `infrastructure` is then found everywhere without a change, the workers included, whose path is passed on | Test from another folder, in an installed layout, with no DEV on the path |
| C09 | DB's dictionary and field reports name `research/code_identity` as a source | They would be out of date | Regenerate with `deploy/db_documents.py`; part of the DB approval that R-064 needs anyway |
| C10 | The manual, README and comments that name `research/backup.py` and the like | Wrong directions are the complaint itself | Update with the move. Old papers and records stay as they are |
| C11 | The owner's scripts in `exchange/OWNER_SCRIPTS` and the runner's rulebook | They call only root commands and the release's start files; the rulebook names `src\research_command.py`, which stays | No change [read] |

**Said more than once in the code, worth ending with the move:** the matcher of `*` and `?` (engine and `deploy`; with
one shared home the exception ratified for R-064 is not needed); the reader of `INSTALLED_DB.json` (F12);
`infrastructure_paths` and `method_paths` (`installer/planner.py` and `deploy/tree_parts.py`). **Left alone:** the
pair of games, written in 13 files; that is harmless and would touch the science.

## 7. Your thirteen rows

| Row | Finding |
| --- | --- |
| I01 | Confirmed. A backup makes only the first three steps of a command's start and skips the software, package and game-definition checks, so it works on a tree in trouble. Must stay so |
| I02, I03 | Confirmed; six callers in all: the job, `Backup.bat`, retire, reinstate, install, copy |
| I04 | Confirmed. `backup_exclude.py` treats an unsound record as "leave out only databases and reports" |
| I05 | Its reader wants the project's section only and refuses if there is none. It can call the shared reader and add that. DB already needs `src/research`, so it stays as optional as now |
| I06 | Confirmed. Stage 1 runs on the PC's own Python with the release's code; stage 2 on the tree's Python, still with the release's code. **Added:** both also reach into `tree\DB\system` for the clock |
| I07, I08 | Confirmed. **Added:** the same two functions exist twice (section 6) |
| I09 | Confirmed: path and bytes both count, so moving identical code recalculates once |
| I10 | Confirmed: four parts in a tree, five in a release. They become five and six |
| I11 | Confirmed. DB's build also notes the engine's and reporting's fingerprints. A database is judged by reporting's, DB's own software and the science it holds [read] |
| I12 | Callers counted in section 4 |
| I13 | Confirmed: `src` is replaced whole, which is the main reason to stay inside it |

## 8. R-064, kept whole

RAT-200 and RAT-201 stay the baseline, with R-054 and the experiments' folder. Nothing is reverted. All your
corrections and their tests move with the code: R64-1 to R64-5, the compared list, and the one reader (`2a1a9028`,
still to be read by you). Entry 1591's five differences and entry 1595's sixth are carried forward. Three things in
R-064 change place or shrink: `backup_exclude.py` and `db_record.py` move; the second matcher goes; the engine need
not count them.

## 9. The plan, if a map is agreed

1. You trace sections 4 to 6 independently; we settle one list. The rows here are the checklist, each to gain: old
   path, new path, test, evidence, your finding, mine.
2. One paper for the owner: the map, the differences from what he approved, the cost, the open choices.
3. After his approval, **the move alone in one commit, with no other change of behaviour**, so that it can be read as
   a move. Then the new part and the records. Then the duplicates. A test at each.
4. Rehearse on invented trees: old tree to new release; old backup into new tree; DB absent; started from another
   folder; every root command; then the same natively on his PC by the runner, if he wishes.
5. Then his own steps, once for all of it: backup, pull, one recalculation, the SAME proof, approvals, release,
   installs.

**What I have not proved:** C03 and C04; anything on Windows; that no script of the owner's own outside the repository
imports these files.

## 10. What we need from the owner

1. **His own grouping.** Your turn 1 calls it a candidate but does not give its words. Please record them, or he can
   tell us both; I would rather compare it than guess it.
2. Does he agree with the aim in one line: *each thing in the folder named for its job, and a change to backups or
   settings never recalculates forecasts again*?
3. Does any script of his own, outside the repository, use files in `src\research`?

## 11. What I ask you to challenge

1. M11 and C05: is it right that the front door is not science? It passes on the words of a command, `--no-update`
   among them, and decides no reuse.
2. M04 and M08: settings and retirement outside the science.
3. M09: split it, or move it whole? Whole is simpler. A change in what the engine's fingerprint covers changes the
   number itself, so it could not hide.
4. C01: a fifth part and a reader of both forms, or the launchers' part widened.
5. M10: worth doing now, or left for later?
6. Anything I missed. `importlib` hides two imports that I followed by hand: a method's `method.py` and a worker's
   task module.
