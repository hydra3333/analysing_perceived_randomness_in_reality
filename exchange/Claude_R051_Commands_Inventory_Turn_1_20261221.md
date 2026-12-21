# R-051, turn 1: an inventory of the commands that are hard to find (facts only)

**Date:** 21 December 2026. **Written by:** the Claude web chat. **Status: facts for the reviewer; no recommendation.**
**This is part (b) of the owner's choice** (22:51: "fable not back until tomorrow midday so (b)"): the factual
inventory, written on Opus. Options and a recommendation wait for Fable, from tomorrow midday. **Reviewer, please be
extra vigilant.** Nothing here is designed, built, released or run. Nothing is put for approval, so it carries no
list of differences; the recommendation paper will.

**Evidence** (the rule of entry 1257): `exchange/CLAUDE_WEB_TOOLS/r051/inventory_commands.py`, run on DEV at
`1317f2cf` and on the owner's release `RELEASE_3900X_20261221_221916` (the ZIP he sent at 22:21). Its output is
`inventory_commands_output_20261221.txt`, cited as "inventory output".

## 0. In short

- **What R-051 asks** (the owner's decision, entry 1292): a joint assessment, toward a joint recommendation for his
  formal decision, of two things. (a) Giving every tree a root command for the routine uses of `Copy_From_Backup`.
  (b) Any other useful command that is hard to find. Kept with it (entry 1295): the flood of W3 notices after a copy
  of data into DEV.
- **The inventory.**
  - 11 commands are in every tree's top folder and 3 more are in DEV's.
  - 2 live only at the top of an unpacked release: `Install_Release` and `Copy_From_Backup`.
  - 1 lies inside every tree, below the top: E_68's own launcher, called by `Run_Studies.bat`.
  - 3 are DEV programs typed with DEV's Python, without a launcher.
  - 1 DEV folder holds tools outside every install: the CPU tester.
  - 6 helpers of the owner lie outside every tree.
- **Every command has its entry in the manual's Appendix A,** except E_68's launcher (not a command of its own),
  the CPU tester (outside by design) and the owner's newest helper. So what makes them hard to find is where they
  live, not a lack of description.
- **The case that started R-051.** The two routine uses of `Copy_From_Backup`, a copy of data into a tree that
  exists and `--check` of a backup, live only in a release unpacked under `D:\DELETE_ME\`, a folder kept to be
  emptied. The reasons the ratified design gives for that place (RAT-163, S7) fit an install and a copy of software.
  They do not fit those two uses (entry 1292).

## 1. Where every command lives today (inventory output)

| Where | Commands | Started by | The manual |
|---|---|---|---|
| **A. Every tree's top folder** (11) | `Run_Research`, `Run_Studies`, `Run_Results_Updater` (the owner only), `Run_Reports`, `Backup`, `Retire_Method`, `Reinstate_Method`, and the four environment scripts | typed; `Run_Studies` also by `Run_Research`; `Backup` also by jobs and installs | each its own Appendix A entry (the four environment scripts share one) |
| **B. DEV's top folder only** (3) | `Make_Installable`, `Make_Release`, `Who_Uses` | typed; the first two also by helper 1 | each its own entry ("DEV only") |
| **C. Only at the top of an unpacked release** (2) | `Install_Release`, `Copy_From_Backup` (their source in DEV: `installer\start\`) | typed; and by the helpers (2a, 2b and 3 install; 3_QA and 4 copy) | each its own entry ("from an unpacked release"); section 11 |
| **D. Inside every tree, below the top** (1) | `src\reporting\studies\E_068\Run_Study_E68.bat` | `Run_Studies.bat`; its header says it "is not a command of its own" | none |
| **E. DEV only, typed with DEV's Python, no launcher** (3) | `deploy\compare_science_with_backup.py`, `method_template\diagnose.py`, the test suite (`-m unittest discover -s tests -p "test_research_*.py"`) | typed | each its own entry ("DEV only") |
| **F. DEV only, outside every install and fingerprint** (1 folder) | `cpu_topology_tester\` (`worker_spreading_probe.py`, `hwmonitor_log_summary.py`) | typed, by hand (its README: for example on a new PC) | none |
| **G. Outside every tree** (6) | the owner's helpers: `1_Flag_And_Release_3900X`, `2a_Update_QA_3900X`, `2b_Update_PROD_3900X`, `3_QA_Copy_From_PROD_SOFTWARE_AND_DATA_3900X`, `3_Update_PROD_I4670`, `4_DEV_Copy_From_PROD_DATA_3900X` (master copies in `exchange\OWNER_SCRIPTS\`, run from the transfer folders) | typed | the first five in the guide before section 1; helper 4 not in the manual |

**Also from the inventory:**
- `installer\layout.py`'s `ROOT_FILES` (a tree's top-folder files) does not name `Copy_From_Backup`.
- Every subcommand of `research_command.py` (6) and of `dev_command.py` (3) has its own BAT (entry 1292).
- The manual's guide says "The owner's five helper BATs"; there are six since 19 December (entry 1293).
- E_68's README and report no longer name `Copy_From_Backup`, so the wording point of entry 1292 is no longer owed.

## 2. Copy_From_Backup's uses, and where S7's reasons apply (manual section 11.3; entry 1292)

| Use | Example | What S7's place in the release protects |
|---|---|---|
| copy `data` from a PROD's or QA's backup into DEV or a QA | helper 4; a refresh of DEV before a study | not needed: the tree exists, keeps its own software and `.venv`; a data copy **never pauses** for the environment and is refused if the `.venv` is not at the tree's list |
| copy `software` from a PROD's backup into a QA | rare | needed: the tree's own code is replaced, so it must not run its own copy of the program |
| copy `both` into a QA, or into a PROD (an empty `_PROD` folder through the pause) | helper 3_QA; a rebuilt PROD | needed: the target may be empty and have no `.venv`; the program's code is checked first |
| `--check <backup.zip>` | before a copy or a seed | not needed: it runs on the PC's own Python and changes nothing |
| `--check <backup.zip> <tree>` | as above, with each game's pair checked | not needed: the named tree's `.venv` Python reads the pairs; no data of the tree is read or changed |

**Facts that bear on (a), without a recommendation.**
- Both stages check the backup, and stage 2 runs on the target's own `.venv`. So a data copy started from a tree's
  root would still be checked by that tree's own software. The release's software, which S7 checks first, only
  matters where the tree's code is replaced.
- A change would touch:
  - `installer\layout.py` (the root files);
  - the release's layout;
  - the ratified installer design (S7, RAT-163);
  - the manual.

  That is shared code and a ratified design, so the owner's rule of 14 December applies: pause, joint assessment,
  his formal decision.

## 3. The W3 notices after a copy of data into DEV (entry 1295)

- **What appears:** after helper 4's copy, DEV's own job printed about 64 W3 start notices a game, each repeated at
  the end: about 250 identical lines that bury the lines that matter.
- **Why it is expected:** each tree keeps its own `IN_PLACE_SINCE` files. The copied record counts from PROD's
  starts (Powerball 1596, Oz Lotto 1713), while DEV's start files, kept in Git, say earlier draws. W3 claims no cause
  and puts nothing back; DEV's files govern.
- **What a change would touch:** the research job's notice printing, which is shared code, with the same rule.

## 4. For the reviewer

1. Is the inventory complete? Is any command missing, or placed in the wrong row of section 1?
2. Are section 2's facts right, in particular which uses S7's reasons protect and which they do not?
3. Is anything else hard to find, or easy to miss, that belongs in (b)?
4. Anything on the W3 notices beyond the facts of section 3?

**Next:** on Fable, from tomorrow midday, Claude's turn 2 with the options and a recommendation for (a), (b) and the
notices, each marked "(recommended)" or not, with its list of differences. Then the reviewer's turn, then the owner's
decision.
