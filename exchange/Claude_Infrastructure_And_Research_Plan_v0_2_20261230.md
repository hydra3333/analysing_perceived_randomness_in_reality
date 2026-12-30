# Infrastructure apart from research: the plan | v0.2 | Claude | 30 December 2026

**For the owner's decision.** It replaces v0.1. The reviewer read v0.1 (`62271746`): a conditional pass, no further
redesign, and amendments, which are made here (section 11). Nothing in it is approved, and nothing of the living
system has been changed. Written on Opus 5.6, without Fable.

**[trial]** marks what the throwaway trial in the cloud showed: on Linux, with invented draws and invented trees.
Its scripts and what they printed are in `exchange/CLAUDE_WEB_TOOLS/infra_trial/`.

## 1. In short

**The aim, in the owner's words:** "a backuper is a backuper. an installer is an installer. it seems both share some
code. none are specifically research."

**What it does.** One new folder, `infrastructure`, holds the backup, the installer, what they share, and DEV's own
tools. `src` then holds research and nothing else. `DB` stays as it is. The four parts of R-064 go in with it: the
backup exclude list, the faster backups, the experiments' folder, and wildcards in the install lists.

**What changes for the owner day to day.** The same BATs, the same settings files in the same places, the same two
approvals. One typed command changes its path (the SAME proof). Every tree calculates everything once more, which
R-064 needed anyway. After that, a change to backups, settings, the lock, the installer or DEV's tools makes no
forecast again [trial].

**The trial.** Today's released software and the moved software were run against each other on invented trees: 72 of
72 checks pass [trial]. No BAT was run and no real result was used; those tests are still to come (section 10).

## 2. What the owner is asked to decide

| | Question | Recommended | The other way |
| --- | --- | --- | --- |
| **1** | May Claude write this plan into DEV's code on `main`, with R-064 in it? | **Yes.** It allows the writing and the reviewer's reading only. Every pull, run, approval, release and install stays a separate word of his | Leave the code as it is, with R-064 paused |
| **2** | When is DEV pulled: before or after the rehearsal on his PC? | **Before, straight after a `Backup.bat` in DEV.** The rehearsal then uses the pulled software on throwaway trees, and nothing is run in DEV until it passes. One copy of the software, one rulebook | Rehearse from a separate copy of the repository first. DEV stays untouched longer, but the runner then needs a second workspace and its own instructions |

If the rehearsal finds a fault, it is put right on `main` and pulled again. QA, PROD and the i5 are not touched by
any of this, so the weekly work in PROD goes on as usual.

## 3. Every difference from what the owner decided or was shown before

**From what he approved in R-064 (RAT-200, RAT-201):**

1. Its new files lie in `infrastructure\backup` and `infrastructure\shared`, not in `src\research`.
2. **One matcher of `*` and `?`** serves the backup list and the install lists, where RAT-201 allowed two. It lies
   in `infrastructure\shared`. Each list keeps its own rules.

**From how things are today:**

3. `installer` and `deploy` move under `infrastructure`. The command for the SAME proof becomes `...python.exe -I -B
   infrastructure\deploy\compare_science_with_backup.py <backup>`.
4. The clock moves out of `DB`, so the times are shown in a tree without DB too.
5. The installed record's "launchers" fingerprint covers the two new folders as well. The record keeps its form.
6. A release's own list (`RELEASE.json`) becomes `RELEASE-3`, and DEV's approval of INFRA gains one line.
7. **Once PROD has the new release, always use a new release to install or copy.** An older release's copier refuses
   software from a new backup, even with `--older`, and refuses to put data into a tree of the new layout. The
   helpers take the newest release by themselves.
8. **`infrastructure\shared` and `infrastructure\backup` belong to the project,** as `src` does now. An install or a
   copy replaces them, so nothing of his own should lie in them, and nothing else of his should be called
   `infrastructure`.
9. One new line in the plan an install or a copy shows, when a tree would keep DB programs that did not come with
   the new software. It is a line, not a question or a stop.
10. The runner's rulebook needs a new version, because it forbids programs by their path. The old prohibitions stay
    in it.
11. Two more pieces of code end up in one place instead of two: the reading of the DB record
    (`infrastructure\shared\db_record.py`; `DB\system\db_software.py` has a reader of its own today, whose stricter
    checks before a build are kept), and the listing of the files of a folder (in `code_identity.py`; the installer
    has its own today).

**From what the two AIs had proposed earlier today:**

12. The extra line in the installed record is dropped; point 5 does its work.
13. Import names are written in full (`infrastructure.shared...`), so that a script of his called `shared.py` or
    `backup.py` is not hidden by ours.

Nothing he decided is dropped.

## 4. The map

