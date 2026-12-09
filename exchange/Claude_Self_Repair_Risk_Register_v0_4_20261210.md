# Self-repair (phase D): the risk register v0.4 - each risk explained, with the owner's decisions

10 December 2026, 00:30. Written by the Claude web chat on Opus 5.5. **A requirements analysis, not a design.**
It merges the register v0.3, the owner's annotations, Claude's first turn
(`exchange/Claude_Self_Repair_Register_Owner_Review_Analysis_v0_1_20261209.md`), the reviewer's second turn
(`exchange/ChatGPT_Self_Repair_Register_Owner_Review_Response_v0_1_20261209.md`) and **the owner's four decisions
of 10 December, 00:03** (section 1). Every risk now says what it is and how it arises, in the owner's terms
(section 3). The `.xlsx` beside it is made from the same data by one script, so the two cannot differ.

## 1. The owner's decisions (00:03), in his words

- **1.** "yes, Every draw hole is filled, recomputed and re-reported, original surviving reports can be deleted. yes to "any repair of a game's results file or ledger means a full remake of that game"."
- **2.** "accept the small residual risk if every trace is lost and emit a warning that somehow the retirements should be reinstated from DEV (what is that process to declare a method retired and then make that happen in the target tree? how can it be re-run, does it occur every time even an infra change is installed out? Same query for reinstating a lost new method? perhaps just stop and force recovery from last backup and the roll forward? i leave it to you two to recommend."
- **3.** "yes."
- **4.** "yes, also see related query in 2 above (re-installs) especially if corruption extends to beyond last few backups. Last resort = delete tree and make a new one from scratch?"

## 2. His questions in decision 2, answered from the code (deploy/tree_tools.py retire, install_tools.py)

