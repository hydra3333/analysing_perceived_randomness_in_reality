# Infrastructure apart from research: the plan | v0.1 | Claude | 30 December 2026

**(Superseded the same day by v0.2, `exchange/Claude_Infrastructure_And_Research_Plan_v0_2_20261230.md`: read that.)**

The one paper that turns 1 to 5 lead to. It replaces turns 2 and 4 where it differs, and answers the reviewer's turn
5 (`82befeb6`). **For the reviewer to read first, then for the owner's decision.** Nothing in it is approved, and
nothing of the living system has been changed. Written on Opus 5.6, without Fable.

**[trial]** marks what the throwaway trial in the cloud showed. The owner allowed it on 30 December 2026, 20:23. Its
scripts and what they printed are in `exchange/CLAUDE_WEB_TOOLS/infra_trial/`.

## 1. In short, for the owner

**The aim, in his words:** "a backuper is a backuper. an installer is an installer. it seems both share some code.
none are specifically research."

**What it does.** One new folder, `infrastructure`, holds the backup, the installer, what they share, and DEV's own
tools. `src` then holds research and nothing else. `DB` stays as it is. The work of R-064 goes in with it.

**What he would notice.** Nothing in how he works: the same BATs, the same settings files in the same places, the
same two approvals. One typed command changes its path (the SAME proof). Every tree calculates everything once more,
which R-064 needed anyway. After that, a change to backups, settings, the lock, the installer or DEV's tools makes
no forecast again.

**The trial worked.** The move was made on a copy, and today's released software and the moved software were run
against each other on invented trees: **69 of 69 checks pass** [trial]. It also found three faults in our own plan,
all now cured in it (section 5).

## 2. The map

| Folder | What is in it | In which trees |
| --- | --- | --- |
| `infrastructure\shared` | `settings`, `tree_lock`, `package_list`, `installed_record`, `db_record`; `command_times` (the clock, now in `DB\system`); `parts` (new: the list of launchers, the two folders below, and their fingerprint) | all |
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

## 3. Differences from what the owner decided or was shown before

1. **R-064's new files** lie in `infrastructure\backup` and `infrastructure\shared`, not in `src\research`
   (RAT-200).
2. **One matcher of `*` and `?`** serves the backup list and the install lists, where RAT-201 allowed two.
3. **`installer` and `deploy` move** under `infrastructure`. The command for the SAME proof becomes `...python.exe
   -I -B infrastructure\deploy\compare_science_with_backup.py <backup>`.
4. **The clock moves out of `DB`,** so the times are shown in a tree without DB too.
5. **The installed record's "launchers" fingerprint** covers the two new folders as well. The record keeps its form.
6. **A release's own list** (`RELEASE.json`) and DEV's approval file each gain one entry.
7. **One new line in the plan** an install or a copy shows, when a tree would keep DB programs that did not come
   with the new software: they may not start until a release carrying DB is installed. It is a line, not a question
   or a stop.
8. **The runner's rulebook** needs a new version, because it forbids programs by their path.

Nothing he decided is dropped: the exclude lists, the faster backups, `experiment_db_root` and the wildcards go in
as built and reviewed.

## 4. How the two new folders are protected and delivered

**One list** names them (`parts.GIVEN_FOLDERS`: `infrastructure/backup`, `infrastructure/shared`). The approval, the
packing, the release's own check, the plan, the removal of files no longer wanted, the copy, the record and the
check at every start all read that list.

**The record.** `INSTALLED.json` keeps its form and its four parts. Its "launchers" fingerprint is made as today,
over the root files that run, and then goes on over every file of the two folders. That one step does all of this
[trial]:

| Case | What happens |
| --- | --- |
| A tree or a backup of today's layout, read by the new software | It has no such files, so its fingerprint is exactly today's: sound |
| A file of the folders changed, missing or added in a QA or a PROD | Every command but a backup stops, as for `src` today |
| A backup with a folder missing, or both, or one byte changed | Refused as a source of software; nothing changed |
| **Today's own copier given a backup of the new layout** | **Refused, with and without `--older`; not one file of the tree changed** |
| Today's own installer, with an older release, on a tree of the new layout | It still reads the last release's name, and refuses without `--older` |

