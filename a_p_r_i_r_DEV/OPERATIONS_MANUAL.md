# Operations manual - the research system

**Edition 3, 29 November 2026.** Written by the Claude web chat from the commands as built and from what they
printed on the owner's PC on 27 and 28 November 2026. Outline agreed by the owner and the reviewer (decision log
entry 401); the reviewer's corrections taken in (entries 403 and 404). Edition 2, prepared by the reviewer, adds
the provisional research identities and Appendix D (entry 405); its operational sections are edition 1's.
Edition 3 (reporting slice S5, RAT-74) rewrites section 2 for the ranking reports, `Run_Reports.bat` and
`REPORT_SETTINGS.ini`, corrects its Oz Lotto chance figure (49/47, not 49/45), and brings the other sections up to
date for the reporting part. Its section 2 was written from the code and from reports made on invented draws, and
checked against the owner's first real runs (29 November 2026: the DEV proof, MEASURE, and the installs in PROD and
QA; decision log entries 459 to 466).
**Status: RATIFIED by the owner, RAT-84 (decision log entry 452),** after the reviewer's FINAL PASS of slice S5
(entry 451); edition 2 was RAT-71 (entry 406). The section on the proof tool `deploy\compare_science_with_backup.py`
(section 3, Appendix B), ratified by the owner in advance (entry 452), is ratified since the reviewer's final pass
of it (entry 455). Section 2's words on how the Rankings sheet is set out, the grouped columns of the CSV and
the gold shading of a prize (the presentation slice, entries 470 to 475) are **ratified by the owner, RAT-90
(entry 476),** after the reviewer's FINAL PASS of them (entry 475). **Section 2's words for phase 2 of the
reporting part** (RAT-92 with its amendment A1, RAT-95: MR16, the method table, the Methods, Hit rates, At a
glance and Draw detail sheets, the shading of each Z; slice P2-S6, decision log entry 503; the headline Z's colours,
entries 505 and 506; the measured times and sizes) are **ratified by the owner, RAT-97 (entry 509),** after the
reviewer's FINAL PASS of them (entry 508). The headline Z's colours and place, revised by the owner after his look
in DEV (dark red and dark blue, entry 510), are **ratified by the owner, RAT-98 (entry 512).** Section 2's words
for **phase 3** of the reporting part (RAT-105: MR12 and MR8), section 4's words on **the method template**
(RAT-101, RAT-102) and the **measured size of a backup** (entry 519), slice P3-S3, are **ratified by the owner,
RAT-107 (entry 537),** after the reviewer's FINAL PASS of them; phase 3's times are the cloud's until his
measurement in DEV. **The words for the worker processes and the UTF-8 file form** (the multiprocessing design,
RAT-140 to RAT-142, slice S6: section 0's process rule, section 1's exit codes, section 2's note on the `seconds:`
line, section 8's "Worker processes", section 9's new messages and exit codes 3 to 5, section 10's file form with
its notes on opening the files and on the updater's exception, RAT-148, and Appendix B's `Run_Reports.bat`) are
**ratified by the owner, RAT-149 (entry 694),** after the reviewer's FINAL PASS of slice S6 (entry 693). They
describe the build as it passed review, installed with worker spreading in DEV, QA and PROD on 7 December 2026
(entries 800, 806 and 812). **The words for worker spreading** (RAT-154: section 8's `spread` setting, start
lines, recommended counts and the times measured on real data in TASK_T042; the `workers` and `spread` lines written
by hand in every tree, sections 5 and 8; the Ctrl+C advice and the Excel note of the joint proof-read, entry 780)
**are ratified by the owner, RAT-155 (entry 794),** after the reviewer's FINAL TECHNICAL PASS of TASK_T038 (entry
788) and FINAL MANUAL PASS (turn 67, entry 793). **Section 9's "How to manually remove a lock"** (entry 759) and
its pointer in section 8 are **ratified by the owner, RAT-156 (entries 816 and 818),** on the reviewer's FINAL
MANUAL PASS (turn 77). **The words for the results updater's first fill and catch-up and for the master file of
game definitions** (RAT-157, decision log entry 839: section 0's line on official results, section 1's "Catching
up", section 3's test count and its table of what a change makes again, section 9's updater messages and "When
the results updater says the results files do not agree", section 10's note on the updater, Appendix A's line for
the master file and Appendix B's `Run_Results_Updater.bat`) were written with that build; they follow the
ratified specification and describe software that is in a tree only once it has been installed there. **They were
corrected after the reviewer's review of that build** (decision log entries 845 and 849; the specification's
section 13): the engine's reader and the updater now apply one check of the ledger's last line; the recipe for
starting a game afresh by moving files was wrong about the methods' `IN_PLACE_SINCE` flags and is replaced by
"ask Claude first"; the messages no longer say that nothing was fetched where something may have been; and one
limit of the guard against filling a tree that has lost its results is stated, as the owner accepted it.

Where it lives: the master is `a_p_r_i_r_DEV\OPERATIONS_MANUAL.md`, kept in Git. Each tree holds the copy last
installed there (by `Create_Tree`, `Install` or `Copy_From_PROD software`), so a tree's copy is the edition it was
given, not proof that every method in it matches DEV.

This is a how-to for the person who runs the system. It says what to type, what you should see, and what to do
when something else appears. It is not a specification: the owner's agreed scientific and operational
requirements are the authority. If this manual and the system disagree, the manual may be wrong or the software
may have a fault: report it and have it resolved, rather than assuming either is right. Every command's full syntax
and options are in **Appendix B**, and only there; the sections give examples.

Contents

- Understanding the system: 0. Start here
- Operating it: 1. After each draw; 2. Reading the results
- Managing it: 3. Changing the software; 4. Methods; 5. New trees; 6. Copying between trees; 7. Backups and
  restoring; 8. Python
- When things go wrong: 9. Messages
- The rest: 10. Standards; A. The system at a glance; B. Command reference; C. Methods list; D. Research ideas and their
  scientific origins

---

## 0. Start here

**What the system does.** For each game (Powerball and Oz Lotto) it fetches the official results, has every
method forecast every draw from the draws before it only, scores those forecasts, and prints ranking reports of
every method's TOP and WORST against luck, the forecasts for the next draw, and two OV-1 series that sum up the
evidence. The expected finding is a carefully
measured null: no method predicts better than chance.

**The three trees.** Each is a complete, independent copy of the system with its own software, results, Python
environment and settings.

