# RAT-202: Claude's corrections after the independent build review (31 December 2026)

Answers `exchange/ChatGPT_RAT202_Infrastructure_Build_Review_20261231.md` (`b53f254a`). Every point was checked against the
code first. **All of B1 to B4 and R1 are right and are met.** Nothing was pulled or run on the owner's PCs.

## The points, one by one

| Point | Found true? | What was done |
| --- | --- | --- |
| **B1** a folder that cannot be asked about was taken for none | Yes: `os.path.lexists` is False on access denied | One walk, `walk_whole` in `src/research/code_identity.py`, serves the engine's listing and every other. Only "no such file" is "not there"; anything else is an error. It comes out as a named refusal in DEV's approval, the packing, the release's own check, the installed check, an install, a copy, and the research job (which had none for an engine it cannot read) |
| **B2** a junction could lead an install or a copy out of the tree | Yes, and in two ways: through `infrastructure` itself, and through a junction inside a folder, whose files an install would have deleted as "no longer in the release" | (1) `receiver.check_replaced_folders`: `src`, `infrastructure` and the two folders must be real folders of the tree, by the check the working folders have had all along (`check_real_folder`). Before the plan is shown, and again under the lock; for an install and for a copy of `software` or `both`. (2) `walk_whole` stops at a link or a junction inside a folder it lists. `DB` and everything else in the tree is not looked at |
| **B3** a new test read the owner's own Python in `DB` | Yes | The test reads only what the project's own list names; a relative import with no name is passed over. A new test shows that an unfinished file and an `import backup` of the owner's are left alone, and that the same line in the project's software is caught |
| **B4** the manual's order was not the ratified one | Yes | Manual 6.3 has the RAT-202 order first, with the holds and the backup to keep. 11.3 now says that "differs from its record" can be a tool too old or real damage, and how to tell; and that files are moved out in the tree, never in a backup. The plan of a copy names both folders, and says when an old backup takes them away. The examples give QA on `G:` |
| **C** the twenty old remarks | Agreed | Left as they are; a note stands beside the generator's constants |
| **R1** the rulebook | Yes | Candidate r2, in the same file: no real `BACKUP_EXCLUDE.ini` is ever taken, DEV's included; a rehearsal uses invented lists and an invented experiments' folder. `DB_MOVIE`, `DB_BUILD_AND_RUN_AV` and `AV_RUN` are named. The chain that follows a clean `Run_Research` is named. The earlier and the present form of `ENVIRONMENT.ini` are told apart |

## Two things the review did not name

1. The plan of an install said "only the updater, the reporting part or the root files differ". It now names the two folders.
2. The words of `Make_Release.bat` blamed the transfer folder when a file of DEV could not be read. They now give both.

## Where this differs from what the owner has decided or been shown

1. **One new refusal, which he has not asked for (B2):** an install, or a copy of software, stops before changing anything if
   `src`, `infrastructure` or one of the two folders is a link, a junction or a file. `src` is in it because the same line
   covers it: with `src` a junction a copy already failed, but after its backup and with the lock left behind.
2. **The runner may not copy DEV's own `BACKUP_EXCLUDE.ini`**, which r1 of the rulebook allowed if a task named it.

## Not taken up

- `tools/check_module_origin.py` belongs to the retired first system and checks nothing of the present layout. It is left as it
  is and will not be used; the rehearsal uses `infra_trial/origins.py`.
- An older tool that finds no record in the target cannot know its age. As the review says, that is from before the move, and
  nothing is added for it.

## For the step sheet, so that it is not lost

- Look in each tree for `infrastructure` AND for `infrastructure.py`, before the pull and before the first install.
- DEV's backup made before the pull is kept until every tree has the release.
- The release must say that it carries DB: a job that ends well does not show that DB and AV start.

## What was run

In the cloud, on Linux, with invented draws: see `exchange/CLAUDE_WEB_TOOLS/infra_build/README.md`. Transitions against
today's release 72 of 72; the tests of what the corrections touch, 27 files, 795 tests, none failing; planted faults, now with
the name of the test that notices each: 39 of 39, thirteen of them for these corrections.
A junction itself can be made only on Windows: here a link stood in for it, and once the question "is this a junction?" was
answered for it. The rehearsal should have one real junction, on a throwaway tree.