**A copy of software** replaces `src` and the two folders whole, and looks at nothing else under `infrastructure`.
From a backup of today's layout it takes the two away, and the empty parent with them.

**An install** goes by the list, so a later release can bring a file more or take one away without anything being
calculated again [trial].

## 5. The three faults the trial and turn 5 found in our plan

1. **The reviewer's J5-1 is real.** Without a cure, today's copier takes a new backup, leaves the two folders out,
   says "COPY COMPLETED", and the tree cannot start [trial]. **My cure is not the one he proposed,** though it uses
   the same place. He suggested a version line inside the launchers' fingerprint, beside my extra line in the
   record. Letting that fingerprint cover the folders' files does the work of both: the extra line of turn 4 is not
   needed, there is no new rule for reading a record, and a damaged backup cannot pass for an old one by losing a
   line.
2. **The short import names would have taken names from the owner.** Turn 4 proposed `shared.settings` and
   `backup.backup`. `DB_PYTHON.bat` puts the project's folders before his script's own. A helper of his called
   `backup.py` or `shared.py` was then hidden by ours and his script failed [trial]. **So the names are written in
   full: `infrastructure.shared.settings`, `infrastructure.backup.backup`.** The tree's own folder goes on the path
   once. The installer stays `installer`, as it is called in a release. Every program was then started from another
   folder: each found all its modules in its own tree, none under two names [trial].
3. **A copy of today's layout left an empty `infrastructure` folder.** Harmless; cured with three lines.

## 6. The transitions, as tried

"Old" is the layout of the release of 28 December; "new" the one proposed. All rows were run by the programs' own
commands, on invented trees with both games [trial].

| Row | From | What was done | What happened |
| --- | --- | --- | --- |
| A | old DEV, with six real variants (E_001, E_012, E_029, E_061) and some 160 invented draws a game | its backup; the move brought by Git; its job; the project's own proof | everything calculated once; **`RESULT: SAME`** for both games |
| B | old QA | the new release, with DB | backup, install, job; nothing old left; every forecast and score the same; DB programs start; the next job has nothing to do again |
| C | old QA | the new release without DB | the plan says beforehand that the DB programs may not start, and they do not; forecasts and reports are not touched; a release with DB cures it |
| D | empty folder, QA | the new release, through its pause | as now; the same forecasts and scores as today's software makes |
| E | new QA | software and data from an **old** PROD backup | **refused** without `--older`. With it: whole and sound in the old layout, DB with it. The new release brings it forward again |
| F | old QA, new QA, empty PROD folder | software, or both, from a **new** PROD backup | each whole and sound in the new layout |
| G | new DEV | data from an **old** PROD backup | only data changes; the same results |
| J | old QA | **today's copier,** a new PROD backup | software or both: refused, nothing changed. Data alone: works |
| J2 | new QA | **today's copier,** data from an old PROD backup | refused, nothing changed: use the new release's copier |
| H | old QA; new QA | an install, and a copy, stopped after 0 to 70 files | the lock is kept, the job does not run, and the same command finishes it, **but for one moment,** below |
| I | new QA | today's installer | refused without `--older`. With it: it works, and the two folders lie there unused. The new release then puts it right |

**H, the one moment.** A copy of software takes `src` away whole and then puts it back. Stopped exactly between the
two, the same command refuses, because the folder no longer looks like a tree. The reviewer foresaw it, and **it is
so in today's software too.** I propose no code for it: the message already names the ways on, and the manual gets
one sentence (start afresh in an empty folder, or put the backup back).

**After a half-stopped first install** a command may end in Python's own words instead of ours, because the old
files are gone and the new ones not all there. That can happen once in each tree, at this move only. The step sheet
says so.

**I, the way back.** Not an older release, but the backup made before.

## 7. Nothing left behind

