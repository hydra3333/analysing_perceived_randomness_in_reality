# Self-repair: the risk register v0.6 - every risk row mapped to the agreed proposals

10 December 2026, 11:55. Written by the Claude web chat on Fable 5.2. **A requirements record, not a design.**
v0.6 is v0.5 brought into line with the joint document of 26 working proposals
(`exchange/Joint_Working_Proposals_And_Integrated_Plan_v1_0_20261210.md`), which both AIs agree, and with the
owner's decisions of 10 December (section 1). **What changed since v0.5:** every row now names the proposals
that answer it (the last column; section 4A gives the same the other way round); rows 5, 10, 21, 22, 40, 44, 51,
55 and 57 are reworded to the agreed treatment (deletion after a conflict; the simpler recovery of start and
retirement draws; the retire and reinstate commands); the column "where" now says where a responsibility lies
(in each tree; in moving software and data between trees; both), **not a build stage: there is one integrated
design** (the owner, entry 916). No row has been removed. The `.xlsx` beside it is made from the same data by
one script, so the two cannot differ.

## 1. The owner's decisions, in his words

- **1 (00:03).** "yes, Every draw hole is filled, recomputed and re-reported, original surviving reports can be deleted. yes to "any repair of a game's results file or ledger means a full remake of that game"."
- **2 (00:03).** "accept the small residual risk if every trace is lost and emit a warning that somehow the retirements should be reinstated from DEV (what is that process to declare a method retired and then make that happen in the target tree? how can it be re-run, does it occur every time even an infra change is installed out? Same query for reinstating a lost new method? perhaps just stop and force recovery from last backup and the roll forward? i leave it to you two to recommend."
- **3 (00:03).** "yes."
- **4 (00:03).** "yes, also see related query in 2 above (re-installs) especially if corruption extends to beyond last few backups. Last resort = delete tree and make a new one from scratch?"
- **5 (09:46).** "something as simple as deleting a file (not editing a file unless config, no deleting software or infra either) is an ideal way get round a known conflict ... simply delete a file or folder tree and self-repair automatically fixes everything."
- **6 (10:00).** "it probably should reinstate. it's the easy fix to a mistaken retire in prod/qa, although how to reinstate in DEV is a good question deserving of a fix and probably also worthy of working in all 3 trees like the retire bat."
- **7 (10:07).** "steps 3 and 4 come after step 5. [the joint stock-take and research come after the ZIP work]"
- **8 (reviewer's turn).** "for simplicity yes. [a reinstated method counts during the period it was retired]"
- **9 (reviewer's turn).** "I have become extremely uncomfortable with any concept of separate design phases and wish for one single design phase which takes all of the factors into account and ensure these work well together ..."
- **10 (11:32).** "as long as there is exceptionally good overarching continuity across all sections, one of the high risks is one part of design not properly taking into account another part of the design."

## 2. How retirement works today, and what is now agreed

- **How is a method retired today?** In DEV only: Retire.bat family/variant reason. It locks every tree, backs up each tree it will change, then writes I_AM_RETIRED in each tree that has the method (DEV, QA, PROD), each from that tree's own next draw. It runs no job; each tree's next job drops the method's work from that draw on. You commit DEV's file to Git.
- **Can it be re-run?** Yes, but it is not a reinstatement: a tree that already has the file (even a garbled one) is left alone; a tree that has lost it is retired again from its next draw, usually a later boundary than the original. Nothing reinstates a method today.
- **Does an install or copy re-apply it?** Install.bat copies the software and leaves each tree's own start and retirement files alone; it only refuses to add back a wholly missing method that DEV has retired. Copy_From_PROD.bat software (or both) QA does copy PROD's start and retirement files into QA, by design. A data-only copy brings the other tree's job's record with the data, so that record is not evidence of the receiving tree's own boundaries.
- **And a lost method (its software gone)?** Install.bat from DEV can put it back if DEV has it approved and not retired (and its shared helpers allow). Its start draw is then written afresh (it counts from now) unless put back from this tree's own record.
- **What is now agreed (proposals 9, 10, 11, 23, 24)** A lost start or retirement draw is put back from this tree's own job's record where that can be trusted; a garbled retirement file skips the method with a BIG warning naming the command; a loss without trace is an accepted risk. Retire and reinstate commands in every tree, each acting on its own tree; the next approved release from DEV makes the tree agree with DEV. Reinstating is as if the method had never been retired. No automatic reading of backups; no bookkeeping of unresolved cases. Last resort: a new tree.

## 2A. The principles

1. It just works: an ordinary command finds reasonably foreseeable damage, missing files and stale outputs, and puts
   them right by itself where it can.
2. Scientific correctness first: validated official draws, approved software, N-1 isolation, games never pooled, each
   tree's own method boundaries. A discrepancy is looked into.
3. Make again what is affected; a full recalculation is an accepted cost. Any repair of a game's results file or ledger
   means a full remake of that game alone (decision 1).
4. Every draw hole, at every level, is filled (decision 1). Deleting a derived file or folder on purpose, while nothing
   is running, is a supported way to have it made again. After a STOP for a website conflict, deleting that game's
   results file is your instruction to take the website's draws, and the remake says what changed. Software, settings,
   approval marks, the lock and the start and retirement files are not fixed by deleting.
5. Look before overwriting: keep damaged inputs aside where they might matter; never invent history (start and
   retirement draws, timings, ledger lines).
6. The safeguards stand: the official source and its manners, no website work in --no-update or the reports, the lock,
   your STOP, no automatic retry of a failed command, no cross-tree reads beyond your own commands.
7. Owed work survives: once a repair is needed, the work it owes is kept until truly done.
8. Say what happened: never a clean finish over an unresolved fault.
9. A record is evidence only for the tree, game and method version it was made for; installs, copies, restores and your
   retire or reinstate are deliberate changes, never "repaired" back.
10. One integrated design for self-repair and the ZIP work; that a whole tree can be made again is itself a strong
   remedy, and is why most protections here can stay light.

## 2B. The warnings (intent; the numbers and words are the design's)

- Ordinary work (catch-up, a new method, an engine change) stays plain information.
- Abnormal repairs get a short numbered warning by kind, about six: official results put back or fetched again (not
  proved equal); calculations made again; a method's boundary put back, or unknown and the method skipped; report
  coverage put back or the ALL fallback used; work owed and not yet done; an unresolved fault, stopped.
- Each says the game, what was found, what was done, what is left to do, the exact command or owner action that remedies
  it where one exists, and whether the work finished; repeated at the job's end. The exact numbers and words are the
  design's.

## 3. The glossary

| Term | Meaning |
|---|---|
| official draw results | The results published by Lotterywest-GOV. |
| results file | A tree's locally held, checked copy of one game's official draw history (source_data\<GAME>_results_master.csv). Checked, not infallible. |
| results ledger | The record of every accepted updater run on that results file, including runs that added nothing (NO_CHANGE). Its last line names the current results file; earlier lines are history of updater runs, not of draws. |
| source_data | The folder holding both games' results files and ledgers, the saved website downloads and the saved earlier results files. Data, not code. |
| catch-up | The ordinary fetch of new draws, which also checks the current month and the five before it against the website (further back if needed). |
| first fill | Fetching a game's whole history into a tree that holds none of it. |
| a method's stored work | For one method and one game: its forecasts file (one line per draw it forecast, or declined to) and its scores file (one line per forecast whose draw has happened). |
| OV-1 series | The two whole-system summary results: the exploratory series over all stored work, and the second series counting each method only from its start draw in this tree up to its retirement. Exploratory; no error bound. |
| the job's record | SCIENCE_IDENTITY.json, one per game: what the last completed calculation computed, from which results, with which methods and their start and retirement draws. Not necessarily the last clean job. Today it does not say which tree made it, and a data copy from another tree brings that tree's record: such a record is not evidence about this tree (proposal 24). |
| start draw | IN_PLACE_SINCE: the last draw this tree held when the method (this version) was put in place; the second OV-1 series counts it from the next draw. One value per game. |
| retirement | I_AM_RETIRED: the draw from which a method makes no forecast or score and no longer counts in OV-1, and why; one file holds both games' draws. Its earlier results stay. Today set by Retire.bat in DEV, which writes it in every tree at once; proposed: a retire command in every tree (proposal 11). |
| draw hole | A draw missing where one should be: in a results file, in a method's stored work, or among the reports asked for. Not a draw a method legitimately declined, a draw not yet scored, a draw before a method has enough history, a draw after its retirement, or a report not asked for. |
| make again | Recalculate or re-report from sound inputs, deleting what is unusable first (keeping damaged inputs aside where they might matter). |
| put back | Restore recorded information from a credible surviving copy. |
| re-establish | Make a new valid state without claiming it equals what was lost. |
| report coverage | Which draws' ranking reports and which workbooks you asked for: LAST, ALL, chosen draws. |
| clock times | When something was done, by the PC's clock: an operational record only. Draw numbers are the science's timeline; the date is also used to ask the website for a date range and to check it. |
| temporary file | A file written first and then renamed into place (.part-), which reduces the chance of a half file under the real name. |
| lock | records\TREE.lock: says a command is working on the tree, or was stopped and left it. Never removed automatically. |
| reinstate | Take a retirement back, as if the method had never been retired: it keeps its original start draw, its missed draws are forecast and scored (labelled as made after the result), and it counts again in both OV-1 series (proposal 23). Nothing does this today. |
| approved release | What DEV hands to another tree: the approved software and a full list of the methods it knows, each marked active or retired. "DEV has the last word" means an install of an approved release, never a live look into the DEV tree. |
| credible (of a file or record) | Readable, valid in form, and belonging to this tree, game and method version. A file that is not credible is treated as missing. |
| the one integrated design | One design for self-repair and the ZIP work together (the owner, 10 December); "in each tree" and "moving between trees" say where a responsibility lies, not when it is built. |

## 4. The groups

| Group | Name | What we do | Rows | Decision |
|---|---|---|---|---|
| 1 | Official results lost or damaged | Full refetch and full remake of the game after any repair of its results file or ledger; draw holes filled; owed work survives interruptions; deliberate deletion supported. | 3, 4, 5, 6, 7, 8, 37, 48, 50, 57 | Decided: yes (decision 1). |
| 2 | Calculations lost or damaged | Made again; the start-of-job check catches valid-looking edits. | 15, 16, 17, 18, 19, 20, 38, 39 | Decided: yes (decision 1). |
| 3 | Method start and retirement | Put back from this tree's own job's record where it can be trusted; a garbled retirement file skips the method with a BIG warning; a start draw that cannot be put back counts from now; a loss without trace is an accepted risk. Retire and reinstate commands in every tree; the next approved release from DEV has the last word. No automatic reading of backups. | 21, 22, 40 | Decided: yes (decision 2; entries 910, 913, 916). |
| 4 | Reports | Missing or damaged reports regenerated; lost coverage means ALL plus the latest workbook; a damaged report under its own name accepted (Run_Reports ALL); missing settings mean defaults, invalid settings stop. | 26, 27, 28, 29, 30, 41, 42, 43 | Decided: yes (decision 3). |
| 5 | Software | Noticed where possible; your command named; never self-installed. | 33, 44 | Decided: yes (decision 4). |
| 6 | True stops | Kept, with clearer messages. | 9, 10, 11, 12, 24, 25, 32, 34, 35, 36, 47, 51, 52, 55, 56 | Decided: yes (decision 4). |
| 7 | Not a concern | Left as is. | 31, 45, 46, 49, 54 | Decided: yes (decision 4). |
| 8 | Install ZIPs | Checked before use; with the ZIP requirements, in the one integrated design. | 53 | Decided: yes (decision 4). |
| - | Normal work, and faults already handled | - | 1, 2, 13, 14, 23 | - |

## 4A. The 26 proposals, and the risk rows each answers

| Proposal | What it is | Where it is dealt with | Risk rows it answers |
|---|---|---|---|
| 1 | It just works | both | 14, 16, 19 |
| 2 | A results file or ledger lost or damaged: fetch again and remake that game | in each tree | 3, 4, 5, 6, 7, 8, 15, 37, 48, 50 |
| 3 | The remake is of that one game, never both | in each tree | 3, 4, 5, 6, 15, 37, 50 |
| 4 | Every draw hole is filled | in each tree | 16, 17, 18, 38 |
| 5 | Work that is owed is never forgotten | both: they must agree | 3, 7, 9, 25, 28, 35, 57 |
| 6 | A check at the start of every job against the last job's record | both: they must agree | 15, 20, 39 |
| 7 | Deleting something is a supported fix | in each tree | 5, 6, 17, 18, 19, 20, 37, 38, 51 |
| 8 | The website disagrees with a draw you already hold | in each tree | 5, 10, 49, 51 |
| 9 | A method's start-draw file is lost | both: they must agree | 21, 40 |
| 10 | A method's retirement file is lost | both: they must agree | 22, 40 |
| 11 | Retire and reinstate commands in every tree; DEV has the last word | both: they must agree | 22, 40 |
| 12 | Reports are made again when missing or known to be damaged | in each tree | 26, 27, 28, 29, 30, 41, 42, 43 |
| 13 | Missing or changed software is noticed, never self-installed | moving software and data between trees | 33, 44, 45 |
| 14 | The true stops stay; a new tree is the last resort | both | 9, 10, 11, 24, 25, 28, 29, 32, 34, 35, 36, 44, 55, 56 |
| 15 | Warnings you can act on | both | 3, 4, 5, 6, 17, 22, 23, 27, 31 |
| 16 | Look before overwriting; never invent history | both | 8, 10, 36, 48 |
| 17 | The safeguards stand | standing rule | 1, 2, 11, 24, 25, 32, 47 |
| 18 | Not concerns | standing rule | 12, 13, 31, 46, 49, 54 |
| 19 | An install ZIP is checked before it is used | moving software and data between trees | 53 |
| 20 | What a new tree gets | moving software and data between trees | 2, 50, 55 |
| 21 | The updater's END line gets a time | in each tree | none (an improvement, not a risk) |
| 22 | Plain words | standing rule | none (a working rule) |
| 23 | What reinstating means | both: they must agree | 40 |
| 24 | What counts as trustworthy evidence, and deliberate changes are not damage | both: they must agree | 20, 21, 35, 39, 40 |
| 25 | The science rules stand | standing rule | 14, 52 |
| 26 | How it will be proven and brought in | standing rule | 52 |

## 5. The register

Layers:
- R: Official results (website to results file)
- C: Calculations (results to forecasts, scores, OV-1)
- P: Reports
- T: The tree, its software and the PC
- Z: Install ZIPs (phase F)

Likelihood and impact (if left): L, M, H, rough relative estimates; U unknown.

| # | Group | Layer | Risk | What it is | How it arises | What happens today | Lik. | Impact | Response | What we would do | What cannot be recovered | Decision | Where it is dealt with | Proposals |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | - | R | New draws to fetch (catch-up) | The tree does not yet hold the latest draws. | Normal: a draw has happened since the last run. | automatic now | H | M | automatic now | Each run fetches the new draws and checks the last five months against the website. | - | Not a fault (normal work). | no new work | 17 |
| 2 | - | R | A game with no results at all (first fill) | A game has no results file in this tree. | A game with no results file in an authorised tree: rare, because Create_Tree.bat copies DEV's results; for example the throwaway trees of phase C. | automatic now | H new tree | H | automatic now | The whole history is fetched from the website. | - | Not a fault (normal work). | no new work | 17, 20 |
| 3 | 1 | R | Results update stopped half way | The updater put a new results file in place but stopped before recording it in the ledger. | A power cut, crash or closed window in the moment between the updater's two writes. | refuses and waits for you | M | H | make again | Fetch the game's whole history again; recalculate and re-report the whole game; say so. | The ledger's details of that update. Forecasts made again are marked as made after their results (their original timing is lost). | Decided (decision 1): full remake of the game. | in each tree | 2, 3, 5, 15 |
| 4 | 1 | R | Ledger's last line cut short | The results ledger (the record of every updater run) ends in half a line. | The PC stopped while the updater was writing a ledger line. | refuses and waits for you | M | H | make again | As row 3. | The cut line's details. Forecasts made again are marked as made after their results (their original timing is lost). | Decided (decision 1): full remake of the game. | in each tree | 2, 3, 15 |
| 5 | 1 | R | Results file or ledger missing or damaged | One of the pair (results file, results ledger) is gone or unreadable. | Deleted by accident or on purpose; a disk fault; edited by hand; a half-finished copy. | refuses and waits for you | M | H | make again | As row 3; no attempt to prove the new file the same as the old. If only the ledger is lost and the results file is still credible (readable and valid), a disagreement with the freshly fetched history still stops (row 10): a lost ledger is not a way round. | Proof that the new history equals the old one. Forecasts made again are marked as made after their results (their original timing is lost). | Decided (decision 1 and entry 906): full remake. | in each tree | 2, 3, 7, 8, 15 |
| 6 | 1 | R | Both results files gone, calculations still there | A game's results file and ledger are both gone; its forecasts and reports remain. | The two files deleted (or the source_data folder, row 37). | refuses and waits for you | M | H | make again | As row 3; said plainly to be a history fetched again, not proved equal. | Proof that the new history equals the old one. Forecasts made again are marked as made after their results (their original timing is lost). | Decided (decision 1). | in each tree | 2, 3, 7, 15 |
| 7 | 1 | R | First fill stopped half way | A new tree's first fetch of a game did not finish. | The PC stopped, or the website stopped answering, mid-fill. | refuses and waits for you | M | H | make again | Begin the first fill again. | - | Decided (decision 1). | in each tree | 2, 5 |
| 8 | 1 | R | Half-written temporary file left behind | The updater writes a temporary file (name with .part-) and then renames it into place; one is left over. | The PC stopped mid-write. | warns only, every run until you delete it | M | L | make again | Cleared by the next run (kept aside if it might matter), only when nothing is writing. | - | Decided (decision 1). | in each tree | 2, 16 |
| 9 | 6 | R | Results file cannot be written | The updater cannot save the results file. | Disk full; no permission; the file is open in another program. | stops: you act | M | H | stop: you act; then make again | Stop while the cause lasts; once you have fixed it, the next run repairs as row 3. | - | Decided (decision 4). | in each tree | 5, 14 |
| 10 | 6 | R | Website disagrees with a draw already held | A draw fetched again differs from the same draw in your results file. | Every catch-up fetches the last five months again and compares. A difference means Lotterywest corrected a published result, or your file was altered. | stops: you act | L | H | stop: you act | STOP while a credible (readable and valid) results file stands, whatever the ledger's state; the game and the draws are named; nothing you hold is replaced. If you decide the website is right, you delete that game's results file (or better, move it out of the tree): the history is fetched again, the game is remade, and a numbered warning says which draws differ from credible values the tree accepted earlier, or that nothing was left to compare. An accidental deletion gets the same treatment and the same warning. | The exact old values, if no credible earlier copy survives. | Decided (decision 4; your point of entry 910; both AIs agree). | in each tree | 8, 14, 16 |
| 11 | 6 | R | Website unavailable or incomplete | The website does not answer, blocks, or returns too little. | The site is down, slow, changed or protecting itself. | the fetch stops; the job carries on with the results held, and does not finish clean | M | M | stop: you act | No retry, no other source. The next run asks again. | - | Decided (decision 4). | no new work | 14, 17 |
| 12 | 6 | R | PC clock wrong | The PC's date is wrong. | Set wrongly by hand or by a fault. | the fetch is skipped with a warning; calculations go on | L | M | leave as is | The clock is used only to ask the website for a date range; the science uses draw numbers. You correct the clock. | - | Decided (decision 4). | no new work | 18 |
| 13 | - | T | (withdrawn: links and junctions) | You do not use them. | - | - | - | - | - | - | - | Withdrawn (entry 899). | no new work | 18 |
| 14 | - | C | Normal recalculation | New draws, a new or changed method, or a new engine need calculating. | Normal work, or an install. | automatic now | H | H | automatic now | The job calculates what is new or changed. | - | Not a fault (normal work). | no new work | 1, 25 |
| 15 | 2 | C | Results changed under stored calculations | Draws the forecasts were made from have changed. | After row 10 is resolved, or after rows 3 to 7. | automatic now | L | H | make again | With decision 1: the whole game recalculated and re-reported. | Forecasts made again are marked as made after their results (their original timing is lost). | Decided (decision 1). | in each tree | 2, 3, 6 |
| 16 | 2 | C | Last line of a method's stored work cut short | A method's forecasts or scores file ends in half a line. | The PC stopped during a job. | automatic now (the half line is cut) | M | M | automatic now | As now. | - | Decided (decision 1). | no new work | 1, 4 |
| 17 | 2 | C | A method's stored work damaged | A method's forecasts or scores file cannot be read, or has a draw hole. | A disk fault; a hand edit; a half-finished copy. | automatic now for most damage (that method recalculated); a few odd kinds stop the game | M | H | make again | Every detected data fault (not a software or disk fault): that method recalculated and its reports remade. | - | Decided (decision 1). | in each tree | 4, 7, 15 |
| 18 | 2 | C | A method's stored work missing | One or both of a method's two files are gone. | Deleted, by accident or on purpose. | automatic now | M | H | make again | As now: a missing scores file is filled without discarding valid forecasts; a missing forecasts file means that method is recalculated; warned when unexpected. | - | Decided (decision 1). | in each tree | 4, 7 |
| 19 | 2 | C | OV-1 series missing or damaged | The two whole-system summary results are gone or unreadable. | Deleted or damaged. | automatic now (made again every job) | M | H | automatic now | As now. | - | Decided (decision 1). | no new work | 1, 7 |
| 20 | 2 | C | The job's record or engine marker missing | The job's record of what it computed (SCIENCE_IDENTITY.json), or the note of which engine made the results, is gone. | Deleted or damaged. | automatic now (written again; an unknown engine means a full recalculation) | M | H | automatic now | As now (an unknown engine still means both games recalculated, the existing rule); what survives is read first (rows 21, 22, 39, 40 use it). | - | Decided (decision 1). | both: they must agree | 6, 7, 24 |
| 21 | 3 | C | A method's start draw file missing or garbled | IN_PLACE_SINCE: the last draw this tree held when the method was put in place. The second OV-1 series counts the method from the next draw. | Deleted or edited by accident. | written afresh: the method counts from now, without a loud warning | M | H | put back | Put back from this tree's own job's record (trusted only if made in this tree, for this game and this version of the method); else the method counts from now, with a loud warning. Backups are not read automatically. | The original start draw, if no copy survives. | Decided (decision 2; entry 910). | both: they must agree | 9, 24 |
| 22 | 3 | C | A method's retirement file garbled | I_AM_RETIRED exists but cannot be read. | Edited by accident; a disk fault. | that method is skipped for that game, with a warning; all else runs | M | H | put back | The garbled file is kept; the method is skipped at every run with a BIG warning that names the command to settle it (retire or reinstate), and the run does not finish clean. If the job's record gives the draw credibly, it may be put back. | As row 40. | Decided (decision 2; entry 910). | both: they must agree | 10, 11, 15 |
| 23 | - | C | A method's calculation fails | A method raises an error for a draw. | A bug in that method, or data it was not written for. | warned; other methods and the reports carry on; the job does not finish clean; tried again next job | M | H | leave as is | As now, with a BIG warning repeated at the end. | - | Your note (row 23): BIG warning. | no new work | 15 |
| 24 | 6 | C | A worker process fails | One of the 10 calculating processes dies. | Python crash, memory, the PC. | stops: you act (the job stops) | L-M | H | stop: you act | No automatic rerun; you run the job again. | - | Decided (decision 4). | no new work | 14, 17 |
| 25 | 6 | C | The PC stops mid-job | A job did not finish. | Power cut, crash, closed window. | the next run continues; the lock may need you to clear it | M | H | automatic now, or stop if the lock is uncertain | As now. | - | Decided (decision 4). | no new work | 5, 14, 17 |
| 26 | 4 | P | Reports missing or out of date | A report that should exist is missing or older than its calculations. | Deleted; new draws; recalculation. | automatic now | M | M | automatic now | As now. With decision 1, after a full game remake its reports are deleted and made fresh. | - | Decided (decision 3). | no new work | 12 |
| 27 | 4 | P | A report open in Excel | A report cannot be replaced because Excel has it open. | You are looking at it during a run. | left as it was, marked NOT CURRENT, made at the next run | M | M | leave as is | Close Excel; the next run makes it. | - | Decided (decision 3). | no new work | 12, 15 |
| 28 | 4 | P | Run_Reports.bat finds no current calculations | The reports command is run when the calculations are missing or out of date. | Run_Reports.bat run on its own after damage, before Run_Research.bat. | refuses and says to run the job | M | H | stop: you act | Run_Reports.bat stays reports-only (it never fetches or calculates); its message names the exact command. Run_Research.bat does both. | - | Decided (decision 3). | no new work | 5, 12, 14 |
| 29 | 4 | P | REPORT_SETTINGS.ini invalid | Your optional report settings file has a mistake in it. | A hand-edit mistake. | refuses for that game | L | M | stop: you act | Stop for that game until you correct it; never guessed. | - | Decided (decision 3). | no new work | 12, 14 |
| 30 | 4 | P | Reports' status file damaged | made_times.csv in the reports folder: for each report file, whether it is current or NOT CURRENT (and why), and when it was written. Not a timeline: like the "date modified" Windows shows. Kept beside the reports, not in them, so that the same calculations always give byte-identical reports. | Edited or damaged. | a damaged one can block report writing | L | L | make again | Never block reporting: rebuild the status file from the reports present; a lost "written at" time shown as unknown, never invented. (Lost report coverage is row 41.) | The old "written at" times. | Decided (decision 3). | in each tree | 12 |
| 31 | 7 | T | After-job backup not made | The backup the job makes at its end failed. | T: drive full or unavailable. | warned; the job does not finish clean | L-M | L | leave as is | As now; the next job makes one. | That one backup. | Decided (decision 4). | no new work | 15, 18 |
| 32 | 6 | T | Lock left behind | records\TREE.lock remains after a command was stopped. | A command was ended (window closed, power cut). | stops: you act | M | H | stop: you act | You remove it after checking nothing is running; never removed automatically. | - | Decided (decision 4). | no new work | 14, 17 |
| 33 | 5 | T | Installed software missing or changed | Program files of the tree are gone or altered. | Deleted, edited, a half-finished install. | partly noticed | M | H | notice and name your command | Noticed where possible; the message names your fix: Install.bat from DEV, Copy_From_PROD.bat software QA, Restore.bat, or Git in DEV. | - | Decided (decision 4). | moving software and data between trees | 13 |
| 34 | 6 | T | Settings, paths or Python missing | ENVIRONMENT.ini, a drive, or the tree's .venv is missing or wrong. | Deleted; a drive letter changed. | stops: you act | M | H | stop: you act | As now; the message names the cause. | - | Decided (decision 4). | no new work | 14 |
| 35 | 6 | T | Install, copy or restore stopped half way | One of your tree commands did not finish. | Power cut, crash, closed window. | stops: you act (names the backup it made first) | L-M | H | stop: you act | You choose: run it again, or Restore.bat. | - | Decided (decision 4). | moving software and data between trees | 5, 14, 24 |
| 36 | 6 | T | Disk, clock or another program at fault | Something outside the system fails. | A disk error; antivirus holding a file; the clock. | partly noticed | M | H-M | stop: you act; then make again | Stop while it lasts; repaired by the next run once fixed. | - | Decided (decision 4). | in each tree | 14, 16 |
| 37 | 1 | R | Whole source_data folder deleted | Both games' results files, ledgers, saved downloads and saved earlier files are gone. | Deleted by accident. | partly noticed | M | H | make again | Both games: whole history fetched again, full recalculation and re-report. | The saved downloads and earlier files; the ledger history. | Decided (decision 1). | in each tree | 2, 3, 7 |
| 38 | 2 | C | Whole calculations folder deleted | results\research (or one game's part, or its method results) is gone. | Deleted by accident or on purpose. | partly noticed | M | H | make again | Full recalculation and reports; start and retirement draws kept or put back (row 40). | Forecasts made again are marked as made after their results (their original timing is lost). | Decided (decision 1). | in each tree | 4, 7 |
| 39 | 2 | C | A stored calculation altered but still valid-looking | A forecast or score line changed in a way that still reads correctly. | An accidental edit (find and replace, a file opened and saved in an editor). | not noticed | L | H | make again | The start-of-job check: the tree is compared with the job's last record before anything changes; a method that differs is recalculated. | Forecasts made again are marked as made after their results (their original timing is lost). | Decided (decision 1). | both: they must agree | 6, 24 |
| 40 | 3 | C | A method's retirement or start file deleted | I_AM_RETIRED or IN_PLACE_SINCE is gone. Today a deleted retirement file silently brings the method back. | Deleted by accident. | not noticed | M | H | put back | Deleted, and this tree's own job's record names it: put back, with a warning. If only one game's record survives: that game's draw is put back, and the other game is retired from its next draw, with a warning that this is a new boundary and not the old one. Gone without trace: nobody can know; the method runs again (accepted risk). Retire and reinstate commands in every tree settle any of these, and the next approved release from DEV makes the tree agree with DEV. No automatic reading of backups; no bookkeeping of unresolved cases. A lost start draw: as row 21. | If every trace is lost, the loss cannot be detected at all (residual risk accepted). A boundary set anew is not the original one. | Decided (decision 2; entries 910, 913; reinstatement "for simplicity yes"). | both: they must agree | 9, 10, 11, 23, 24 |
| 41 | 4 | P | Record of which reports you asked for lost | The reports folder records which draws' reports and which workbooks you asked for (ALL, LAST, chosen draws). | The reports folder deleted, or that record damaged. | not noticed (falls back to LAST silently) | M | M | make again | Fall back to ALL ranking files, the latest workbook and any known requested workbooks; warn. | Exactly which older workbooks you had asked for. | Decided (decision 3). | in each tree | 12 |
| 42 | 4 | P | REPORT_SETTINGS.ini deleted | Your optional report settings file is gone. You have none in any tree today. | Deleted. | defaults used | M-L | M | leave as is | Defaults (as now). | Your settings, if you had any. | Decided (decision 3). | no new work | 12 |
| 43 | 4 | P | A report damaged under its own name | A report file is present but its content is spoiled. | A disk fault; edited by hand. | not noticed | L | M | leave as is | Run_Reports.bat ALL remakes every report if you suspect one. | - | Decided (decision 3). | no new work | 12 |
| 44 | 5 | T | A method's software or a shared program folder lost | A method folder (or the programs it shares) is gone or edited. | Deleted or edited by accident. | not noticed | M | H | notice and name your command | Noticed against the job's last record; Install.bat from DEV puts back a method that is not retired in DEV; its start draw put back as row 21. A retired method is not reinstalled: Restore.bat. (Reinstating a retired method is by the reinstate command or an approved release: proposals 11, 23.) | The start draw, if no copy survives. | Decided (decision 4). | moving software and data between trees | 13, 14 |
| 45 | 7 | T | DEV's install approval mark lost | I_AM_INSTALLABLE: DEV's mark that its software may be installed. | Deleted, or the software changed since. | Install.bat refuses | M-L | H | leave as is | You run Make_Installable.bat again; never re-approved automatically. | - | Decided (decision 4). | no new work | 13 |
| 46 | 7 | T | Job log lost | records\JOB_LOG.jsonl, the history of past jobs, is gone. | Deleted. | not noticed | M | L-M | leave as is | A new log begins; history not invented. | The past jobs' log. | Decided (decision 4). | no new work | 18 |
| 47 | 6 | T | Lock deleted while a command runs | The lock vanishes while the job is still working. | Deleted by hand or by a folder deletion mid-run. | not noticed | L | H | leave as is | Your rule stands: never delete a live lock. | - | Decided (decision 4). | no new work | 17 |
| 48 | 1 | R | Older ledger lines damaged | Earlier lines of the results ledger are damaged; the last line is fine. | An edit, a disk fault. | not noticed | L | M | leave as is | Only the last line is used; if damage is noticed, as row 4. | The history of past updater runs. | Decided (decision 1). | no new work | 2, 16 |
| 49 | 7 | R | Saved downloads or earlier results files lost | The website downloads and earlier results files the updater keeps in source_data. | Deleted. | not noticed | M | L-M | leave as is | Not needed: a repair fetches the history again (decision 1). | Those copies. | Decided (decisions 1, 4). | no new work | 8, 18 |
| 50 | 1 | R | Every trace of a game gone | Nothing at all remains of a game. | Deleted. | treated as a first fill | L | M-H | make again | First fill, said plainly; never claimed to be the old history. | The old history's provenance. | Decided (decision 1). | in each tree | 2, 3, 20 |
| 51 | 6 | R | A wrong draw older than five months, in both file and ledger | A valid-looking wrong value outside the catch-up's overlap. | An old edit, a past source fault. | not noticed | L | H | leave as is | Not checked every run (too many page loads). If you suspect an old draw, deleting that game's results file has the whole history fetched again and the game remade, with the warning of row 10. | - | Decided (decision 4). | no new work | 7, 8 |
| 52 | 6 | T | A defect in the software itself | The programs calculate something wrongly. | A bug. | by review and tests | U | H | prevent | Review and tests; a corrected version and a recalculation. | - | Decided (decision 4). | no new work | 25, 26 |
| 53 | 8 | Z | An install ZIP cut short, altered or wrong | A future install or update package is not what it should be. | Download fault, tampering, wrong file. | no ZIP installs yet | M | H | prevent | Phase F: check the whole ZIP against an identity kept outside it before installing anything. | - | Decided (decision 4): to phase F. | moving software and data between trees | 19 |
| 54 | 7 | T | A backup ZIP damaged or its folder deleted | A backup cannot be used. | A disk fault; deleted. | found only at restore | M | M | leave as is | Use another backup. | That backup. | Decided (decision 4). | no new work | 18 |
| 55 | 6 | T | A whole tree lost, or its settings wrong but plausible | The tree folder is gone, or its settings point wrongly. | Deleted; a bad edit. | stops: you act | L-M | H | stop: you act | You restore it (Restore.bat; then its .venv made again and a job run) or make a new one (Create_Tree.bat, which copies DEV's approved software and DEV's results; its first job recalculates everything): the last resort. The ZIP requirements settle the permitted ways to establish or seed a tree. | The old tree's start and retirement draws, report preferences and history; its second OV-1 series starts again. | Decided (decision 4). | moving software and data between trees | 14, 20 |
| 56 | 6 | T | Disk full, permissions, a file where a folder should be | The tree cannot be written as needed. | Disk full; a permission change; a mistaken copy. | partly noticed | M | H | stop: you act; then make again | Stop while it lasts; repaired by the next run once fixed; nothing else deleted to make room. | - | Decided (decision 4). | in each tree | 14 |
| 57 | 1 | R | A repair itself interrupted, or forgotten | Work owed after a repair (a refetch, a recalculation, a re-report) was not finished. | The PC stopped mid-repair; or only the updater was run. | new | M if repairs | H | make again | Your idea: each process first looks for draw holes and owed work; a simple marker keeps owed work until it is truly done (not cleared by --no-update, a reports-only run or a run of one game), so the next run finishes it. It also covers an interrupted retire or reinstate, and an interrupted install. | - | Decided (decision 1). | both: they must agree | 5 |

## 6. Next (the owner's direction: one integrated design)

1. The owner reads the joint document and this register, and says what is missing.
2. The ZIP requirements are finished (the parked papers picked up, not restarted).
3. One requirements baseline, with one numbering; the owner approves it.
4. One design for the whole, on Fable: the skeleton first, seen by the reviewer; sections; a final cross-check;
   the reviewer's whole-design review; the owner ratifies.
5. Build and test in the stages the design sets. 6. Bring it into use. 7. The joint stock-take (phase E).
8. The Python 3.15.3 reminder; research resumes.

Nothing here authorises a design, code, a run or an install.

END.
