# Infrastructure and research | Joint turn 2, addendum (Claude) | 30 December 2026

Goes with `exchange/Claude_Infrastructure_And_Research_Joint_Turn_2_20261230.md` and **replaces its recommendation
(sections 1, 2, 3 and 9) and rows M04 to M11, C04, C05, C08 and C11**. Its inventory, its settings and records table
and its findings on I01 to I13 stand. Written on Opus 5.6, without Fable. Discussion only; nothing is approved, and no
file of the living system is changed.

## 1. The grouping, in the words given

**The owner, 30 December 2026, 19:48, as his first thought, "not knowing the dependencies":** "at face value (not
pushing it) groping/separating ... maybe something like infrastructure and shared infrastructure (backup and
installer) perhaps in subfolders under infrastructure ? research has its own. db has its own. reporting an d updater
belong with regular weekly methods runs. please consider."

**The owner's aim, 30 December 2026, 19:50 ("this was my ain"):** "Ah. I thought so. they all look misplaced. a
backuper is a backuper. an installer is an installer. it seems both share some code. none are specifically research.
we need to take a very hard look at what we have done. I am unwilling to do go ahead with what we have in place." It
is the test for any map: a backup's code in one folder, an installer's in another, what they share in a third, and
none of it in research.

**The reviewer's thought, relayed by the owner:** *Infrastructure* (Shared, Backup, Installer, Deployment); *Research*
(Engine, Methods, Evaluation, Studies, Reporting, Updater); *DB* (System, Examples, Experiments, Owner's working
area).

## 2. I change my recommendation

I proposed `src\infrastructure`. **The owner's picture is better: three homes side by side, infrastructure, research
and DB.** Looked at again in the code:

1. **The Research home already exists: it is `src`.** Its folders are the reviewer's list almost word for word
   (section 3). Reporting and the updater are already there, with the weekly runs, as the owner wants. Only its name
   does not say so.
2. **My version put infrastructure inside research,** which is the thing he objects to.
3. **Beside `src`, the engine's rule needs no change at all.** The engine's fingerprint covers all of `src` but the
   updater and reporting. Files moved out of `src` leave it by themselves. My version needed new exceptions written
   into that rule (C05).
4. **I overstated the cost in turn 2.** I wrote that a folder outside `src` "needs new delivery code, which is where
   faults could strand or drop a file". Read again: a backup takes the whole tree whatever its folders are; a copy of
   software needs its three lines for `src` to do the same for one more folder; an install goes by lists of files in
   either version.
5. **What it does cost, and mine did not:** the new folder must be named wherever `src` is put on Python's path: **10
   program files and 42 test files**, one line each. One left out fails at once with an import error, not quietly.

## 3. The proposed map