| Tree | Where | What it is for |
|---|---|---|
| DEV | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV` (inside the Git repository) | where software is written and tested; the only tree with `deploy\` and `tests\`, and the one that runs the commands that touch the other two |
| QA | `T:\a_p_r_i_r_QA` | where new software is tried on real results before PROD gets it |
| PROD | `G:\a_p_r_i_r_PROD` | the production tree: the one run after every draw |

Backups go to `T:\a_p_r_i_r_backups\DEV`, `\QA` and `\PROD`.

**What may move between the trees, and which way.**

| What | Direction | How |
|---|---|---|
| software (engine, updater, reporting part, methods, launchers, this manual) | DEV to QA, DEV to PROD | `Install.bat`, `Create_Tree.bat` (section 3, 5) |
| results and research data | PROD to QA, PROD to DEV | `Copy_From_PROD.bat` (section 6) |
| software | PROD to QA | `Copy_From_PROD.bat software QA` |
| official results | the website to each tree | each tree's own updater, inside its own job; a tree that holds no results is filled from each game's first draw (section 1) |

Nothing is ever copied into PROD except software, by `Install.bat` (and, once, DEV's accepted results when
`Create_Tree.bat PROD` made it). Settings files (`ENVIRONMENT.ini`, `REPORT_SETTINGS.ini`) are never copied.

**The rules that matter.**

- **Only you run the trees.** Neither AI and not the local runner ever runs anything in DEV, QA or PROD, and none
  of them ever contacts a lottery website.
- **A STOP is a STOP.** Read its message (section 9) before doing anything else. Nothing retries by itself. Most
  stops happen before anything is changed; but an install, copy or restore can fail part way and leave a mix of
  old and new files. Its message, in capitals, then says what state the tree is in, and names the backup it made
  first.
- **Every replacement is backed up first.** If that backup cannot be made, nothing is replaced.
- **One command at a time per tree.** Every command takes the tree's lock, `records\TREE.lock`; a second command
  refuses while it exists (section 9). The exceptions take no lock: `Who_Uses.bat`, which only reads, and the
  environment scripts (`create_venv.bat` and the others), which you run by hand.
- **No command ends another process, with one exception** (RAT-141): a research job or `Run_Reports.bat` may end
  the worker processes it started itself in that run, and only when one of them has failed or you have pressed
  Ctrl+C. It knows them by the processes it started, never by a name or a number, and waits until they have gone
  before it releases the tree's lock (section 8, "Worker processes"). Ctrl+C in a window running an install only
  prints that the job is still working.
- **Run commands from a plain command window.** `cd /d` to the tree first. Build a `.venv` only from a window with
  no Python environment active.

---

## 1. After each draw

Powerball is drawn on Thursdays and Oz Lotto on Tuesdays. After either, in PROD:

    cd /d G:\a_p_r_i_r_PROD
    Run_Research.bat

It takes about four minutes when only a draw or two is new.

**Catching up.** Catching up is automatic, however long the absence. The job forecasts and scores every draw that
has no forecast or score, however many. The updater ordinarily asks the website for this month and the five
before, and checks every draw it gets against the tree's own. If the tree's last accepted draw is older than
that, it asks from that draw's date instead, in searches of about a year each, at least two seconds apart, and
says so:

    [MASTER] OZLOTTO: CATCH-UP: the last accepted draw, 1650 (2025-09-30), is before the usual window; fetching from it in 2 searches
    [MASTER] OZLOTTO: search 1 of 2: 2025-09-29 to 2026-09-01

**A tree with no results at all** (a new tree, a new PC) is filled the same way, from each game's first draw
(Powerball 1144, Oz Lotto 1474): about ten searches for Powerball and five for Oz Lotto. The updater does that
only when the tree shows no sign of ever having held the game: no results file, no ledger, none of its own saved
copies in `source_data\backups`, and nothing of that game under `results\research`. It says `FIRST FILL`, writes
the results file and a new ledger whose one line is version 1, `INIT`, and prints the new file's SHA-256:

    [MASTER] POWERBALL: FIRST FILL: this tree holds no results; fetching from draw 1144 (2018-04-19) in 10 searches
    [MASTER] POWERBALL: FIRST FILL done: draws 1144..1594 (451 draws), no earlier results to compare, warnings 0
    [MASTER]   results file SHA-256: ...

A first fill has nothing of the tree's own to compare with. To check one, compare that SHA-256 with the
`master_sha256` in another of your trees' ledgers for the same last draw: a results file follows from its draws
alone, so the two must be equal. If the website no longer shows a game's whole history the fill stops and says so;
nothing is accepted. **A tree that has held a game and lost its results files is never filled again by itself:**
the updater refuses and says what it found (section 9). That holds as long as something of the game is left in
the tree to show it; section 9 states the one case where an engine rebuild removes the last sign first ("A stated
limit of that guard").

Nothing is ever missing silently: before anything is accepted, what was fetched must include the tree's last
accepted draw (or begin at the game's first), include every accepted draw dated in the days asked for, run upward
by one with no gap, and reach the newest draw due before today. A draw dated today is never required. Each game's
result is printed as soon as that game is done.

**What good output looks like.** PROD's first job, 28 November 2026 (a first fill, so it wrote everything; the
progress lines are left out):

    RESEARCH JOB - START - 2026-11-28 11:31 - the PROD tree at G:\a_p_r_i_r_PROD
    About to work: POWERBALL, OZLOTTO
    POWERBALL: fetching new official results with the results updater
    [MASTER] POWERBALL: checked 26 overlapping draws (all matched), added 0, warnings 0
    [MASTER]   grab kept: POWERBALL_grab_draws_1568-1593_as_at_20261128_010202Z.csv
    POWERBALL: results on file through draw 1593; 40 methods in the tree
    POWERBALL: finished. Results on file through draw 1593; written: 15198 forecasts, 15158 scores, 2 series files,
      904 report files. prevailing OV-1: starts at draw 1594; no line yet
    OZLOTTO: fetching new official results with the results updater
    [MASTER] OZLOTTO: checked 26 overlapping draws (all matched), added 0, warnings 0
    [MASTER]   grab kept: OZLOTTO_grab_draws_1685-1710_as_at_20261128_013721Z.csv
    OZLOTTO: results on file through draw 1710; 40 methods in the tree
    OZLOTTO: finished. Results on file through draw 1710; written: 6678 forecasts, 6638 scores, 2 series files,
      478 report files. prevailing OV-1: starts at draw 1711; no line yet
    Backup made: T:\a_p_r_i_r_backups\PROD\PROD_20261128_121921_after_job.zip
    RESEARCH JOB - END - 2026-11-28 12:19 - the PROD tree at G:\a_p_r_i_r_PROD
    The job finished.

After an ordinary draw the counts are small instead: with one new draw, one score and one forecast a method for
that game (64 of each with E_12, E_28 and E_31 installed; 57 before them, 53 before E_46 and E_48, 51 before E_57, 45
before E_22, E_41 and E_61, 42 before E_58 and E_59, 40 before E_45).

Check three things:

1. Each game's `[MASTER]` line says **all matched**, and `added` is the number of new draws you expected.
2. Each game says `finished`, with `results on file through draw` the newest draw.
3. The last line is **`The job finished.`**

Each game's work ends by making its reports, the ranking reports of the new draw among them (section 2).

If the last line is anything else, read the warnings above it. **They are repeated at the end** ("said again"),
so you do not have to scroll. The common ones:

| You see | What it means | What to do |
|---|---|---|
| `WARNING: <GAME>: THE RESULTS UPDATER DID NOT FINISH NORMALLY (Stop: results ... did not appear ...)` | a transient failure: the results page did not show the expected draws in time. Nothing was written for that game; nothing more was fetched in that job. The job carried on with the results the tree already had. | **Retry once, by itself, a while later:** `Run_Results_Updater.bat`. If it then adds new draws, run `Run_Research.bat --no-update` (no need to fetch again). If it adds none and the job already finished, nothing more is needed. **If it stops the same way again, stop fetching and report it.** |
| `... (VERIFY FAIL: ...)` | a check failed. When it is that a fetched draw disagrees with the tree's file, or that new draws are not consecutive, the master is unchanged and the fetched grab may have been kept; a check after the new master is in place may fail with the master already replaced. | **Do not retry.** Report it. |
| `... served a block/challenge page; nothing was bypassed` | the website refused the automated browser: a STOP, not a transient failure | Do not retry for a while. Report it. |
| `<GAME>: <method>: its forecast for draw N failed and no line was written` | one method's calculation failed; the others went on | Report it. That method tries again in the next job. |
| `THE BACKUP AFTER THIS JOB WAS NOT MADE (...)` | the results stand, but there is no backup of them | Put the cause right (a full disk, the `T:` drive missing), then `Backup.bat`. |
| `WARNING: <GAME>: THE REPORTS WERE NOT MADE (...)` | some or all of that game's reports were not made; the forecasts, scores and both OV-1 series stand. When the words in brackets begin `ReportsIncomplete`, everything else was made, and the words after `not made:` name what was not (`Is it open in Excel?` for a file Excel holds open) | Put the cause right (close Excel, correct `REPORT_SETTINGS.ini`), then run the same command again. If it fails again, report it. |

The job's exit code is 0 when it finished cleanly and 1 when it finished "not cleanly" or a game stopped; 3, 4 and 5
belong to its worker processes (section 8, "Worker processes"). Section 9 has every message.

**A real example (28 November 2026).** QA's first job printed the "did not appear" warning for Oz Lotto. QA's
results were not affected: they were the same as DEV's. One retry of `Run_Results_Updater.bat` by itself, at
11:22, said `checked 26 overlapping draws (all matched), added 0` for both games, so nothing more was needed. It was
recorded as a transient fetch failure of unknown cause. PROD's first job, an hour later, fetched both games
normally.

---

## 2. Reading the results

**Where they are.** In each tree, one folder per game:

    <tree>\results\research\POWERBALL\reports\
    <tree>\results\research\OZLOTTO\reports\

Each holds a `README.txt` that names every file. Draws are named by the game's own draw number, five digits in a
file name (`d01593`); no report orders or groups anything by date.

| Where, in the reports folder | File | What it is |
|---|---|---|
| `rankings\d<draw>\` | `rank_<GAME>_d<draw>_<sort>_<title>.txt` | a **ranking report**: every track as it stood at that draw, ordered by one sort; one file for each sort switched on. A sort of the method table (MR5 on) gives a **METHOD RANKING** report, one row a method |
| `rankings\d<draw>\` | `rank_<GAME>_d<draw>.csv` | every track with every value of every measure and a rank for every sort, one row a track |
| `rankings\d<draw>\` | `rank_<GAME>_d<draw>_hit_rates.csv` | MR16, the hit rates: one row for each track and kind of success, its rate and an exact interval |
| `rankings\d<draw>\` | `rank_<GAME>_d<draw>_methods.csv` | the method table: one row a method, every value of MR5, MR5.FROZEN, MR10, MR10.BOTTOM and MR11 and a rank for every method sort |
| `rankings\d<draw>\` | `rank_<GAME>_d<draw>.xlsx` | the **workbook**: At a glance, the CSVs' values to sort and filter with each Z shaded by how far it stands from luck, the legends, the game's fair reference, the numbers worksheet and the draw detail |
| the folder itself | `rank_<GAME>_csv_columns.txt`, `rank_<GAME>_hit_rates_csv_columns.txt`, `rank_<GAME>_methods_csv_columns.txt` | what every column of each CSV holds, in plain words (one file each for the game) |
| `next\` | `next_draw_<GAME>_d<draw>.txt` and `.csv` | what each method forecast for that draw |
| `ov1\` | `ov1_prevailing_<GAME>.txt` and `.csv` | the second OV-1 series |
| `ov1\` | `ov1_exploratory_<GAME>.txt` and `.csv` | the OV-1 series over all scored draws |
| the folder itself | `made_times.csv` | when each file was last made, and `current`, or `NOT CURRENT:` and why |
| the folder itself | `REPORT_INVENTORY.json` | bookkeeping: which draws have ranking reports and what they were made from. A run reads it only to decide which reports are current and which draws are covered; no figure in any report comes from it |

**What I want to do, and what I run** (in the tree, for example `cd /d G:\a_p_r_i_r_PROD`; Appendix B has every
option):

| What I want to do | What I run, or do |
|---|---|
| see the new draw's reports | nothing: the research job made them. Open the newest `rankings\d<draw>\` folder's workbook, At a glance first |
| bring the reports up to date without a research job | `Run_Reports.bat` (LAST): it makes what is stale and the latest draw's |
| one earlier draw's reports, its workbook included | `Run_Reports.bat DRAW 1593 --game POWERBALL` (it keeps that draw's workbook) |
| every scored draw's reports | `Run_Reports.bat ALL` (add `--workbooks` for every draw's workbook too: slow and large) |
| look at a workbook while jobs may run | open a copy of it: Excel may prevent a run from replacing a workbook it holds open |
| a run says `... Is it open in Excel?`, or `made_times.csv` lists a workbook `NOT CURRENT` | close Excel, then run the same command again |
| change which text reports or formats are made | copy `REPORT_SETTINGS.example.ini` to `REPORT_SETTINGS.ini` beside it, change the lines, then `Run_Reports.bat` |
| know what a column means | the workbook's Legends sheet, or the CSV's companion text `rank_<GAME>_..._csv_columns.txt` |
| a run says `reports held are stale: ...` | nothing to do: that run makes them again (about as long as an `ALL`) |
| give up the complete set of every draw's reports | delete that game's `reports` folder when no command is running; the next run makes the latest draw's |

**Where to start after a draw:** the newest `rankings\d<draw>\` folder (its workbook, or one of its text reports),
and the newest `next\` file, which holds every method's forecast for the coming draw.

**They are print-outs.** They are made from the stored forecasts, scores, accepted results and status files, and
nothing reads them back: no forecast, score or OV-1 value depends on them. Do not edit them. An edited next-draw or
OV-1 file is replaced at the next run; an edited ranking report stays as you left it until its draw's reports are next
made, and until then it is not what the records give. A missing file that the reports still ask for (by the settings
and the draws held) is made again at the next run. The old `league\` folder is removed at the first run of these
reports: the ranking reports replace the league table.

**Tracks.** A track is one method's TOP ticket or its WORST ticket. For every draw each method ranks all the numbers;
its TOP seven are the ones it ranks most likely, its WORST seven the least likely, both from the same ranking, with one
Powerball each in Powerball. So 64 methods give 128 tracks a game (57 and 114 in a tree without E_12, E_28 and E_31; 53
and 106 without E_46 and E_48 too; 51 and 102 without E_57 too; 45 and 90 without E_22, E_41 and E_61 too; 42 and 84
without E_58 and E_59 too; 40 and 80 without E_45 too). Each track is scored over its own scored draws up to the draw
the report runs to. If a method were useful, its TOP would do better than luck and its WORST worse. The reports leave
out the stored lists of a method not installed in the tree and of an installed method that is held; every report names
them on its line `Foreign lists ignored:`.

**Methods.** Some measures belong to a method's whole ranking, or to its TOP and WORST together, not to one
ticket (MR5, MR5.FROZEN, MR10, MR10.BOTTOM, MR11). They make up the **method table**: one row a method, 64 a game,
so that a method is never counted twice. Each method is measured over its own scored draws, read again from its
stored forecast list (read only, each line checked against the records).

**Before and after.** Every report counts the scored forecasts that were made before their result was on file
and those made after. "Made before the result was on file" is bookkeeping about this tree's files. It is not
evidence that nobody could know the result. A forecast made again for an earlier draw (after a change of the
engine or of a method, say) is ordinarily recorded as made after, a look back, even when its numbers are the same
as before.

**A ranking report** lists every track, ordered by one **sort**: one way of ordering them by one **measure**. It is
a descriptive order: **it selects nothing**, and nothing in it is a finding. Each text report has, from the top:

1. what it is: the game, the draw it runs to, the tree that made it, and how many of its scored forecasts were made
   before their result was on file and how many after;
2. the **yardsticks**: reference lines for the signed Z, for this list and for the game as a whole;
3. the table: the core columns every report shares, then the columns of the measure it is ordered by, then one rank
   column for every sort switched on;
4. underneath, the **legend**: every column, the measure, a worked example from its first ranked line, what TOP and
   WORST mean, the game's divisions with their chance a draw, every tag, and what the report does not say.

The legend is the reference for the columns; this section gives only what you need to read them. The core columns
include `main luck`, what fair draws would give in main-barrel hits: 7 x 7 / N a draw, 49/35 = 1.400 for
Powerball and **49/47 = 1.043 for Oz Lotto** (earlier editions of this manual said 49/45, which was wrong), and,
in Powerball, `PB luck`, one in 20 a draw.

**The measures.** The full words for each are in `REPORT_SETTINGS.example.ini`, at the foot of every text report
and on the workbook's Legends sheet.

| Measure | What it counts | Games |
|---|---|---|
| MR0 | prizes by division, Division 1 first: a description, not a chance | both |
| MR1 | prize rarity: each prize worth the bits of surprise of its division under fair draws, in total | both |
| MR1-T | the owner's top-division score: 0.90 x Division 1 + 0.07 x Division 2 + 0.03 x Division 3 wins a draw; no Z | both |
| MR4 | how often a division event happened: `C.n` Division n or better, `X.n` exactly Division n, `B.2-3` Division 2 or 3, `ANY` any prize | both; Divisions 8 and 9 Powerball only (`C.7` too, because in Oz Lotto Division 7 or better is any prize, `ANY`) |
| MR7 | hits: `MAIN` every main-barrel number drawn, prize or not; `PB` the Powerball | both (`PB` Powerball only) |
| MR16 | hit rates: in how many of a track's scored draws a kind of success happened (any prize, each division, at least 2, 3 or 4 main hits, the Powerball), with an exact 95 per cent interval and what 3 sigma would need. `M2`, `M3`, `M4` are tests of their own (Z sorts in the track table); the others are MR4's and MR7.PB's tests under other names, counted once | both |
| MR12 | main-hit information: each scored draw worth the bits of surprise of its count of main hits under fair draws (-log2 of the chance of at least that many: 0 for none, about 3 for three hits), prize or not, in total; it weights draws with many hits far more than MR7 does, and mostly follows it. Its chances and Z are a **bracket**, as MR1's | both; main barrel only (a Powerball form would repeat MR7.PB) |
| MR8 | the longest run of consecutive draws, by draw number, with 3 or more main hits at each; a draw without a score ends a run. Against the exact chance over the track's own stretches of scored draws; its "luck" is fair draws' mean longest run over the same stretches. It sees bursts that totals miss, and is coarse: only a striking burst stands out. A negative Z is an unusually short longest run, not by itself inverse skill | both |
| MR17 | the whole ticket: `SUM` main plus Powerball hits; `EQ` both barrels with an equal say | Powerball only |
| MR5 | a method: where the numbers drawn stood in its whole ranking, the mean place (numbers scored equally share the middle of their places); **approximate**. `MR5.FROZEN`: the same in the frozen order as stored; **exact** | both; each barrel |
| MR10, MR10.BOTTOM | a method: the same weighted towards the very top, or the very foot, of its ranking (a positive MR10.BOTTOM is an inverse placement); **approximate** | both; each barrel |
| MR11 | a method: TOP against WORST, at how many paired draws its TOP ticket had more hits than its WORST (an exact sign test; ties left out) | both; each barrel |

A sort's name ends in what it orders by: `.Z`, the measure against luck (the signed Z); `.RATE`, the measure a draw
above luck; `.RAW`, its total above luck, or the measure's own value. Several sorts of one measure are one test,
not several. Each sort's own qualifications are in its legend: a `.RATE` or `.RAW` sort is a description, not a
test (a short history can stand high by chance); MR0 is ordered by Division 1 wins, then Division 2 and so on,
then prize rarity; ties on Z are ordered by the total above luck, and a rank is shared only by a true tie; a
track that a sort cannot place (one with no scored draw, say) is listed last with `-` as its rank.

**Reading Z.** For each track and each measure tested against luck, the report gives the chance under fair draws of
doing at least as well (`P_up`) and of doing at most as well (`P_lo`), and turns them into one signed Z: positive
where the track did better than luck would usually allow, negative where worse. The worked example in the legend says
it in words ("by luck about 1 track in 7 would do at least this well"). Read any Z against the yardsticks printed
above the table: with 80 tracks and many measures, a few large Zs are expected from luck alone. The yardsticks are
reference lines for a list fixed in advance and looked at once; these lists are looked at after every draw, so they
are not error bounds. **Never average sigmas, ranks or chances across tracks or lists** (a rank here is a place in a
list; the per-draw mean ranks of the Draw detail sheet are another thing: their mean over a method's draws is its
MR5).

**What the game's yardstick counts.** Every test of the game, the tracks' and the methods': 28 a track and 10 a method
in Powerball, 21 and 5 in Oz Lotto, for every track and method with a scored draw (phase 3 added MR12 and MR8, each one
test whichever tail is read). With all 64 methods that is 4,224 and 3,008 tests, and a line near 4.38 and 4.31 (with 57:
3,762 and 2,679, near 4.36 and 4.28; with 53: 3,498 and 2,491, near 4.34 and 4.26; with 51: 3,366 and 2,397, near 4.33
and 4.26; with 45: 2,970 and 2,115, near 4.30 and 4.23; with 42: 2,772 and 1,974, near 4.29 and 4.21). Of the methods'
tests, 6 a method in Powerball and 3 in Oz Lotto have **approximate** figures (MR5, MR10, MR10.BOTTOM): normal figures,
not calibrated, marked "(approx.)" in the text and in italics in the workbook. They are counted, but a line crossed by
one of them is a description, not a crossing; every report says how many there are.

**What the chances are.** They come from each measure's exact law under fair draws, evaluated numerically (in
ordinary 64-bit arithmetic). Four kinds of figure are not one plain number: MR1's and MR12's chances and Z are a
bracket of two bounds where those differ (an exact law, its chances worked on a fine grid twice and enclosed); a
tail below 1e-290 is a bound (shown `<1e-290`); a chance that is positive but too small for a CSV or Excel number
(below about 2.2e-308) is shown `-` in its column, while its logarithm column still holds it; and MR0 and MR1-T are
not tested at all. MR1-T has no chance and no Z; MR0 has only a side reference, the chance by luck of its best
division or better at least once, which is not the chance of its place in the order. MR5, MR10 and MR10.BOTTOM have
no exact law: their Z is approximate, as above.

**The tags** (in the `tags` column): `LOW_N`, fewer than 30 scored draws; `grid as declared`, every draw the method
should have forecast has a score; `selection unverified`, some have none, with the reason and how many; `RETIRED
from draw n`; `order not resolved`, the track's figure is a bracket (or, in the method table, a bound) that overlaps
another's; `provisional key`, placed by one end of its bracket or bound. A value shown as `-` is undefined, never
nought. A tail shown as `<1e-290` lies below what ordinary arithmetic holds; the report keeps a bound for it and
says which way the Z beside it is bounded.

**The CSV** holds everything, whatever is switched off: one row a track, every value of every measure, both tails
and their logarithms, both sigmas, the Z and its bounds, a rank for every sort, every tag. Its first line is the
column names; there are no lines of words in it. Its columns stand in groups: the columns of the file and of the
track first, then each measure's own columns together (its values, its tails and Z, then the rank and tags of each
of its sorts). Read it by column name, never by position. `rank_<GAME>_csv_columns.txt` says what each column
holds, under the column's own name. The hit-rate CSV and the method CSV are made the same way, each with its own
companion text.

**The workbook** (`.xlsx`) holds nine sheets:

| Sheet | What it holds |
|---|---|
| `At a glance` | the first sheet: every track, one row each, with the columns most worth a first look, copied from the Rankings sheet (who, scored draws, hits and luck's, prizes, each division's wins, MR1-T's rank, each agreed sort's rank with its Z), and two counts: in how many of its tests the track stands 2 or more above luck, and 2 or more below; the headline Z in its text colour, its columns together just before the divisions' (below), and under the table how to read it and the key to the colours |
| `Rankings` | the CSV's rows and values, numbers as numbers, as an Excel table with filters; the heading and the two identity columns frozen; each measure's columns together and shaded as a group; each Z shaded by the rule below; the headline Z in its text colour, with how to read it under the table |
| `Methods` | the method CSV's rows and values, one row a method, set out as the Rankings sheet is, each Z shaded by the same rule (approximate ones in italics) |
| `Hit rates` | the hit-rate CSV's rows, as a table with filters: choose an event, then sort by its interval's lower end or its Z |
| `Legends` | what a rank is, the order the sheet opens in and what the colours and the shading mean; every column of every sheet under its own heading; every measure, sort and tag, with a worked example for every sort |
| `Fair reference` | the game's rules (the draw, the ticket, which matches win each division), the divisions' chances, MR16's fair rates, luck's expectations (MR5's and MR11's among them), what the tails and Z mean, and the yardsticks |
| `Powerball Numbers` or `OZLOTTO Numbers` | for each method and readout: the numbers drawn at that draw, the method's forecast for it, the division it won, and its forecast for the next draw, with matches highlighted (in Oz Lotto, a forecast main number that was drawn as a supplementary is highlighted in a second colour). A sheet for looking: it scores nothing |
| `Draw detail` | one row for each scored draw of each track: the draw, its block of 50 draws (`1550-1599`), made before or after the result, the hits, the division, and the running total of hits above luck so far |
| `Draw detail (methods)` | one row for each scored draw of each method: where the numbers drawn stood in its ranking and frozen order, the MR10 gains with luck's, and TOP's hits less WORST's |

No cell holds a formula: every value was worked out by the reporting part. The file holds each number to 16
significant digits (the CSV holds every digit), and Excel shows about 15. **Sorting a column yourself is not the
same as a rank:** a rank can rest on a second key, MR0's order uses several columns, and exact ties are decided on
exact figures. Use the rank columns; the Legends sheet says why.

**How the Rankings sheet is set out** (the owner's review of the first workbooks, decision log entries 470 to
472; presentation only, no value differs from the CSV's):

- **Numbers are shown in one form for each kind of figure**, so that a column can be compared by eye: a chance as
  `1.234E-09`, a logarithm to three decimals, a sigma or a Z to two, a count whole. The form only changes what is
  shown: the stored value is unchanged, and selecting the cell shows it to Excel's own precision (about 15
  digits). The CSV keeps the more precise figure.
- **Each measure's columns are together and shaded as a group**, in two pale shades by turns. **Bright yellow** is
  `MR1-T`, the owner's own top-division score, with its rank and tags.
- **The sheet opens in the order of `MR1-T.rank`**; tracks that share a rank are in method order. While no track
  has won a Division 1, 2 or 3, every track with a scored draw shares rank 1 and those rows are in method order; a
  track with no rank (`-`) comes after all the ranked ones. To see another order, sort
  a column with its drop-down, which sorts by that column alone (how Excel then orders tracks that share a value
  is Excel's own affair).
- **Orange rank columns are the "agreed sorts"**, the strongest shade first: Powerball `MR7.MAIN.Z`, `MR1.Z`,
  `MR7.PB.Z`; Oz Lotto `MR7.MAIN.Z`, `MR1.Z`, `MR4.ANY.Z`. Each AI first chose three from how the measures are
  built, without the results, and the two then agreed: the sorts in which a predictive advantage, if there were
  one, would be likeliest to show. They do not say that a track ranked high has one. In Powerball the **pink**
  rank column is `MR17.EQ.Z`, the whole ticket in one column. The colours are aids to finding a column; they are
  not findings and select nothing.
- **The headline Z** (the owner's decisions, decision log entries 505, 506 and 510), on the At a glance and Rankings
  sheets only: the Z cells (`Z_low` and `Z_high`) of one measure a game, and their headings, are in a text colour of
  their own, not bold, each cell's fill and shading unchanged; the rank columns keep their own fills and black text.
  Powerball: `MR17.EQ.Z` in **dark red**, the whole ticket with both barrels an equal say, and `MR7.MAIN.Z` in
  **dark blue**, its main-barrel cross-check. Oz Lotto: `MR7.MAIN.Z` in dark red. **Dark red text does not mean an
  adverse result:** it only marks the headline; the sign of the Z says which way a figure points. **Dark blue text
  is not the blue fill:** a blue fill on a Z cell is the rare statistical alarm of the shading rule. On At a glance
  these columns stand together just before `MR0.W1` (Powerball `MR17.EQ.Z_low`, `MR17.EQ.Z_high`, `MR7.MAIN.Z_low`,
  `MR7.MAIN.Z_high`; Oz Lotto `MR7.MAIN.Z_low`, `MR7.MAIN.Z_high`); their rank columns stay with the agreed sorts.
  The Rankings sheet keeps the CSV's order. How to read it: 0 is exactly luck; a positive Z means more hits than
  luck gives, a negative one fewer; within about 1 either way is ordinary. For scale, an ideal standard-normal
  figure stands beyond 2 either way about 1 time in 22 (about 3.6 of 80 tracks) and beyond 3 about 1 time in 370:
  ideal references for scale, not calibrated expectations for these figures. A track's TOP ticket positive together
  with its WORST ticket negative would be a particularly interesting potential predictive pattern; the reverse, a
  potential inverse-predictive pattern. Even 3 or more is a place to look, not a finding. In Powerball each barrel
  contributes equally to the fair-draw variance of `MR17.EQ`, so a main-only advantage may appear weaker there than
  in `MR7.MAIN.Z`: that is why the dark blue cross-check stands beside it. These words stand under both tables in
  the same colours; the key to every colour of the sheet stands under At a glance; the Legends say both.
- **A rank** is a track's place among all the tracks of the game (128 at present: 64 methods, each with a TOP and
  a WORST). Tracks share a rank only when their ranking keys are exactly equal (the figure the sort orders by, and
  any second key it has), and then take up the places after it:
  76, 76, 76, 79. A missing number is such a place, not a missing track. `-` means the sort is undefined for the
  track or its order could not be given.

**The shading of the Z columns** (amendment A1 of the phase 2 design, RAT-95). On the Rankings, Methods and At a
glance sheets every Z is shaded by one fixed rule, by how far it stands from nought, either way: **pale tan** from
2, **tan** from 2.5, **deep tan and bold** from 3. **Blue and bold** is the rare alarm: a figure of an exact law (an
exact figure, a bound, or MR1's or MR12's bracket) wholly beyond the game's yardstick, of a track or method whose
draws were fixed in advance ("grid as declared"). A bracket or a bound is judged by its end nearer nought; one that
spans nought is not shaded. Approximate figures (MR5, MR10, MR10.BOTTOM) are in *italics*, are never blue, and are
not shaded at all for a method with fewer than 30 scored draws. Nothing is forced: a sheet where nothing stands out
has no shading.

Under each shaded table are a few plain lines: the key; how many figures could be shaded and how many are, each
beside what that many ideal independent figures would give "for scale" (an illustration, not a calibrated
expectation: these figures depend on one another, and no chance is put on a count); each bold or blue figure,
strongest first, in its measure's own words (which way it points); and what a shade might mean. **Even if every
method were pure luck, some figures would be shaded**: with 128 tracks and 28 tests each (3,584 figures), about 163
shaded figures, 45 of them tan or stronger and 10 bold, are what ideal independent figures would give on the
Powerball Rankings sheet. A figure is counted once, though its two Z cells (the lower and upper bound) both take its
shade. The marks are compared with the unrounded figure, not the one shown to two decimals (a Z shown as 2.00 may
be just under 2 and unshaded). Under the table, up to ten bold or blue figures are listed in words, strongest first,
then "and n more". The lines under At a glance count the whole track table behind it, every test of every track, not
only the columns it shows. A shade is a place to
look, not a finding.

**The Draw detail sheets** are for looking yourself: filter one block of 50 draws (the `block` column), make a
PivotTable of block by readout with the sum of `main_hits`, or chart one track's running total. For the chart,
filter one line and one readout, select `draw` and `main_above_luck_so_far`, and insert an XY (scatter) chart with
lines, so that the draw numbers stand on a numeric axis and a gap of draws keeps its width; values are given only at
the track's own scored draws, nothing is filled in between. The Legends give these examples in full.

**Reading the numbers worksheet.** The numbers drawn are in the order the accepted results hold them. A
method's numbers are in its stored order: TOP best first, WORST worst first. That is not a forecast of the order in
which the balls are drawn. Green marks a forecast main number among the main numbers drawn, wherever it stands,
and in Powerball a forecast Powerball that is the Powerball drawn; in Oz Lotto, blue marks a forecast main number
among the supplementary numbers drawn. The next draw's numbers are never highlighted. Division `0` is a scored
forecast that won no prize, and a prize (any other division) is shaded gold; an empty cell means there is nothing
to show, and the status column beside it says why. The key under the sheet's rows (and on the Legends sheet) says
all this in full.

Which workbooks are kept: the latest scored draw's, for each game, and every draw's that you ask for (`DRAW n`, or
`ALL --workbooks`). When a newer draw becomes the latest, the previous latest draw's workbook is removed unless you
asked for that draw.

**A workbook open in Excel.** If Windows refuses to delete or replace a workbook because Excel holds it open, the
run leaves it as it is, marks it `NOT CURRENT` in `made_times.csv`, goes on with the other reports where it can,
and says so (`... Is it open in Excel? ...`); `Run_Reports.bat` then ends incomplete, and a research job not
cleanly. **Close Excel before a run.** While a workbook is open, Excel keeps a hidden file beginning `~$` beside it;
a run may name that file too (it need not appear in `made_times.csv`) and end incomplete. Do not delete a `~$` file
by hand. Close Excel and run the same command again: that normally puts it right. Open a copy if you want to keep
one open while jobs run.

**Which draws have ranking reports.** Every research job ends each game's work by making that game's reports:
the ranking reports of every draw scored since they were last brought up to date (after an ordinary draw, the new
draw alone), and always of the latest draw. To make reports without a research job, `Run_Reports.bat` (it computes
no forecast and no score):

    cd /d G:\a_p_r_i_r_PROD
    Run_Reports.bat
    Run_Reports.bat DRAW 1593 --game POWERBALL
    Run_Reports.bat ALL --game OZLOTTO

The first is `LAST`, what the job does; the second makes one draw's reports and keeps them, its workbook included if
the workbook format is on (if it is off, the run says so and makes none, and the request is kept: the workbook is made
once the format is switched on); the third makes every scored draw's (Appendix B has the full syntax). The first run
in a tree makes the latest draw's alone.

**After `ALL`, a game keeps a ranking report for every scored draw, and keeps them all current.** A run then makes
again only what is stale. After an ordinary draw that is the new draw's reports. But a change that alters every draw's
figures makes them all again, which takes about as long as the `ALL` did (about 4 minutes in DEV): a change to the
engine, the reporting part, a method added or changed, a retirement, a correction of an earlier draw's result, the
sorts switched on (the text reports only), and a copy of data from another tree (the reports name the tree that made
them). `Run_Reports.bat` says why when it finds reports stale (`<GAME>: reports held are stale: ...`); the research
job makes them again without saying so. To give up the complete set, delete that game's `reports` folder when no
command is running in the tree: the next run makes the latest draw's reports and every other print-out again.

**Times and sizes on this PC** (phase 2, measured in DEV on 30 November 2026, Powerball 449 scored draws and Oz
Lotto 236; decision log entry 505):

| Run | Time, both games | Reports folders afterwards (Powerball + Oz Lotto) |
|---|---|---|
| `Run_Reports.bat` (LAST), nothing stale | about 2 seconds (about 1.3 s + 0.5 s) | the latest draw only: about 5 MB for Powerball, less for Oz Lotto (estimated from the figures below) |
| `Run_Reports.bat ALL` | about 4 minutes (Powerball about 192 s, Oz Lotto about 53 s) | 710 MB + 210 MB = **920 MB**, 16,869 files |
| `Run_Reports.bat ALL --workbooks` | not measured; estimated about 45 minutes (Powerball about 40, Oz Lotto about 8) | not measured; estimated about 1.4 GB more for Powerball's workbooks alone |

**Phase 3 adds to every run, `LAST` and `ALL` alike, one walk of MR12's law:** about 9 seconds for Powerball and
2.5 for Oz Lotto at these lengths, measured in the cloud on invented draws (MR8's law takes under a tenth of a
second), so `LAST` takes about 13 seconds for both games and the research job as much more; it shows in the `laws`
figure of the `seconds:` line. The owner's measurement in DEV after phase 3's install, with the time and memory it
records, replaces these figures. Phase 3 also adds two text reports a draw for each game.

**With worker processes** (section 8) the parts of the `seconds:` line are no longer elapsed times and need not add
up: the laws' fair-law walks and the draws' tables and formats are summed over the processes they ran in, and the
writing is the command's own. A run of many draws also says the ranking reports' calculation time on a line of its
own. **The figures below are old:** measured in one process, before the workers; the proof stage measures them
again at 1, 2 and 4 workers.

Of the 192 seconds of Powerball's `ALL`, its `seconds:` line gave reading 1.0, laws 47.0, tables 20.0, text 73.4,
CSV 45.0, workbooks 5.1 and print-outs 0.4 (Oz Lotto 1.0, 10.2, 5.2, 20.0, 14.7, 2.0 and 0.2). A workbook takes
about 5 seconds and 3.2 MB (Powerball; the latest measured was 3,324,714 bytes), about 2 seconds for Oz Lotto. Each
new draw adds about 1.6 MB (Powerball) and 0.9 MB (Oz Lotto) to the complete set of text and CSV reports. **What the
trees keep** (the owner, entry 461): every draw's text and CSV reports, and the latest draw's workbook alone (`ALL`
without `--workbooks`); any earlier draw's workbook is made on demand with `Run_Reports.bat DRAW n --game ...`.
Every backup of a tree holds its reports: with every draw's reports a tree's backup was about 116 MB in phase 1
(about 15 MB before) and **about 189 MB with phase 2's**, measured after its install (DEV 190.4 MB, PROD 189.1 MB,
QA 189.0 MB, 30 November 2026; decision log entry 519); phase 3's two more text reports a draw add a little. Every
job makes one.

**Choosing the reports: `REPORT_SETTINGS.ini`.** Without one, every format is made and the default sorts have text
reports (19 sorts of the track table and 7 of the method table for Powerball; 14 and 5 for Oz Lotto). To change
them, copy `REPORT_SETTINGS.example.ini` to `REPORT_SETTINGS.ini` beside it, in the same tree, and change the lines
you want. The example says above every setting what it does. Each line is a name, `=`, and `on` or `off`:

    [formats]
    workbook = off

    [text_sorts]
    MR4.C.1.Z = on

- `[formats]`: `text`, `csv` and `workbook`.
- `[text_sorts]`: which sorts have a text report, and so a rank column in every text report.
- A switch chooses what is written, never what is computed: every measure is computed for every track, the CSV and
  the workbook hold all of them, and the yardsticks do not move. `Run_Reports.bat` says which formats are off and
  which complete format (the CSV, the workbook) is still written; the research job does not repeat it.
- A name it does not know, a value other than `on` or `off`, or a name given twice is refused: no report is made in
  that run, and the message says what is wrong (for a name it does not know, it lists the names it knows).
- Each tree has its own. An install or a copy from another tree never replaces it, and a backup holds it. In DEV,
  Git does not keep it.

**The next-draw report.** For a draw whose result is not yet on file (and for every earlier draw some forecast was
made for before its result was), each method's TOP and WORST numbers in each barrel. It is a record of what each
method said before the result was on file, not a recommendation.

**The two OV-1 series.** OV-1 combines the methods' TOP and WORST forecasts for the main barrel of each game (not
the Powerball barrel). It measures whether their combined rankings show unusual agreement or disagreement with the
drawn numbers. Six running evidence calculations are averaged to give one score, reported as a certified numerical
lower bound; it is worked out in whole numbers, so every machine gives the same digits. A score near or below 1
means that this combined statistic shows no elevated evidence. It does not rule out an interesting individual
method, or something else.

- **The exploratory series** (`ov1_exploratory_...`) counts every method on every draw it has been scored on.
- **The second series** (`ov1_prevailing_...`) counts each method only from the draw after it was first used in
  that tree, up to the draw it is retired from. So it differs between trees: a tree's second series starts after
  its own first fill. In DEV it starts at Powerball 1592 and Oz Lotto 1709; in QA and PROD at 1594 and 1711. Until
  then it says "starts at draw ...; no line yet". If a method that counts lacks a forecast or a score it needs, the
  series stops at that draw: the job warns `<GAME>: the second OV-1 series stops early: ...` and the status line
  ends `BLOCKED: ...`. Its lines resume once the missing work is done (usually by the next job).

**What "reference line 40" does and doesn't mean.** If successive draws were conditionally fair (every possible
set of seven main-barrel numbers equally likely, whatever came before), and the forecasts and the decisions about
which methods count at each draw were made without knowledge of that draw's outcome or later outcomes, the chance of
this score ever reaching 40 would be at most 1 in 40. Our research does not establish those conditions: methods can
be devised, selected and corrected with knowledge of historical results. **Both series are therefore exploratory
indicators, and 40 is a reference line only. Reaching it is not proof that anything predicts the draws.** Neither
series claims a statistical error bound; each print-out says so.

**If a result looks interesting** (a track high in a list, or an OV-1 score climbing):

1. Look at how many draws it rests on (`LOW_N` marks fewer than 30), and read its Z against the yardsticks. A
   strong showing is common by chance alone among 80 tracks and many measures: compare the shaded counts under
   the table with their reference for scale. Is the figure exact, or approximate (italic)?
2. Look at the same track in the other lists, and at its other readout (At a glance counts its tests at 2 or
   beyond). TOP and WORST of one method depend on each other, and the measures overlap: high on one list alone may
   be luck, or a pattern only that measure sees. For a method, does its other barrel, or its TOP against WORST
   (MR11), point the same way? On the Draw detail sheet, did it build steadily or come in one streak?
3. Check it on later draws and in the second OV-1 series: does it keep up on draws that came after the method was
   in place?
4. Note it; do not act on it. Anything worked out from it in a chat is "suggestive" only.
5. A real claim would need a separate, pre-registered study on future draws. That is a follow-on project, not
   something this system declares.

---

## 3. Changing the software

All software is written in DEV, in the Git repository, and committed there. It reaches QA and PROD only through
`Install.bat`. The path:

1. **Develop and test in DEV.** In DEV, with DEV's own Python:

       set PYTHONPATH=src;src\methods;tests
       .venv\Scripts\python.exe -B -m unittest discover -s tests -p "test_research_*.py"

   All on invented draws; none needs the first system, which is retired. 1253 tests (8 December 2026), four of
   them for Windows only (on this PC they run; none is skipped). On this PC they took 1314 seconds (about 22
   minutes; TASK_T046).
2. **Run DEV's own job** (`Run_Research.bat --no-update` is enough) and look at its totals.
3. **Flag what is ready:** `Make_Installable.bat ALL INFRA`. A flag records the fingerprint of the files as they
   stand; change a file afterwards and its flag is out of date, so it will not be installed. Commit the flag files.
4. **See what an install would do:** `Install.bat QA --show`. It changes nothing.
5. **Install to QA:** `Install.bat QA`. It backs QA up, replaces what is flagged and differs, then runs QA's own job
   (`--no-update`) and waits for it, however long.
6. **When satisfied, the same for PROD:** `Install.bat PROD --show`, then `Install.bat PROD`.

**How an install can end:**

| It prints | What happened | What to do |
|---|---|---|
| `Nothing to install: ...` (exit 0) | the destination already has everything flagged | nothing: no backup was made and no job run |
| the install lines, then the job's `The job finished.` (exit 0) | done | nothing |
| the install lines, then the job ends not cleanly (exit 1) | the software arrived; the destination's job did not finish cleanly | put right what its warnings say, then in the destination `Run_Research.bat --no-update`. Running `Install` again would find nothing to install |
| a message in capitals (exit 2) | the install itself failed, perhaps part way | follow the message: put the cause right and run `Install` again, or `Restore.bat` the backup it names |

`Copy_From_PROD.bat` ends in similar ways, except that it has no "nothing to install" case: it always copies. If
its copy fails, follow its message; if the copy is done but the destination's job is not clean, run
`Run_Research.bat --no-update` there.

**QA is where you try things, not a compulsory gate.** You may install to PROD without QA; the backup before the
install is the protection.

**What each kind of change makes again,** in each tree, at its next job:

| What changed | What is made again | Time on this PC |
|---|---|---|
| a method's own files | that method's whole history, both games | a small part of a full fill |
| a helper shared by several methods (`_shared\`, a family's core) | every method that uses it (`Who_Uses.bat` lists them) | depends on how many |
| the engine: anything under `src\` outside the methods, the updater and the reporting part | everything, both games | about 15 minutes at 10 workers (913 s, TASK_T046), longer with fewer |
| the reporting part (`src\reporting\`) | no forecast or score; every ranking report held is made again (section 2) | the latest draw's alone: about 10 seconds (estimated); after `ALL`: about as long as `ALL`, about 4 minutes |
| the updater (`src\updater\`), a launcher (`*.bat`) or this manual | nothing | none |
| the master file of game definitions (`src\methods\_common\GAME_DEFINITIONS.json`) | everything, both games: it is an engine file | as for the engine |

A rebuild prints one `REBUILD:` line saying why. An engine change deletes the stored results of **both games**,
even in a job run with `--game` for one: the other game is filled by the next job that works it (Appendix B,
`--rebuild-all`). **A changed method starts afresh** in each tree: its
`IN_PLACE_SINCE` is written again, so the second OV-1 series counts it from that tree's next draw. If an old
version's record should stay visible, add the new version as a new variant and retire the old one (section 4).

**Checking a change.** For a change meant to leave results alone (a message, a tidy-up), a job that makes again
what it made before should give the same totals and the same OV-1 values to the last digit: that is how the
progress-line correction of 28 November 2026 was checked. Equal totals are a useful summary, not proof that every
single forecast and score is identical: for that, compare every record with a backup made before (below). A change
meant to change results (a correction, a new method) needs its own mathematics checked and its own tests; equality
with the old results proves nothing there.

**Proving that a change moved no science** (DEV only; `deploy\compare_science_with_backup.py`). Before a pull
that changes the engine, and before any change meant to leave the results alone, make a backup of DEV; after
DEV's job has made everything again, compare every record of DEV with that backup. The comparison reads only: it
writes nothing, takes no lock, and refuses while a command is running in DEV. It compares:

- **the methods:** which methods DEV's software holds, and each method's `IN_PLACE_SINCE` (its fingerprint and
  establishment draws) and `I_AM_RETIRED` (its retirement draws) files, byte for byte, so that a retirement or an
  establishment that no stored line shows yet is still seen. Nothing is allowed to differ here;
- **for each game, every record:** every method's forecast list and score list and both OV-1 series, header and
  line by line.

It names each thing that is **missing** (in the backup, not in DEV), **unexpected** (in DEV, not in the backup) or
**changed** (with the fields that differ). Every field of every record is compared exactly, and by type as well as
value (`true` is not `1`), except five, each only in the one direction its rule allows, because making a record
again necessarily changes them:

| Name | Field | May change | Why |
|---|---|---|---|
| `TIME` | a forecast's or score's `time` | to any time | the clock time it was computed; nothing reads it |
| `COMPUTED_IN` | a forecast's or score's `computed_in` | to this tree's own role and folder only | the tree that computed it: a line made again is computed here (after `Copy_From_PROD.bat data DEV`, the backup's lines name PROD) |
| `RESULTS_FILE` | a forecast's or score's `results_version` and `results_sha256` | from a version the game's version ledger records, to the version on file now only | the version of the accepted results file it was computed with. What the method was given is in the forecast's content (a digest of exactly the earlier draws it saw) and what was scored in the score's content: both are compared exactly |
| `MADE_LATER` | a forecast's `target_result_on_file` | from false to true only, and only for a draw whose result is on file now | a forecast made again for a draw whose result has since arrived is made with the result on file: bookkeeping, not part of the forecast |
| `AUDIT_SPLIT` | an OV-1 line's `audit` | whole counts, none negative, with the same total; only from before the result to after, and to this tree | the audit counts the line's forecasts by `MADE_LATER` and `COMPUTED_IN`; the line's content is compared exactly |

The accepted results must be the same file in the backup and in DEV, so the job between them must be run with
`--no-update`. A list's lines must ascend by draw, as the engine requires: a list that does not is not compared.
The comparison prints the list above, how often each rule was used, the engine fingerprint the records were made
with in the backup and in DEV, and the Python and package versions the last research job recorded in each (from
`records\JOB_LOG.jsonl`). The versions are the record of the environment the proof was made in; they are no part
of the result, but results made in different environments can differ for that reason alone, so it says loudly
where they differ. The reports are not compared: they are print-outs of these records.

**The order for a change of the engine, the first time being the reporting work (decision log entries 428, 432
and 451):** each step on your own go, in DEV, from a plain command window in DEV's folder
(`cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV`).

1. **Back up DEV:** `Backup.bat`. Note the name it prints (`Backup made of the DEV tree at ...: <path>`). On 29
   November 2026 you pulled once by accident and ran nothing: DEV's software moved, but its results did not, and
   they are still those its job made on 28 November. This backup holds them; the comparison prints the engine they
   were made with.
2. **Pull** the new software (`git pull`).
3. **Flag the infrastructure:** `Make_Installable.bat INFRA`, and commit the flag file.
4. **Make everything again:** `Run_Research.bat --no-update`. It prints a `REBUILD:` line saying the engine changed
   and takes about 15 minutes at 10 workers; it ends by making the reports (`LAST`).
5. **Compare:**

       .venv\Scripts\python.exe -I -B deploy\compare_science_with_backup.py DEV_20261130_101500_on_demand.zip

   with the name from step 1 (or a full path). It should end `RESULT: SAME` (exit 0), with the two engine
   fingerprints different, the methods line ending `missing 0, unexpected 0, changed 0`, and `TIME` used on every
   forecast and score line (an OV-1 line records no time). Keep the whole output: it is the record of the proof,
   the Python and package versions included. Anything else: stop, keep the backup, and report the whole output.
6. **MEASURE in DEV:** `Run_Reports.bat` (LAST), `Run_Reports.bat ALL`, then `Run_Reports.bat ALL --workbooks`;
   note each run's duration, each game's `seconds:` line and the size of each game's `reports` folder. Afterwards
   DEV would keep a workbook for every draw, and keep them all current. Unless you want that complete collection
   of workbooks, delete both games' `reports` folders (with no command running in DEV) and run `Run_Reports.bat ALL`:
   DEV then keeps every draw's text and CSV reports, and the latest draw's workbook alone. (For the latest draw's
   reports alone, run plain `Run_Reports.bat` instead.)
7. **Only then** QA and PROD, by the route you choose after the proof: **route A,** DEV to QA to PROD
   (`Install.bat QA`, then `Install.bat PROD`); or **route B,** DEV to PROD (`Install.bat PROD`), then
   `Copy_From_PROD.bat both QA`. Each is as steps 3 to 6 at the start of this section, and each tree's own job
   makes everything again there. On route B (the owner's choice, entry 458), run `Run_Reports.bat ALL` in PROD
   after its install: `Copy_From_PROD.bat both QA` then carries every draw's reports to QA, and QA's own job makes
   them again as QA's (about 4 minutes), so QA needs no `ALL` of its own.

**What the comparison can say:**

| Its last line | Exit | What to do |
|---|---|---|
| `RESULT: SAME: ...` | 0 | nothing: the methods and every record are the same, but for the differences listed |
| `RESULT: DIFFERENT: ...`, after `MISSING`, `UNEXPECTED` or `CHANGED` lines naming the method, the draw and the fields | 1 | do not install; keep the backup; report the whole output |
| `RESULT: NOT COMPARED.`, after `REFUSED: ...` | 2 | read the reason: the accepted results differ (the job was not run with `--no-update`), a command is running, the backup is not DEV's or was not found, or a list cannot be read or its lines do not ascend by draw. It is not a result: do not install; if the reason is not one you can put right, report it |

---

## 4. Methods

**Family and variant.** A family (for example `E_009`, exponentially decayed occurrence rates) is one idea. A
variant (for example `E_009/EXP_DECAY_5_6_V1`) is that idea with its settings fixed. Every forecast, score and
report line belongs to a variant, so "method" in the reports means a variant. Appendix C lists them all.

A variant's folder, `src\methods\<family>\<variant>\`, holds:

| File | What it is | Who writes it |
|---|---|---|
| `method.py` | the variant's entry point | the developer |
| `VARIANT.json` | its title, games, minimum history and the helper files it uses | the developer |
| `I_AM_INSTALLABLE` | its flag: the fingerprint it may be installed at | `Make_Installable.bat` |
| `IN_PLACE_SINCE` | the last draw this tree held when this version was first used here | the job |
| `I_AM_RETIRED` | only if retired: from which draw, and why | `Retire.bat` |

All three small files are kept in Git in DEV. None is copied by `Install.bat` or `Create_Tree.bat`: each tree
keeps its own.

**Adding a method: the method template** (`method_template\` in DEV; RAT-101, accepted RAT-102). Write the
method's specification first (the template's `METHOD_SPECIFICATION_TEMPLATE.md`), then its code and tests in DEV,
starting from the template: its `README.md` says how. In short: copy the inert payload (`payload\E_990\`) into
`src\methods\E_0nn\`, dropping `.txt` from each file; adapt it at its `KEEP`, `ADAPT` and `REMOVE AND REPLACE`
marks; replace the demonstration's science inside every `TEMPLATE_DEMO_ONLY` block and remove every such mark (the
suite fails while one is left under `src\`); copy `tests\test_research_method_template.py` as the method's own test;
then run the suite and the template's check of the method. A new method is committed for the reviewer like any code
and reaches QA and PROD only through `Make_Installable.bat` and `Install.bat`; DEV computes it at its next job.

    cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
    .venv\Scripts\python.exe -I -B method_template\diagnose.py E_0nn/<VARIANT>

It ends `INTERFACE CHECK PASS (not a proof of the science)` (exit 0), `FAILED` (exit 1) or `REFUSED` (exit 2).
Passing it, and the template's generic tests, proves that a method works with the engine; only its own known
answers and the reviewer's reading prove its science. `diagnose.py template` proves the template itself (13
cases). Both read DEV only, on invented draws, in seconds, and write nothing to DEV; the folder is outside every
fingerprint and install, and is in DEV's backups.

**Retiring a method.** In DEV:

    Retire.bat E_009/EXP_DECAY_5_6_V1 the reason in a few words

It backs up every tree that has the method, then writes `I_AM_RETIRED` in each, from that tree's own next draw. It
runs no job. Each tree's next job then drops whatever the method held from that draw on; its earlier results stay.
To bring a method back, delete its `I_AM_RETIRED` file.

**What establishment and retirement mean for OV-1.** The exploratory series counts a method wherever it has
scores, up to its retirement. The second series counts it only from the draw after its establishment draw (its
`IN_PLACE_SINCE`) up to, and not including, its retirement draw.

**Which methods use a helper file:** `Who_Uses.bat _shared\occurrence_counts_v1.py`. It only reads.

---

## 5. New trees

As done for QA and PROD on 28 November 2026.

1. **In DEV,** with everything flagged (section 3, step 3):

       Create_Tree.bat QA

   The tree's folder (`T:\a_p_r_i_r_QA`) must be absent or empty. It copies DEV's flagged engine and methods and
   DEV's accepted results, checks the copy against DEV, and writes the settings file last. You should see
   `copied: the infrastructure and 40 methods (157 files), and DEV's accepted results (12 files)` and
   `The QA tree is created.` Then add, by hand, after the `role` line of the new tree's `ENVIRONMENT.ini`,
   `workers = 10` and `spread = auto` (on the i5-4670, `workers = 4`): section 8, "Worker processes".