`nothing_old.py` reads the files as they lie on the disk, new ones too, not Git's list. **205 live lines used an old
place or an old name before the move, 0 after; 18 lines of words remain** and are put right by hand. All 52 programs
and tests that find their tree by counting folders above themselves find it [trial].

This replaces what turn 4 said about `every_reference.py`: the reviewer is right that its 682 are hits and that
"nothing but history" was no usable rule. That list stays as the place to look; the rule is now **no live use of an
old place or name**, and every program started once from another folder.

**Outside DEV:** the owner's six helpers name none of the moved places. The runner's rulebook and its
`check_module_origin.py` do, and change with it. Old evidence is not touched.

## 8. The project's own tests on the moved copy

The 35 test files that use what moved: **958 tests, 5 fail,** each only because my script made a line too long; in
the real change those lines are written by hand. The 24 files of the methods' tests were loaded, not run. Tests that
build an invented tree had to be told of the new places, as expected; one case went (a release without the clock
cannot exist any more).

## 9. What is not proved

1. **Windows.** Everything here ran on Linux. No BAT was run. That is for the rehearsal on the owner's PC, with his
   word.
2. **Real results.** The trial used invented draws. The SAME proof in DEV, both games, is still needed.
3. **The doubles** (one matcher, one reader of the DB record, one list of part files) were not part of the trial.
4. **The owner's live copies of the helpers** have not been compared with our masters.

## 10. The order of work, if the owner approves

1. **The change, on `main`, pushed once.** Two commits, each of which runs: the move with everything that delivers
   it; then the doubles. Written by hand, with the coding practices, a test with a planted fault for each rule, and
   the manual's map.
2. **The reviewer reads it.** Then the runner's rulebook, before any runner task.
3. **A rehearsal** on the owner's PC under `D:\DELETE_ME`, on invented trees, by the BATs: rows A to J in short, and
   the owner's helpers on stand-ins. Needs his word.
4. **The step sheet for the real trees,** each step with his word: `Backup.bat` in DEV; pull; DEV's job on both
   games; the SAME proof; the two approvals; the release, **which must say that it carries DB**; QA; PROD; the i5.
   Helpers 3 and 4 only after PROD has the new release. From then on use the new release for every copy.

**Until then: no pull and no helper 1.**

## 11. The reviewer's turn 5, point by point

| His point | Answer |
| --- | --- |
| J5-1 | Real, shown, cured (sections 4 and 5). His tests, old on new, old on old, new on both, and a backup with the folders stripped, are all in the trial |
| J5-2 | With the cure the extra field is gone, and most of its rules with it. What stays: one list of the two folders; both writers of the record use the one function; a readable release name even when the tree differs; approved bytes checked in the release, in the plan and after the install |
| J5-3, E | Right: refused without `--older`. Corrected |
| J5-3, H | Right about the moment without `src`. Shown, and stated in section 6. Not built for, by the owner's rule on the very unlikely |
| J5-3, I | Shown with and without `--older`, and the way back. A backup of such a mixed tree would be refused as a source, which is right (read in the code, not run) |
| J5-3, B and D | The later update that drops a file is in the trial |
| J5-4 | Taken in: one line in the plan of an install and of a copy, in both directions. Seen in the plan of an install (row C); the copy uses the same line, which was not run |
| J5-5 | Taken in (section 7) |
| A namesake beside ours | Tried, and it changed the plan (section 5, point 2) |
| "Do not delete untracked contents of old folders on the step sheet" | Agreed. The pull left only Python's own cache in `installer` [trial]; the step sheet shows how to look, and he decides |
| One integrated commit | Agreed in substance: each commit runs by itself, and they are pushed together |

## 12. What I ask of the reviewer

1. **The cure in section 4.** Is there a tree or a backup, old or new, that the wider "launchers" fingerprint would
   judge wrongly?
2. The full import names (section 5, point 2), which change what we had agreed.
3. Whether section 3 is a complete list of differences from what the owner decided.

If he has no objection that needs a new design, this paper goes to the owner for his decision.