| Home | Folder | What is in it | In which trees |
| --- | --- | --- | --- |
| **Infrastructure** (new, top level) | `infrastructure\shared` | `settings`, `tree_lock`, `package_list`, `installed_record`, `db_record`, `parts` (new: the list of launchers and the fingerprints of all parts but the engine), `times` (the clock) | all |
| | `infrastructure\backup` | `backup`, `backup_exclude` | all |
| | `infrastructure\installer` | as `installer\` now | DEV; in a release at its top, as now; never in a tree |
| | `infrastructure\deploy` | as `deploy\` now | DEV only |
| **Research** | `src\research` | the engine | all |
| | `src\methods`, `src\evaluation` | the methods, the prize divisions | all |
| | `src\reporting` (with `studies`), `src\updater` | as now | all |
| | `src\research_command.py` | the front door, as now | all |
| **DB** | `DB\system`, `DB\examples`, `DB\AV` | as now | all, optional |

An installed tree would hold `infrastructure\shared` and `infrastructure\backup` and never the other two. A release
names its files one by one, so this is a list and not a rule to remember; a test holds it.

**`shared` must not become a place for odds and ends.** In it goes only what at least two of these use: the commands,
the backup, the installer, DB, reporting. Nothing in it may be needed to calculate a forecast or a score.

**One ordinary backup:** `Backup.bat` -> `src\research_command.py` -> `shared.settings`, `shared.tree_lock` ->
`backup.backup` -> `backup.backup_exclude` -> `shared.db_record`.

## 4. Rows that change

| Row | Now proposed |
| --- | --- |
| M01, M02 | MOVE to `infrastructure\backup` |
| M03 to M07 | MOVE to `infrastructure\shared` |
| M08 `method_status.py` | **STAYS in `src\research`.** Retiring a method is about the methods. It is rarely changed, so counting it with the engine costs little. This also ends the question I put to you about it |
| M09 `code_identity.py` | SPLIT, as before: the engine's fingerprint and marker stay; the launchers' list and the other parts' fingerprints go to `shared\parts.py` |
| M10 `db_times.py` | MOVE to `shared\times.py` |
| M11 `src\research_command.py` | **STAYS, and stays counted with the engine,** as now. No exception by name. The installer starts it by its path in trees of the present layout, so moving it would break a copy of data into one of those |
| S06, S07 `installer`, `deploy` | MOVE under `infrastructure`, contents unchanged. **This is a second step that can be left out:** it changes no fingerprint of the science, touches about 70 files (50 of them tests, mostly one line), and alters the command typed for the SAME proof. I recommend it, because otherwise infrastructure is again in three places |
| C04 an older release into a new tree | Easier than in my version: older software ignores the new top folder, which would be left lying unused. Still to be tested |
| C05 | The engine's rule is unchanged. Test: every program file belongs to exactly one part, one method, DB, or DEV's own tools |
| C08 | 10 program files name the new folder on the path. Test each start point from another folder |
| C11 | The owner's scripts: no change; he has no others of his own as yet that use these files (his words, 30 December, 19:51: "no other scripts of mine as yet"). The SAME proof's typed command changes, in the manual, if `deploy` moves |
| New: C12 | A copy of software must also remove `infrastructure` where the backup, being older, has none |
| New: C13 | The import names would be `shared`, `backup`, `installer`, `deploy`, so that the installer's own imports read the same in DEV and in a release |

C01 (the installed record's fifth part, and reading today's form), C02, C03, C06, C07, C09 and C10 stand as they were.

**What stays in `src\research` though everything uses it:** `windows_text`, `method_flags`, `variant_folders`,
`variant_lists`. The science reads its marks, declarations and lists through them, so a change to them must still be
able to make everything again. The manual's map must say so.

## 5. Two places where I differ from the reviewer's list

1. **The name `src`.** I would not rename it to `research`. The paths are written into every method's tools, tests and
   papers, and `research\research` would puzzle more than it helps. The manual can say: `src` is Research.
2. **"Studies" under Research and "Experiments" under DB** need one plain rule, or the next thing built will have two
   homes. Proposed: a *study* reads the weekly results and runs with the job (E_068); an *experiment* makes databases
   of its own and runs when asked (AV today; PCF next). **PCF's programs must not go into `src`:** they would be
   counted as the engine, and every change to them would make every forecast again. So `DB\experiments\PCF`, with its
   databases outside the tree as RAT-200 has it. AV can move beside it then, or stay; it need not be settled now.

**The owner's working area:** his own files can lie anywhere in `DB` today, and one lies loose at its top. A folder
such as `DB\mine` would keep them apart from the project's. That is his to choose, and nothing needs building for it.

## 6. The cost, and what is not proved

**Unchanged:** one full recalculation in each tree, which R-064 needs anyway; the approvals INFRA and DB; DEV's SAME
proof; one release. After that a change to backups, settings, the lock, the launchers' list, the installer or DEV's
tools makes no forecast again.

**Not proved:** nothing here has been tried. Before any code for DEV, I would first make a throwaway copy in the
cloud, move the files by a script, and run the tests that use them. That would show whether 10 and 42 are the true
numbers. It needs the owner's word, since the work is paused.

## 7. The plan, in three steps that can each be read alone

1. **The move:** files change place and import lines change, nothing else. Then every start point is tried.
2. **The parts and records:** the fifth part, today's records still read, old backup into new tree, new release into
   old tree.
3. **The doubles end:** one matcher of `*` and `?`, one reader of `INSTALLED_DB.json`, one list of each part's files.

R-064 travels whole inside this, as turn 2 section 8 says. The rows of both papers are the checklist to be
cross-checked before and after.

## 8. For the reviewer to challenge

1. Is the owner's layout really no riskier than mine to deliver? Trace `copying.copy_software`,
   `planner.plan_infrastructure` and `layout.part_files` yourself.
2. `shared`: is anything in it that the science needs, or anything outside it that belongs?
3. M08 and M11, which I now leave with the engine.
4. Whether moving `installer` and `deploy` is worth touching some 70 files.
5. The rule for studies and experiments.