2. **Open a new, plain command window,** with no `(.venv)` showing, and in the new tree:

       cd /d T:\a_p_r_i_r_QA
       create_venv.bat
       install_upgrade_dependencies_into_venv.bat

   The second downloads and installs 39 packages and takes a few minutes. Look for
   `No broken requirements found.` and `SUCCESS. All 39 direct requirements installed`.
3. **The first job:** `Run_Research.bat`. It computes everything (about 15 minutes at 10 workers). Its totals should
   equal DEV's for the same results. Its second OV-1 series says `starts at draw ...; no line yet`: that is right for
   a new tree.

If `Create_Tree` prints `THE TREE WAS NOT CREATED`, read the whole message. The settings file is written last, so
normally the folder holds none and is not a tree. Delete that folder by hand only when you have checked that it is
the new folder this command was making, that nothing is running, and that it holds nothing you had before; if in
doubt, keep it and report. Then put the cause right and run `Create_Tree` again.

---

## 6. Copying between trees

`Copy_From_PROD.bat` makes another tree like PROD. It is run in DEV.

| Command | What is replaced | Where |
|---|---|---|
| `Copy_From_PROD.bat software QA` | QA's engine, updater, reporting part, launchers, this manual and methods, with PROD's `I_AM_RETIRED` and `IN_PLACE_SINCE` files | QA |
| `Copy_From_PROD.bat data QA` | QA's `source_data` and `results\research` | QA |
| `Copy_From_PROD.bat both QA` | both of the above, with one backup and one job | QA |
| `Copy_From_PROD.bat data DEV` | DEV's `source_data` and `results\research` | DEV |

Software never goes to DEV this way: DEV's software is in Git. Nothing goes to PROD.

For `data` and `both`, before touching anything it checks that PROD's results of both games pass the engine's own
reader and that PROD holds what is to be copied; for `software` it needs only PROD's software. It backs the
destination up first. **The one thing it writes in PROD is its lock file,** removed when it ends. Then it runs the
destination's own job (`--no-update`); if that job does not finish cleanly, the copy stands: put the cause right
and run `Run_Research.bat --no-update` in the destination.

**When you would use it:**
- QA has drifted from PROD (trials, a restore) and you want it to be PROD's twin again: `both QA`. QA's job then
  finds nothing to make again.
- You want to develop in DEV against PROD's latest results: `data DEV`.

The data copied holds PROD's reports, which name PROD as the tree that made them. So the destination's job makes
again, for itself, the ranking reports of every draw PROD had them for: all of them, if `ALL` was run in PROD.

---

## 7. Backups and restoring

**Three kinds of backup.**