- **How is a method retired today?** In DEV only: Retire.bat family/variant reason. It backs up every tree that has the method, then writes I_AM_RETIRED in each tree (DEV, QA, PROD) at once, each from that tree's own next draw. It runs no job; each tree's next job drops the method's work from that draw on. DEV's file is kept in Git.
- **Can it be re-run?** Yes, but it is not a reinstatement: a tree that already has the file is left alone; a tree that has lost it is retired again from its NEXT draw, a later boundary than the original. The fact and the reason are right; the draw is not.
- **Does an install re-apply it?** No. Install.bat and Copy_From_PROD.bat never copy start or retirement files: each tree keeps its own. Install only refuses to add back a method that is retired in DEV.
- **And a lost method (its software gone)?** Install.bat from DEV puts it back if it is not retired in DEV. Its start draw is then written afresh (it counts from now) unless put back from the job's record or a backup.
- **Claude's recommendation (for the reviewer to confirm or change)** In order: (1) put the file back from the job's record; (2) else from the newest credible backup holding it, read only, one file; (3) Install.bat and Copy_From_PROD.bat, which read DEV and the tree anyway, check that every method retired in DEV is retired in the tree, and say so if not (DEV is a fourth witness to the fact, Git-kept, though not to the tree's draw); (4) if the draw still cannot be known, skip that method with a BIG warning naming the remedies: Restore.bat from a backup that holds it and then a normal run to roll forward (your suggestion), or Retire.bat again from DEV accepting a later boundary; (5) last resort, as you say: Create_Tree.bat makes a new tree from scratch (its second OV-1 series starts again; retired methods are not copied into it).

## 3. The glossary

| Term | Meaning |
|---|---|
| official draw results | The results published by Lotterywest-GOV. |
| results file | A tree's locally held, checked copy of one game's official draw history (source_data\<GAME>_results_master.csv). Checked, not infallible. |
| results ledger | The record of every updater run on that results file, including runs that added nothing. Its last line names the current results file; earlier lines are history. |
| source_data | The folder holding both games' results files and ledgers, the saved website downloads and the saved earlier results files. Data, not code. |
| catch-up | The ordinary fetch of new draws, which also checks the last five months against the website. |
| first fill | Fetching a game's whole history into a tree that holds none of it. |
| a method's stored work | For one method and one game: its forecasts file (one line per draw it forecast, or declined to) and its scores file (one line per forecast whose draw has happened). |
| OV-1 series | The two whole-system summary results: the exploratory series over all stored work, and the second series counting each method only from its start draw in this tree up to its retirement. Exploratory; no error bound. |
| the job's record | SCIENCE_IDENTITY.json, one per game: what the last job computed, from which results, with which methods and their start and retirement draws. |
| start draw | IN_PLACE_SINCE: the last draw this tree held when the method (this version) was put in place; the second OV-1 series counts it from the next draw. One value per game. |
| retirement | I_AM_RETIRED: the draw from which a method stops counting, and why. Its earlier results stay. Set by Retire.bat in DEV, which writes it in every tree at once. |
| draw hole | A draw missing where one should be: in a results file, in a method's stored work, or among the reports asked for. Not a draw a method legitimately declined, nor a report not asked for. |
| make again | Recalculate or re-report from sound inputs, deleting what is unusable first (keeping damaged inputs aside where they might matter). |
| put back | Restore recorded information from a credible surviving copy. |
| re-establish | Make a new valid state without claiming it equals what was lost. |
| report coverage | Which draws' ranking reports and which workbooks you asked for: LAST, ALL, chosen draws. |
| clock times | When a file was written, by the PC's clock: for the record only. Draw numbers are the timeline. |
| temporary file | A file written first and then renamed into place (.part-), so a stop never leaves a half file under the real name. |
| lock | records\TREE.lock: says a command is working on the tree. Never removed while one runs. |

## 4. The groups

| Group | Name | What we do | Rows | Decision |
|---|---|---|---|---|
| 1 | Official results lost or damaged | Full refetch and full remake of the game after any repair of its results file or ledger; draw holes filled; owed work survives interruptions; deliberate deletion supported. | 3, 4, 5, 6, 7, 8, 37, 48, 50, 57 | Decided: yes (decision 1). |
| 2 | Calculations lost or damaged | Made again; the start-of-job check catches valid-looking edits. | 15, 16, 17, 18, 19, 20, 38, 39 | Decided: yes (decision 1). |
| 3 | Method start and retirement | Put back from the job's record or a backup; DEV checked at installs; else skip the method with a big warning. Residual risk accepted. | 21, 22, 40 | Decided: yes (decision 2). |
| 4 | Reports | Missing or damaged reports regenerated; lost coverage means ALL plus the latest workbook; a damaged report under its own name accepted (Run_Reports ALL); missing settings mean defaults, invalid settings stop. | 26, 27, 28, 29, 30, 41, 42, 43 | Decided: yes (decision 3). |
| 5 | Software | Noticed where possible; your command named; never self-installed. | 33, 44 | Decided: yes (decision 4). |
| 6 | True stops | Kept, with clearer messages. | 9, 10, 11, 12, 24, 25, 32, 34, 35, 36, 47, 51, 52, 55, 56 | Decided: yes (decision 4). |
| 7 | Not a concern | Left as is. | 31, 45, 46, 49, 54 | Decided: yes (decision 4). |
| 8 | Install ZIPs | To phase F. | 53 | Decided: yes (decision 4). |
| - | Normal work, not faults | - | 1, 2, 13, 14, 23 | - |

## 5. The register

Layers:
- R: Official results (website to results file)
- C: Calculations (results to forecasts, scores, OV-1)
- P: Reports
- T: The tree, its software and the PC
- Z: Install ZIPs (phase F)

Likelihood and impact (if left): L, M, H, rough relative estimates; U unknown.

| # | Group | Layer | Risk | What it is | How it arises | What happens today | Lik. | Impact | Response | What we would do | What cannot be recovered | Decision |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | - | R | New draws to fetch (catch-up) | The tree does not yet hold the latest draws. | Normal: a draw has happened since the last run. | automatic now | H | M | automatic now | Each run fetches the new draws and checks the last five months against the website. | - | Not a fault (normal work). |
| 2 | - | R | A game with no results at all (first fill) | A game has no results file in this tree. | Normal for a new tree made by Create_Tree.bat. | automatic now | H new tree | H | automatic now | The whole history is fetched from the website. | - | Not a fault (normal work). |
| 3 | 1 | R | Results update stopped half way | The updater put a new results file in place but stopped before recording it in the ledger. | A power cut, crash or closed window in the moment between the updater's two writes. | refuses and waits for you | M | H | make again | Fetch the game's whole history again; recalculate and re-report the whole game; say so. | Nothing of value: the website holds the history. | Decided (decision 1): full remake of the game. |
| 4 | 1 | R | Ledger's last line cut short | The results ledger (the record of every updater run) ends in half a line. | The PC stopped while the updater was writing a ledger line. | refuses and waits for you | M | H | make again | As row 3. | The cut line's own details. | Decided (decision 1): full remake of the game. |
| 5 | 1 | R | Results file or ledger missing or damaged | One of the pair (results file, results ledger) is gone or unreadable. | Deleted by accident or on purpose; a disk fault; edited by hand; a half-finished copy. | refuses and waits for you | M | H | make again | As row 3; no attempt to prove the new file the same as the old. | Proof that the new history equals the old one. | Decided (decision 1 and entry 906): full remake. |
| 6 | 1 | R | Both results files gone, calculations still there | A game's results file and ledger are both gone; its forecasts and reports remain. | The two files deleted (or the source_data folder, row 37). | refuses and waits for you | M | H | make again | As row 3; said plainly to be a history fetched again, not proved equal. | Proof that the new history equals the old one. | Decided (decision 1). |
| 7 | 1 | R | First fill stopped half way | A new tree's first fetch of a game did not finish. | The PC stopped, or the website stopped answering, mid-fill. | refuses and waits for you | M | H | make again | Begin the first fill again. | - | Decided (decision 1). |
| 8 | 1 | R | Half-written temporary file left behind | The updater writes a temporary file (name with .part-) and then renames it into place; one is left over. | The PC stopped mid-write. | warns only, every run until you delete it | M | L | make again | Cleared by the next run (kept aside if it might matter), only when nothing is writing. | - | Decided (decision 1). |
| 9 | 6 | R | Results file cannot be written | The updater cannot save the results file. | Disk full; no permission; the file is open in another program. | stops: you act | M | H | stop: you act; then make again | Stop while the cause lasts; once you have fixed it, the next run repairs as row 3. | - | Decided (decision 4). |
| 10 | 6 | R | Website disagrees with a draw already held | A draw fetched again differs from the same draw in your results file. | Every catch-up fetches the last five months again and compares. A difference means Lotterywest corrected a published result, or your file was altered. | stops: you act | L | H | stop: you act | Stop; you investigate; never replaced silently. If you judge the website right, deleting the results file has the history fetched again and the game remade (your rule, row 5). | - | Decided (decision 4). |
| 11 | 6 | R | Website unavailable or incomplete | The website does not answer, blocks, or returns too little. | The site is down, slow, changed or protecting itself. | the fetch stops; the job carries on with the results held, and does not finish clean | M | M | stop: you act | No retry, no other source. The next run asks again. | - | Decided (decision 4). |
| 12 | 6 | R | PC clock wrong | The PC's date is wrong. | Set wrongly by hand or by a fault. | the fetch is skipped with a warning; calculations go on | L | M | leave as is | The clock is used only to ask the website for a date range; the science uses draw numbers. You correct the clock. | - | Decided (decision 4). |
| 13 | - | T | (withdrawn: links and junctions) | You do not use them. | - | - | - | - | - | - | - | Withdrawn (entry 899). |
| 14 | - | C | Normal recalculation | New draws, a new or changed method, or a new engine need calculating. | Normal work, or an install. | automatic now | H | H | automatic now | The job calculates what is new or changed. | - | Not a fault (normal work). |
| 15 | 2 | C | Results changed under stored calculations | Draws the forecasts were made from have changed. | After row 10 is resolved, or after rows 3 to 7. | automatic now | L | H | make again | With decision 1: the whole game recalculated and re-reported. | - | Decided (decision 1). |
| 16 | 2 | C | Last line of a method's stored work cut short | A method's forecasts or scores file ends in half a line. | The PC stopped during a job. | automatic now (the half line is cut) | M | M | automatic now | As now. | - | Decided (decision 1). |
| 17 | 2 | C | A method's stored work damaged | A method's forecasts or scores file cannot be read, or has a draw hole. | A disk fault; a hand edit; a half-finished copy. | automatic now for most damage (that method recalculated); a few odd kinds stop the game | M | H | make again | Every kind of damage: that method recalculated and its reports remade. | - | Decided (decision 1). |
| 18 | 2 | C | A method's stored work missing | One or both of a method's two files are gone. | Deleted, by accident or on purpose. | automatic now | M | H | make again | As now; warned when it was not expected. | - | Decided (decision 1). |
| 19 | 2 | C | OV-1 series missing or damaged | The two whole-system summary results are gone or unreadable. | Deleted or damaged. | automatic now (made again every job) | M | H | automatic now | As now. | - | Decided (decision 1). |
| 20 | 2 | C | The job's record or engine marker missing | The job's record of what it computed (SCIENCE_IDENTITY.json), or the note of which engine made the results, is gone. | Deleted or damaged. | automatic now (written again; an unknown engine means a full recalculation) | M | H | automatic now | As now; what survives is read first (rows 21, 22, 39, 40 use it). | - | Decided (decision 1). |
| 21 | 3 | C | A method's start draw file missing or garbled | IN_PLACE_SINCE: the last draw this tree held when the method was put in place. The second OV-1 series counts the method from the next draw. | Deleted or edited by accident. | written afresh: the method counts from now, without a loud warning | M | H | put back | Put back from the job's record, else from a backup; if neither, count from now with a big warning. | The original start draw, if no copy survives. | Decided (decision 2). |
| 22 | 3 | C | A method's retirement file garbled | I_AM_RETIRED exists but cannot be read. | Edited by accident; a disk fault. | that method is skipped for that game, with a warning; all else runs | M | H | put back | Put back as row 40; if not possible, skip that method with a big warning. | As row 40. | Decided (decision 2). |
| 23 | - | C | A method's calculation fails | A method raises an error for a draw. | A bug in that method, or data it was not written for. | warned; other methods and the reports carry on; the job does not finish clean; tried again next job | M | H | leave as is | As now, with a BIG warning repeated at the end. | - | Your note (row 23): BIG warning. |
| 24 | 6 | C | A worker process fails | One of the 10 calculating processes dies. | Python crash, memory, the PC. | stops: you act (the job stops) | L-M | H | stop: you act | No automatic rerun; you run the job again. | - | Decided (decision 4). |
| 25 | 6 | C | The PC stops mid-job | A job did not finish. | Power cut, crash, closed window. | the next run continues; the lock may need you to clear it | M | H | automatic now, or stop if the lock is uncertain | As now. | - | Decided (decision 4). |
| 26 | 4 | P | Reports missing or out of date | A report that should exist is missing or older than its calculations. | Deleted; new draws; recalculation. | automatic now | M | M | automatic now | As now. With decision 1, after a full game remake its reports are deleted and made fresh. | - | Decided (decision 3). |
| 27 | 4 | P | A report open in Excel | A report cannot be replaced because Excel has it open. | You are looking at it during a run. | left as it was, marked NOT CURRENT, made at the next run | M | M | leave as is | Close Excel; the next run makes it. | - | Decided (decision 3). |
| 28 | 4 | P | Run_Reports.bat finds no current calculations | The reports command is run when the calculations are missing or out of date. | Run_Reports.bat run on its own after damage, before Run_Research.bat. | refuses and says to run the job | M | H | stop: you act | Run_Reports.bat stays reports-only (it never fetches or calculates); its message names the exact command. Run_Research.bat does both. | - | Decided (decision 3). |
| 29 | 4 | P | REPORT_SETTINGS.ini invalid | Your optional report settings file has a mistake in it. | A hand-edit mistake. | refuses for that game | L | M | stop: you act | Stop for that game until you correct it; never guessed. | - | Decided (decision 3). |
| 30 | 4 | P | Reports' status file damaged | made_times.csv in the reports folder: for each report file, whether it is current or NOT CURRENT (and why), and when it was written. Not a timeline: like the "date modified" Windows shows. Kept beside the reports, not in them, so that the same calculations always give byte-identical reports. | Edited or damaged. | a damaged one can block report writing | L | L | make again | Never block reporting: rebuild the status file from the reports present; a lost "written at" time shown as unknown, never invented. (Lost report coverage is row 41.) | The old "written at" times. | Decided (decision 3). |
| 31 | 7 | T | After-job backup not made | The backup the job makes at its end failed. | T: drive full or unavailable. | warns only | L-M | L | leave as is | As now; the next job makes one. | That one backup. | Decided (decision 4). |
| 32 | 6 | T | Lock left behind | records\TREE.lock remains after a command was stopped. | A command was ended (window closed, power cut). | stops: you act | M | H | stop: you act | You remove it after checking nothing is running; never removed automatically. | - | Decided (decision 4). |
| 33 | 5 | T | Installed software missing or changed | Program files of the tree are gone or altered. | Deleted, edited, a half-finished install. | partly noticed | M | H | notice and name your command | Noticed where possible; the message names your fix: Install.bat from DEV, Copy_From_PROD.bat software QA, Restore.bat, or Git in DEV. | - | Decided (decision 4). |
| 34 | 6 | T | Settings, paths or Python missing | ENVIRONMENT.ini, a drive, or the tree's .venv is missing or wrong. | Deleted; a drive letter changed. | stops: you act | M | H | stop: you act | As now; the message names the cause. | - | Decided (decision 4). |
| 35 | 6 | T | Install, copy or restore stopped half way | One of your tree commands did not finish. | Power cut, crash, closed window. | stops: you act (names the backup it made first) | L-M | H | stop: you act | You choose: run it again, or Restore.bat. | - | Decided (decision 4). |
| 36 | 6 | T | Disk, clock or another program at fault | Something outside the system fails. | A disk error; antivirus holding a file; the clock. | partly noticed | M | H-M | stop: you act; then make again | Stop while it lasts; repaired by the next run once fixed. | - | Decided (decision 4). |
| 37 | 1 | R | Whole source_data folder deleted | Both games' results files, ledgers, saved downloads and saved earlier files are gone. | Deleted by accident. | partly noticed | M | H | make again | Both games: whole history fetched again, full recalculation and re-report. | The saved downloads and earlier files; the ledger history. | Decided (decision 1). |
| 38 | 2 | C | Whole calculations folder deleted | results\research (or one game's part, or its method results) is gone. | Deleted by accident or on purpose. | partly noticed | M | H | make again | Full recalculation and reports; start and retirement draws kept or put back (row 40). | - | Decided (decision 1). |
| 39 | 2 | C | A stored calculation altered but still valid-looking | A forecast or score line changed in a way that still reads correctly. | An accidental edit (find and replace, a file opened and saved in an editor). | not noticed | L | H | make again | The start-of-job check: the tree is compared with the job's last record before anything changes; a method that differs is recalculated. | - | Decided (decision 1). |
| 40 | 3 | C | A method's retirement or start file deleted | I_AM_RETIRED or IN_PLACE_SINCE is gone. Today a deleted retirement file silently brings the method back. | Deleted by accident. | not noticed | M | H | put back | Put back from the job's record, else a backup holding it. Install.bat and Copy_From_PROD.bat also check that every method retired in DEV is retired in the tree. If the draw cannot be known: skip that method, BIG warning naming the remedies (section 4). | If every trace is lost, a retired method cannot be told from an active one (residual risk accepted). | Decided (decision 2); remedy wording for the AIs. |
| 41 | 4 | P | Record of which reports you asked for lost | The reports folder records which draws' reports and which workbooks you asked for (ALL, LAST, chosen draws). | The reports folder deleted, or that record damaged. | not noticed (falls back to LAST silently) | M | M | make again | Fall back to ALL ranking files, the latest workbook and any known requested workbooks; warn. | Exactly which older workbooks you had asked for. | Decided (decision 3). |
| 42 | 4 | P | REPORT_SETTINGS.ini deleted | Your optional report settings file is gone. You have none in any tree today. | Deleted. | defaults used | M-L | M | leave as is | Defaults (as now). | Your settings, if you had any. | Decided (decision 3). |
| 43 | 4 | P | A report damaged under its own name | A report file is present but its content is spoiled. | A disk fault; edited by hand. | not noticed | L | M | leave as is | Run_Reports.bat ALL remakes every report if you suspect one. | - | Decided (decision 3). |
| 44 | 5 | T | A method's software or a shared program folder lost | A method folder (or the programs it shares) is gone or edited. | Deleted or edited by accident. | not noticed | M | H | notice and name your command | Noticed against the job's last record; Install.bat from DEV puts back a method that is not retired in DEV; its start draw put back as row 21. A retired method is not reinstalled: Restore.bat. | The start draw, if no copy survives. | Decided (decision 4). |
| 45 | 7 | T | DEV's install approval mark lost | I_AM_INSTALLABLE: DEV's mark that its software may be installed. | Deleted, or the software changed since. | Install.bat refuses | M-L | H | leave as is | You run Make_Installable.bat again; never re-approved automatically. | - | Decided (decision 4). |
| 46 | 7 | T | Job log lost | records\JOB_LOG.jsonl, the history of past jobs, is gone. | Deleted. | not noticed | M | L-M | leave as is | A new log begins; history not invented. | The past jobs' log. | Decided (decision 4). |
| 47 | 6 | T | Lock deleted while a command runs | The lock vanishes while the job is still working. | Deleted by hand or by a folder deletion mid-run. | not noticed | L | H | leave as is | Your rule stands: never delete a live lock. | - | Decided (decision 4). |
| 48 | 1 | R | Older ledger lines damaged | Earlier lines of the results ledger are damaged; the last line is fine. | An edit, a disk fault. | not noticed | L | M | leave as is | Only the last line is used; if damage is noticed, as row 4. | The history of past updater runs. | Decided (decision 1). |
| 49 | 7 | R | Saved downloads or earlier results files lost | The website downloads and earlier results files the updater keeps in source_data. | Deleted. | not noticed | M | L-M | leave as is | Not needed: a repair fetches the history again (decision 1). | Those copies. | Decided (decisions 1, 4). |
| 50 | 1 | R | Every trace of a game gone | Nothing at all remains of a game. | Deleted. | treated as a first fill | L | M-H | make again | First fill, said plainly; never claimed to be the old history. | The old history's provenance. | Decided (decision 1). |
| 51 | 6 | R | A wrong draw older than five months, in both file and ledger | A valid-looking wrong value outside the catch-up's overlap. | An old edit, a past source fault. | not noticed | L | H | leave as is | Not checked every run (too many page loads). If you suspect it, delete the results file (row 5). | - | Decided (decision 4). |
| 52 | 6 | T | A defect in the software itself | The programs calculate something wrongly. | A bug. | by review and tests | U | H | prevent | Review and tests; a corrected version and a recalculation. | - | Decided (decision 4). |
| 53 | 8 | Z | An install ZIP cut short, altered or wrong | A future install or update package is not what it should be. | Download fault, tampering, wrong file. | no ZIP installs yet | M | H | prevent | Phase F: check the whole ZIP against an identity kept outside it before installing anything. | - | Decided (decision 4): to phase F. |
| 54 | 7 | T | A backup ZIP damaged or its folder deleted | A backup cannot be used. | A disk fault; deleted. | found only at restore | M | M | leave as is | Use another backup. | That backup. | Decided (decision 4). |
| 55 | 6 | T | A whole tree lost, or its settings wrong but plausible | The tree folder is gone, or its settings point wrongly. | Deleted; a bad edit. | stops: you act | L-M | H | stop: you act | You restore it (Restore.bat) or make a new one (Create_Tree.bat, then its first fill): the last resort. | A new tree's second OV-1 series starts again. | Decided (decision 4). |
| 56 | 6 | T | Disk full, permissions, a file where a folder should be | The tree cannot be written as needed. | Disk full; a permission change; a mistaken copy. | partly noticed | M | H | stop: you act; then make again | Stop while it lasts; repaired by the next run once fixed; nothing else deleted to make room. | - | Decided (decision 4). |
| 57 | 1 | R | A repair itself interrupted, or forgotten | Work owed after a repair (a refetch, a recalculation, a re-report) was not finished. | The PC stopped mid-repair; or only the updater was run. | new | M if repairs | H | make again | Your idea: each process first looks for draw holes and owed work; a simple marker keeps owed work until it is truly done, so the next run finishes it. | - | Decided (decision 1). |

## 6. Next

1. The reviewer's check of v0.4, above all section 2's recommendation and the explanations.
2. The owner reads v0.4 (the `.xlsx`) and says where an explanation is still unclear.
3. When all three concur: the design specification, on Fable.

END.