| Folder | What is in it | In which trees |
| --- | --- | --- |
| `infrastructure\shared` | `settings`, `tree_lock`, `package_list`, `installed_record`, `db_record`; `command_times` (the clock); `parts` (new: the list of launchers, the two folders, their fingerprint); the matcher of `*` and `?` | all |
| `infrastructure\backup` | `backup`, `backup_exclude` | all |
| `infrastructure\installer` | as `installer\` now | DEV; at the top of a release, as now; never in a tree |
| `infrastructure\deploy` | as `deploy\` now | DEV only |
| `src` | research: the engine, methods, evaluation, reporting with its studies, the updater, and the front door `research_command.py` | all |
| `DB` | as now | all, optional |

**What stays in `src\research` though others use it:** `method_status` (retiring a method is about methods),
`code_identity` (it loses only the launchers' list and fingerprint), `windows_text`, `method_flags`,
`variant_folders`, `variant_lists`. The science reads its marks and lists through them.

**What may go into `shared`:** only what at least two of these use: the commands, the backup, the installer, DB,
reporting. Nothing in it may be needed to calculate a forecast or a score.

**Studies and experiments:** what makes and uses a database of its own belongs in `DB`; what reads the weekly
results into a report belongs with reporting. PCF's programs go into `DB\experiments\PCF` when PCF resumes, never
into `src`.

## 5. How the two new folders are delivered and protected

**One list** names them. The approval, the packing, the release's own check, the plan, the removal of files no
longer wanted, the copy, the record, and the check wherever the installed record is checked, all read that list.

**The record.** `INSTALLED.json` keeps its form and its four parts. Its "launchers" fingerprint is made as today,
over the root files that run, and then goes on over every file of the two folders. For a sound record made by either
release [trial]:

| Case | What happens |
| --- | --- |
| A tree or a backup of today's layout, read by the new software | It has no such files, so its fingerprint is exactly today's: sound |
| A file of the folders changed, missing or added in a QA or a PROD | The commands that check the record stop, as for `src` today: every command of the tree but a backup, and `DB_BUILD` |
| A new backup with a folder missing, or both, or one byte changed | Refused as a source of software; not a file of the tree changed |
| Today's own copier given a backup of the new layout | Refused, with and without `--older`; not a file of the tree changed |
| Today's own installer, with an older release, on a tree of the new layout | It still reads the last release's name, and refuses without `--older` |

**What it does not promise.** A matching fingerprint says the files are the ones installed, not that every program
will start. If a file every program needs is missing, a command ends in Python's own words instead of ours, as it
would for `src` today.

**In the real code, as the reviewer asks** (his P1 and P2), each with its test:

- One listing of a folder's files for the fingerprint, the packing and the copy. It judges a name inside the tree
  only, and a folder that cannot be read is an error, never an empty list.
- DEV's approval and the packing refuse if either folder is missing or empty.
- The list of launchers used for a tree of today's layout stays exactly as it is, if a BAT is ever added.
- Nothing lies directly in `infrastructure`; a test holds DEV and a release to that.

**Two cases that are refused though nobody did wrong,** to be named in the manual: a tree of today's layout that
already holds files under one of the two names; and a tree of the new layout that was taken back with an older
release and `--older`. Neither can then give its software to another tree. The record is never edited to get past
it.

## 6. The transitions, as tried

"Old" is the layout of the release of 28 December; "new" the one proposed. All rows were run by the programs' own
commands, with both games [trial].

| Row | From | What was done | What happened |
| --- | --- | --- | --- |
| A | old DEV, six real variants, some 160 invented draws a game | its backup; the move brought by Git; its job; the project's own proof | everything calculated once; `RESULT: SAME` for both games |
| B | old QA | the new release, with DB | backup, install, job; nothing old left; every forecast and score the same; DB programs start; the next job writes no forecast and no score |
| C | old QA | the new release without DB | research still runs. The plan says beforehand that the DB programs may not start, and they do not; a release with DB cures it |
| D | empty folder, QA | the new release, through its pause | as now; the same forecasts and scores as today's software makes |
| E | new QA | software and data from an old PROD backup | refused without `--older`. With it: whole and sound in the old layout, DB with it. The new release brings it forward again |
| F | old QA, new QA, empty PROD folder | software, or both, from a new PROD backup | each whole and sound in the new layout |
| G | new DEV | data from an old PROD backup | only data changes; the same results |
| H | old QA; new QA | an install, and a copy, stopped at ten chosen places | the lock is kept and the job does not run. With the lock removed by hand, the same command finishes it in nine of them; the tenth is below |
| I | new QA | today's installer | refused without `--older`. With it, it works, and the two folders lie there unused. The new release puts it right |
| J | old QA; new QA | today's copier | software from a new backup: refused. Data from a new backup into an old QA: works. Data into a new QA: refused |

**The two fingerprints** [trial]. A line added in `infrastructure\shared`: DEV's job writes 0 forecasts and 0 scores
in both games, and none of the 8 forecast and score files is touched. A line added in the engine: all 8 are written
again, with the same results, and the job after that writes nothing.

**H, the one place found.** A copy of software takes `src` away whole and then puts it back. Stopped between the
two, the same command refuses, because the folder no longer looks like a tree. That is so in today's software too.
No code is proposed for it. The manual gets the way on: first make sure no job is running, as now; then start afresh
in an empty folder, or go back to the backup made before. A backup does not bring back what his exclude list left
out, nor experiment databases kept elsewhere.

**After a half-stopped first install** a command may end in Python's own words instead of ours: the old files are gone
and the new ones not all there. The step sheet says so.

**The way back** from the new layout is the backup made before, not an older release.

## 7. Nothing left behind

A search of the files as they lie on the disk found 205 live lines using an old place or name before the move and 0
after, for the patterns it looks for; 18 lines of words remain and are put right by hand [trial]. Because a search
finds only what it looks for, the list of who uses each moved file is also gone through one by one, and every
program is started once from another folder.

**The owner's helpers.** The six masters in `exchange/OWNER_SCRIPTS` name none of the moved places. They call the
root BATs and the release's BATs, whose names do not change. The live copies under `D:\DELETE_ME\a_p_r_i_r_transfer`
and `E:\a_p_r_i_r\a_p_r_i_r_transfer` are compared with the masters, with his word, and any other script there is
looked at.

## 8. The project's own tests

On the moved copy, 35 test files that use what moved: 958 tests, 5 fail, each because my script made a line too
long. In the real change all of them must pass. The method tests were loaded, not run; DEV's whole suite was not
run.

## 9. What is not proved yet

1. **Windows.** No BAT was run.
2. **Real results.** The SAME proof in DEV, both games, is still needed.
3. **The three doubles ended** (section 3, points 2 and 11) were not part of the trial.
4. **DB in full.** A build and a query of invented results worked in the new layout; the owner's own databases, his
   movies and AV were not run.

## 10. The order of work, if the owner says yes to both

| Step | Who | What |
| --- | --- | --- |
| 1 | Claude | Writes the change, by hand, with a test for each rule. Pushed to `main` once, with the manual and the runner's new rulebook |
| 2 | ChatGPT | Reads it. Corrections. **Still no pull** |
| 3 | The owner, on his word | Looks whether a tree already holds a folder called `infrastructure` (one line for each tree); `Backup.bat` in DEV; then the pull. **Nothing is run in DEV yet, helper 4 included** |
| 4 | The runner, on his word | The rehearsal under `D:\DELETE_ME`, with the BATs, on throwaway trees: rows A to J in short, today's release against the new one, and stand-ins of helpers 2a, 3 and 4 |
| 5 | The owner, each on his word | DEV's job, both games; the SAME proof; the two approvals; the release, which must say that it carries DB |
| 6 | The owner, each on his word | QA; the 3900X's PROD; the i5's PROD. Helpers 3 and 4 only after PROD has the new release |
| 7 | The owner | His own `BACKUP_EXCLUDE.ini` files and `experiment_db_root` lines, when he likes. Then PCF resumes |

Helper 2b and the i5's helper do the same as 2a with other paths. Helper 1 begins with a pull, so it is not
rehearsed; the two BATs it calls are. **Until step 3: no pull. Helper 1 only from step 5 on.**

## 11. The reviewer's review of v0.1, point by point

| His point | What was done |
| --- | --- |
| P1, the listing of files | Taken in (section 5). He is right that the name test also looked at folders above the tree. Today's code has the same slip, in two places; one listing ends both |
| P1, files already there; an old release put over a new one | Taken in (section 5; step 3) |
| P2, other things called `infrastructure` | Tried. An `infrastructure.py` in a tree's root stops the job at once, loudly. A stray `infrastructure\__init__.py` does no harm and is not noticed. So: the name is reserved, we put nothing there, and step 3 looks. No further machinery |
| P2, the origin check | He is right that it helped the programs with a path a direct start does not give. Taken out and repeated: every program still finds its own modules, none twice, and the parent folder is the tree's own. Worker processes and BATs are for the rehearsal |
| P3, the recalculation test | **He is right, and it was worse than he says: my check in DEV had watched no file at all.** Done again for both games, by the job's own count and by the files (section 6). It holds |
| P4, "nothing changed" | The refusals now compare every file of the tree but `.venv` |
| P4, the copy's DB line | Now tried for copies, both directions |
| P4, H, C, `nothing_old`, tests, DB | Worded as he asks (sections 6 to 9) |
| Differences for the owner | Section 3 is now thirteen points in three groups |
| Helpers and live copies | Section 7 and steps 3 and 4. Three stand-ins, not six, for the reason under the table |
| How the software reaches the rehearsal | The owner's question 2 |