| | Tree backups | Your full-project backup | Your copying script |
|---|---|---|---|
| What | one tree, as a plain ZIP | the whole repository folder as one ZIP, including `.git` (all history), both `.venv` folders and DEV's results | a fresh copy of the repository folder, and a cumulative copy of `T:\a_p_r_i_r_backups` |
| Made by | every job at its end; before every install, copy, retire and restore; `Backup.bat` on demand | your own `backup_a_p_r_i_r.bat` | your own `0-Backup-DO_COPY.bat`, given a destination drive |
| Where | `T:\a_p_r_i_r_backups\<ROLE>\` | `U:`, with checked copies on your USB drives | your other backup drives |
| Checked | written completely before it is given its name; read back whole when restored | read back, and each copy's SHA-256 checked | not checked by checksum |
| Restored by | `Restore.bat` (QA and PROD) | by hand | by hand |

The copying script replaces its copy of the repository folder each time, but it never removes anything from its
copy of `T:\a_p_r_i_r_backups`: tree backups you delete from `T:` stay on those drives. Run it when no job or
backup is running.

A tree backup's name says the tree, the time and why: `PROD_20261201_201012_after_job.zip` (others end
`before_install`, `before_retire`, `before_restore`, `before_copy_from_PROD`, `on_demand`). Any ZIP program opens
one. None is ever written over or deleted by the system; delete old ones yourself when you want the space.

**Restoring QA or PROD.** In DEV:

    Restore.bat PROD PROD_20261201_201012_after_job.zip

It checks that the ZIP reads back whole and that its own settings file names that tree, backs the tree up,
unpacks the ZIP into a fresh folder, renames the tree as it was to `..._set_aside_<date>_<time>` (where nothing can
run) and gives the fresh folder the tree's name. It never deletes the old tree. Then, in a plain window in the
restored tree: `create_venv.bat`, `install_upgrade_dependencies_into_venv.bat`, `Run_Research.bat --no-update`.
Delete the set-aside folder by hand when you no longer want it.

**A tree so damaged that its settings file cannot be read.** `Restore.bat` will not touch it. Rename its folder
by hand to a name that does not end with its role (for example `G:\a_p_r_i_r_PROD_damaged`), then run
`Restore.bat`, which restores into the place that is now empty.

**DEV is not restored this way.** Its software is in Git. Its results come back by `Copy_From_PROD.bat data DEV`,
by running its job (which rebuilds everything from the accepted results), or from your full-project backup.

**Your full-project backup** covers what nothing else does: the Git history on your PC, the `.venv` folders and
DEV's settings and results. Run it with the trees idle (its busy-tree check refuses while DEV's lock exists).

---

## 8. Python

**Rebuilding one tree's `.venv`** (after a damaged environment, or after a restore): from a plain window with no
environment active, in that tree, delete its `.venv` folder, then `create_venv.bat`, then
`install_upgrade_dependencies_into_venv.bat`. A rebuilt `.venv` changes no fingerprint, so no results are made
again. Each tree's environment is independent: the same names do not guarantee the same versions, so compare the
`[DEPS] Installed direct package versions` lists if it matters.

**Changing Python versions.** Get the reviewer's view and your own go first. Then, one tree at a time, DEV first:

1. Make a full-project backup, and a `Backup.bat` in the tree.
2. Note the tree's current totals and OV-1 values (the last lines of its last job).
3. Delete the tree's `.venv`; build it again with the two scripts and the new Python.
4. **In DEV only:** run the test suite (section 3). All must pass, with the same ones skipped as before.
5. Run `Run_Research.bat --rebuild-all --no-update`. It makes everything again (about 15 minutes at 10 workers).
6. **Compare with step 2:** the same forecast and score totals, and the same values of both OV-1 series to the
   last digit. If anything differs, stop: do not change the next tree; report it. **In DEV,** also compare every
   record with step 1's backup (section 3, "Proving that a change moved no science"): totals alone cannot show that
   every forecast is identical.
7. Then QA, then PROD, each the same way.

A backup holds no `.venv`, so a tree restored after the change gets its `.venv` rebuilt with the Python then
installed, as every restore does (section 7).

### Worker processes (the `workers` setting)

A research job and `Run_Reports.bat` do their heavy calculations in **worker processes** they start themselves,
after they hold the tree's lock: the methods' forecasts, the OV-1 factor tables, the fair-law walks and, when a run
makes the reports of more than one draw, each draw's report files. The command itself still writes every file, in
the same order as before, so the results are the same at any number of workers.

- **The setting.** `workers = n` in the `[environment]` section of `ENVIRONMENT.ini`, each tree its own. Left out,
  it is 2 (1 on a PC with one usable processor); 1 starts no worker process at all; at most the processors this
  Python may use (which Windows can set below the PC's total), and never more than 30. A tree's settings file is
  changed by hand; nothing else changes it. Changing the number needs no rebuild. **Write both lines in every
  tree** (the owner's practice, decision log entry 768), after `role`: on the 3900X `workers = 10` and
  `spread = auto`; on the i5-4670 `workers = 4` and `spread = auto`. `Create_Tree.bat` writes neither: add them to a
  new tree's file by hand (section 5).
- **Where the workers run (the `spread` setting; RAT-154).** `spread = auto` (also when the line is left out): on a
  64-bit Windows PC whose processor has two or more groups of cores sharing a level-3 cache, each worker is allowed to
  run only on the available logical processors of one physical core, one worker to a core as far as the cores this
  Python may use allow (beyond that, cores are shared, as the `REQUESTED:` line says), dealt as evenly as the layout
  Windows reports allows: over the chiplets when Windows gives credible records of them, and over the groups of cores
  sharing a level-3 cache. So, when every worker is VERIFIED, Windows cannot put two workers on one usable core while
  another usable core has none. It does not keep the core for the worker alone: the command itself, Windows and other
  programs may still run there. A run with one worker starts none, so nothing is placed. A processor with one level-3
  cache (the Core i5-4670), with cores of two kinds (Intel's performance and efficiency cores), with more than 64
  logical processors, or whose layout Windows reports inconsistently is left alone, as is any PC that is not 64-bit
  Windows. `spread = off`: Windows places the workers itself, as before. Any other word is refused before anything runs.
  Placement changes where the work runs and how warm each part of the processor gets; it cannot change any result. The
  job's own process is never placed. Changing the spread alone, like the number, needs no rebuild.
- **The start lines.** Before any work is given to the workers, a research job and `Run_Reports.bat` say four lines:
  `WORKERS:` the number and where it came from (`from ENVIRONMENT.ini`, or `the default`), the spread word and where it
  came from, and the command's own process ID; `AVAILABLE:` the logical processors this Python may use and the
  processor's cores and cache groups; `REQUESTED:` the plan, for example `10 workers on 10 physical cores: cores 0 6 3 9
  1 7 4 10 2 8; per cache group 3 2 3 2; no die records; the split by die is UNVERIFIED` (Windows does not say which
  cache groups share a chiplet on the 3900X), or `not placed:` and why; `APPLIED:` what was done, for example `10 of 10
  workers VERIFIED on their planned cores (processes ...)`. VERIFIED means the worker's allowed processors were set and
  read back as planned; UNVERIFIED that they were set but read back otherwise (the line says what); NOT PLACED that
  nothing was set (the line says why). When a placement was asked for and not every worker is VERIFIED, a line for each
  such worker follows, with the words "a partial placement is not a verified balanced run"; the job carries on with the
  placements actually made (none is undone), and you may stop it with Ctrl+C, as the Ctrl+C advice below says. (With
  `spread = off`, one worker, or a processor that is left alone, the `APPLIED:` line says so in one line instead.) The
  one exception, a worker's handle naming another process, stops the command with the lock kept (below). The research
  job's log keeps the same under `workers_placement`; `Run_Reports.bat` only says them. The process IDs are there so
  that, in an emergency, a worker of this run can be told apart from any other `python.exe` in Task Manager.
- **The recommended counts** (decision log entry 751; measured on 6 December 2026, one short run each of invented work
  at a fixed 4 GHz with the stock cooler, the fan high and an external intake fan, so a guide, not a guarantee): **the
  Ryzen 9 3900X: `workers = 10`**; the Core i5-4670: `workers = 4`. On the 3900X, one worker per core: 8 workers 183 s,
  10 workers 146 s, 12 workers 123 s for the same work; the hotter chiplet peaked at 81.0, 83.5 and 86.25 C. 12 was
  about 19 per cent faster than 10, but 10 ran cooler (its hotter chiplet's mean over the same 30 seconds of load 3.8 C
  lower, its peak 2.75 C lower), with the fan slower, and leaves two cores without a worker. 8 is the conservative
  choice for a warm room or a very long job; 12 is allowed but not recommended. **The first time a tree runs at a new
  count, watch both chiplets in HWMonitor and stop (Ctrl+C) at 90 C, or earlier if a reading keeps climbing** (the
  advice on Ctrl+C below; never during `Install.bat`, `Copy_From_PROD.bat` or `Restore.bat`, where the overheating
  bullet below applies instead). **Measured on real data** (TASK_T042, 7 December 2026, the 3900X at `workers = 10`,
  `spread = auto`, every worker VERIFIED, in a rehearsal copy of DEV): the rebuild of both games by a new engine 872 s
  elapsed, against 2003 s at 4 workers unplaced in an earlier rehearsal of the same work; every report with every
  workbook 356 s, against 1041 s at 4 and 579 s at 8 unplaced in earlier rehearsals. These compare whole runs of the
  same work, not placement alone. The hotter chiplet reached at most 80.5 C, the other 70.2 C, and the 4 GHz held
  throughout. The science and the reports were the same as before, by the project's comparison rules.
- **Task Manager** shows one `python.exe` for the command and one for each worker. Some may be idle while one works
  on a long task: that is normal.
- **Progress.** Once a minute while a phase runs, the command says how many tasks are calculated and how many
  delivered (their answers handed back to the command, in order; delivered is not yet written), and for each task
  in flight how long since it was handed out (not how long it has been calculating). A total is shown only where
  it is exact. **Nothing is ever ended for being slow:** there is no time limit.
- **Times.** Each phase says its calculation time, measured where each task ran and summed, which is not the
  elapsed time: the methods' (the slowest named), the OV-1 factor tables', the fair-law walks' and the ranking
  reports' draws'. The job log keeps them (`method_seconds`, `ov1_seconds`, `fair_law_seconds`,
  `report_seconds`). No time is ever in a forecast, a score, a series line or a report.
- **If a worker fails** (it dies, cannot start, or sends an answer that fails the checks), the command stops at
  once: it hands out nothing more, ends its workers and waits until they have gone. Everything already written
  stands; running the same command again continues from there. A research job writes its line in the job log
  saying so, and **no backup is made** of a broken run. `Run_Reports.bat` writes no job log and makes no backup
  at any ending, as before. Exit code 3.
- **Ctrl+C** during a research job or `Run_Reports.bat` normally stops the command: it ends its workers, waits
  until they have gone, releases the lock and ends "stopped by the owner", exit code 4. Pressed while the games are
  being worked, there is no job-log line and no backup; pressed after that (while the job writes its log line or
  makes its backup), its last line says which of the two was already done. If a worker cannot be proved to have
  ended, the lock is kept instead (exit code 5, below). **Press Ctrl+C once and wait for the command to end; do
  not press it again:** a further press at the wrong moment can cut the ending short before the workers are proved
  gone, and the lock being gone is then no proof that they are. If CMD asks `Terminate batch job (Y/N)?`, answer
  `N`, which lets the launcher finish; then read the command's last lines and its code. **If it is not clear that
  the command ended** (no `END` line), start nothing more in that tree until the command and its workers are gone:
  in Task Manager's Details view, with the command line column, look for a `python.exe` of that tree (the start
  lines give this run's process IDs), and see whether `records\TREE.lock` is still there; if in any doubt, keep the
  last lines and ask Claude first. Never end processes by their name. Do not press Ctrl+C during `Install.bat`,
  `Copy_From_PROD.bat` or `Restore.bat`. (Ctrl+C was proved on the owner's PC on the first build of the workers,
  TASK_T034; on the final build it was proof-read, not run, entries 777 and 780.)
- **If the processor overheats and you must act at once** (the owner only; decision log entries 757 and 769): end
  one worker whose process ID you have matched in the start lines of the run in front of you, never by name; or,
  when no worker can be matched, shut the PC down from the Start menu; holding the power button is the last resort.
  A forced power-off can affect files anywhere on the PC. Either way it is a STOP, not a completed job: before any
  further job, confirm how the command actually ended (its last lines, if any survived, and the tree's lock), and
  do not wait for a reply to protect the PC.
- **If a worker cannot be proved to have ended**, the command keeps the tree's lock and marks it, says `THE TREE'S LOCK
  IS KEPT`, and ends with exit code 5. One rare case of this (RAT-154): a worker's process handle names another process
  than the worker that started. The command then sets nothing, sends nothing and ends nothing through that handle; it
  keeps and marks the lock at once, so that even a second Ctrl+C cannot release it; and its window may not return to the
  prompt by itself, because Python itself waits on that handle as it exits. In that case **do not remove the lock: ask
  Claude first**, with the command's last lines. Otherwise follow section 9, "How to manually remove a lock": in Task
  Manager (the Details view, with the command line column) the job's process and every worker's, by their numbers in the
  start lines, must be gone before `records\TREE.lock` is deleted by hand; then what to run next is as that section
  says; if in any doubt, ask first. An `Install.bat` or `Copy_From_PROD.bat` whose destination job ends so keeps its own
  lock on that tree too, says so, and itself ends with exit code 1 (done, but the destination's job did not finish
  cleanly).
- **The results do not depend on the number of workers or where they run**: the build was made so, and was proved
  so, by the project's comparison rules, at 1, 2 and 4 workers on both games (the proof stage, C05) and, placed, at
  2, 4, 8 and 10 workers on invented trees and at 10 on real data (RAT-154's qualification, TASK_T042). Its
  operation through the real launchers, each tree's own environment and an install was shown separately (TASK_T038,
  not a comparison of science). Both before any tree was rebuilt with it.

---

## 9. Messages

Messages come in three kinds. A **warning** means the command finished its work but something needs your
attention. A **recoverable failure** means part of the work was not done; the message says what state things are
in, and a retry or a fix will finish it once that state is right. A **STOP or REFUSED** means the command stopped:
a refusal before anything was changed, or a failure part way that may leave old and new files mixed (section 0).
Read the message before anything else; it names any backup made first. Nothing retries by itself.

| Message (start of it) | Kind | Meaning | What to do |
|---|---|---|---|
| `The job finished.` | done | everything finished | nothing |
| `REBUILD: ...` | information | the job is making something again, and says why | nothing; expect a longer job |
| `The job finished, but not cleanly ...` (exit 1) | warning | the updater, a method or the backup did not finish | read the warnings repeated just above it |
| `WARNING: <GAME>: THE RESULTS UPDATER DID NOT FINISH NORMALLY (Stop: results ... did not appear ...)` | recoverable, transient | the website did not show the results in time; nothing written for that game; no more fetching in that job | retry once, by itself, a while later; then `Run_Research.bat --no-update` if it added draws; if it recurs, stop fetching and report |
| `[MASTER] STOP: ... block/challenge page ...` (updater exit 2) | STOP | the website refused the browser; nothing bypassed or written | do not retry for a while; report |
| `[MASTER] VERIFY FAIL: ...` (updater exit 1) | STOP | a check failed: usually a fetched draw disagrees with the tree's file, or new draws are not consecutive | do not retry; report. For those two checks the master is unchanged and the grab may have been kept; a check after the new master was put in place may leave it replaced |
| `[MASTER] STOP: ... the searches ... did not return draw N ..., the last accepted draw`, `... did not return K accepted draw(s) dated in that range`, `... did not return draw(s) ..., which the weekly rule dates before ...` (updater exit 2) | STOP | what the website returned does not cover what it must: the tree's last accepted draw, an accepted draw in the days asked for, or the newest draw due before today. No accepted file was changed; what was fetched is kept in `source_data\grabs` | run again later (a draw may not be published yet); if it happens again, report it with the message |
| `[MASTER] STOP: ... a first fill must begin at draw N ...` (updater exit 2) | STOP | a tree with no results was being filled and the website did not return the game's first draw: it may no longer show the whole history. Nothing was accepted | report it. A new tree can instead be given the results by `Copy_From_PROD.bat` (section 6) or `Restore.bat` |
| `[MASTER] REFUSED: ... this tree holds no results file and no ledger, but it has held this game before (found: ...)` (updater exit 3) | REFUSED | the results file and its ledger are gone but something of the game is still in the tree. The updater does not rebuild a lost history. Nothing was fetched or changed | "When the results updater says the results files do not agree", below |
| `[MASTER] VERIFY FAIL: ... is there but ... is not`, `... does not end with a complete line`, `... its last line ...`, `... does not match the last ledger entry`, `... disagrees with its ledger counts`, `... appeared while the first fill was being made` (updater exit 1) | STOP | the results file and its ledger are not a pair that agrees: usually an update or a first fill was interrupted. **Read which of two things the message says.** `Nothing was fetched or changed`: the check was made before the fetch, and the tree is as it was. `This run has just written to these files and is reading them back`, or `appeared while the first fill was being made`: this run had already fetched (its grab is kept in `source_data\grabs`) and had written a results file or a ledger line, which did not read back as a whole pair; the files are left as they are. In neither case is anything repaired, rolled back or deleted for you, and a game that the same run had already finished stands | the same section, below. Do not delete anything first |
| `<GAME>: STOPPED: ...<GAME>_results_master_ledger.csv: ... So <GAME>_results_master.csv is not taken as the accepted results, and nothing is repaired for you ...` (`Run_Research`, exit 1; the same words after `REFUSED` from `Run_Reports` and `Copy_From_PROD.bat`) | STOP | the same check of the pair, made by everything that reads the accepted results: the ledger's last line is not a whole line naming the results file (it was cut short by an interrupted update, or a file was changed). It is one piece of code, the updater's too, so a job with `--no-update` stops that game as the updater would. Nothing of that game is computed, changed or removed; the other game is worked | the same section, below. Do not delete anything first |
| `[MASTER] VERIFY FAIL: ... is a symbolic link or a junction`, `... cannot be examined`, `... cannot be listed`, `... has a second name (a hard link)`, `... is a file where a folder ...` (updater exit 1) | STOP | something in the tree is not an ordinary file or folder of the tree, or cannot be read. The updater never takes that for "nothing there". Nothing was fetched or changed | find out how it came about (a drive not ready, permissions, a tool that made a link); report it if unsure |
| `[MASTER] WARNING: <GAME>: ...part-<number> was left by an interrupted update ...` | warning | an earlier update stopped before it replaced the results file. The accepted results are whole (they were just verified) and the update goes on. The warning repeats on every run until the file is gone | look at the file if you wish, then delete it yourself; the updater never deletes it |
| `[MASTER] VERIFY FAIL: ...part-<number> is already there ...` (updater exit 1) | STOP, harmless | the same leftover happens to carry the process number this run needs, so the run would not write over it. The results file is unchanged | delete that leftover yourself and run again |
| `[MASTER] REFUSED: ... the last accepted draw, N, is dated ..., which is after this PC's date ...` (updater exit 3) | REFUSED | the tree's newest draw is dated in the future by this PC's clock. Nothing was fetched or changed | check the PC's date yourself (nothing in this system ever changes it); report it if the date is right |
| `RESULTS UPDATER - END - it did not finish (exit code N) ... Do not assume the results files are unchanged ...` | information | the last line of `Run_Results_Updater.bat` after any failure. A failure before anything was accepted changes nothing; one after the new results file was put in place can leave it without its ledger line | read the `[MASTER]` line above it; the next run checks each results file against its ledger before anything else and says what it finds |
| `REFUSED: ...GAME_DEFINITIONS.json: ...` (`Run_Research`, `Run_Reports`, `Run_Results_Updater`; exit 2) | REFUSED | the master file of game definitions is missing or faulty; the message names the place in it. Nothing was started. `Backup.bat` still works | the file is installed software and is never edited in a tree: make a backup if you wish, then install again from DEV (`Install.bat`); in DEV, restore the file from Git |
| `[MASTER] FILE ERROR: ... (is a file open in another program?)` | recoverable, but check first | a results file could not be written. It may have happened after the master was replaced and before its ledger line was added | do not simply retry: read the message, look at the master, its ledger and the saved copy in `source_data\backups`, and if they do not agree, report it before anything else runs. The other game's update, if done, stands |
| `[MASTER] REFUSED: ...` (any other; updater exit 3) | REFUSED | a wrong option, or the tree is not right | read it; correct the command |
| `<GAME>: <method>: its forecast for draw N failed and no line was written` | warning | one method failed; the rest went on | report; it tries again next job |
| `THE BACKUP AFTER THIS JOB WAS NOT MADE (...)` | recoverable | results stand; no backup | fix the cause; `Backup.bat` |
| `REFUSED: a process of this tree is running: ...TREE.lock exists` | REFUSED | another command holds the lock, or one was killed and left it | wait. Only if you are sure nothing of that tree is running, and it is not a lock kept by an exit code 5 that said to ask first (section 8, "Worker processes"), delete `records\TREE.lock` by hand; if in doubt, ask first |
| `REFUSED: ...` (any other, exit 2) | REFUSED | the folder is not the tree its settings say, a settings file is wrong, the tree's Python is missing, a link instead of a folder, or a command was typed wrongly | read it; it says what to put right; nothing was changed |
| `... is still working and its lock is kept. Waiting for it to end by itself...` | information | you pressed Ctrl+C during an install or copy; the destination's job carries on | wait for it; on Windows Ctrl+C may also reach that job, which then stops by itself, and the command keeps the lock until it has ended |
| `A STOP is a STOP: at least one game did not finish; nothing retries by itself.` | STOP | a game could not be worked | read the warnings above |
| `THE JOB STOPPED: its worker processes failed: ...` (exit 3) | STOP | a worker process died, could not start, or sent an answer that failed the checks; nothing more was handed out; what was written stands; no backup | run the same command again; if it recurs, report it with the words after `failed:` |
| `REPORTS - END - ... THE RUN STOPPED: its worker processes failed: ...` (`Run_Reports`, exit 3) | STOP | the same for `Run_Reports`; the draws being made stay pending | run it again; if it recurs, report it |
| `... - END - stopped by the owner (Ctrl+C) ...` (exit 4) | information | you pressed Ctrl+C; the command's ordinary ending: the workers have ended and the lock is released | run the same command again to continue; if the end was not clear, section 8, "Worker processes" |
| `... THE TREE'S LOCK IS KEPT ...` (exit 5) | STOP | a worker process could not be proved to have ended | section 8, "Worker processes": if the words name a handle that names another process, or you are in any doubt, do not remove the lock: ask first; otherwise check Task Manager and only then delete `records\TREE.lock` by hand |
| `<GAME>: ... calculation time, ... summed where they ran (not the job's elapsed time): ...` | information | the time of one phase on the worker processes | nothing; note it if you are measuring |
| `THE TREE WAS NOT CREATED (...)` | STOP | `Create_Tree` failed part way; normally the folder holds no settings file and is not a tree | follow section 5: delete the folder only after the checks it lists; if in doubt keep it and report |
| a message in capitals from `Install`, `Retire`, `Copy_From_PROD` or `Restore` (exit 2) | STOP | the command failed, perhaps part way, leaving old and new files mixed | it says what state the tree is in and what to do; the backup it made first is named (section 3, "How an install can end") |
| `<GAME>: the second OV-1 series stops early: ...` | warning | a method that counts lacks a forecast or score; the series stops there | usually the next job resolves it; report it if it stays |
| `WARNING: <GAME>: THE REPORTS WERE NOT MADE (...)` (in a job) | recoverable | some or all of that game's reports were not made; the science stands (section 1) | put the cause right, then `Run_Reports.bat` |
| `REPORTS - END - ... every report asked for is made and current.` (`Run_Reports`, exit 0) | done | everything asked for is made | nothing |
| `<GAME>: INCOMPLETE: ... not made: ...` (`Run_Reports`, exit 1) | recoverable | everything else was made; each output named was not, and is tried again at the next run | put right what it names; run `Run_Reports.bat` again; if it fails again, report it |
| `... could not be replaced (...). Is it open in Excel? ...` (or `could not be removed`) | recoverable | Windows refused to replace or delete a file, perhaps because Excel holds it open (a workbook, or Excel's own hidden `~$` file; the words name a possible cause, not proof), so it was left as it was; a tracked workbook is marked `NOT CURRENT` in `made_times.csv` | close Excel; run the same command again; never delete a `~$` file by hand |
| `<GAME>: REFUSED: ... Its existing reports cannot be certified current; nothing was written for <GAME>.` | REFUSED | `REPORT_SETTINGS.ini` is wrong, a `DRAW` is not a scored draw, the tree's accepted results cannot be read, or the tree has no record of what its science was made from (it has never run `Run_Research.bat`) | read it; it says what to put right. A cause of one game's alone leaves the other game's reports made |
| `<GAME>: THE REPORTS WERE NOT MADE (...)` (`Run_Reports`, exit 1) | recoverable | a fault in the reporting part itself; its traceback follows | report it with the traceback |
| `<GAME>: reports held are stale: ...` | information | `Run_Reports` found reports made from something that has since changed, and says what; it makes them again | nothing; it takes about as long as `ALL`, about 4 minutes (section 2) |
| `<GAME>: switched off in ...REPORT_SETTINGS.ini: ...` | information | which formats are off, and which complete format is still written | nothing, if that is what you meant |
| `REFUSED: "..." is not something the reports can be asked for ...`, `REFUSED: DRAW needs one game ...`, `REFUSED: --workbooks goes with ALL only ...` | REFUSED | `Run_Reports` was typed wrongly (Appendix B); nothing was written | correct the command |

**Exit codes** (shown by `echo %ERRORLEVEL%` straight after a command):

| Command | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| `Run_Research.bat` | finished | finished not cleanly, or a game stopped | refused | its worker processes failed | stopped by the owner (Ctrl+C) | a worker not proved ended: the lock is kept |
| `Run_Reports.bat` | every report asked for is made and current | incomplete: some output asked for was not made or is not current, or one game was refused while the other was worked | refused: nothing was written | its worker processes failed | stopped by the owner (Ctrl+C) | a worker not proved ended: the lock is kept |
| `Run_Results_Updater.bat` | done (or nothing new) | a check failed | STOP | refused | - | - |
| `compare_science_with_backup.py` (DEV) | SAME | DIFFERENT | not compared | - | - | - |
| DEV's commands | done | done, but the destination's job did not finish cleanly (`Make_Installable`: not everything flagged; `Who_Uses`: no method uses that helper, not a failure) | refused, or failed part way | - | - | - |

### When the results updater says the results files do not agree

A game's accepted results are two files that go together in `source_data`: `<GAME>_results_master.csv` and
`<GAME>_results_master_ledger.csv`, whose last line names the results file by its SHA-256. The updater checks the
pair before it fetches anything. When they are not a pair that agrees it stops, names the paths, and changes
nothing: it never repairs, rolls back or deletes. **Every file is evidence until you have decided; do not delete,
rename or edit anything first.** The other game is not affected, and if its update was done earlier in the same
run it stands. The research job, the reports and the copies between trees read the results through the engine's
reader, which makes the very same check of the ledger's last line (one piece of code, used by both): a ledger
the updater refuses for its last line, none of them accepts. (The updater's other checks, of its folders, of what
it fetched and of every draw in the series, are its own.) So a ledger line cut short by an interrupted update stops
that game in a job run with `--no-update` too, and nothing is computed from the results file beside it.

1. **Make a backup now:** `Backup.bat`. It keeps `source_data` as it is, the odd files included.
2. **Read the message and look in `source_data`.** What you find says what most likely happened:

| What is there | What happened, most likely |
|---|---|
| the results file and its ledger, the message `does not match the last ledger entry`, and a recent `<GAME>_master_draws_...` in `source_data\backups` | an update put the new results file in place and stopped before it added the ledger's line. The file as it was is that saved copy |
| the results file but no ledger, in a tree that was being filled for the first time | a first fill stopped between the two files, or part way through the first |
| a ledger whose `last line` is at fault, or that `does not end with a complete line` | the ledger's last line was cut short while it was being written, or the file was edited |
| a ledger but no results file | the results file was lost or moved |
| neither file, and the message `it has held this game before (found: ...)` | the results files were lost, moved or never copied in, while something of the game's research is still in the tree |

3. **Put the tree right by one of the ordinary ways,** each of which keeps a backup first and checks what it
   puts in place:
   - **PROD:** `Restore.bat PROD <backup>` with the newest backup made after a job that finished (section 7);
     then its job fetches again whatever is newer and checks it.
   - **QA or DEV:** `Copy_From_PROD.bat data QA` or `Copy_From_PROD.bat data DEV` (section 6), which makes that
     tree's results and research PROD's.
   - **A tree that was being filled for the first time, and has never had results of this game:** move the
     results file that was left (and a ledger cut short, if there is one) out of the tree into a folder of your
     own, keep them, and run again; the fill starts afresh.
   - **To start a game afresh on purpose in a tree that has held it: ask Claude first.** Moving files out of the
     tree is not a clean restart, for two reasons. The message names only the first thing of each kind that it
     found; more saved copies and leftovers may be there. And each method's `IN_PLACE_SINCE` flag lies beside the
     method's software, not under `results\research`, so moving the research does **not** reset it: the second
     OV-1 series would go on counting each method from the draw at which it was first used in this tree, not
     from the new start. Never edit or delete those flags by hand.
4. **If what you find is none of these, or two of them at once, or you are not sure which, ask Claude first,**
   with the message and a listing of `source_data`. Nothing is lost by waiting: the tree's backups in
   `T:\a_p_r_i_r_backups` are not touched by any of this.

A file named `<GAME>_results_master.csv.part-<number>` is something else: an update stopped before it replaced the
results file, the accepted pair is whole, and the updater only warns (the table above). Delete it when you have
looked at it.

**A stated limit of that guard (the owner's decision of 8 December 2026, decision log entry 845).** The updater
refuses to fill a game afresh while anything in the tree shows that the tree has held it. One thing can remove the
last such sign before the updater looks. When the engine has changed, when `--rebuild-all` is given, or when
nothing says which engine made the stored results, the job deletes the methods' lists and the OV-1 files of
**both** games before it fetches (`--game` does not narrow this: the game not worked loses them too). If a game's
results file, its ledger, the updater's saved copies and leftovers, and everything else of that game's research
(its science identity and its reports included) were already gone, those lists and folders were the last sign.
The updater then finds none, in that job or a later one, and makes a first fill, which it announces as
`FIRST FILL`. The owner accepts this, and the calculation again that follows. What it means:

- the figures are the same as before, given the same official draws, methods, settings and each method's
  establishment and retirement draws (the `IN_PLACE_SINCE` and `I_AM_RETIRED` flags lie beside the methods'
  software and stay as they are);
- it cannot be shown that the new results file is equal to the one that was lost, and the times at which the
  deleted lists were first made are not made again: a forecast for a draw already drawn is marked as made after
  its result;
- no known accepted draw is ever replaced silently: where a results file and its ledger are there, they are
  checked before anything else;
- the job's line `REBUILD: everything, in both games ...` and the updater's `FIRST FILL` lines show what was
  done.

### How to manually remove a lock

A tree's lock is the one file `records\TREE.lock` in that tree. While it is there, every command that takes the lock
refuses in that tree (`REFUSED: a process of this tree is running: ...TREE.lock exists`); a few take none (DEV's
`Who_Uses.bat`, which only reads, and the environment scripts, section 0). A command that ends normally removes its
own lock; one that was killed, or ended by a forced shutdown, leaves it. No program removes another's lock: only
you, by hand, and only a lock you have identified as stale after the checks below. **A lock held by a command, or
by a job it started, must never be removed while that command or job, or any worker of it, still runs** (decision
log entry 759).

1. **Ask Claude first, and remove nothing,** whenever anything points to a process that could not be identified or
   proved to have ended: the words `THE TREE'S LOCK IS KEPT`, a worker's handle naming another process, a window
   that has not returned to the prompt, a lock file that cannot be read or looks incomplete, start lines missing or
   incomplete (so that you cannot name every process of the run), or any doubt. This holds whatever the exit code
   (an `Install.bat` or `Copy_From_PROD.bat` whose destination job kept its lock ends with 1, not 5) and whether or
   not the lock file holds a `KEPT:` line: that line says the lock was kept on purpose, but its absence proves
   nothing (writing it can fail).
2. **Read the lock file:** go to the tree's folder and check where you are, then `type records\TREE.lock`:

       cd /d T:\a_p_r_i_r_QA
       cd
       type records\TREE.lock

   (the QA tree as an example; use the tree whose lock it is; `cd` must print that folder). Its first line says what
   took it, when, and the process number of the command that took it, for example `research job; started
   2026-12-07 18:59; process 18684; key ...`. For a job started by `Install.bat` or `Copy_From_PROD.bat` that number
   is DEV's command, not the job's.
3. **Check that every process of that run has ended.** From the run's own lines take the job's process number (the
   `WORKERS:` line, `job process <number>`) and the worker numbers (the `APPLIED:` line, `processes ...`), with the
   lock file's number. In Task Manager's Details view, with the Command line column shown, none of those numbers may
   be there, and no `python.exe` whose command line names that tree's folder (a worker's command line need not name
   the tree, so the numbers are what count). An empty or missing `APPLIED:` list is not a proof: with any number you
   cannot account for, ask first. If one is still there, wait; never end a process to make this check pass (the one
   exception is the owner-only overheating rule in section 8, "Worker processes").
4. **The trees a command of DEV locks:** `Install.bat` DEV's and the destination's; `Copy_From_PROD.bat` DEV's,
   PROD's and the destination's (one tree counted once); `Retire.bat` DEV's and every existing QA and PROD tree's,
   whether or not it holds that method; `Restore.bat` DEV's and the destination's, if it is a tree. After one of
   them was killed, check each of those trees by steps 1 to 3. **After an interrupted `Restore.bat`**, the
   destination may lie under its own name, under `..._being_restored_<time>` or under `..._set_aside_<time>`, each
   possibly with a lock: remove nothing and ask Claude first.
5. **Delete only that one identified file,** from the tree's folder checked as in step 2 (no wildcard, nothing else
   in `records\`, never the folder), then check:

       del records\TREE.lock
       if exist records\TREE.lock (echo LOCK PRESENT) else (echo NO LOCK)

6. **What to run next depends on the command that left the lock.** For `Run_Research.bat`, `Run_Reports.bat`,
   `Run_Results_Updater.bat` or `Backup.bat`: once the cause is put right, run the same command again (a research
   job carries on from what was stored; a game it had not finished is filled again). For a command of DEV
   (`Install.bat`, `Copy_From_PROD.bat`, `Retire.bat`, `Restore.bat`, `Create_Tree.bat`): follow the words it
   printed (for example `The software is installed, but the QA tree's job did not finish cleanly ... run
   Run_Research.bat --no-update in T:\a_p_r_i_r_QA`, or `THE INSTALL DID NOT FINISH ... run Install.bat QA again ...
   Or put the tree back as it was: Restore.bat ...`), keep every backup it made, and if its words are missing or
   unclear, ask Claude first before running anything again or restoring.

---

## 10. Standards

- **File form:** every text file of the living system is UTF-8 without a byte-order mark and ends its lines CRLF,
  the `.jsonl` lists included; text that is ASCII by definition (the lists' records, the results files) stays
  ASCII. Reports, settings, a retirement's reason and a tree's path may hold any language. A reader refuses a file
  that is not UTF-8, begins with a byte-order mark or holds a NUL, naming the file and the byte. Git converts
  nothing (`.gitattributes`: `* -text`). See `doc\FILE_FORM_STANDARD_v0_2.md` and its UTF-8 amendment
  `doc\FILE_FORM_STANDARD_Amendment_UTF8_v0_3.md` (RAT-142). DEV's checker: `deploy\file_form.py`. The commands'
  own output is UTF-8 with CRLF, as is what `>` and `2>` in a command window catch of it; a character that cannot
  be written (a broken name from Windows) shows as a visible escape such as `\udcff`. The project changes no
  code page or other setting of the PC; what the console, CMD, PowerShell or another program does to that output
  is outside what is promised. The launchers and the environment scripts print only fixed ASCII messages, naming
  files beside themselves; Python prints the real paths. **One exception (the owner, RAT-148):** the results
  updater keeps its own way of reading and writing its files. Since RAT-157 it refuses a ledger that holds a byte
  outside ASCII, does not end with a whole line, or whose last line is not whole and valid; it still does not
  look for a NUL. The guard for that is the system's reader, through which every research job and every
  `Run_Reports.bat` read the results file and its ledger, and which refuses a NUL or any byte outside ASCII
  anywhere in either, naming the file and the byte; nothing made from the results can pass it.
  **Opening the files.** Notepad++ and Windows Notepad read them as UTF-8 (a file of plain ASCII may show "ANSI" in
  Notepad++'s status bar: it reads the same). If a character ever shows as `Ã©` instead of `é`, choose Encoding,
  UTF-8 to read it right; when saving by hand, keep "UTF-8", never "UTF-8-BOM" (a file that begins with a
  byte-order mark is refused, by name). **Excel and a `.csv`:** opened by a double-click, Excel reads a CSV as the
  old Windows encoding, so a character outside ASCII would show wrongly in Excel alone; the file is right. Today
  every CSV the system writes is ASCII, so nothing shows; if one ever holds such a character, open it with Data,
  From Text/CSV, File Origin "65001: Unicode (UTF-8)". The workbooks (`.xlsx`) are not affected.
- **Coding practices:** `doc\CODING_PRACTICES_v0_1.md`, binding on all code. Every code commit says "coding
  practices met" or lists the exceptions.
- **The science that never changes:** method-facing N-1 (a method sees only the draws before its target), games
  never pooled, TOP and WORST from one ranking. See the scientific sections of
  `doc\Predictive_Randomness_System_Specification_v0_6.md`.
- **The records:** `exchange\DECISIONS\DECISION_LOG.md` holds every decision.

---

## Appendix A. The system at a glance

**A tree's folders.**

| Folder or file | What it holds | In Git (DEV) |
|---|---|---|
| `ENVIRONMENT.ini` | the settings: this tree's role, and each tree's folder and backup folder | no |
| `*.bat` at the root | the launchers (Appendix B) | yes |
| `OPERATIONS_MANUAL.md` | this manual: the edition last installed in this tree | yes (the master) |
| `REPORT_SETTINGS.example.ini` | the report settings, each explained, with their defaults | yes |
| `REPORT_SETTINGS.ini` | this tree's own report settings, if you made one (section 2) | no |
| `src\research\` | the engine: reading results, the permitted view, forecasting, scoring, OV-1, the job | yes |
| `src\reporting\` | the reporting part: the ranking reports, the workbooks, the next-draw and OV-1 print-outs | yes |
| `src\updater\` | the results updater | yes |
| `src\methods\_common\GAME_DEFINITIONS.json` | the master file of the two games' fixed definitions (below) | yes |
| `src\methods\` | the 64 methods in 24 families (57 in 21 before E_12, E_28 and E_31; 53 in 19 before E_46 and E_48; 51 in 18 before E_57; 45 in 15 before E_22, E_41 and E_61; 42 in 13 before E_58 and E_59), `_shared\` helpers, `_common\` (the methods' shared code) | yes |
| `src\I_AM_INSTALLABLE` | the infrastructure's flag | yes |
| `source_data\` | the accepted results: `<GAME>_results_master.csv`, its ledger, `grabs\`, `backups\` | no |
| `results\research\<GAME>\` | each method's `forecasts.jsonl` and `scores.jsonl` (under `variants\`), the OV-1 series, `reports\` | no |
| `results\research\INFRASTRUCTURE` | the engine fingerprint the results were made with | no |
| `records\` | `TREE.lock` while a command runs; `JOB_LOG.jsonl`, one line per job | no |
| `.venv\` | the tree's Python environment | no |
| `deploy\`, `tests\` | DEV only: DEV's commands and the test suite | yes |

**The fingerprints.** A fingerprint is a SHA-256 over a set of files.
- **The engine's** covers every file under `src\` outside the methods, the updater and the reporting part. A
  difference from `results\research\INFRASTRUCTURE` makes everything again.
- **The reporting part's** covers `src\reporting\`. It makes no forecast or score again; a difference from what a
  game's reports were made with makes those reports again (section 2).
- **A method's** covers its own files and the helpers its `VARIANT.json` names. A difference from the first line
  of its stored lists makes that method again.
- **The updater's** and **the root files'** (the launchers, the environment scripts and this manual) decide only
  what may be installed. They make nothing again. So an edit of this manual needs `Make_Installable.bat INFRA`
  and an install to reach QA and PROD; the install still runs the destination's ordinary job, which finds
  nothing to make again. A purely editorial edit can wait for the next ordinary install.

**The master file of game definitions.** `src\methods\_common\GAME_DEFINITIONS.json` holds what is fixed about
each game since its present rules began: its first draw and that draw's date, the highest number of each barrel,
the names of its profile, and the two names the official website uses for the game in the address of its results
search (`page_name` and `game_filter_code`). The engine, the reporting part, every method and the updater read
it through one reader (`game_profiles.py` beside it), once, when a program starts; there is no second copy and no
default. **It is not a setting.** It is the same in every tree, is part of the engine's fingerprint, and is never
edited in a tree. Changing a value in it (for example if the website renames a game's page) is done in DEV, is
reviewed, and reaches a tree by `Install.bat`; like any engine change it makes every tree calculate everything
again once, and marks the forecasts on file for draws already drawn as made after their results. The shape of a
game (which barrels, seven main numbers, three supplementary numbers for Oz Lotto) is not in the file's gift: the
results files and the checks are built on it, and a file that says otherwise is refused. A change to a game's
numbers would be a new era of that game: a decision of its own, and new code.

**The job, in order:** take the lock; check the tree is the tree its settings say; fetch with the updater (unless
`--no-update`); find what is out of date and make that again; forecast every draw that has no forecast, the next
draw included; score every forecast whose result is on file; make both OV-1 series; make the reports (`LAST`,
section 2); add a line to `JOB_LOG.jsonl`; make a backup; release the lock.

---

## Appendix B. Command reference

Syntax: `[ ]` optional, `{ a | b }` choose one, `...` may repeat. Every command works on the tree its file lies in,
and first checks that the tree is the one its settings say. Run each from that tree's folder.

### Run_Research.bat (every tree)

    Run_Research.bat [--game {POWERBALL | OZLOTTO | BOTH}] [--no-update] [--rebuild family/variant ...] [--rebuild-all]

Fetches new results, makes again what is out of date, forecasts and scores, makes both OV-1 series and the
reports (`LAST`, as `Run_Reports.bat` makes them), logs the job and makes a backup (Appendix A).

| Option | What it does | Where it applies |
|---|---|---|
| `--game` | works one game only; default `BOTH` | every tree |
| `--no-update` | leaves the updater out: works on the results the tree already holds | every tree; used by `Install`, `Copy_From_PROD` and `Restore` for the destination's job |
| `--rebuild family/variant ...` | deletes those methods' results and makes them again | every tree |
| `--rebuild-all` | deletes every stored result **of both games**, and makes again those of the games this job works (about 15 minutes for both at 10 workers) | every tree |

**`--game` with `--rebuild-all`:** `Run_Research.bat --game POWERBALL --rebuild-all --no-update` deletes the stored
results of both games but fills only Powerball; Oz Lotto is filled by the next job that works it. The same happens
after an engine change. Accepted results (`source_data`) are never deleted. For a whole rebuild, normally work both
games.

`--under-lock <key>` also exists: DEV's commands use it to run another tree's job under the lock they hold. Never
type it.

### Run_Results_Updater.bat (every tree; only the owner runs it)

    Run_Results_Updater.bat [--games {POWERBALL | OZLOTTO | POWERBALL,OZLOTTO}] [--months-back n]
                            [--browser {chrome | firefox}] [--pause seconds]

Fetches official results from `www.lotterywest.wa.gov.au` and nowhere else: ordinarily this month and the five
before; from the tree's last accepted draw if that is older, however old; from each game's first draw if the tree
holds no results and shows no sign of having held any (section 1). It requires every draw the tree already holds
to agree, and appends the new draws to this tree's `source_data`. It keeps what it fetched in `source_data\grabs`
and, when it replaces a results file, the file as it was in `source_data\backups`, and adds a line to the game's
ledger. Each game's result is printed when that game is done. It never deletes, repairs or rolls back anything
(section 9).

| Option | What it does | Default |
|---|---|---|
| `--games` | which games | both |
| `--months-back n` | the least number of months before this one to fetch and check, 0 to 60. It asks for more overlap with what the tree holds; it is never needed to catch up and never limits one | 5 |
| `--browser` | which installed browser it drives, headless | `chrome` |
| `--pause seconds` | the least time between two pages; may only lengthen it | 2 |

### Run_Reports.bat (every tree)

    Run_Reports.bat [{LAST | DRAW n | ALL [--workbooks]}] [--game {POWERBALL | OZLOTTO | BOTH}]

Makes the reports from what the tree has stored, without a research job: it computes no forecast, no score and no
OV-1 line, and fetches nothing. It takes the tree's lock. Section 2 says what the reports are.

| Argument | What it makes | Notes |
|---|---|---|
| `LAST` (the default) | the ranking reports of every draw scored since they were last brought up to date, and always of the latest draw | what every research job does |
| `DRAW n` | the ranking reports of draw `n`, and keeps them; its workbook too if the workbook format is on (if it is off, the run says so and the request is kept) | needs one game: `--game POWERBALL` or `--game OZLOTTO`; `n` must be a scored draw |
| `ALL` | the ranking reports of every scored draw; from then on they are all kept current | the workbook only for the latest draw and the draws asked for |
| `ALL --workbooks` | the same, with a workbook for every scored draw | `--workbooks` goes with `ALL` only |
| `--game` | one game, or both; default `BOTH` | the games are worked one after the other, never pooled |

Every run also makes again whatever reports are stale or missing, the next-draw and OV-1 print-outs and the
README, and removes ranking files the settings no longer ask for. `REPORT_SETTINGS.ini` chooses the formats and
the text reports (section 2). It starts its own worker processes once it holds the lock (section 8, "Worker
processes"); a run of one draw makes it in its own process. Ends `REPORTS - END - ... every report asked for is
made and current.` when all is done; exit codes: section 9.

### Backup.bat (every tree)

    Backup.bat

Makes a backup of this tree now, named `<ROLE>_<date>_<time>_on_demand.zip`, in its backup folder. No options.

### Make_Installable.bat (DEV only)

    Make_Installable.bat {family/variant ... | ALL} [INFRA]
    Make_Installable.bat INFRA

Writes the flag `I_AM_INSTALLABLE` with the current fingerprint.

| Argument | What it flags |
|---|---|
| `family/variant ...` | those methods |
| `ALL` | every method |
| `INFRA` | the infrastructure (the engine's, the updater's, the reporting part's and the launchers' fingerprints) in `src\` |

Prints `flagged:` or `already flagged, unchanged:` for each, or `NOT FLAGGED:` with the reason. Exit 1 if
anything named was not flagged.

### Who_Uses.bat (DEV only)

    Who_Uses.bat helper_file

Lists every method that uses a helper file, for example `Who_Uses.bat _shared\recurrence_gaps_v1.py`. Changes
nothing and takes no lock. Exit 0 if some method uses it; exit 1 if none does (not a failure).

### Create_Tree.bat (DEV only)

    Create_Tree.bat {QA | PROD}

Makes a new QA or PROD tree in its folder, which must be absent or empty: DEV's flagged infrastructure, every
flagged method that is not retired, and DEV's accepted results; the settings file last. Then build its `.venv` and
run its first job (section 5).

### Install.bat (DEV only)

    Install.bat {QA | PROD} [--show]

Replaces the destination's infrastructure if it is flagged and differs, and replaces or adds every flagged method
that differs or is missing; backs the destination up first; then runs the destination's own job (`--no-update`)
and waits for it.

| Option | What it does |
|---|---|
| `--show` | prints what would be done; changes nothing; takes the locks |

If nothing is flagged and different it prints `Nothing to install` and makes no backup and runs no job. How else it
can end, and what to do: section 3.

Left alone, and named: a part whose flag is missing or out of date; a helper shared by several methods unless
every method of the destination that uses it is flagged too; a method only the destination has. A retired method
is never added. None of the three small files is copied.

### Retire.bat (DEV only)

    Retire.bat family/variant reason in a few words

Backs up every tree that has the method, then writes `I_AM_RETIRED` beside it in each, from that tree's own next
draw. Runs no job. To undo: delete the file.

### Copy_From_PROD.bat (DEV only)

    Copy_From_PROD.bat {software | data | both} QA
    Copy_From_PROD.bat data DEV

| Argument | What is replaced |
|---|---|
| `software` | QA's engine, updater, reporting part, launchers, this manual and methods, with PROD's `I_AM_RETIRED` and `IN_PLACE_SINCE` |
| `data` | the destination's `source_data` and `results\research` |
| `both` | both, with one backup and one job |
| `QA` / `DEV` | the destination; `software` and `both` only to QA |

For `data` and `both` it checks PROD's results first. It backs the destination up, copies, then runs the
destination's job (`--no-update`). Writes only its lock file in PROD. How it can end: section 3, after the install
table.

### Restore.bat (DEV only)

    Restore.bat {QA | PROD} backup_file.zip

Puts QA or PROD back from one of its own backups (a name in its backup folder, or a full path). The tree as it was
is renamed aside, never deleted. Then rebuild its `.venv` and run its job (section 7).

### The environment scripts (every tree)

    create_venv.bat
    install_upgrade_dependencies_into_venv.bat [{INSTALL_UPGRADE | INSTALL | UPGRADE | VERIFY}]

| Script or mode | What it does |
|---|---|
| `create_venv.bat` | makes this tree's `.venv`; never overwrites one; refuses while another environment is active |
| `INSTALL_UPGRADE` (default), `INSTALL`, `UPGRADE` | the same operation: upgrades pip, then installs or upgrades all 39 packages |
| `VERIFY` | installs and upgrades nothing; reports what is installed (it may write the package-version snapshot) |

`activate_venv.bat` and `deactivate_venv.bat` exist for working by hand; no command needs them.

### compare_science_with_backup.py (DEV only)

    .venv\Scripts\python.exe -I -B deploy\compare_science_with_backup.py backup_file.zip

Compares DEV's methods (the roster, and each one's establishment and retirement files) and every forecast, score
and OV-1 line of DEV with those in one of DEV's own backups (a name in DEV's backup folder, or a full path), and
names everything missing, unexpected or changed. Reads only: writes nothing and takes no lock; refuses while a
command is running. The five allowed differences and what to do with each result: section 3. Exit 0 SAME, 1
DIFFERENT, 2 not compared.

### method_template\diagnose.py (DEV only)

    .venv\Scripts\python.exe -I -B method_template\diagnose.py template
    .venv\Scripts\python.exe -I -B method_template\diagnose.py <family>/<variant>

`template` proves the method template (13 cases, both games, the real engine on invented draws); a
`<family>/<variant>` of DEV's `src\methods` gets the interface check (section 4). Reads only; works in a temporary
folder it removes. Exit 0 PASS, 1 FAILED, 2 REFUSED (a name that is not a variant folder).

### The test suite (DEV only)

    set PYTHONPATH=src;src\methods;tests
    .venv\Scripts\python.exe -B -m unittest discover -s tests -p "test_research_*.py"

All on invented draws; no test lets the real updater run.

---

## Appendix C. Methods list

**Implemented: 64 variants in 24 families** in DEV from 3 December 2026 (E_12, E_28 and E_31 added, RAT-132 to RAT-134,
and E_46 and E_48 earlier that day, RAT-130 and RAT-131; E_57, RAT-124, E_22, E_41 and E_61, RAT-121 to RAT-123, and
E_58 and E_59, RAT-117, on 2 December; E_45 on 1 December, RAT-113). The first 53 are installed in all three trees (2
December 2026); QA and PROD hold 53 until the later ones are installed there. "Needs" is the number of earlier draws a
variant needs before it forecasts (the same for both games). All but E_31 use the draws as unordered sets; **E_31 reads
the main numbers in the order drawn** (the reader's drawn-order view, on the owner's standing assumption that the
published sequence is the drawn order, R2 I-09). The lines are short reminders; each family's design note in `doc\`
defines it exactly.

| Variant | What it does | Needs |
|---|---|---|
| **E_1 Historical Appearance Frequency** | | |
| `E_001/FULL_HISTORY_RAW_COUNTS_V1` | ranks numbers by how often each has been drawn in all earlier draws | 1 |
| **E_2 Expected Recurrence-Interval Alignment** | ranks numbers by how close the gap since each was last drawn is to its usual gap | |
| `E_002/RECUR_MEAN_ALL_V1` | usual gap = the mean of all its earlier gaps | 104 |
| `E_002/RECUR_MEDIAN_ALL_V1` | usual gap = the median of all its earlier gaps | 104 |
| `E_002/RECUR_MEAN_LAST8_V1` | usual gap = the mean of its last 8 gaps | 104 |
| **E_3 Occurrence-Curve Endpoint Forecast** | fits a curve to each number's recent occurrences and scores its value at the target draw | |
| `E_003/POLY_LS_W52_D2_V1` | least-squares fit, last 52 draws, degree 2 | 52 |
| `E_003/POLY_LS_W52_D3_V1` | least-squares fit, last 52 draws, degree 3 | 52 |
| `E_003/POLY_LS_W104_D3_V1` | least-squares fit, last 104 draws, degree 3 | 104 |
| `E_003/POLY_INTERP_W52_D4_H4_V1` | interpolation through five smoothed points of the last 52 draws, degree 4 | 52 |
| `E_003/POLY_MINIMAX_W52_D2_H4_V1` | minimax fit to the smoothed last 52 draws, degree 2 | 52 |
| `E_003/POLY_MINIMAX_W52_D3_H4_V1` | minimax fit to the smoothed last 52 draws, degree 3 | 52 |
| **E_4 Occurrence-Curve Gradient Forecast** | the same six fits as E_3, scored by the curve's slope at the target draw | |
| `E_004/POLY_LS_W52_D2_V1` | as E_3's, slope | 52 |
| `E_004/POLY_LS_W52_D3_V1` | as E_3's, slope | 52 |
| `E_004/POLY_LS_W104_D3_V1` | as E_3's, slope | 104 |
| `E_004/POLY_INTERP_W52_D4_H4_V1` | as E_3's, slope | 52 |
| `E_004/POLY_MINIMAX_W52_D2_H4_V1` | as E_3's, slope | 52 |
| `E_004/POLY_MINIMAX_W52_D3_H4_V1` | as E_3's, slope | 52 |
| **E_6 Per-Number Fitted Distribution Models** | a Beta-Bernoulli model of each number's chance of being drawn | |
| `E_006/BETA_BERNOULLI_FULL_MEMORY_V1` | every earlier draw counts equally | 1 |
| `E_006/BETA_BERNOULLI_DECAY_74_75_V1` | older draws count less, by 74/75 per draw | 1 |
| `E_006/BETA_BERNOULLI_DECAY_149_150_V1` | older draws count less, by 149/150 per draw | 1 |
| **E_7 Bayesian Frequency Shrinkage** | each number's frequency shrunk toward the overall rate (prior strength 52) | |
| `E_007/BETA_SHRINK_W52_C52_V1` | over the last 52 draws | 52 |
| `E_007/BETA_SHRINK_W104_C52_V1` | over the last 104 draws | 104 |
| `E_007/BETA_SHRINK_FULL_C52_V1` | over all earlier draws | 1 |
| **E_8 Hierarchical Dirichlet-Multinomial Propensity** | propensities pooled across periods of fixed length | |
| `E_008/HIER_PERIODS_P13_V1` | periods of 13 draws | 26 |
| `E_008/HIER_PERIODS_P26_V1` | periods of 26 draws | 52 |
| `E_008/HIER_PERIODS_P52_V1` | periods of 52 draws | 104 |
| **E_9 Exponentially Decayed Occurrence Rates** | occurrence counts with older draws weighted down | |
| `E_009/EXP_DECAY_5_6_V1` | decay 5/6 per draw (short memory) | 1 |
| `E_009/EXP_DECAY_18_19_V1` | decay 18/19 per draw | 1 |
| `E_009/EXP_DECAY_37_38_V1` | decay 37/38 per draw (long memory) | 1 |
| **E_10 Multi-Horizon Frequency Contrasts** | a short-window frequency against a long-window one | |
| `E_010/CONTRAST_S13_L104_V1` | 13 draws against 104 | 104 |
| `E_010/CONTRAST_S26_L208_V1` | 26 draws against 208 | 208 |
| `E_010/CONTRAST_S52_FULL_V1` | 52 draws against all earlier draws | 104 |
| **E_12 Hidden Markov Propensity Regimes (the spectral form; regime-inspired, no fitted model)** | the link between which numbers were above their own rate in the latest draws and which were above it in the next draw, learnt from the earlier draws (the last W left out of the pairs it learns from, though every earlier draw counts in each number's own rate) and sharpened toward its strongest shared directions ("see-saws"); a number scores by how far the present evidence points to its side | |
| `E_012/REGIME_W1_P3_V1` | the present evidence the last draw (it also sees regimes that alternate) | 52 |
| `E_012/REGIME_W8_P3_V1` | the present evidence the last 8 draws (longer stretches) | 52 |
| **E_17 Discrete Recurrence Hazard Curves** | the chance of reappearing, by how long a number has been absent | |
| `E_017/HAZARD_BINS_C100_V1` | binned hazard over all earlier gaps (prior strength 100) | 52 |
| `E_017/HAZARD_BINS_W208_C100_V1` | binned hazard over the last 208 draws (prior strength 100) | 208 |
| `E_017/HAZARD_LOGAGE_SIGN_V1` | the sign of the hazard's trend in log absence | 52 |
| **E_18 Mixtures of Recurrence Modes** | gaps modelled as a mixture of four recurrence modes (prior 10) | |
| `E_018/MIX4_ALL_C10_V1` | all earlier completed gaps | 104 |
| `E_018/MIX4_W104_C10_V1` | gaps within the last 104 draws | 104 |
| `E_018/MIX4_W208_C10_V1` | gaps within the last 208 draws | 208 |
| **E_19 Periodic Recurrence-Hazard Peaks** | looks for a hazard that peaks on a fixed cycle | |
| `E_019/PERIODIC_T2_V1` | a cycle of 2 draws | 104 |
| `E_019/PERIODIC_T3_V1` | a cycle of 3 draws | 104 |
| `E_019/PERIODIC_T4_V1` | a cycle of 4 draws | 104 |
| **E_22 Lagged Event-Trigger Matrices** | does one number tend to follow another? Each ordered pair's rate, against the follower's own rate, shrunk where the first has been seen seldom | |
| `E_022/TRIGGER_LAG1_C52_V1` | the numbers of the latest draw as triggers (one draw back); prior strength 52 occasions | 52 |
| `E_022/TRIGGER_LAGS4_C52_V1` | as above, with the numbers of each of the latest four draws (one to four draws back), added | 52 |
| **E_28 Markov Transitions of Draw Summaries** | each draw put in one of three bands of a summary (bands from the fair law); does the band of one draw change the chances of the next draw's band? Decoded exactly to numbers (uses the numbers' values: its tickets are blocks, ends or one parity) | |
| `E_028/SUMMARY_SUM_B3_V1` | the summary the total of the numbers (low, middle or high) | 52 |
| `E_028/SUMMARY_EDGE_B3_V1` | the summary how far the numbers lie from the middle of the range | 52 |
| `E_028/SUMMARY_ODD_B3_V1` | the summary how many numbers are odd | 52 |
| **E_31 Plackett-Luce Sequential Selection (the order carried forward)** | the first method on the drawn order: does the position a ball came out in say anything about the next draw? Each exit position's rate of being drawn next, as its excess over all the classified balls together, so that a plain repeat of the last draw's balls does not by itself make the ranking (though in ORDER_PREV_V1 a repeat lifts its TOP and its WORST alike; no cause is isolated); silent on the Powerball (one ball, no order) | |
| `E_031/ORDER_PREV_V1` | the exit positions of the previous draw (the other balls score nought) | 52 |
| `E_031/ORDER_LAST_V1` | each ball's exit position at its latest appearance, however long ago | 52 |
| **E_41 Context-Tree and Compression Prediction** | every pattern of a number's own recent drawn/not-drawn history, short against long weighed by how well each has predicted (context-tree weighting, one tree a barrel pooled over its numbers) | |
| `E_041/CTW_D8_V1` | each number's last 8 draws | 52 |
| `E_041/CTW_D12_V1` | each number's last 12 draws | 52 |
| **E_45 Delay-Embedded Nearest-Analogue Forecast** | the owner's Method B: the numbers that followed the past situations most like the latest draws | |
| `E_045/ANALOG_E2_K3_V1` | a situation is the last 2 draws; the 3 nearest past situations (ties included) vote for their successors' numbers, a vote doubling for each further number shared | 52 |
| `E_045/ANALOG_E3_K4_V1` | as above, with the last 3 draws and the 4 nearest | 52 |
| **E_46 Local S-Map Nonlinear State Forecast (a restricted likeness-coordinate S-map-inspired regression)** | each number's "was in the next draw" fitted on how like the present each past situation of the last 2 draws was, and read at "exactly like now": a vote of every past situation's successor with weights corrected by the fit | |
| `E_046/SMAP_E2_GLOBAL_V1` | every past situation weighted equally | 52 |
| `E_046/SMAP_E2_LOCAL_V1` | each past situation weighted (3/2) to the power of its likeness to the present (the nearer past counts more) | 52 |
| **E_48 Cross-Mapping of Potentially Connected Processes (the internal form; cross-mapping-inspired)** | for every other number, the earlier times its own recent pattern (drawn or not, draw by draw) was as it is now; a number scores its excess rate after those times, shrunk where they were few (prior 52), added over the other numbers | |
| `E_048/XMAP_E2_C52_V1` | each number's pattern over the last 2 draws | 52 |
| `E_048/XMAP_E3_C52_V1` | each number's pattern over the last 3 draws | 52 |
| **E_57 Fixed-Size Determinantal Seven-Set Model (fermion-style; de Broglie-Bohm pilot-wave inspired)** | a law for the whole draw in which alike numbers avoid each other, restricted to one hidden attribute that the draws keep steady (rivals); the attribute estimated from the earlier draws' covariance; the Powerball barrel by frequency | |
| `E_057/DPP_BALANCE_DYNAMIC_V1` | the law tilted against the latest draw's lean on the attribute; each number scored by its exact chance under it | 104 |
| `E_057/DPP_RIVALS_STATIC_V1` | each number's place on the attribute: the two ends are groups of rivals (a test of how evenly a ticket hits, not of likelier numbers) | 104 |
| **E_58 Unconditioned Coupled Latent-Wave Field (de Broglie-Bohm pilot-wave inspired)** | one shared rhythm, each number rising and falling on it with its own timing; the rhythm and the timings both from all earlier draws | |
| `E_058/DBB_PILOT_WAVE_ALL_V1` | the timings from all earlier draws | 104 |
| **E_59 Draw-Conditioned Coupled Latent-Wave Field (de Broglie-Bohm pilot-wave inspired)** | as E_58, but each number's timing re-estimated at every draw from the latest draws only | |
| `E_059/DBB_PILOT_WAVE_W104_V1` | the timings from the latest 104 draws | 104 |
| `E_059/DBB_PILOT_WAVE_W52_V1` | the timings from the latest 52 draws | 104 |
| **E_61 Guided-Particle Circulation on the ring of the numbers (de Broglie-Bohm pilot-wave inspired)** | the numbers in their own order round a ring, the highest next to 1; a wave travelling round it, either way, favours a run of neighbours that moves on each draw (on purpose not blind to the numbers' values) | |
| `E_061/DBB_LABEL_RING_K1_V1` | one crest | 104 |
| `E_061/DBB_LABEL_RING_K3_V1` | the best of one, two or three crests | 104 |

The family designs: E_1 and E_6 in their own design notes, E_2 and E_17 to E_19 in the wave 2 design, E_3 and E_4
in the polynomial-fit design, E_7 to E_10 in the wave 1 design, E_45 in its specification
(`doc\Predictive_Randomness_E45_Method_Specification_v0_2.md`, RAT-113), E_58 and E_59 in theirs
(`doc\Predictive_Randomness_E58_E59_Method_Specification_v0_2.md`, RAT-117), E_22, E_41 and E_61 in theirs
(`doc\Predictive_Randomness_E22_`, `_E41_` and `_E61_Method_Specification_v0_2.md`, RAT-121 to RAT-123), E_57 in
its own (`doc\Predictive_Randomness_E57_Method_Specification_v0_2.md`, RAT-124), E_46 and E_48 in theirs
(`doc\Predictive_Randomness_E46_E48_Method_Specification_v0_2.md`, RAT-130 and RAT-131; its section 4 records why E_47
is not built), E_12, E_28 and E_31 in theirs (`doc\Predictive_Randomness_E12_E28_E31_Method_Specification_v0_2.md`,
RAT-132 to RAT-134; its section 4.2 records why the constant-strength Plackett-Luce model is not built) (all in `doc\`).

**Catalogued, not built.** The R2 method catalogue
(`doc\Predictive_Randomness_Experimental_Method_Specifications_R2_v0_5.md`, section 7) keeps 62 identities. These 38
families are not built (E_47 by the owner's decision of 3 December 2026: no way of ranking numbers by instability earned
a place); E_61's catalogued form with hidden places, deferred, E_48's with an outside series, E_12's fitted hidden
Markov model and E_31's constant-strength Plackett-Luce model are listed with them (42 entries in all); the catalogue
holds each one's profile. Which come next is for the discussion on method priorities (decision log entries 289 and 398),
not for this manual.

| Group | Families |
|---|---|
| The original six | E_5 Shared Population/Draw Distribution Model |
| Frequency, Bayesian and regime | E_11 Change-Point Segmented Propensities; E_12 as a fitted hidden Markov model (its catalogued form; the spectral form is built); E_13 Latent State-Space Drift; E_14 Calendar-Phase Conditional Patterns; E_15 Historical Epoch Hierarchies; E_16 Biased Without-Replacement Urn Model |
| Recurrence and event process | E_20 Self-Exciting or Self-Inhibiting Occurrence; E_21 Cross-Number Recurrence Synchrony |
| Within-draw, set structure and drawn order | E_23 Pair Co-Occurrence Propensities; E_24 Higher-Order Triplet Interactions; E_25 Graph-Based Number Association; E_26 Draw-Level Geometry and Summary States; E_27 Nearest Neighbour of Historical Draw Sets; E_29 Physical Draw Position Preferences; E_30 Draw-Order Transition Signatures; E_31 with one constant strength a ball (not built: frequency in disguise, 3 December 2026); E_32 Permutation/Ordinal Structure of Draw Order |
| Spectral, curve fitting and long memory | E_33 Fourier and Harmonic Occurrence Forecasts; E_34 Wavelet-Localized Cycles; E_35 Singular Spectrum Analysis; E_36 Gaussian-Process Next-Step Curves; E_37 Spline and Local-Polynomial Extrapolation; E_38 Empirical Mode Decomposition; E_39 Detrended Fluctuation and Long-Memory Features; E_40 Nonlinear Phase and Periodicity Maps |
| Information theory and nonlinear dynamics | E_42 Conditional Mutual Information Features; E_43 Transfer-Entropy Directional Signals; E_44 Recurrence-Plot Analogue Prediction; E_47 Lyapunov-Style Instability Conditioning (not built: a finding, 3 December 2026); E_48 with an outside series (its catalogued form; the internal form is built) |
| Machine learning, external signals and ensembles | E_49 Regularized Logistic Event Forecasts; E_50 Random-Forest Conditional Patterns; E_51 Boosted-Tree Interaction Discovery; E_52 Reservoir Computing for Latent Dynamics; E_53 Evolutionary Symbolic Regression; E_54 External-Date Covariate Synchrony; E_55 Complementarity-Aware Multi-Method Combination; E_56 Adaptive Temporal Method Mixtures |
| Pilot-wave (de Broglie-Bohm) inspired | E_60 Post-Change Non-Equilibrium Relaxation Analogue; E_61 Guided-Particle Circulation Model (with hidden places; deferred); E_62 Guided-Particle Circulation with Reinjection |

**Additional research leads, provisionally numbered.** The owner requested identifiers even for leads not
yet specified, and placed NL-means last. E_1-E_62 are the existing R2 catalogue; the following E-identities
are temporary labels for discussion, not ratified additions to R2, implementation permission, or an agreed
order among the other investigations. Appendix D preserves their origins and detail.

| Provisional ID | Research lead | Status |
|---|---|---|
| E_63 | Constrained free-beta field | Pilot-wave (de Broglie-Bohm) inspired; unbuilt, to specify |
| E_64 | Regularised wave-node motion | Pilot-wave (de Broglie-Bohm) inspired; unbuilt, to specify |
| E_65 | Independently noisy positions | Pilot-wave (de Broglie-Bohm) inspired; unbuilt, to specify |
| E_66 | Two-dimensional torus | Pilot-wave (de Broglie-Bohm) inspired; unbuilt, to specify |
| E_67 | Cross-barrel field coupling | Pilot-wave (de Broglie-Bohm) inspired; unbuilt, to specify |
| E_68 | Full configuration-space / entangled wave | Pilot-wave (de Broglie-Bohm) inspired; unbuilt, to specify |
| E_69 | Topological data analysis / persistent homology | Historical GAIS lead, deferred; not yet a planned experiment |
| E_70 | Algorithmic information / normality in multiple bases | Historical GAIS lead, previously set aside; related to E_41, not yet a distinct specified experiment |
| E_71 | Pattern-spotting by non-local means (NL-means) | Deferred, R-002; last, by the owner's direction |

The owner's Method A is already represented by E_17 (log-age variant installed); retain its wider recurrence-gap
research. Method B belongs to E_45, including its proposed forbidden ordinal patterns investigation (R-001).
Neither needs a duplicate number. Other variants within an existing family retain that family's identity until a
distinct hypothesis is specified. A catalogue entry is not a priority, except that the owner explicitly places
NL-means last among the research ideas. Temporary labels must be reconciled with R2 before implementation.

---

## Appendix D. Research ideas and their scientific origins

This appendix preserves the substantive research record, with the source mathematics, distinctions and open
questions, including ideas not yet given permanent method numbers. It is a research reference, not an
operational procedure, ratification of a new method, or authority to develop one. The source papers remain
retained and authoritative in their proper scope; the current ratified scientific and operational requirements
take precedence over historical proposals. The two games remain separate, with legal outputs appropriate to
each game and barrel, strict N-1 method-facing history, and TOP/WORST from the same ranking. Both OV-1 series are
exploratory. Historical Powerball-only sample sizes, estimates, proposed diagnostics, holdout language, and
operational arrangements in source extracts below are historical, not newly adopted obligations; adapt any
future implementation to the current system and both games. No predictive advantage or physical mechanism is
established by the analogies. Synthetic research, where useful, is separate from real data and never a gate.

### D.1 Pilot-wave (de Broglie-Bohm) inspired research: E_57-E_62

The six numbered families and the six additional leads below originate in R1 v0.4 section 4.7:
`doc/Predictive_Randomness_Experimental_Methods_Research_R1_v0_4.md`. The following is the complete substantive
section, retained in ASCII form (typographic substitutions only, heading levels adapted). R1 is a historical
research catalogue; its provisional designs are not implementation specifications. E_57-E_62 remain unbuilt.
The source's original Powerball examples do not restrict eventual separate Oz Lotto designs.

#### 4.7 Pilot-wave / de Broglie-Bohm-inspired mathematical family - accepted/provisional for R1 (E_57-E_62)

**User decision:** all four proposed C-PW1-C-PW4 candidates were added without exclusions; the subsequent
guided-trajectory family E_61 and E_62 is also provisionally accepted with mathematical corrections. All preceding
numbered experiments remain untouched. They are **analogy-inspired modelling experiments**, not assertions that the
lottery machine exhibits quantum wave functions or Bohmian trajectories. The shared provenance of these ideas is
scientifically interesting but cannot by itself confer predictive validity. This distinction is about the strength of
the *claim*, not a rule for excluding a heterodox experiment.

**Physics background and interpretation.** de Broglie-Bohm theory describes particles with definite trajectories guided
by a wave function. Quantum equilibrium can yield Born-rule statistics and an associated notion of absolute uncertainty
[S27]. Valentini investigated non-equilibrium distributions and relaxation toward Born-rule statistics [S28]. The
existence of these physical theories does **not** supply a measured pilot wave for the draw apparatus. These papers
inspire precise mathematical *structures* worth testing on lottery histories. Determinantal point processes (DPPs) and
tensor-network Born machines have independent mathematical/machine-learning literatures [S29, S30]. Neither is a
validated physical explanation for lottery balls.

**Scope:** the primary sample is unchanged (Draw 1144 onward, seven distinct main numbers from 35 plus one Powerball
from 20). The sequence preserved in the Lotterywest-derived CSV is **operator-labelled drawn order**, supported by The
Lott's documentation (section 1.1a). Ordered likelihoods may be used where a model truly specifies sequential sampling,
with the choice of ordered versus unordered observation governed by a common R2 policy. The evidence does not provide
independent filmed verification for every historical draw, and no old-rule draws are used.

##### E_57 - Fixed-Size Determinantal Seven-Set Model (C-PW1; Fermion-Style Diversity)

*Built on 2 December 2026 in a restricted form, a diagonal plus one direction, with a dynamic (predictive) and a
static variant (RAT-124; Appendix C). The profile below is the catalogue's research origin; a general or
likelihood-fitted kernel is kept for later.*

- **Family / inputs:** Quantum-inspired set probability and subset repulsion; `U` main-barrel sets. **Development
  effort:** H; in-memory 35x35 linear algebra is feasible, but valid learning and probability computation require care.
- **Hypothesis:** the propensity of a *whole* seven-number set may contain structured pairwise exclusion/diversity
  beyond the combinatorial fact of seven unique numbers. This allows a legal set-level forecast, unlike independent
  Bernoulli picks.
- **Mathematical construction:** let `L` be a real positive-semidefinite 35x35 matrix. For any seven-element set `S`,
  define the **fixed-size L-ensemble DPP**:

  `P(S | |S|=7, L) = det(L[S,S]) / Z_7(L)` where `Z_7(L) = sum_{|T|=7} det(L[T,T])` (equivalently the seventh elementary
  symmetric polynomial of the eigenvalues of `L`).

  Taking `L = I` yields **exactly uniform probability for every legal seven-set**: `1 / C(35,7)`. A diagonal unequal `L`
  controls item propensities; off-diagonal entries describe similarity and lead to diversity/repulsion **subject to the
  positive-semidefinite requirement** [S29]. The sample-size constraint itself also introduces negative association, so
  reported repulsion must not be conflated with mere sampling without replacement.
- **Proposed next-draw output:** full seven-set score/probability; optionally per-number inclusion marginals for
  compatibility with ranking-based experiments. For a joint draw, select the Powerball via an independently defined
  one-of-20 model or a separately registered combination method. The Powerball barrel has no interesting seven-set DPP
  analogue when only one number is drawn.
- **Experiment families / controls to discuss at R2:** identity `L`, diagonal `L`, low-rank-plus-diagonal `L`,
  constrained similarity features, rolling parameter fits, and comparisons against E_16, E_23-E_24 and E_31. Preserve
  each variant's identity, regardless of correlation.
- **Critical technical limits:** a standard DPP is *repulsive*; it cannot represent all forms of positive co-selection
  attraction, and the fixed-size constraint complicates interpretation. An unrestricted 35x35 matrix has far more
  flexibility than a 444-draw history can identify reliably. Use explicit parameterisation and regularisation as
  *implementation choices*, not as exclusion gates. Ordinary NumPy/SciPy are potential dependencies; no new package
  needs installation at the R1 stage.
- **Evidence status:** DPP mathematics is established [S29]; its claimed advantage on Powerball is **unverified**. The
  quantum/fermion analogy establishes no physical mechanism.

##### E_58 - Unconditioned Coupled Latent-Wave Field (C-PW2)

*Built on 2 December 2026 in its first-order, one-rhythm form (RAT-117; Appendix C). The profile below is the
catalogue's research origin.*

- **Family / inputs:** Latent field, complex amplitudes, coupled oscillations; `U`, with optional covariates only as a
  separately declared variant. **Development effort:** H.
- **Hypothesis:** a hidden shared dynamical state may contain coupled, phase-dependent temporal structure that can be
  inferred from past draws and extrapolated, even where each individual number's history is weak.
- **Provisional construction:** define a 35-component complex state `psi_t` and a norm-preserving evolution `psi_(t+1) =
  U psi_t`, with `U` a constrained unitary matrix (a separate 20-component state for Powerball, if used).
  Number-specific *weights* are `w_i(t) = |psi_i(t)|^2`. The coupling and phases can create interference-like patterns
  and common spectral components. A fixed evolution matrix makes norm conservation precise; a time-varying rule would
  need its own declaration.
- **Crucial sample-space requirement:** `sum_i |psi_i|^2 = 1` describes **one categorical choice**, not a
  seven-without-replacement selection. To generate seven main numbers, **an explicitly specified legal fixed-size
  selection rule is mandatory**: e.g., sequential probability-proportional-to-weight sampling without replacement, or a
  set-level kernel derived from the weights. These options are mathematically distinct variants with distinct
  probabilities. Multiplying `|psi_i|^2` by seven is **not generally a valid inclusion-probability formula**, since an
  entry can exceed one and the dependence among seven choices is not defined. A Powerball-only amplitude state directly
  supports a one-of-20 categorical distribution.
- **What 'unconditioned' means:** given previously fitted initial state and evolution parameters, the latent field
  evolves without an additional draw-by-draw *state correction*. Past draws are used for **historical model fitting**,
  so this is not a claim that observed results are ignored entirely. It is also **not** a physical reproduction of
  Bohmian guidance.
- **Proposed testable output:** next-draw seven-set score/marginals and Powerball score, with explicit comparison
  against E_33 and other harmonic models whose oscillations are per-number rather than coupled. Record whether measured
  apparent improvements are due to coupling or merely the added flexibility of a larger parameter family.
- **Model capacity:** a free dense complex coupling model is strongly underconstrained by ~444 historical draws.
  Consider a sparse/neighbor-coupled, low-rank, banded or few-mode version for an initial *implementation*, but retain
  unconstrained versions as research leads rather than deleting them. NumPy/SciPy are candidate dependencies.
- **Evidence status:** Schrodinger-style amplitude mathematics and Born-type generative modelling exist [S30]; their
  **proposed time-evolving use here is a project-specific construction**, not a direct published recipe for forecasting
  lottery draws.

##### E_59 - Draw-Conditioned Coupled Latent-Wave Field (C-PW3)

*Built on 2 December 2026 as finite-window re-estimation (RAT-117; Appendix C). The profile below is the catalogue's
research origin; the residual-map and Bayesian forms are kept for later variants.*

- **Family / inputs:** Latent dynamics with observation-conditioned state update; `U`. **Development effort:** H.
- **Hypothesis:** observed draw outcomes might provide information that updates an underlying hidden-field state, and
  that update could improve next-draw prediction over the unconditioned propagation in E_58.
- **Provisional construction:** start with the constrained field and legal fixed-size observation likelihood in E_58. At
  each completed draw `t`, update a filtered estimate of the hidden state using **only the observed draw available by
  t**; propagate that posterior/filtered state to make the forecast for `t+1`. An observation-conditioned Bayesian
  update, measurement-like map or learned state-space filter are possible **distinct, versioned variants**. This is an
  *analogy* to conditioning and does not claim that a lottery observation physically collapses a Bohmian wave function.
- **Proposed outputs:** one-step-ahead seven-set and Powerball rankings or probabilities; a direct paired comparison
  with E_58 that isolates the contribution of observation conditioning.
- **Critical constraints:** the next target draw must **never** enter its own latent-state filter or initialisation. A
  freely learned update rule may memorize the history; specify parameter counting, regularisation and temporal fitting
  windows at R2. If an update breaks state normalisation or the seven-set sampling rule, re-normalisation and legal-set
  probabilities must be explicitly defined.
- **Evidence status:** observation-conditioned hidden-state methods are legitimate; the wave-labelled adaptation and
  claimed predictive potential remain speculative and untested.

##### E_60 - Post-Change Non-Equilibrium Relaxation Analogue (C-PW4)

- **Family / inputs:** Transient non-stationarity, change-point and decay models; `U`, optional `X` for **documented,
  time-available** equipment, ball-set or maintenance events. **Development effort:** M/H.
- **Hypothesis:** a process may exhibit a transient deviation in selection propensities after a change and subsequently
  relax toward a reference pattern. Motivated by non-equilibrium relaxation analogies in pilot-wave theory [S28], but
  **not** asserted to be a quantum process in a lottery machine.
- **Provisional mathematical structure:** for ball `i` after an epoch-start or independently documented event `t0`,
  define a time-dependent deviation such as `delta_i(t) = A_i exp(-(t-t0)/tau_i)`; combine this with a valid probability
  model for seven-number sets and a separate model for Powerball. Other decay laws (stretched-exponential, oscillatory
  decay, regime mixtures) may become named variants. The reference tendency need **not** be assumed uniform in all
  variants.
- **No equipment-data barrier:** first examine **observable** dates within the same-rule period (including the 19 April
  2018 rule/equipment transition) as explicitly declared epochs; independently documented apparatus events can improve
  interpretation if available, but are optional. The primary same-rule dataset has no preceding observations under the
  *same* conditions before Draw 1144, which limits what an initial-transient model can claim. A variant may infer latent
  change points using only historical data available at each forecasting origin. Never use a post-event future draw to
  select a past change point for that forecast.
- **Proposed outputs:** next-draw propensities conditioned on time since a declared/inferred event, plus diagnostic
  estimates of whether and how a transient changes. Compare with E_11 and E_15, retaining all even if very correlated.
- **Evidence status:** Valentini studies relaxation toward equilibrium in a pilot-wave context [S28]; exponential decay
  of *lottery draw-number bias* is an **independent speculative hypothesis**, not a result established by that paper.
  Without documented event metadata, causal claims about equipment are not warranted.

##### 4.7.1 E_61 - Guided-Particle Circulation Model (C-PW5A; provisional)

*Built on 2 December 2026 in a restricted form, the places on the ring being the numbers' own order (RAT-123;
Appendix C). The profile below, with hidden places, is the catalogue's research origin, deferred and kept.*

**Research character:** deliberately speculative but mathematically operational hidden-trajectory model, inspired by the
form of Bohmian guidance rather than by observed quantum physics in a lottery machine. **Applicability:** real observed
same-rule Powerball draws, separately for 35 main-number particles and 20 Powerball particles. Artificial datasets are
only additional, separately reported diagnostics.

**Hypothesis.** Each number labels a particle at an unknown position on an abstract one-dimensional circular ring. All
particles move under a common time-dependent complex guiding field. A fixed capture region favours particles near it at
the next draw. Historical draws provide indirect evidence about latent positions; in the reference variant, they do not
physically alter the guiding field or particles. This may yield shared oscillations, persistent neighbours,
attraction/co-occurrence, linked recurrence, and a **fixed latent cyclic ordering** despite apparently irregular
observed numbers. Nothing asserts that lottery balls literally follow a quantum pilot wave.

**Proposed state and dynamics (reference):** at a draw time `t` each number `j` has hidden position `theta_j(t)  in  [0,
2pi)`. For a small truncation `K` (initial candidate `K  in  {1,2,3}`):

```text
psi(theta,t)     = sum[k=-K..K] c_k * exp(i*(k*theta - alpha*k*k*t))
normalisation    = sum[k=-K..K] |c_k|^2 = 1
reference        = |c_0| > sum[k!=0] |c_k|  ; psi is nowhere zero
reference beta   = 2*alpha ; epsilon = 0
v(theta,t)       = beta * Im(conj(psi)*dpsi/dtheta) / |psi|^2
dtheta_j / dt    = v(theta_j,t)
```

The dominant-constant-mode condition is **sufficient, not necessary** for avoiding zeros. It makes the exact reference
mathematically well-defined. The `beta = 2*alpha` condition matches the continuity equation for this free-wave
dispersion and yields **Bohmian-form equivariant transport** without the previous `epsilon` regulariser. With `epsilon >
0`, or freely chosen `beta`, this is a valid alternative **regularised or generic guided-flow** model but should not be
called exactly Bohmian. Coefficients with wave nodes are not forbidden research ideas; they require an explicit
different treatment. A single nonzero Fourier mode gives constant-velocity rotation; `K = 1` **does not** imply rigid
rotation because modes `-1,0,+1` can interfere. Equal-magnitude counter-propagating modes may yield a zero-current
standing wave; report frozen dynamics as a possible fitted outcome, never automatically as a discovery. The above
one-dimensional smooth, periodic deterministic system should **not** be advertised as a chaos detector; two-dimensional
variants are a distinct research question.

**Selection and legal draw rule.** Let `theta_c = 0` fix the rotational reference. Give each particle positive weight
`w_j(t) = exp(kappa*cos(theta_j(t) - theta_c))`, then draw **seven different main labels without replacement**,
sequentially according to the remaining weights. For Powerball, draw **one of 20** by its normalised weight, in an
entirely separate model. With `kappa = 0`, the seven-set model is exactly uniform regardless of the hidden dynamics. A
separate Born-style variant is `w_j = |psi(theta_j,t)|^(2*kappa)` where well-defined. These are operational *weight
functions*, not proof of quantum mechanics. The sequential weighted model and E_57's fixed-size determinantal model are
**not equivalent**, including when E_57's matrix is diagonal.

**Observational likelihoods.** For a genuine observed ordered sequence `a_1,...,a_7`, the sequential model assigns:

```text
P(a_1,...,a_7) = product[r=1..7] w_(a_r) / sum[j not in {a_1,...,a_(r-1)}] w_j
```

For the unordered seven-set `S`, sum this expression over the `7!` possible orders; a validated Wallenius
noncentral-hypergeometric integral is a possible computational alternative. The Lotterywest sequence is supported as
**operator-labelled drawn order** by The Lott documentation (section 1.1a). The unordered and ordered observational
likelihoods are both legitimate model options wherever mathematically compatible. R2 shall define one common data-use
and provenance rule covering both, and models must record which likelihood was used. This does not assert independent
video confirmation of all historical sequences. The single Powerball likelihood is a normalised 20-class weight. All
seven-number outputs remain legal and all probabilities normalised.

**Inference and forecasting.** Fit field coefficients, dispersion, capture sharpness and latent positions **only on
historical observations available before each forecast target N**. Integration may use validated substepped ordinary
differential equation solvers. Avoid naive 35-dimensional particle filters as a presumed solution: sample degeneracy and
static-parameter estimation are material risks. Examine sliding/windowed fitting of latent initial positions and
parameters by multistart optimisation, Markov chain Monte Carlo, resample-move or advanced sequential Monte Carlo;
warm-start updates are allowed only from preceding forecasts. N-1 temporal boundaries, optimiser randomness and model
version are recorded. Produce full 35-number inclusion ranks, top seven, one-of-20 Powerball ranks, and optional legal
joint-set probability or score. Fitting and predicting are separate timed operations.

**Falsifiable signatures:** (i) a single latent cyclic order persists under smooth deterministic shared flow, (ii)
nearby hidden neighbours can co-occur, allowing **attraction-like** patterns that E_57's repulsion model does not
directly express, (iii) coupled recurrence intervals and short-lag persistence, (iv) any fitted circulation/phase
pattern may transfer to a future forecast. A fitted latent ordering is defined only up to ring rotation and other
justified symmetries; that must be accounted for before judging recovery.

**Noise and dimensionality:** the initial reference is **zero independent particle noise** to preserve ordering. A
shared stochastic disturbance or capture-port jitter could preserve ordering in a specified model. Independent particle
noise may permit crossings and therefore becomes a versioned, separately reported variant. Two-dimensional torus and
cross-barrel field coupling are retained *leads* without being assumed as part of this reference method.

**Synthetic identifiability diagnostic, not eligibility gate:** on artificial histories produced by the model, assess
(a) hidden ordering and parameter recovery subject to symmetries, (b) actual forecast quality, (c) repeatability, (d)
sample-size sensitivity, and (e) resource requirements. Synthetic fitting states and records must remain outside
real-data fitting. **Failure to recover synthetic truth or forecast the model's own artificial data cannot bar a
real-data run or delete the method**; it informs interpretation and suggests additional model variants. If a real-data
model forecasts well while synthetic self-recovery fails, explicitly report that its stated hidden-particle explanation
is unsubstantiated by the recovery diagnostic.

**Challenges:** initial hidden-order configuration has vast combinatorial freedom; optimisation may be expensive, many
parameterisations may be observationally equivalent, and apparent arcs may emerge by chance. Maintain a fixed and
versioned inference budget rather than opportunistic retrospective changes. Exact runtime and feasibility are **unknown
until benchmarked**, with the same agreed method-retention rights as all other E-methods. NumPy and SciPy are probable
baseline packages; further numerical acceleration only if benchmarked.

##### 4.7.1a E_62 - Guided-Particle Circulation with Reinjection (C-PW5B; provisional)

**Purpose:** a distinct real-data forecasting hypothesis based on E_61's mathematical framework, but permitting draw
outcomes to **alter the subsequent hidden state**. Selected particles undergo a prespecified repositioning or
reinjection rule after the draw (for example to a re-entry arc or phase distribution); unsampled particles continue
under the field. This explicitly tests historical feedback, rather than E_61's observation-only conditioning.

- **State transition:** define the reinjection rule *before* observing a target draw, including whether it preserves or
  changes the latent cyclic order. No fixed-order assertion survives automatically when reinjection crosses other
  particle positions.
- **Selection:** maintain legal main seven-without-replacement weighted draws and single-ball Powerball selection, with
  separate barrel systems, null nesting at `kappa = 0`, and both unordered and explicitly labelled operator-drawn-order
  likelihood options governed by the common R2 policy.
- **Inference:** adapt E_61's sliding/warm-start inference to the fact that the latent transition now depends on past
  observed outcomes. Every target N must use only draws through N-1; data assimilation is not hindsight access to target
  N.
- **Predictions:** ranks, valid main seven-set and Powerball choices, probability/score metadata and an explicit
  comparison with E_61 while preserving both permanent method identities.
- **Distinct predicted effects:** reinforcement, depletion, reinjection delays, recurrence shifts and potentially
  changing latent adjacency. Which occur depends on the frozen reinjection rule, not the quantum-inspired label.
- **Versions retained:** reinjection location/distribution, timing, shared versus independent noise, dimensionality and
  coupling can produce separately tracked variants, with model-definition changes disclosed.
- **Synthetic diagnostics:** self-recovery and planted-effect studies may refine engineering and interpretation but
  **never** substitute observations or synthetic fitted states into a real historical forecast or act as a hard
  eligibility gate.
- **Resource and dependencies:** potentially as expensive as or more expensive than E_61; benchmark before committing to
  computational schedules. Full-window estimation and complex state filtering may require later acceleration, not
  mandatory at R1.

##### 4.7.1b Remaining pilot-wave-inspired research leads, not deleted

The constrained free-`beta` field, regularised wave-node motion, independently noisy positions, two-dimensional torus,
cross-barrel coupling, and full configuration-space/entangled wave remain separate *research leads*. Their unnumbered
state is not a rejection or a reason to give them less evidentiary consideration; assign new stable E-identities when
sufficiently specified. The original unrestricted guided-trajectory concept has been realised provisionally by
E_61/E_62, rather than falsely retained as if still undefined.

##### 4.7.2 Distinctions to preserve in R2/R3

1. **Do not infer a mechanism from a fit.** A fitted DPP, coupled oscillation or post-event relaxation is a statistical
   claim about recorded observations, not evidence that de Broglie-Bohm theory governs the draw mechanism.
2. **Avoid a false equivalence with Pauli exclusion.** Drawing seven distinct lottery balls is sampling without
   replacement; fermionic antisymmetry motivates a *mathematical* analogy only.
3. **Keep outcome constraints exact.** Seven unique main balls, one Powerball, legal ranges and valid probability
   normalisation hold for every candidate claiming full probabilities. Candidates may still output non-probability
   scores if that is explicit.
4. **Keep the original experiments and correlated methods.** E_57 may be related to E_16/E_23; E_58/E_59 to E_33/E_52;
   E_60 to E_11/E_15. Similarity is a reporting variable, never a veto or reason to discard a model.
5. **Preserve separate synthetic and real observations/outputs.** Synthetic research may inform feasibility, model
   construction, method priority, debugging and interpretation, provided it is declared. Synthetic generated draws,
   synthetic fitted states and synthetic-only result scores must never be substituted into real predictive fitting or
   represented as real-data performance. Method retention and real-data eligibility never depend on passing synthetic
   diagnostics.
6. **Keep the implementation order flexible.** Inclusion of E_57-E_60 is accepted and E_61/E_62 are accepted
   provisionally for R1. We may discuss order based on software dependencies, testability or user preference, but
   **not** exclude an idea because accepted physics would predict no advantage.

---

**R1 bibliography for this family** (source reference labels retained):

- **[S27]** Durr, Goldstein & Zanghi (1992), *Quantum Equilibrium and the Origin of Absolute Uncertainty*, *Journal of
  Statistical Physics* 67, 843-907 - https://doi.org/10.1007/BF01049004 ; accessible manuscript
  https://arxiv.org/abs/quant-ph/0308039 . Relevant for physical interpretation and its constraints, not lottery
  forecasting.
- **[S28]** Valentini (1991), *Signal-locality, uncertainty, and the subquantum H-theorem. I*, *Physics Letters A* 156,
  5-11 - https://doi.org/10.1016/0375-9601(91)90116-P . Establishes a theoretical non-equilibrium / relaxation proposal
  in pilot-wave foundations; it does **not** study mechanical lottery equipment.
- **[S29]** Kulesza & Taskar (2012), *Determinantal Point Processes for Machine Learning*, *Foundations and Trends in
  Machine Learning* 5, 123-286 - https://doi.org/10.1561/2200000044 ;
  https://mlanthology.org/ftml/2012/kulesza2012ftml-determinantal/ . Establishes DPP subset-diversity mathematics and
  tractable operations.
- **[S30]** Han, Wang, Fan, Wang & Zhang (2018), *Unsupervised Generative Modeling Using Matrix Product States*,
  *Physical Review X* 8, 031012 - https://doi.org/10.1103/PhysRevX.8.031012 . Demonstrates Born-rule-inspired generative
  modelling; **not** the time-varying coupled field proposed for E_58/E_59.

### D.2 Provisional identities for the remaining pilot-wave leads

R1 section 4.7.1b names all six separately but supplies no finished specifications. The following explanations
expand the original short titles using the neighbouring E_61/E_62 discussion; they are interpretations and
questions for design, not claims that the mathematical or inference choices have already been settled.

**E_63 (temporary) - Constrained free-beta field.** R1's exact node-free ring reference has dispersion alpha
and beta = 2*alpha. Investigate beta chosen independently within a declared constrained model. The reference
velocity is beta*Im(conj(psi)*dpsi/dtheta)/|psi|^2; changing beta alters the relation to the continuity equation.
Specify permissible coefficients, beta range, identifiability and comparison with the reference. Do not claim
exact Bohmian equivariance when its conditions fail. Keep a uniform-selection control.

**E_64 (temporary) - Regularised wave-node motion.** Relax the reference sufficient condition
|c_0| > sum[k!=0]|c_k| and investigate nodes, near-zero amplitudes and possible regularised guidance, e.g.
denominator |psi|^2 + epsilon with a declared epsilon > 0. The treatment of singular velocities, integration
accuracy, boundary conditions, and the effect of regularisation on equivariance remain open. This is a
distinct mathematical analogue, not the exact reference dynamics.

**E_65 (temporary) - Independently noisy positions.** Extend the shared smooth deterministic flow with
independent particle disturbances. Specify the stochastic process, correlations, integration and seed
handling. Independent noise may allow crossings and destroys the automatic cyclic-order invariant. Compare
with zero-noise and shared disturbances; do not presume identifiability or interpret fitted noise physically.

**E_66 (temporary) - Two-dimensional torus.** Extend the abstract periodic ring to two periodic coordinates.
Consider a field on a torus and a corresponding vector-valued guidance rule, with a declared capture/selection
geometry. One-dimensional cyclic ordering does not carry over; investigate dynamics, recurrence, possible
mixing and computational cost without presuming chaos. Field basis, integrator and fitting are unresolved.

**E_67 (temporary) - Cross-barrel field coupling.** Investigate coupling between the latent main and
supplementary Powerball systems (or past cross-barrel observations used in prediction), preserving their
different label spaces, legal selection and separate scoring. The games themselves must never be pooled.
Specify whether coupling is through shared parameters, state evolution or past observations; distinguish it
from the independent models in E_58/E_61. No such coupling is assumed by the reference method. Applicability
where only one barrel exists must be addressed explicitly.

**E_68 (temporary) - Full configuration-space / entangled wave.** A shared field on one coordinate is not
the same as a wave over the entire configuration Q = (q_1,...,q_n). The Bohmian guidance form
v_j(Q,t) = (hbar/m_j)*Im(grad_j psi(Q,t)/psi(Q,t)) motivates a separate, potentially non-factorisable
configuration-space construction. Investigate how a tractable representation of that wave could guide
labelled particles jointly, how to normalise it, treat nodes, impose legal observation/selection rules, and
infer parameters using only earlier draws. A product-separable reference versus genuinely coupled state is a
possible comparison, not a decided design. The dimensionality and identifiability problem is substantial;
resource feasibility, state representation and likelihood remain unresolved. No physical entanglement of
lottery balls is asserted. Retain the lead irrespective of anticipated feasibility.

These descriptions do not impose a development order. No extra permanent E-identity is assigned to each
possible subvariant. The earlier unrestricted guided-trajectory concept is represented provisionally by E_61
and E_62, as R1 explicitly says. The future-priorities draft of 25 November is a discussion input only, not an
amendment to the roadmap.

### D.3 Methods A and B: recurrence-gap spectrum and delay-embedding analogues

Source: `doc/GASI_thought_experiments/Proposal_Methods_A_and_B_FROM_GAIS_v0.1.md`, sections 1-4 and 8;
also OWNER_REMINDERS R-001. The following preserves the original research detail, including corrections to the
GAIS proposal, diagnostic statistics, prediction construction, numerical settings and limitations.
It is a historical proposal extract, not a fresh mandate for sample counts, simulation campaigns, old holdouts,
runtime estimates or reporting protocols. The owner has since mapped Method A to E_17 (the log-age variant is
installed) and Method B to E_45 (built on 1 December 2026, RAT-113; the forbidden ordinal patterns question kept for
later). The wider original ideas remain available for discussion. The original order-data caveat is superseded by the
accepted operator-labelled drawn-order policy. In particular, the original suggested within-draw spacing construction
was rejected, not all spacing research. The original rejection of a physical pilot-wave interpretation is not a veto
on the subsequently catalogued mathematical analogues. The original optional predictive use of forbidden patterns
remains an idea, not an automatic synthetic-performance gate. The original proposal and its references retain the full
historical record.

#### 1. Summary of the two methods

##### Method A - "Recurrence-gap spectrum: do ball numbers repel or cluster across weeks?"

**How it works**

- Each ball number (1-35 main, 1-20 Powerball) has its own history of the weeks in which it was drawn.
- Treat each history like the "energy levels" or "zeta zeros" studied in random-matrix theory.
- Ask whether a number that has just appeared is less likely to reappear soon ("repulsion", the Riemann/random-matrix
  signature) or more likely ("clustering"), compared with fair draws.
- Also ask whether appearances are more regular or more bunched over longer windows than fair draws allow.

**Prediction:** a fitted "chance of appearing next week, given weeks since last appearance" curve ranks the numbers. The
top 7, plus the top Powerball, are the prediction.

**Under fair draws:** the curve is flat and the method has no edge.

##### Method B - "Delay-embedding analogues and forbidden patterns: is there week-to-week dynamical memory?"

**How it works**

- Build a "recent situation" from the last few weeks of draws.
- Find the past weeks whose recent situation most resembled it, and use what followed them as the prediction. This is
  the method of analogues, the practical predictive form of Takens' theorem.
- Separately, check whether certain up/down orderings of consecutive weekly values never occur ("forbidden ordinal
  patterns"). Such patterns are a fingerprint of deterministic dynamics that random sequences do not leave.

**Prediction:** the weighted votes of the analogue weeks' successors rank the numbers. The top 7, plus the top
Powerball, are the prediction.

**Under fair draws:** past situations carry no information about the future and the method has no edge.

---

#### 2. Shared provenance and what was changed from the source

##### 2.1 Origin

Both methods come from the GAIS response in `GASI_thought_experiments_possibly_unexplored_areas.md`, specifically:

- Framework 1 (Riemann Hypothesis, random-matrix theory and quantum chaos) and its Phase 1 (spacing test, Brody
  distribution).
- Framework 3 (Takens' embedding and attractor reconstruction) and its Phase 3 (Bandt-Pompe permutation entropy,
  forbidden patterns).
- Phase 4 (surrogate-data testing), which is adopted for both.

##### 2.2 Corrections to the source (recorded so they are not carried into any spec)

1. **Within-draw spacing test (GAIS Phase 1) is rejected as constructed.**
   - Balls are drawn without replacement from whole numbers, so two balls in the same draw can never be closer than 1
     apart.
   - Normalised spacings therefore can never be near zero. Any fitted curve will show "repulsion" whatever the physics.
   - With only 6 integer gaps per draw, the "unfolding" step GAIS describes has no meaning.
   - Method A replaces this with an across-time construction (section 3.4) that has an exact, artefact-free null.
2. **Brody parameter mislabelled.**
   - GAIS says a Brody parameter near 1 indicates "Riemann zeros / GUE".
   - Brody parameter 1 reproduces the Wigner surmise for the orthogonal ensemble (GOE, linear repulsion). It does not
     reproduce the unitary ensemble (GUE, quadratic repulsion), which is the one matching the zeta zeros.
   - The GUE formula GAIS quotes, P(s) = (32/pi^2) s^2 exp(-4 s^2 / pi), is itself correct, but it is not the Brody-1
     case.
3. **No mechanism links the Riemann Hypothesis to lottery predictability.**
   - The Montgomery-Odlyzko result is a statistical resemblance between zeta zeros and random-matrix eigenvalues.
   - Nothing about it can be "applied" to predict draws.
   - What can be borrowed is the toolkit: spacing statistics, number variance, rigidity and form factor. Method A uses
     only that toolkit.
4. **Correlation-dimension estimation (GAIS Framework 3) is excluded.**
   - With N data points, the largest correlation dimension that can be credibly estimated is roughly 2 x log10(N)
     (Eckmann and Ruelle, 1992). That is about 5 for the ~446 draws in the current format.
   - A "finite fractal dimension" found at this sample size would be untrustworthy.
   - Method B uses analogue forecasting and ordinal patterns instead. Both are designed for short series.
5. **Smaller slips.**
   - "Solovay-Strassen" (GAIS Framework 4) is a primality test, not a normality test.
   - GAIS's draw count of ~1,040 over 20 years ignores the format change. Only the post-April-2018 draws are comparable
     (section 5.1).

##### 2.3 What was deliberately left out

- **Framework 2 (de Broglie-Bohm pilot waves, quantum non-equilibrium):** no observable in weekly lottery results could
  distinguish it from classical chaos.
- **Framework 4 (algorithmic information, normality in all bases):** needs far more data than exists. With ~446 draws it
  reduces to ordinary frequency tests.
- **Phase 2 (topological data analysis, persistent homology):**
  - Heavier dependencies (ripser or giotto-tda) and more compute.
  - Persistence diagrams of ~446 points in 7 dimensions are dominated by sampling noise.
  - It could be revisited later if the owner wants it, but it is not proposed here.

---

#### 3. Method A - Recurrence-gap spectrum

##### 3.1 One-line title

Recurrence-gap spectrum: do ball numbers repel or cluster across weeks?

##### 3.2 Provenance

- **H. Montgomery (1973):** derived the pair-correlation function of the Riemann zeta zeros. F. Dyson recognised it as
  the pair correlation of eigenvalues of random unitary (GUE) matrices.
- **A. Odlyzko (1987 onward):** confirmed this numerically to extraordinary precision for very high zeros.
- **E. Wigner and F. Dyson (1950s-60s):** random-matrix theory as a model for energy levels of heavy nuclei. Eigenvalues
  "repel": small spacings are suppressed.
- **O. Bohigas, M.-J. Giannoni and C. Schmit (1984):** the conjecture that quantum systems with chaotic classical
  counterparts show random-matrix level statistics, while integrable systems show Poisson (independent) statistics.
- **T. Brody (1973):** a one-parameter spacing distribution interpolating between Poisson and the Wigner (GOE) surmise.
- **Standard spectral statistics:** nearest-neighbour spacing distribution, number variance Sigma^2(L), Dyson-Mehta
  spectral rigidity Delta_3(L), and the spectral form factor (Fourier-domain correlation).

The idea borrowed is diagnostic. Random-matrix statistics give a well-developed vocabulary for whether events along a
line are:

- independent (Poisson-like),
- mutually avoiding (repulsion, rigidity), or
- bunched (clustering).

Applied to "when does ball number n come up", that vocabulary becomes a sharp randomness test with an exact null.

##### 3.3 Why the within-draw version is not used

See section 2.2 item 1. Constraints of the game rules, not physics, would produce the effect GAIS proposed to look for.

##### 3.4 Construction (adopted)

1. **Data:** post-format draws only (Draw 1144, 19 April 2018, onward; section 5.1).
2. **Indicator histories.** For each main number n in 1..35, build a 0/1 series I_n(t) over draws t = 1..N, where I_n(t)
   = 1 if n was drawn in draw t. Do the same for each Powerball number m in 1..20 using the Powerball barrel only.
3. **Event "spectrum":** the draw indices where I_n(t) = 1. The gaps are the differences between consecutive indices
   (gap >= 1; gap = 1 means consecutive weeks).
4. **Exact null for a single number.**
   - Under fair draws, I_n(t) is independent Bernoulli(p) across draws, with p = 7/35 = 0.2 for main numbers and p =
     1/20 = 0.05 for Powerball numbers.
   - Gaps are therefore exactly geometric: P(gap = k) = p (1 - p)^(k - 1).
   - "Unfolding" is trivial: the mean gap is 1/p (5 draws main, 20 draws Powerball) and the rate is constant.
5. **Pooled statistics.** Across numbers, the series are not independent, because each draw contains exactly 7 main
   numbers. Pooled statistics therefore take their null from Monte Carlo simulation of the real game (section 5.2), not
   from a formula.
6. **Expected volume (to ~Oct 2026, ~446 draws):**
   - Main: about 89 appearances per number, about 88 internal gaps each, about 3,080 pooled gaps.
   - Powerball: about 22 appearances per number, about 420 pooled gaps.
7. **Censoring.** The stretch before a number's first appearance and the stretch since its last appearance are
   incomplete gaps.
   - Pre-declare: exclude them from gap-distribution statistics.
   - Include the current open gap only as the predictor input (section 3.6).

##### 3.5 Diagnostic statistics (pre-declared)

All are computed separately for the main barrel (pooled over 35 numbers) and the Powerball barrel (pooled over 20
numbers). Each is compared with the same statistic on at least 10,000 simulated fair histories of identical length.

- **A1. Short-gap ratio (primary).**
  - The observed fraction of gaps equal to 1, compared with the null (p: 0.2 main, 0.05 Powerball).
  - A deficit means repulsion (the random-matrix-like direction). An excess means clustering.
  - Also report gaps of 2 and 3 as secondary.
- **A2. Gap-distribution distance.**
  - A single goodness-of-fit distance between the pooled gap histogram and the geometric law, for example chi-square
    over bins 1, 2, 3, 4-5, 6-8, 9-13, 14+ for main.
  - Its p-value comes from the simulated envelope, not chi-square tables.
- **A3. Hazard profile.**
  - h(k) = P(number appears at gap k | it has not appeared for k - 1 draws). This is flat at p under the null.
  - Fit one slope, a logistic regression of appearance on log(gap) pooled across numbers.
  - Slope < 0: the longer since last seen, the less likely (clustering/"hot").
  - Slope > 0: the longer since last seen, the more likely (repulsion/"due").
- **A4. Number variance Sigma^2(L) (primary).**
  - For window lengths L = 5, 10, 20, 50 draws (pre-declared, overlapping windows), compute the variance of a number's
    appearance count across windows, averaged over numbers.
  - The null per number is exactly binomial: L x p x (1 - p).
  - Below null means more regular than chance (rigidity, the random-matrix signature, which grows only logarithmically
    with L). Above null means bunching.
  - Report the ratio observed/null for each L against the simulated envelope.
- **A5. Form factor / periodicity (secondary, optional).**
  - Compute the periodogram of each centred indicator series, normalise and average across numbers, then test the
    largest peak against the simulated envelope.
  - This is the closest cheap analogue of the spectral form factor.
  - Physical hook: if ball sets or draw machines rotate on a fixed cycle and one set or machine is slightly biased, a
    peak at that period is the expected signature (section 3.9).

##### 3.6 Predictor

For each target draw t + 1, using only draws 1..t (strict walk-forward):

1. **Fit the hazard model** of A3 on draws 1..t, pooled across numbers, separately for each barrel.
   - Two parameters (intercept and slope on log gap), with mild shrinkage toward the null (slope 0) so early fits on
     little data do not swing wildly.
   - Pre-declare the shrinkage, for example a ridge penalty fixed in advance.
2. **Compute each number's current open gap** g_n (draws since last appearance).
3. **Score each number** by predicted probability h(g_n + 1).
4. **Pick** the top 7 main numbers and the top Powerball number.
   - Ties are broken by a seeded random draw, with the seed recorded.
   - Do not break ties by lowest number: that silently biases toward low numbers.
5. **Burn-in.** No predictions before a pre-declared minimum history, for example 52 draws (one year). Before that the
   hazard fit is mostly noise.

The sign of any effect is learned from the data, not chosen by hand. If the fitted slope is about 0, the picks are
effectively random, which is the correct null behaviour.

This predictor is the formal, testable version of the folk "hot numbers" and "due numbers" beliefs. A clean null result
is itself informative: it tests the gambler's-fallacy claims directly.

##### 3.7 Measurement within the project

- **Predictions:**
  - One prediction record per target draw, produced walk-forward.
  - Scored by the project's existing scoring (matches, prize-division equivalents) exactly as other methods are.
- **Baselines:**
  - Under fair draws, 7 picks from 35 match on average 7 x 7/35 = 1.4 main numbers (hypergeometric). The Powerball
    matches with probability 0.05.
  - Compare the method's score with these expectations and with the score distribution obtained by running the identical
    predictor on simulated fair histories. This null includes any selection or fitting artefacts.
- **Diagnostics:** A1-A5 are reported as randomness-test outputs, separate from prediction scores, each with its
  simulated-envelope p-value or z-score.
- **Real-world forward predictions:** once the method is frozen, its next-draw predictions join the project's forward
  predictions. They are the test that counts.

##### 3.8 Effort and runtime

- **Code:**
  - About 200-300 lines: indicator building, gap extraction, A1-A5, hazard fit, predictor.
  - It reuses the shared fair-draw simulator (section 5.2).
- **Dependencies:** numpy, scipy.
- **Runtime:**
  - The diagnostics on 10,000 simulated histories take seconds; the indicator arithmetic is about 10^8 operations,
    vectorised.
  - The walk-forward predictor null (about 1,000 simulated histories x about 400 refits each) takes a few minutes if the
    hazard fit is kept cheap (closed-form or a few Newton steps on a two-parameter model).
  - Well under the half-hour budget.

##### 3.9 Expectations and things to watch

- **Expected outcome:** null. Mechanically mixed balls drawn weekly have no known way to "remember" last week's numbers.
- **What the data could detect (rough):**
  - With ~3,080 main gaps, the standard error of the short-gap ratio is about sqrt(0.2 x 0.8 / 3080), about 0.007.
  - A shift of about 0.02 (a 10% relative change) would reach about 3 sigma.
  - Such an effect would raise expected main matches only from 1.40 to about 1.5 per draw, which is detectable over ~400
    walk-forward draws at best marginally.
  - Any real effect is expected to be small.
- **Things to watch:**
  - *Era mixing:* never pool the pre-2018 formats into these statistics (section 5.1).
  - *Censoring handling* (section 3.4 item 7). Getting it wrong biases A1 and A2.
  - *Powerball sparsity:* ~420 gaps give much weaker tests than the main barrel. Expect wide envelopes.
  - *Cross-number dependence:* never use per-number binomial formulas for pooled p-values. Use the simulator.
  - *Cherry-picking:* do not report "number 17 is clustered" findings from 35 per-number tests without correction. The
    pre-declared statistics are pooled.
  - *Physical covariates:*
    - The current format was introduced with two Smartplay Halogen II draw machines (per public sources).
    - If per-draw machine or ball-set identity is available from any official source, record it as a covariate.
    - A real bias tied to one machine or one ball set would appear as periodicity (A5) or as a split between
      machine-specific subsets.
    - This is the single most plausible route to a genuine non-random finding, and it is a mechanical one, not an exotic
      one.

---

#### 4. Method B - Delay-embedding analogues and forbidden ordinal patterns

##### 4.1 One-line title

Delay-embedding analogues and forbidden patterns: is there week-to-week dynamical memory?

##### 4.2 Provenance

- **N. Packard, J. Crutchfield, J. D. Farmer and R. Shaw (1980); F. Takens (1981):** the state of a deterministic
  dynamical system can be reconstructed, up to a smooth change of coordinates, from delayed copies of a single observed
  quantity (delay embedding).
- **P. Grassberger and I. Procaccia (1983):** the correlation dimension. **J.-P. Eckmann and D. Ruelle (1992):** its
  data-size limits (section 2.2 item 4).
- **E. Lorenz (1969):** the method of analogues. Forecast by finding past states similar to the present one and seeing
  what followed.
- **G. Sugihara and R. May (1990):** simplex projection. Analogue forecasting in a delay embedding, used specifically to
  distinguish deterministic chaos from noise in short series. Later, S-maps test for state-dependent non-linearity.
- **C. Bandt and B. Pompe (2002):** permutation entropy, from the ordinal patterns of consecutive values.
- **J. Amigo, S. Zambrano and M. Sanjuan (2007):** "true and false forbidden patterns".
  - Deterministic systems have ordinal patterns that can never occur.
  - In random series a missing pattern is only a finite-sample accident.
- **L. Zunino and colleagues (2017):** tied values (equal consecutive values) can create spurious forbidden patterns and
  false conclusions.
- **J. Theiler and colleagues (1992):** surrogate-data testing for non-linearity.

The idea borrowed is this. If the weekly draw carried any deterministic memory, Takens says it is in principle
recoverable from the observed series. The tools that work at small N are analogue forecasting and ordinal patterns, not
dimension estimates.

##### 4.3 Why correlation dimension is not used

See section 2.2 item 4.

##### 4.4 Series (pre-declared; keep to this list)

- **S1 - Powerball value**, 1..20. Scalar. Many ties (section 4.6).
- **S2 - Sum of the 7 main numbers**, 28..224; null mean 126, null standard deviation about 24.2. Scalar, few ties.
  Diagnostic only; it does not map to picks.
- **S3 - Whole main draw as a 35-bit set.** Used for analogue forecasting of main picks.
- **S4 - Drawn-order series** (conditional on data availability; section 5.6), for example the first-drawn main ball.
  Physically the most meaningful series for dynamics. Include only if drawn order can be scraped reliably for the whole
  post-2018 era.

No other series without a recorded decision. Each added series is another chance for a false positive (section 5.3).

##### 4.5 B1 - Analogue forecasting (simplex projection) - predictor

**For S3 (main picks)**

1. **State at draw t:** the last E draws as E 35-bit sets.
   - Pack each draw into one 64-bit integer.
   - Hamming distance is then popcount(xor), summed over the E draws.
2. **Library for target t + 1:** all past (state at s, draw at s + 1) pairs with s + 1 <= t. This is strict walk-forward
   with no look-ahead.
3. **Neighbours:** the k = E + 1 nearest library states. Ties at the boundary distance are included with equal
   fractional weight, or by seeded random selection; pre-declare which.
4. **Votes:** each neighbour's successor draw votes for its 7 numbers, weighted exp(-d / d_min), the Sugihara-May
   weighting (guard against d_min = 0).
5. **Pick** the top 7 by weighted vote. Ties are broken by seeded random draw.

**For S1 (Powerball pick):** the same method on the scalar S1 delay vector (S1(t), S1(t-1), ..., S1(t-E+1)), with
Euclidean distance. Neighbours' successor Powerball values vote; pick the top value.

**Settings**

- Primary setting pre-declared as E = 2, tau = 1 (consecutive weeks).
- Also report E = 1, 3 and 4 in full as secondary, never selecting the best after the fact.
- Burn-in: no predictions before 52 draws.

**Skill measures**

- For prediction: the project's standard scoring, as for Method A.
- For the dynamics diagnosis on S1 and S2 (the Sugihara-May test):
  - the correlation rho between predicted and actual values;
  - mean absolute error relative to the naive "training mean" forecast.
- Report skill against E (and against forecast horizon 1-3 draws). A genuinely deterministic system shows skill that
  declines with horizon; noise shows none at any horizon.

**Optional (secondary): S-map on S2**

- Test whether skill improves as the locality parameter theta rises above 0.
- Improvement indicates state-dependent (non-linear) dynamics.
- Include only if cheap to add once B1 exists.

**An expected weakness, recorded in advance**

- Two fair 7-from-35 draws share on average 1.4 numbers, so Hamming distances cluster tightly around 11.
- "Nearest" past states are therefore barely nearer than random ones. This is the curse of dimensionality, and it is why
  E is kept small.
- If B1 shows no skill, this weakness is part of the honest interpretation. If it does show skill, leakage is the first
  suspect (section 4.9).

##### 4.6 B2 - Forbidden ordinal patterns - diagnostic

1. **Series:** S1 and S2 (and S4 if adopted).
2. **Orders:** d = 3, 4, 5, with tau = 1.
   - d = 6 is excluded: 720 patterns over ~440 vectors gives under one expected count per pattern, so about half would
     be "missing" by chance.
   - At d = 5 (120 patterns, about 3.7 expected each) about 3 patterns are expected to be missing by chance alone.
   - At d = 4 (24 patterns, about 18 expected each) a missing pattern would be remarkable.
3. **Tie rule (pre-declared).**
   - Equal values are ranked by order of occurrence; this is the common convention.
   - Under the null, ties are frequent for S1: about 27% of 4-value windows and about 42% of 5-value windows contain at
     least one tie.
   - Run a sensitivity version that drops tied windows, and report both.
4. **Statistics:**
   - (i) the number of missing patterns;
   - (ii) normalised permutation entropy H in [0, 1];
   - (iii) the chi-square of pattern counts.
   - All are compared with at least 10,000 simulated fair histories run through the identical pipeline, including the
     identical tie rule. This makes tie-induced bias appear equally in the null and cancel.
5. **Nesting check (key discriminator).**
   - A genuinely forbidden pattern at order d forces every order-(d + 1) pattern containing it to be forbidden too, so
     true forbidden patterns propagate and grow in number with d.
   - Chance misses do not nest consistently.
   - Report whether any pattern missing at d = 4 has all its d = 5 extensions missing.
6. **Optional predictive use (secondary):** given the last d - 1 values, rank next-value regions by how
   under-represented each continuation pattern is. This is only worth building if B2 shows a significant missing-pattern
   result.

##### 4.7 Measurement within the project

- **Predictions:** B1 produces one prediction record per target draw (7 main + 1 Powerball), walk-forward, scored by the
  project's standard scoring.
- **Baselines:** the same as Method A (1.4 expected main matches, 0.05 Powerball), plus the score distribution from
  running B1 unchanged on at least 1,000 simulated fair histories.
- **Diagnostics:** B1 skill curves (S1, S2) and B2 statistics, each with simulated-envelope p-values or z-scores,
  reported separately from prediction scores.
- **Forward predictions:** as for Method A.

##### 4.8 Effort and runtime

- **Code:**
  - B1: about 150-250 lines.
  - B2: about 100-200 lines; no ordpy needed, as the ordinal encoding is a few lines of numpy.
  - Reuses the shared fair-draw simulator.
- **Runtime:**
  - B1 per history: about 400 targets x up to about 446 library states x E popcounts, about 10^6 operations; trivial.
  - B1 over 1,000 null histories x 4 values of E: a few minutes in vectorised numpy.
  - Spread across the 3900X's 12 cores via multiprocessing if wanted; each history is independent.
  - B2 over 10,000 null histories: seconds to a minute.
  - Total well under the half-hour budget.

##### 4.9 Expectations and things to watch

- **Expected outcome:** null.
  - Each draw is a separately run physical event.
  - Two machines and possibly several ball sets are in use.
  - Nothing physical obviously carries a "state" from one Thursday to the next.
- **What the data could detect (rough):**
  - The standard error of a forecast-skill correlation over ~400 walk-forward targets is about 1 / sqrt(400) = 0.05.
  - Skill around rho = 0.15 would be about 3 sigma.
  - That is a fairly strong effect; weak memory would go undetected.
- **Things to watch:**
  - *Look-ahead leakage (most important):*
    - Any library pair whose successor is the target draw or later invalidates the result.
    - A positive B1 result should be presumed to be a leakage bug until proven otherwise.
    - Recommended test: run B1 on simulated fair histories and confirm the skill is at chance.
  - *Post-hoc choice of E or k:* report the full pre-declared grid. Never promote the best-looking setting to "primary"
    afterwards.
  - *Ties:* see section 4.6. Never interpret missing patterns in S1 without the matched simulated null.
  - *Sorted versus drawn order:*
    - Published sorted results destroy the within-draw time order.
    - S3 is unaffected, because it uses sets.
    - S4 depends on drawn order being available.
  - *Machine switching:* if per-draw machine identity is ever available, it is a natural split. Dynamics, if any, would
    live within one machine's sequence.

---

#### 8. References (for provenance; not required reading)

- Amigo, J. M., Zambrano, S., Sanjuan, M. A. F. (2007). True and false forbidden patterns in deterministic and random
  dynamics. Europhysics Letters 79, 50001.
- Bandt, C., Pompe, B. (2002). Permutation entropy: a natural complexity measure for time series. Physical Review
  Letters 88, 174102.
- Bohigas, O., Giannoni, M.-J., Schmit, C. (1984). Characterization of chaotic quantum spectra and universality of level
  fluctuation laws. Physical Review Letters 52, 1.
- Brody, T. A. (1973). A statistical measure for the repulsion of energy levels. Lettere al Nuovo Cimento 7, 482.
- Eckmann, J.-P., Ruelle, D. (1992). Fundamental limitations for estimating dimensions and Lyapunov exponents in
  dynamical systems. Physica D 56, 185.
- Grassberger, P., Procaccia, I. (1983). Characterization of strange attractors. Physical Review Letters 50, 346.
- Lorenz, E. N. (1969). Atmospheric predictability as revealed by naturally occurring analogues. Journal of the
  Atmospheric Sciences 26, 636.
- Montgomery, H. L. (1973). The pair correlation of zeros of the zeta function. Proceedings of Symposia in Pure
  Mathematics 24, 181.
- Odlyzko, A. M. (1987). On the distribution of spacings between zeros of the zeta function. Mathematics of Computation
  48, 273.
- Packard, N. H., Crutchfield, J. P., Farmer, J. D., Shaw, R. S. (1980). Geometry from a time series. Physical Review
  Letters 45, 712.
- Sugihara, G., May, R. M. (1990). Nonlinear forecasting as a way of distinguishing chaos from measurement error in time
  series. Nature 344, 734.
- Takens, F. (1981). Detecting strange attractors in turbulence. Lecture Notes in Mathematics 898, 366.
- Theiler, J., Eubank, S., Longtin, A., Galdrikian, B., Farmer, J. D. (1992). Testing for nonlinearity in time series:
  the method of surrogate data. Physica D 58, 77.
- Zunino, L., Olivares, F., Scholkmann, F., Rosso, O. A. (2017). Permutation entropy based time series analysis:
  equalities in the input signal can lead to false conclusions. Physics Letters A 381, 1883.
- Lotterywest media releases, 12-13 April 2018: Powerball format change to 7 from 35 plus 1 from 20, first draw Draw
  1144 on Thursday 19 April 2018.



### D.4 Other historical research avenues (provisional identities)

Source: `doc/GASI_thought_experiments/GASI_thought_experiments_possibly_unexplored_areas.md`, Framework 4
and Phase 2, and the corrections and historical disposition in the Methods A/B proposal section 2.3.
These remain visible, without silently reinstating the source's rejected claims or assigning a development order.

**E_69 (temporary) - Topological data analysis / persistent homology.** Represent draw observations as points
in a declared feature space, examine the persistent connected components, loops or other topology across a
range of scales, and compare any proposed structure with suitably matched fair histories. The original
proposal envisaged a seven-coordinate point cloud and possible ripser or giotto-tda tools. The follow-up
A/B proposal deferred it because small samples in high dimensions may be dominated by sampling noise and
the dependencies are heavier. A defensible metric, representation, control and mapping (if any) from
diagnostic to next-draw ranks remain open. This is not an established low-sample-size advantage.

**E_70 (temporary) - Algorithmic information / normality in multiple bases.** The GAIS proposal contemplated
unusual information/compressibility and normality-based diagnostics. The A/B follow-up set it aside as
requiring more observations; the original claim about Solovay-Strassen is erroneous (it is a primality
test, not a normality test). Investigate only if a distinct and well-defined representation and experiment
can be justified; distinguish it from E_41's context-tree/compression prediction and other existing
information-theory methods. This temporary identity is for retention and discussion, not a new accepted
predictive method.

### D.5 E_71 (temporary) - Pattern-spotting by non-local means (NL-means) - LAST

Source: `exchange/OWNER_REMINDERS.md`, R-002. The owner places this idea last, superseding the old reminder
about its timing after wave 3. It is deferred, not rejected. NL-means is an image-denoising technique that
averages pixels using similarities between surrounding patches, including patches far away in the image.
Ideas originally retained for discussion:

- What: discuss, even if only to record why it is set aside, whether non-local means (NL-means, an
  image denoising method that averages each pixel with others anywhere in the image whose
  surrounding patches look alike) or a similar "non-local" technique could say anything about the
  draws. Ideas to discuss:
  - viewing the draw history in different ways: as a series of images over time, as one large image
    (draws by numbers, for example), or other imaginative arrangements;
  - applying NL-means or similar to those views, and seeing whether any structure (edges, repeated
    patches, anything) emerges that fair draws would not produce;
  - whether any such structure could be turned into a testable way of ranking numbers for the next
    draw;
  - whether it suggests some other oddball method that is easy to code.
  The owner's own view: probably not feasible, but worth discussing and recording either way.

A future design would need a causal representation of historical observations, a patch-similarity rule and
a means of turning any discovered structure into testable next-target rankings; these are not yet specified.
No later target may enter a denoised feature or a similarity search for an earlier forecast. No feasibility
or predictive advantage is claimed. This is the last research lead in the inventory by owner direction.

END.
