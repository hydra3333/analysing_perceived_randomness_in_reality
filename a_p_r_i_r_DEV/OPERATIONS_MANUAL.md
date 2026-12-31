# Operations manual - the research system

**Edition 4, 11 December 2026: the concise edition (RAT-165); revised 12 December 2026 for build stage B2** (the
release, the receiver and the checklists: section 11), **and 14 December 2026** (R-038: Appendix B brought up to the
methods; the examples' QA folder and transfer folder; two wording points), **and 15 December 2026** (R-041: the
helper BATs' guide before section 1; Appendix B to 86 methods with E_027 and E_073; section 5's success line; the
reviewer's two wording points), **and 16 December 2026** (R-043: Appendix B to 90 methods with E_040 and E_074,
and the R-040 programme among the leads; then 93 methods with E_075, 97 with E_056, and 100 with E_076), **and 17
December 2026** (104 methods with E_077), **and 20 December 2026** (RAT-188: the studies, `Run_Studies.bat`, run
after every clean research job; the R-040 programme's and E_68's lines brought up to date; then 106 methods with
E_029 and E_030, RAT-191), **and 24 December 2026** (R-052: the results databases, section 13; what a release and a
copy of software now carry of `DB`; `Make_Installable.bat DB`; the helper BATs, now six; the launchers' description),
**and 25 December 2026** (the first helper BAT approves the database software too; section 13: a database holds the
ranking reports the tree holds, and says so in a box where any are missing; section 7: how long a backup takes, and
that it says so), **and 26 December 2026** (every command shows its times: Appendix A), **and 30 December 2026**
(RAT-200, RAT-201: section 7: `BACKUP_EXCLUDE.ini`, your own list of what a backup leaves out, and every backup says how
far it has come; section 5: `experiment_db_root`; section 11.3: the list goes with software into a QA; RAT-202: what
runs a tree lies in `infrastructure\`, apart from the research in `src\`: sections 1, 6 and 11). Written by the Claude
web chat from the code of build stages B1 and B2 (DEV, the integrated design RAT-163 with RAT-164 to RAT-166). It
replaces edition 3, the long one, which is in Git's history; the reasons behind the rules are in the specifications,
the decision log and Git, not here. **Status: in use, under RAT-165.** It describes DEV's software; each tree holds the
copy of this manual that its last install gave it.

- **What it is:** a how-to for the person who runs the system: what to type, what you should see, what to do when
  something else appears. Not a specification: the owner's agreed requirements are the authority. If this manual
  and the system disagree, report it; assume neither is right.
- **Where it lives:** the master is `a_p_r_i_r_DEV\OPERATIONS_MANUAL.md`, in Git. Each tree holds the copy it was
  last given.
- **Every command's syntax and options are in Appendix A**, and only there. The families and methods are in
  Appendix B. The research ideas and their scientific origins (edition 3's Appendix D) are kept whole in
  `exchange\Research_Ideas_And_Origins_From_Manual_Edition_3.md`.

**Contents.** Before section 1: putting a release into the trees with the helper BATs. 1 The system in brief. 2
After each draw. 3 Reading the results. 4 Methods. 5 Settings, Python and worker processes. 6 Changing the software,
and the proof that a change moved no science. 7 Backups. 8 Ctrl+C, a lock kept, and removing a left lock. 9
Messages, exit codes, and when the results updater stops. 10 The first install. 11 The release, the receiver and the
checklists. 12 Standards. 13 The results databases. Appendix A Command reference. Appendix B Families and methods.

---

## Putting a release into the trees with the helper BATs (the usual order)

The owner's six helper BATs make a release and put it into the trees on both PCs, and bring PROD's data into DEV. They
only call the project's own commands (section 11) in the order you would type them, so every check, backup and lock of
those commands still applies. Each BAT shows what it will use, asks Y or N (either case) before each stage, stops at
the first non-zero exit code, deletes nothing, retries nothing and never uses `--older`. **N at any question stops it**
and says what was left. If a command pauses for the environment (exit code 6), do what it says, then type the rerun
command the BAT prints. A dry run: answer N at the first question; nothing is changed.

**Where they live.** The masters are in Git, in `exchange\OWNER_SCRIPTS\`. Copy them into each PC's transfer
folder, and copy them again whenever a `git pull` changes them:

- **The 3900X:** `1_Flag_And_Release_3900X.bat`, `2a_Update_QA_3900X.bat`, `2b_Update_PROD_3900X.bat`,
  `3_QA_Copy_From_PROD_SOFTWARE_AND_DATA_3900X.bat` and `4_DEV_Copy_From_PROD_DATA_3900X.bat`, into
  `D:\DELETE_ME\a_p_r_i_r_transfer`.
- **The i5 (I4670):** `3_Update_PROD_I4670.bat`, into `E:\a_p_r_i_r\a_p_r_i_r_transfer`.

**Before you start:** the change is reviewed and accepted; DEV's own run of it (`Run_Research.bat --no-update` in
DEV) finished as expected; no job is running in a tree you are about to change, and its Scheduled Tasks are off
(section 11.4).

**(a) The 3900X, in this order** (from any window; each BAT works on its own fixed folders):

1. `D:\DELETE_ME\a_p_r_i_r_transfer\1_Flag_And_Release_3900X.bat`
   - Y: `git pull --ff-only` in the repository, then `Make_Installable.bat ALL INFRA DB` in DEV: each new or changed
     method, the infrastructure if it changed, and the database software if it changed, says it was flagged; the rest
     are unchanged. It lists the flag files waiting to be committed. (The database software's approval is still its
     own flag, apart from the infrastructure's: the helper asks for both in the one command.)
   - At its PAUSE box, commit and push the flags yourself in a second window, then close it:

         cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV
         git add -A .
         git commit -m "installable flags"
         git push

   - Y: `Make_Release.bat` makes `RELEASE_3900X_YYYYMMDD_HHMMSS.zip` in the transfer folder and names it.
2. **PROD:** `D:\DELETE_ME\a_p_r_i_r_transfer\2b_Update_PROD_3900X.bat` (the newest release by name, or the full
   path of the one you name)
   - Y: unpacks the release into `D:\DELETE_ME\RELEASE_3900X_...` (or reuses that folder if it is already
     unpacked), runs `Install_Release.bat --check`, then shows PROD's plan (`--show`). See that the plan holds only
     what you expect.
   - Y: installs it (section 11.2): a backup before, the install, PROD's own job without fetching, a backup after.
3. **QA from PROD:** `D:\DELETE_ME\a_p_r_i_r_transfer\3_QA_Copy_From_PROD_SOFTWARE_AND_DATA_3900X.bat` (PROD's
   newest after-job backup and the newest release, or `[backup ZIP] [release ZIP]` named in that order)
   - Y: the release's own check, then `Copy_From_Backup.bat --check` of the backup against QA. **Read both games'
     pair messages:** an exit code of 0 does not prove that both pairs were accepted. Answer N if either was not.
   - Y: the copy's plan (`--show`, both).
   - Y: copies PROD's software and data into QA (section 11.3): a backup before, the copy, QA's own job without
     fetching, a backup after. QA then holds what PROD holds.
   - `2a_Update_QA_3900X.bat` instead installs a release into QA and keeps QA's own data, as 2b does for PROD. It
     is not needed when step 3 follows.
4. **DEV's data, when you want it:** `D:\DELETE_ME\a_p_r_i_r_transfer\4_DEV_Copy_From_PROD_DATA_3900X.bat` (the same
   newest backup and release, or `[backup ZIP] [release ZIP]`) copies PROD's data into DEV, never software: DEV's
   software comes from Git.

**(b) The i5 (I4670), afterwards** (software only: its PROD keeps its own data and fetches its own results):

1. Copy the release ZIP made in (a) step 1, the ZIP alone (not its unpacked folder), from the 3900X's
   `D:\DELETE_ME\a_p_r_i_r_transfer` into the i5's `E:\a_p_r_i_r\a_p_r_i_r_transfer` (a USB drive or the network).
2. On the i5: `E:\a_p_r_i_r\a_p_r_i_r_transfer\3_Update_PROD_I4670.bat` (the newest release by name, or the full
   path of the one you name). As (a) step 2, except that it unpacks into the i5's transfer folder: Y for the check
   and the plan, then Y to install into `E:\a_p_r_i_r\a_p_r_i_r_PROD`.

Both PRODs then hold the same software; each fetches its own results at its next `Run_Research.bat`.

---

## 1. The system in brief

**What it does,** for each game (Powerball and Oz Lotto), never pooled:

1. fetches the official results (from `www.lotterywest.wa.gov.au` only);
2. has every method forecast every draw from the draws before it only (N-1);
3. scores the forecasts;
4. prints ranking reports of every method's TOP and WORST tickets against luck, the forecasts for the next draw,
   and two OV-1 series that sum up the evidence.

The expected finding is a carefully measured null: no method predicts better than chance.

**The three trees.** Each is a complete, independent copy: its own software, results, Python environment, settings.

| Tree | Where | For |
|---|---|---|
| DEV | `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV` (in Git) | writing and testing software; the only tree with `infrastructure\installer\`, `infrastructure\deploy\`, `tests\` and `method_template\` |
| QA | `G:\a_p_r_i_r_QA` | trying new software on real results before PROD |
| PROD | `G:\a_p_r_i_r_PROD` | production: run after every draw |

Backups: each tree's own `backup_root` (today `T:\a_p_r_i_r_backups\DEV`, `\QA`, `\PROD`).

**What moves between trees.**

- Software: DEV to QA or PROD, only by a release and its receiver (section 11).
- Results and research data: between trees, only by `Copy_From_Backup` from a backup (section 11).
- Official results: the website to each tree, by each tree's own updater.
- The database software, and the files of your own that you list: with the software (section 13). A results database:
  never; each tree builds its own.
- Settings files (`ENVIRONMENT.ini`, `REPORT_SETTINGS.ini`) are never copied, installed over or written by a program
  (you may put back a tree's own settings from its own backup by hand). `BACKUP_EXCLUDE.ini` likewise, but for one
  thing: a copy of software from a PROD's backup into a QA brings PROD's (section 11.3).

**The rules that matter.**

- **Only you run the trees.** Neither AI nor the local runner runs anything in DEV, QA or PROD, and none of them
  contacts a lottery website.
- **A STOP is a STOP.** Read its message (section 9) before anything else. Nothing retries by itself.
- **Every replacement is backed up first.** If that backup cannot be made, nothing is replaced.
- **One command at a time per tree.** Every command takes the tree's lock, `records\TREE.lock`, before anything else
  and holds it to its end; a second command refuses while it exists. Taking no lock: `Who_Uses.bat` (reads only), the
  `DB` commands but `DB_BUILD.bat` (section 13), the comparison tool (reads only, refuses while a command runs) and the
  environment scripts (run by hand).
- **No command ends another process,** with one exception (RAT-141): a research job or `Run_Reports.bat` may end the
  worker processes it started itself in that run, only when one has failed or you pressed Ctrl+C, knowing them by
  the processes it started, never by name or number, and waiting until they have gone before it releases the lock.
- **Run commands from a plain command window,** after `cd /d` to the tree. Build a `.venv` only from a window with
  no Python environment active.
- **Nothing ever changes the PC's date, time or time zone.**

**A tree's folders.**

| Folder or file | What it holds | In Git (DEV) |
|---|---|---|
| `ENVIRONMENT.ini` | the tree's settings (section 5) | no |
| `ENVIRONMENT.example.ini` | the settings' form, each line explained | yes |
| `*.bat` at the root | the launchers, each a BAT that starts a program under `src\` (or, in DEV, `infrastructure\deploy\`); the environment scripts; `Run_Studies.bat`, the one list of the tree's studies (RAT-188) | yes |
| `OPERATIONS_MANUAL.md` | this manual | yes (the master) |
| `BACKUP_EXCLUDE.example.ini`, `BACKUP_EXCLUDE.ini` | the backup list explained; the tree's own, if made (section 7) | the example only |
| `REPORT_SETTINGS.example.ini`, `REPORT_SETTINGS.ini` | the report settings explained; the tree's own, if made (section 3) | the example only |
| `src\research\` | the engine: reading results, forecasting, scoring, OV-1, the job | yes |
| `src\reporting\` | the reporting part, with `studies\` (each study's files, for example `studies\E_068\`; RAT-188) | yes |
| `src\updater\` | the results updater | yes |
| `src\methods\` | the methods (Appendix B), `_shared\` helpers, `_common\` with `GAME_DEFINITIONS.json` | yes |
| `src\I_AM_INSTALLABLE` | DEV's approval of all but the methods and `DB` (`Make_Installable.bat INFRA`) | yes |
| `infrastructure\shared\` | what the commands, the backup, the installer, `DB` and the reports share in running a tree: its settings, its lock, the package list, the two installed records, the times shown | yes |
| `infrastructure\backup\` | making a backup, and your list of what it leaves out | yes |
| `infrastructure\installer\`, `infrastructure\deploy\` | DEV only: the installer that a release carries at its top, and DEV's own tools | yes |
| `source_data\` | the accepted results (`<GAME>_results_master.csv` and its ledger), `grabs\`, `backups\` | no |
| `results\research\<GAME>\` | each method's `forecasts.jsonl` and `scores.jsonl` (under `variants\`), the OV-1 series, `reports\`, the game's record `SCIENCE_IDENTITY.json` | no |
| `results\research\INFRASTRUCTURE` | the engine fingerprint the results were made with | no |
| `results\studies\<study>\` | a study's reports and log, this tree's own (never copied between trees) | no |
| `records\` | `TREE.lock` while a command runs; `JOB_LOG.jsonl`, one line a job; in QA and PROD `INSTALLED.json`, the installed record, and `INSTALLED_DB.json`, the record of the `DB` files a release or a copy put there | no |
| `DB\` | the results databases, their software and your own work with them (section 13) | all but the databases and their build reports |
| `.venv\` | the tree's Python environment | no |

**Research, and what runs a tree** (RAT-202). `src\` is the research: what calculates, scores and reports, and the job.
`infrastructure\` is what runs a tree, and no forecast, score or report depends on it. `infrastructure\shared\` and
`infrastructure\backup\` are the project's, as `src\` is: every install, and every copy of software, replaces them. Keep
nothing of your own in them, and give nothing else of your own the name `infrastructure`.

**The settings, the lists and the records.**

| File | Who writes it | What reads it |
|---|---|---|
| `ENVIRONMENT.ini` | you | every command, first |
| `BACKUP_EXCLUDE.ini` | you; a QA also takes PROD's with software (section 11.3) | every backup |
| `REPORT_SETTINGS.ini` | you | the reports |
| `DB\DB_INSTALL_PROJECT.ini` | the project, in DEV | `Make_Installable.bat DB`, `Make_Release.bat`, DEV's `DB_BUILD.bat` |
| `DB\DB_INSTALL_OWNER.ini` | you, in DEV | `Make_Release.bat` |
| `requirements.txt` | the script that installs the packages | the start of every command, `Make_Release.bat`, the installer |
| `records\INSTALLED.json` | an install, or a copy of software | the start of every command in a QA or a PROD but a backup; `DB_BUILD.bat`; the installer |
| `records\INSTALLED_DB.json` | the same, for the files of `DB` | `DB_BUILD.bat`, every backup, the installer |
| `results\research\<GAME>\SCIENCE_IDENTITY.json` | the research job | the job, `DB_BUILD.bat`, a copy of data |
| `src\methods\_common\GAME_DEFINITIONS.json` | the project, in DEV | the engine, the methods, the reports, the updater, `DB` |
| `RELEASE.json`, at a release's top | `Make_Release.bat` | the two start programs of that release |

**The fingerprints** (a SHA-256 over a set of files).

- **The engine's:** every file under `src\` outside the methods, the updater and the reporting part. A difference
  from `results\research\INFRASTRUCTURE` makes everything again, both games.
- **The reporting part's:** `src\reporting\`. Makes no forecast or score again; remakes the reports made with
  another.
- **A method's:** its own files and the helpers its `VARIANT.json` names. A difference from its stored lists makes
  that method again.
- **The database software's:** the files `DB\DB_INSTALL_PROJECT.ini` names. Makes nothing again; a database built by
  another says so when it is opened.
- **The updater's and the launchers':** decide only what may be installed and what the installed record checks;
  they make nothing again. In the installed record, "launchers" covers the launchers, `infrastructure\shared\` and
  `infrastructure\backup\` together. This manual is in no fingerprint that makes anything again.

**The master file of game definitions,** `src\methods\_common\GAME_DEFINITIONS.json`:

- holds what is fixed about each game: its first draw and date, each barrel's highest number, its profile names, and
  the two names the website uses in its results search;
- is read by the engine, the reporting part, every method and the updater through one reader; no copy, no default;
- **is not a setting:** the same in every tree, part of the engine's fingerprint, never edited in a tree; a change is
  made in DEV, reviewed, and released, and makes everything again once.

**The research job, in order:**

1. the start checks, with the lock (section 9.1);
2. look at the stored work it may change, before changing anything (W2, W3; section 9.2);
3. the whole tree's work deleted if the engine changed or `--rebuild-all` was given (both games);
4. then each game in turn: fetch with the updater (unless `--no-update`) and read the accepted results; make again
   what is out of date; forecast every draw without a forecast, the next draw included; score every forecast whose
   result is on file; make both OV-1 series; make the reports (`LAST`);
5. a line in `JOB_LOG.jsonl`; a backup; the lock released.

---

## 2. After each draw

Powerball is drawn on Thursdays, Oz Lotto on Tuesdays. After either, in PROD:

    cd /d G:\a_p_r_i_r_PROD
    Run_Research.bat

About four minutes when a draw or two is new; then, by itself, the databases (section 13), some minutes more.

**Check three things:**

1. Each game's `[MASTER]` line says **all matched**, and `added` is the number of new draws you expected.
2. Each game says `finished`, with `results on file through draw` the newest draw.
3. The last line is **`The job finished.`**

If the last line is anything else, read the warnings above it; **each is said again at the end** ("said again").
Section 9 has every message. The common ones:

| You see | Means | Do |
|---|---|---|
| `WARNING W5: <GAME>: THE RESULTS UPDATER DID NOT FINISH NORMALLY (Stop: results ... did not appear ...)` | the results page did not show the draws in time; nothing written for that game; no more fetching in that job; the job went on with the results it had | retry once, a while later: `Run_Results_Updater.bat`; if it adds draws, `Run_Research.bat --no-update`; if it stops the same way again, stop fetching and report it |
| `... (VERIFY FAIL: ...)` | a check failed (section 9.4) | do not retry; read section 9.4 |
| `... served a block/challenge page; nothing was bypassed` | the website refused the browser: a STOP | do not retry for a while; report it |
| `[MASTER] WARNING: <GAME>: RESULTS REPAIRED (W1). ...` (said again at the end: `WARNING (said again): <GAME>: RESULTS REPAIRED (W1). ...`) | the updater found the results pair damaged or missing and rebuilt it from the official history (section 9.4) | nothing; the job checks its stored work against the accepted results |
| `WARNING W5: <GAME>: <method>: its forecast for draw N failed ...` | one method failed; the rest went on | report it; it tries again next job |
| `WARNING W5: THE BACKUP AFTER THIS JOB WAS NOT MADE (...)` | the results stand; no backup | put the cause right (a full disk, the drive missing), then `Backup.bat` |
| `WARNING W5: <GAME>: THE REPORTS WERE NOT MADE (...)` | some or all of that game's reports were not made; the science stands. `ReportsIncomplete` names what was not (`Is it open in Excel?`) | close Excel or correct `REPORT_SETTINGS.ini`; then `Run_Reports.bat` |
| `WARNING W4: <GAME>: ...` | the reports' record or status file was rebuilt, or no record and no earlier reports were found | nothing, or the commands it names to bring back the rest |

Exit code: 0 finished cleanly; 1 not cleanly, or a game stopped; 3, 4, 5 belong to the worker processes (section 8).

**Catching up and first fill.**

- Catching up is automatic, however long the absence: every draw without a forecast or score is done.
- The updater asks for this month and the five before, and checks every draw against the tree's own. If the last
  accepted draw is older, it asks from that draw's date instead, in searches of about a year, at least two seconds
  apart, and says `CATCH-UP`.
- **A tree with no results and no trace of a game** is filled from the game's first draw (Powerball 1144, Oz Lotto
  1474): it says `FIRST FILL`, writes the results file and a ledger whose one line is version 1, `INIT`, and prints
  the file's SHA-256. To check a first fill, compare that SHA-256 with the `master_sha256` in another tree's ledger
  for the same last draw: they must be equal.
- **A tree that has held a game and lost or damaged its results files** is repaired from the official history,
  never filled blind (section 9.4, warning W1).
- Nothing is missing silently: what was fetched must include the tree's last accepted draw (or begin at the
  game's first), every accepted draw in the days asked for, run upward by one, and reach the newest draw due before
  today. A draw dated today is never required.

**What good output looks like** (an ordinary job; progress lines left out):

    RESEARCH JOB - START - 2026-11-28 11:31 - the PROD tree at G:\a_p_r_i_r_PROD
    About to work: POWERBALL, OZLOTTO
    POWERBALL: fetching new official results with the results updater
    [MASTER] POWERBALL: checked 26 overlapping draws (all matched), added 1, warnings 0
    POWERBALL: results on file through draw 1594; 64 methods in the tree
    POWERBALL: finished. Results on file through draw 1594; written: 64 forecasts, 64 scores, ...
    OZLOTTO: ...
    Making the backup of the PROD tree: 1,234 files, 1,600 MB before compression, of which 2 database(s) in DB are ...
      left out by BACKUP_EXCLUDE.ini: ...
        backup: 120 MB of the ZIP written; 20 s so far
    Backup made: T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261128_121921_after_job.zip
        it took 45 s
    RESEARCH JOB - END - 2026-11-28 12:19 - the PROD tree at G:\a_p_r_i_r_PROD
    The job finished.

After one new draw: one forecast and one score a method for that game.

---

## 3. Reading the results

**Where:** one folder a game, `<tree>\results\research\<GAME>\reports\`, with a `README.txt` naming every file.
Draws are named by the game's draw number (`d01593`); nothing is ordered or grouped by date.

| Where | File | What it is |
|---|---|---|
| `rankings\d<draw>\` | `rank_<GAME>_d<draw>_<sort>_<title>.txt` | a **ranking report**: every track at that draw, ordered by one sort; one a sort switched on (a method-table sort gives a METHOD RANKING) |
| `rankings\d<draw>\` | `rank_<GAME>_d<draw>.csv` | every track, every value of every measure, a rank for every sort |
| `rankings\d<draw>\` | `rank_<GAME>_d<draw>_hit_rates.csv` | MR16, the hit rates, with exact intervals |
| `rankings\d<draw>\` | `rank_<GAME>_d<draw>_methods.csv` | the method table: one row a method |
| `rankings\d<draw>\` | `rank_<GAME>_d<draw>.xlsx` | the **workbook** (below) |
| the folder | `rank_<GAME>_..._csv_columns.txt` | what each CSV column holds |
| `next\` | `next_draw_<GAME>_d<draw>.txt`, `.csv` | what each method forecast for that draw |
| `ov1\` | `ov1_prevailing_<GAME>.*`, `ov1_exploratory_<GAME>.*` | the two OV-1 series |
| the folder | `made_times.csv` | when each file was last made; `current`, or `NOT CURRENT:` and why |
| the folder | `REPORT_INVENTORY.json` | bookkeeping: which draws have reports and what from; no figure comes from it |

**What I want, and what I run** (in the tree; Appendix A has every option):

| I want | I run, or do |
|---|---|
| the new draw's reports | nothing: the job made them. Open the newest `rankings\d<draw>\` workbook, At a glance first |
| reports up to date without a job | `Run_Reports.bat` |
| one earlier draw's reports, with its workbook | `Run_Reports.bat DRAW 1593 --game POWERBALL` |
| every scored draw's reports | `Run_Reports.bat ALL` (`--workbooks` for every workbook: slow and large) |
| change which formats or text reports are made | copy `REPORT_SETTINGS.example.ini` to `REPORT_SETTINGS.ini`, change lines, `Run_Reports.bat` |
| know what a column means | the workbook's Legends sheet, or `rank_<GAME>_..._csv_columns.txt` |
| give up the complete set of reports | delete that game's `reports` folder with nothing running; the next run makes the latest draw's |
| look at a workbook while jobs may run | open a copy: Excel may stop a run replacing a workbook it holds open |

**Key ideas.**

- **They are print-outs.** Made from the stored forecasts, scores and results; nothing reads them back. Do not edit
  them; a missing one still asked for is made again at the next run.
- **A track** is one method's TOP ticket or its WORST ticket: for every draw each method ranks all the numbers; TOP
  is its seven most likely, WORST its seven least, from the same ranking (one Powerball each in Powerball). A useful
  method's TOP would beat luck and its WORST fall short. Lists of a method not installed, or held, are left out and
  named on the line `Foreign lists ignored:`.
- **The method table** holds the measures of a whole ranking (MR5, MR5.FROZEN, MR10, MR10.BOTTOM, MR11): one row a
  method, so a method is never counted twice.
- **Before and after:** every report counts the scored forecasts made before their result was on file and those
  made after. That is bookkeeping about this tree's files, not evidence that nobody could know the result; a
  forecast made again (after a change) is ordinarily "made after".
- **A ranking report selects nothing;** its order is descriptive. Each text report has: what it is (game, draw,
  tree, before/after counts); the yardsticks; the table (core columns, the sort's measure, a rank for every sort);
  the legend (every column, a worked example, the divisions, every tag, what the report does not say).
- **Main luck** is what fair draws give in main-barrel hits a draw: 7 x 7 / N, 49/35 = 1.400 for Powerball,
  49/47 = 1.043 for Oz Lotto; `PB luck` one in 20.

**The measures** (full words in `REPORT_SETTINGS.example.ini`, under every text report, on the Legends sheet).

| Measure | Counts | Games |
|---|---|---|
| MR0 | prizes by division, Division 1 first; a description, not a chance | both |
| MR1 | prize rarity: each prize worth its division's bits of surprise, in total; Z a bracket | both |
| MR1-T | the owner's top-division score, 0.90 x D1 + 0.07 x D2 + 0.03 x D3 wins a draw; no Z | both |
| MR4 | division events: `C.n` Division n or better, `X.n` exactly n, `B.2-3` Division 2 or 3, `ANY` any prize | both (D8, D9 Powerball) |
| MR7 | hits: `MAIN` main-barrel numbers drawn; `PB` the Powerball | both (`PB` Powerball) |
| MR16 | hit rates of each kind of success, exact 95 per cent interval; `M2`, `M3`, `M4` tests of their own | both |
| MR12 | main-hit information: each draw's bits of surprise of its count of main hits; Z a bracket | both, main barrel |
| MR8 | the longest run of consecutive draws with 3 or more main hits; coarse; a negative Z is a short run | both |
| MR17 | the whole ticket: `SUM` main plus Powerball hits; `EQ` both barrels an equal say | Powerball |
| MR5, MR5.FROZEN | a method: mean place of the numbers drawn in its whole ranking (approximate); in the stored frozen order (exact) | both, each barrel |
| MR10, MR10.BOTTOM | a method: the same weighted to the very top, or the very foot (approximate) | both, each barrel |
| MR11 | a method: TOP against WORST, an exact sign test of which had more hits | both, each barrel |

**Reading the figures.**

- **Sort names** end in what they order by: `.Z` against luck; `.RATE` a draw above luck; `.RAW` the total above luck
  or the measure's own value. Several sorts of one measure are one test. `.RATE` and `.RAW` are descriptions.
- **Z:** from the chances under fair draws of doing at least as well (`P_up`) and at most as well (`P_lo`), one
  signed Z: positive better than luck, negative worse. 0 is exactly luck; within about 1 either way is ordinary.
- **Yardsticks:** printed above every table: reference lines for a list fixed in advance and looked at once. These
  lists are looked at after every draw: they are not error bounds. With many tracks and measures a few large Zs are
  expected by luck alone.
- **Never average sigmas, ranks or chances across tracks or lists.**
- **The game's yardstick** counts every test of the game: 28 a track and 10 a method in Powerball, 21 and 5 in Oz
  Lotto. Approximate figures (MR5, MR10, MR10.BOTTOM) are counted, marked "(approx.)" and in italics; a line crossed
  by one is a description, not a crossing.
- **Not one plain number:** MR1's and MR12's chances and Z are a bracket of two bounds; a tail below 1e-290 is a
  bound (`<1e-290`); a chance too small for a CSV or Excel number shows `-`, its logarithm column still holds it;
  MR0 and MR1-T are not tested. `-` is undefined, never nought.
- **Tags:** `LOW_N` fewer than 30 scored draws; `grid as declared` every draw it should have forecast has a score;
  `selection unverified` some have none, with why; `RETIRED from draw n`; `order not resolved` a bracket overlaps
  another's; `provisional key` placed by one end of its bracket or bound.
- **A rank** is a place among all the game's tracks; shared only by an exact tie of the ranking keys, the next
  places then skipped (76, 76, 76, 79). Sorting a column yourself is not a rank: use the rank columns.

**The CSVs** hold everything, whatever is switched off: one row a track, every value, both tails and logarithms,
the Z and its bounds, a rank for every sort, every tag. Read by column name, never by position.

**The workbook,** nine sheets; no cell holds a formula; values to 16 significant digits (the CSV holds every digit):

| Sheet | Holds |
|---|---|
| `At a glance` | every track, the columns most worth a first look, the headline Z, counts of tests at 2 or more above and below luck, how to read it and the colour key |
| `Rankings` | the CSV as an Excel table with filters; opens in the order of `MR1-T.rank`; each measure's columns shaded as a group |
| `Methods` | the method CSV, set out as Rankings |
| `Hit rates` | the hit-rate CSV with filters |
| `Legends` | every column, measure, sort and tag, worked examples, what the colours mean |
| `Fair reference` | the game's rules and divisions, fair rates and expectations, the yardsticks |
| `<GAME> Numbers` | each method's forecast against the numbers drawn, matches highlighted; scores nothing |
| `Draw detail` | one row a scored draw of a track: its block of 50 draws, hits, division, running total above luck |
| `Draw detail (methods)` | one row a scored draw of a method: places of the numbers drawn, MR10 gains, TOP's hits less WORST's |

**Colours and shading** (aids to finding a column; never findings):

- Bright yellow: `MR1-T`, the owner's score. Orange rank columns: the agreed sorts (Powerball `MR7.MAIN.Z`, `MR1.Z`,
  `MR7.PB.Z`; Oz Lotto `MR7.MAIN.Z`, `MR1.Z`, `MR4.ANY.Z`). Pink: Powerball's `MR17.EQ.Z`.
- **The headline Z** (text colour, At a glance and Rankings): Powerball `MR17.EQ.Z` dark red with `MR7.MAIN.Z` dark
  blue beside it as the main-barrel cross-check; Oz Lotto `MR7.MAIN.Z` dark red. Dark red marks the headline, not an
  adverse result; dark blue text is not the blue fill.
- **Z shading,** by distance from nought either way: pale tan from 2, tan from 2.5, deep tan and bold from 3. **Blue
  and bold** is the rare alarm: an exact figure wholly beyond the game's yardstick, for a track "grid as declared".
  A bracket is judged by its end nearer nought; one spanning nought is not shaded; approximate figures are italic,
  never blue, unshaded under 30 scored draws.
- Under each table: the key, how many figures are shaded against what ideal independent figures would give "for
  scale" (an illustration, not an expectation), and the bold or blue ones in words. **Even pure luck shades some.**
- Numbers sheet: green a forecast main number drawn (and the Powerball drawn); blue (Oz Lotto) a forecast main number
  drawn as a supplementary; gold a prize; division `0` a scored forecast that won nothing.

**Which reports a run makes and keeps.**

- Every job ends each game by making its reports (`LAST`): every draw scored since they were last brought up to
  date, and always the latest.
- After `ALL`, every scored draw's reports are kept, and kept current: a change that alters every draw's figures
  (engine, reporting part, a method added or changed, a retirement, a result corrected, the sorts switched on, data
  copied in) makes them all again, about as long as the `ALL` (about 4 minutes in DEV). `Run_Reports.bat` says why
  (`reports held are stale: ...`).
- Workbooks kept: the latest draw's, and every draw's you asked for (`DRAW n`, `ALL --workbooks`).
- **Close Excel before a run.** A workbook Excel holds open is left as it was, marked `NOT CURRENT` in
  `made_times.csv`, and the run ends incomplete (`... Is it open in Excel?`). Never delete a `~$` file by hand;
  close Excel and run the same command again.
- Sizes and times (DEV, 30 November 2026): `LAST` about 13 seconds for both games; `ALL` about 4 minutes and about
  920 MB; a Powerball workbook about 3.2 MB; a tree backup with every draw's reports about 190 MB.

**`REPORT_SETTINGS.ini`.** Without one, every format is made and the default sorts have text reports.

    [formats]
    workbook = off

    [text_sorts]
    MR4.C.1.Z = on

- `[formats]`: `text`, `csv`, `workbook`. `[text_sorts]`: which sorts have a text report.
- A switch chooses what is written, never what is computed; the CSV and the workbook hold every measure; the
  yardsticks do not move.
- A name it does not know, a value other than `on` or `off`, or a name twice: refused, no report made, the message
  says what is wrong.
- Each tree has its own; never installed over or copied; in DEV, not in Git.

**The next-draw report:** each method's TOP and WORST numbers for a draw whose result is not yet on file: a record
of what it said beforehand, not a recommendation.

**The two OV-1 series** combine the methods' TOP and WORST main-barrel forecasts: six running evidence calculations
averaged into one score, a certified numerical lower bound, the same digits on every machine. Near or below 1: no
elevated evidence from this statistic.

- **Exploratory** (`ov1_exploratory_...`): every method on every draw it was scored on.
- **Second, or prevailing** (`ov1_prevailing_...`): each method only from the draw after it was first used in that
  tree (`IN_PLACE_SINCE`) up to its retirement draw; so it differs between trees. Until it starts: "starts at draw
  ...; no line yet". If a counting method lacks a forecast or score, it stops there (`WARNING W5: <GAME>: the second
  OV-1 series stops early: ...`, status line `BLOCKED: ...`) and resumes once the work is done.
- **Reference line 40:** if the draws were conditionally fair and the forecasts and the choice of which methods
  count were made without knowledge of the outcomes, the chance of the score ever reaching 40 would be at most 1 in
  40. The research does not establish those conditions. **Both series are exploratory; 40 is a reference line only;
  reaching it is not proof that anything predicts the draws.**

**If a result looks interesting:**

1. How many draws does it rest on (`LOW_N`)? Read its Z against the yardsticks and the shaded counts. Exact or
   approximate?
2. Look at the same track in other lists and its other readout; for a method, its other barrel and MR11. Did it
   build steadily or in one streak (Draw detail)?
3. Does it keep up on later draws, and in the second OV-1 series?
4. Note it; do not act on it. Anything worked out in a chat is "suggestive" only.
5. A real claim needs a separate, pre-registered study on future draws: a follow-on project.

---

## 4. Methods

**Family and variant.** A family (`E_009`) is one idea; a variant (`E_009/EXP_DECAY_5_6_V1`) is that idea with its
settings fixed. "Method" in the reports means a variant. Appendix B lists them all.

A variant's folder, `src\methods\<family>\<variant>\`:

| File | What it is | Written by |
|---|---|---|
| `method.py` | the entry point | the developer |
| `VARIANT.json` | title, games, minimum history, helper files used | the developer |
| `I_AM_INSTALLABLE` | the fingerprint it may be released at | `Make_Installable.bat` (DEV) |
| `IN_PLACE_SINCE` | the method's fingerprint and, for each game, the last draw this tree held when this version was first used here | the job |
| `I_AM_RETIRED` | only if retired: from which draw in each game, and optionally why | `Retire_Method.bat` |

- The small files are in Git in DEV; each tree keeps its own. Never edit `IN_PLACE_SINCE` by hand.
- **A changed method starts afresh** in each tree: its `IN_PLACE_SINCE` is written again and the second OV-1 series
  counts it from that tree's next draw. To keep an old version's record visible, add the new version as a new variant
  and retire the old one.
- **OV-1:** the exploratory series counts a method wherever it has scores up to its retirement; the second series
  from the draw after its establishment draw up to, not including, its retirement draw.
- A start file that cannot be read is written afresh and said (`WARNING W3`); a retirement file that cannot be read
  passes the method over, its work kept, until you put it right or settle it with `Retire_Method.bat` or
  `Reinstate_Method.bat` (`WARNING W3`; the run is not clean).

**Retiring and reinstating** (each tree by itself; Appendix A):

    Retire_Method.bat E_009/EXP_DECAY_5_6_V1 the reason in a few words
    Reinstate_Method.bat E_009/EXP_DECAY_5_6_V1

- A family can be named whole (`E_009`); `--show` says what would change and changes nothing.
- Retiring writes `I_AM_RETIRED` from this tree's next draw in each game; reinstating removes it: the method counts as
  if never retired (its start kept; its missed draws filled at the next job, marked as made after their results).
- Each makes one backup first and runs no job; the next job drops a retired method's lines from its retirement draw
  and fills a reinstated one's. A family with a member that fails its checks is refused whole.
- A retirement made by hand without a reason gets none added; the reports say "no reason was written".

**Adding a method (the method template, `method_template\` in DEV):**

1. Write its specification first (`METHOD_SPECIFICATION_TEMPLATE.md`); it is reviewed.
2. Copy the inert payload `payload\E_990\` to `src\methods\E_0nn\`, dropping `.txt` from each file.
3. Adapt it at its `KEEP`, `ADAPT` and `REMOVE AND REPLACE` marks; replace the demonstration's science in every
   `TEMPLATE_DEMO_ONLY` block and remove every such mark (the suite fails while one is left under `src\`).
4. Copy `tests\test_research_method_template.py` as the method's own test; add its known answers.
5. Run the suite and the interface check (Appendix A, `diagnose.py`): it ends `INTERFACE CHECK PASS (not a proof of
   the science)`. Only its known answers and the reviewer's reading prove its science.
6. Commit for review; DEV computes it at its next job; it reaches QA and PROD only flagged and released.

**Which methods use a helper:** `Who_Uses.bat _shared\occurrence_counts_v1.py` (reads only).

---

## 5. Settings, Python and worker processes

**The settings file, `ENVIRONMENT.ini`** (one in every tree; written by you from `ENVIRONMENT.example.ini`, in which every
setting is switched off by a `;` until you take it away and write the tree's own value; never copied, installed over or
rewritten by a program):

    [environment]
    role = PROD
    backup_root = T:\a_p_r_i_r_backups\PROD
    pc = 3900X
    workers = 10
    spread = auto

| Line | Meaning | Needed |
|---|---|---|
| `role` | `DEV`, `QA` or `PROD`; the tree's folder name must end in it | yes |
| `backup_root` | a real local folder outside the tree; made at the first backup if missing | yes |
| `pc` | the PC this file was written for (letters, digits, hyphens) | yes |
| `transfer_root` | where DEV's `Make_Release.bat` writes a release when no folder is named | no |
| `workers` | the number of worker processes (below) | no (default 2) |
| `spread` | `auto` or `off` (below) | no (default `auto`) |
| `instance` | a short word, only for two trees of one role sharing a PC or a backup folder | no |
| `experiment_db_root` | the folder, outside the tree and its backups, where the experiments keep their databases and reports, each in a folder of its own | no (an experiment that needs it refuses and says so; nothing else is stopped) |

- The file names no tree's folder: the tree is the folder its launchers lie in.
- Refused, plainly, with nothing done: a missing or unreadable file; the earlier form that named all three trees
  (write it afresh from the example); a folder whose name does not end in the role; a relative path, a link or
  junction, a network place, or a file where a folder should be.
- `experiment_db_root`: on the 3900X `D:\a_p_r_i_r\EXPERIMENT_DB\DEV` (or `\QA`, `\PROD`), on the i5
  `E:\a_p_r_i_r\EXPERIMENT_DB\PROD`. **No backup of a tree holds what lies there:** keeping it safe is yours to do.
- If `pc` is not this PC, every command warns (`WARNING W6`: check the workers, the backup folder and `.venv`) and
  goes on.

**The list of required packages** (RAT-170, RAT-171). `install_upgrade_dependencies_into_venv.bat` lists, one commented
line each, the packages the project and its tests require directly, **without versions**: numpy, scipy, selenium,
threadpoolctl, xlsxwriter. Pip brings what they need. It is the one place they are listed: each run writes them, one per
line, to `requirements.txt` beside it, the file the other programs read. To add or remove one: edit the `.bat` in DEV,
run it there, commit both files, flag INFRA, release. **No Python version and no package version is prescribed, compared
or warned of anywhere:** which Python and which versions a tree uses are your choice.

- The script (a plain `.bat`, always using the tree's own `.venv` Python) upgrades pip first, then installs the
  five, ready-made packages only, fresh downloads (`--no-cache-dir`), with pip's ordinary resolution: with no word
  (or `INSTALL_UPGRADE`, or `UPGRADE`) it also upgrades them and everything they use (`--upgrade-strategy eager`);
  `INSTALL` installs only what is missing (pip may still change a package it brings in, if it needs to); `VERIFY`
  installs nothing (and does not upgrade pip). Then it checks that every required package is installed and that
  `pip check` passes: otherwise `NOT READY`, a failure, never "done". It ends `SUCCESS: this .venv has every required
  package, and they are consistent.` It says which Python the `.venv` runs, and writes its record of what is
  installed (`transitory_data\dependency_snapshots\installed_packages.txt`, overwritten each run), for provenance
  only.
- Every command checks at its start that each required package is installed and warns of each one missing
  (`WARNING W6`), never refusing. Another Python, other versions and packages beside the five are never mentioned.
- A different Python or other package versions can change results, or make something fail; you accept that, and
  any such fault is dealt with if and when it happens. A package change alone makes nothing again.

**Making a tree's `.venv` again** (damaged, or a new Python), from a plain window with no environment active:

1. `cd /d` to the tree; delete its `.venv` folder.
2. `create_venv.bat`. It makes the `.venv` with the Python Windows finds as `python` (the first on your PATH), and
   says which.
3. `install_upgrade_dependencies_into_venv.bat`. It must end
   `[DEPS] SUCCESS: this .venv has every required package, and they are consistent.`

A rebuilt `.venv` changes no fingerprint: nothing is made again.

**Changing Python, or upgrading packages** (your own steps; no software change, no release, no recalculation):

- **A new Python:** install it; then, in each tree you want on it, make its `.venv` again as above. (A Windows
  installer of a patch release, such as 3.15.3 over 3.15.2, replaces the old one in place; nothing is promised about
  what that does to an existing `.venv`, so make each again.) A tree, an old backup or old software left on an older
  Python or older packages may need them to run.
- **Newer packages:** run `install_upgrade_dependencies_into_venv.bat` in that tree.
- Each job's log records the Python and package versions it used; the comparison tool (section 6.3) reports any
  difference between a backup's and a tree's, as information only.

**Worker processes.** A research job and `Run_Reports.bat` do their heavy calculations (the methods' forecasts, the
OV-1 factor tables, the fair-law walks, a many-draw run's report files) in worker processes they start after they
hold the lock. The command itself writes every file, in the same order: **the results do not depend on the number of
workers or where they run** (proved by the project's comparison rules at 1, 2, 4, 8 and 10 workers).

- **`workers = n`:** default 2 (1 on a one-processor PC); 1 starts no worker process; at most the processors this
  Python may use, never more than 30. Recommended: the 3900X `workers = 10`, the i5-4670 `workers = 4`; 8 is the
  conservative choice on the 3900X; 12 is allowed but not recommended. Changing it needs no rebuild.
- **`spread = auto`:** on a 64-bit Windows PC whose processor has two or more groups of cores sharing a level-3
  cache, each worker is allowed only the logical processors of one physical core, one worker to a core as far as
  the cores allow, dealt evenly over the cache groups. Left alone: one level-3 cache (the i5-4670), cores of two
  kinds, more than 64 logical processors, a layout Windows reports inconsistently, or not 64-bit Windows.
  `spread = off`: Windows places the workers. Any other word is refused. Placement changes where work runs, never a
  result; the command's own process is never placed.
- **Four start lines:** `WORKERS:` (the number, the spread, where each came from, the command's process ID);
  `AVAILABLE:` (the processors and layout); `REQUESTED:` (the plan, or `not placed:` and why); `APPLIED:` (what was
  done: VERIFIED, UNVERIFIED or NOT PLACED, with the workers' process IDs). A placement asked for and not every
  worker VERIFIED: a line for each, "a partial placement is not a verified balanced run"; the job carries on.
- **Task Manager** shows one `python.exe` for the command and one a worker; some may be idle.
- **Progress** once a minute: tasks calculated and delivered, and how long each task in flight has been out.
  Nothing is ever ended for being slow.
- **Times:** each phase says its calculation time summed where its tasks ran (not elapsed time); the job log keeps
  them. No calculation time is ever in a forecast, a score, a series line or a report (a line's `time` is only when
  it was computed: the proof's `TIME`).
- **Measured** (the 3900X, 10 workers, spread auto, real data, 7 December 2026): a rebuild of both games 872 s; every
  report with every workbook 356 s.
- **If a worker fails** (dies, cannot start, or sends an answer that fails the checks), the command stops at once,
  ends its workers, waits until they have gone; what was written stands; a research job writes its job-log line and
  **makes no backup**. Exit code 3. Run the same command again.
- **Ctrl+C, a lock kept, overheating:** section 8.

---

## 6. Changing the software, and the proof that a change moved no science

### 6.1 The path of a change

All software is written in DEV, in Git, and reaches QA and PROD only by a release (section 11).

1. **Develop and test in DEV,** with DEV's own Python: the test suite (Appendix A). On this PC the last full run was
   1301 tests in 1392 seconds (TASK_T048), one skipped (a POSIX-only test whose case others cover); the suite has
   grown since (1386 tests on 14 December 2026, in the cloud).
2. **Run DEV's own job:** `Run_Research.bat --no-update`; look at its totals.
3. **Flag what is ready:** `Make_Installable.bat ALL INFRA`, and `DB` too if the database software changed; commit
   the flag files. A flag records the files'
   fingerprint; change a file afterwards and it will not be released.
4. **Release and install:** `Make_Release.bat` in DEV; then `Install_Release.bat` from the unpacked release, into
   each tree (section 11).

QA is where you try things, not a compulsory gate: you may install to PROD without QA; the backup first is the
protection.

**What each change makes again,** in each tree, at its next job:

| What changed | Made again | Time (3900X, 10 workers) |
|---|---|---|
| a method's own files | that method's whole history, both games | a small part of a full fill |
| a helper shared by methods (`_shared\`, a family's core) | every method using it (`Who_Uses.bat`) | depends |
| the engine (`src\` outside methods, updater, reporting), `GAME_DEFINITIONS.json` included | everything, **both games**, even with `--game` (the other game is filled by the next job that works it) | about 15 to 30 minutes (observed 15 and 26) |
| the reporting part (`src\reporting\`) | no forecast or score; every report held | `LAST` seconds; after `ALL` about 4 minutes |
| the updater, a launcher, the environment scripts, anything in `infrastructure\`, this manual, the database software | nothing | none |

A rebuild prints one `REBUILD:` line saying why.

### 6.2 Checking a change

- A change meant to leave results alone: a job that makes again what it made before gives the same totals and the
  same OV-1 values to the last digit. Equal totals are a summary, not proof: for proof, compare every record with a
  backup (6.3).
- A change meant to change results (a correction, a new method) needs its own mathematics checked and its own
  tests; equality with the old results proves nothing there.

### 6.3 The proof that a change moved no science (DEV only; binding)

**When:** before a pull that changes the engine, and before any change meant to leave the results alone.

**FOR RAT-202 (infrastructure in a folder of its own) THE ORDER IS ANOTHER: do not follow the steps below for it.** You
will have a step sheet; it goes by section 10 of `exchange\Claude_Infrastructure_And_Research_Plan_v0_2_20261230.md`:

1. Look, in each tree, whether anything called `infrastructure` or `infrastructure.py` is there already.
2. `Backup.bat` in DEV, then the pull. **After the pull run nothing in DEV, nor helper 1,** until step 3 has passed.
3. The rehearsal on throwaway trees under `D:\DELETE_ME`, by the runner.
4. In DEV: the study E_68's reports aside (below); `Run_Research.bat --no-update`; then the comparison (step 5 below)
   with the backup of step 2: SAME.
5. Only then the approvals, `Make_Installable.bat INFRA` and `Make_Installable.bat DB`, and the release; then QA, the
   PRODs.

**The study E_68, once in every tree:** in DEV after the pull, in the others after the install, and before that tree's next
job, move its earlier reports aside. They are kept, in a folder beside it. Each report names the SHA-256 of the study's
program, whose import lines the move changed, and the study goes on only from a report of the same program (its README,
"CONTINUITY UNCERTAIN"). At its next run it makes a new report to the last draw on file, and goes on from that; the earlier
reports are not made again, so keep them. In the tree's own folder (if the first line says that the folder is there
already, stop):

       md results\studies\E_068_before_RAT_202
       move results\studies\E_068\E68_STUDY_POWERBALL_to_*.* results\studies\E_068_before_RAT_202\
       move results\studies\E_068\E68_STUDY_OZLOTTO_to_*.* results\studies\E_068_before_RAT_202\

Then `Run_Studies.bat`, and compare each game's newest CSV, moved and new, when both end at the same draw: `fc /b <the
moved one> <the new one>` must find no differences. (The proof, SAME, does not look at this study.) If the step is
forgotten, every job ends with a WARNING that names E_68, the study makes no new report, and nothing is harmed. If a
tree ever goes back to a release of before RAT-202, move the new reports out and these back.

**Keep the backup of step 2** until every tree has the release: a backup made later, of a tree that is part way, does
not take its place. (This part goes when RAT-202 is in every tree.)

**The order for every other change, each step on your own go,** in DEV, from a plain command window
(`cd /d E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV`):

1. **Back up DEV:** `Backup.bat`. Note the name it prints (`Backup made of the DEV tree at ...: <path>`).
2. **Take the new software:** `git pull`.
3. **Flag the infrastructure:** `Make_Installable.bat INFRA`; commit the flag file.
4. **Make everything again:** `Run_Research.bat --no-update`. It prints `REBUILD:` (the engine changed), takes about 15
   to 30 minutes at 10 workers (observed 15 and 26), and ends by making the reports (`LAST`). `--no-update` is
   required: the accepted results must be the same file in the backup and in DEV.
5. **Compare:**

       .venv\Scripts\python.exe -I -B infrastructure\deploy\compare_science_with_backup.py DEV_3900X_20261130_101500_on_demand.zip

   with the name from step 1 (or a full path).
6. **MEASURE** (when the reporting part changed): `Run_Reports.bat`, `Run_Reports.bat ALL`, then
   `Run_Reports.bat ALL --workbooks`; note each run's duration, each game's `seconds:` line and each `reports`
   folder's size. Then, unless you want every draw's workbook kept, delete both games' `reports` folders (nothing
   running) and run `Run_Reports.bat ALL`.
7. **Only then** QA and PROD, from a release.

**The pass criteria, all of them:**

- the last line `RESULT: SAME` (exit 0);
- the two engine fingerprints (the backup's and DEV's) different, where the engine changed;
- the methods line ending `missing 0, unexpected 0, changed 0`;
- nothing missing, unexpected or changed in any record;
- `TIME` used on every forecast and score line (an OV-1 line records no time): this shows everything really was
  calculated again;
- **no allowance ever widened to obtain SAME.**

Keep the whole output: it is the record of the proof, the Python and package versions included. **Anything else is a
STOP:** nothing is released or installed; keep the backup; report the whole output.

**What it compares** (it reads only: writes nothing, takes no lock, refuses while a command runs in DEV):

- **the methods:** which methods DEV holds, and each one's `IN_PLACE_SINCE` and `I_AM_RETIRED` files, byte for
  byte. Nothing may differ here.
- **each game's records:** every method's forecast and score lists and both OV-1 series, header and line by line;
  every field exactly, by type as well as value (`true` is not `1`), except these five, each only in its one
  allowed direction:

| Name | Field | May change | Why |
|---|---|---|---|
| `TIME` | a forecast's or score's `time` | to any time | when it was computed; nothing reads it |
| `COMPUTED_IN` | a forecast's or score's `computed_in` | to this tree's own role, folder and PC only | a line made again is computed here, on this PC |
| `RESULTS_FILE` | `results_version`, `results_sha256` | from a version the game's ledger records to the version on file now only | the results file it was computed with; what the method saw and what was scored are compared exactly |
| `MADE_LATER` | a forecast's `target_result_on_file` | false to true only, for a draw whose result is on file now | bookkeeping, not part of the forecast |
| `AUDIT_SPLIT` | an OV-1 line's `audit` | whole counts, none negative, same total, only from before to after the result and to this tree | the line's content is compared exactly |

- A list whose lines do not ascend by draw is not compared. The reports are not compared (they are print-outs).
- It prints how often each rule was used, the engine fingerprints in the backup and in DEV, and the Python and
  package versions each last job recorded (`records\JOB_LOG.jsonl`), saying loudly where they differ.

| Its last line | Exit | Do |
|---|---|---|
| `RESULT: SAME: ...` | 0 | check every criterion above |
| `RESULT: DIFFERENT: ...`, after `MISSING`, `UNEXPECTED` or `CHANGED` lines | 1 | do not install; keep the backup; report the whole output |
| `RESULT: NOT COMPARED.`, after `REFUSED: ...` | 2 | read why (results differ: the job was not run with `--no-update`; a command running; the backup not DEV's or not found; a list unreadable or not ascending); not a result: do not install |

---

## 7. Backups

| | Tree backups | Your full-project backup | Your copying script |
|---|---|---|---|
| What | one tree, a plain ZIP | the whole repository folder, `.git`, both `.venv` and DEV's results | a copy of the repository and a cumulative copy of the backup folders |
| Made by | every job at its end; before retire and reinstate; `Backup.bat` | your `backup_a_p_r_i_r.bat` | your `0-Backup-DO_COPY.bat` |
| Where | the tree's `backup_root` | `U:`, checked copies on USB drives | your other drives |
| Checked | written whole before it is named | read back, SHA-256 checked | not by checksum |
| Restored by | the restore checklist (section 11.4) | by hand | by hand |

- **Names:** `<ROLE>_<PC>[_<instance>]_<date>_<time>_<why>.zip`, for example
  `PROD_I5-4670_20261215_203000_after_job.zip`; `<why>` is `after_job`, `before_retire`, `before_reinstate` or
  `on_demand`.
- **A backup takes minutes where large databases lie in `DB`,** since each is compressed again every time. Every backup
  says how much there is and what is left out, then every 20 seconds how far it has come, then how long it took.
- Written under a temporary name and named only when whole; **never written over** (a number is added if the name is
  taken); never deleted by the system: delete old ones yourself.
- A backup needs only the settings, the tree's own Python and the lock: it works when the software, the environment
  or the definitions are in trouble. It holds no `.venv`. If `.venv` cannot run, copy the tree's folder by hand.
- **DEV is not restored from a tree backup:** its software is in Git; its results come back by its job, from your
  full-project backup, or by a copy of data from a PROD's or a QA's backup (`Copy_From_Backup`, section 11.3).
- **Without a list of yours a tree's backup holds its `DB` folder whole, every results database in it included.** It
  copies files as they are: close whatever has a database open before a job or a backup, and delete the databases you
  have finished with (section 13).
- **What a backup leaves out is yours to say, tree by tree: `BACKUP_EXCLUDE.ini`** (RAT-200). Copy
  `BACKUP_EXCLUDE.example.ini`, which explains itself, to that name beside it, and take the `;` from the lines you want:

      [Files]
      DB\AV_*.sqlite
      DB\DB_*.sqlite

  - Only what lies in `DB`, and the reports (`results\research\<GAME>\reports`), can be left out. All else always goes
    in, and in `DB` so do the files an install or a copy put there, the two install lists, and, before an install or a
    copy, everything but databases and reports: whatever is about to be replaced is in the backup made just before.
  - **The games' databases can hold research tables of your own,** which `DB_BUILD.bat` cannot make again. Before you
    leave the databases out, keep a copy of those outside the tree (`DB_SAVE.bat` makes a sound one).
  - A line that is wrong, or a list that cannot be read, leaves nothing out, and the backup says so. The list never
    stops a backup, and changing it makes nothing be calculated again. No list: nothing is left out.
  - **A tree put back by hand from a backup without its reports** needs `Run_Reports.bat ALL` before its databases are
    built, or they hold the latest draws' reports only.
- Run your full-project backup and copying script with the trees idle (it refuses while DEV's lock exists).

---

## 8. Ctrl+C, a lock kept, and removing a left lock (binding)

### 8.1 Ctrl+C during a research job or `Run_Reports.bat`

1. **Press Ctrl+C once and wait** for the command to end. Do not press it again: a second press at the wrong moment
   can cut the ending short before the workers are proved gone, and the lock being gone is then no proof that they
   are.
2. If CMD asks `Terminate batch job (Y/N)?`, answer `N`, so the launcher finishes.
3. Read the last lines and the exit code. The ordinary ending: the workers ended, the lock released,
   `... - END - stopped by the owner (Ctrl+C)`, exit code 4. Pressed while the games are worked: no job-log line and
   no backup; pressed later, the last line says which of the two was already done. Run the same command again to
   continue.
4. **If it is not clear the command ended** (no `END` line): start nothing more in that tree. In Task Manager's
   Details view, with the Command line column, look for a `python.exe` of that tree (the start lines give this run's
   process IDs), and see whether `records\TREE.lock` is still there. In any doubt, keep the last lines and ask Claude
   first. **Never end processes by their name.**
5. Do not press Ctrl+C during an install or a copy (section 11).

### 8.2 A worker that cannot be proved to have ended (exit code 5)

- The command keeps the tree's lock, marks it, says `THE TREE'S LOCK IS KEPT`, and ends with exit code 5.
- **The rare case (RAT-154):** a worker's process handle names another process. The command then sets, sends and
  ends nothing through that handle; it keeps and marks the lock at once (even a second Ctrl+C cannot release it);
  its window may not return to the prompt by itself. **Do not remove the lock: ask Claude first,** with the last
  lines.
- Otherwise: section 8.4. The job's process and every worker's, by their numbers in the start lines, must be gone
  before `records\TREE.lock` is deleted by hand.

### 8.3 If the processor overheats and you must act at once (the owner only)

- End one worker whose process ID you have matched in the start lines of the run in front of you, never by name;
  or, when no worker can be matched, shut the PC down from the Start menu; holding the power button is the last
  resort. A forced power-off can affect files anywhere on the PC.
- Either way it is a STOP, not a completed job: before any further job, confirm how the command actually ended (its
  last lines, if any survived, and the tree's lock). Do not wait for a reply to protect the PC.

### 8.4 How to remove a left lock by hand

A tree's lock is the one file `records\TREE.lock`. While it is there, every command that takes the lock refuses in
that tree (`REFUSED: a process of this tree is running: ...TREE.lock exists`). A command that ends normally removes
its own lock; one killed, or ended by a forced shutdown, leaves it. No program removes another's lock: only you, by
hand, and only after these checks. **A lock must never be removed while the command that holds it, or a job or
worker of it, still runs.**

1. **Ask Claude first, and remove nothing,** whenever anything points to a process that could not be identified or
   proved ended: the words `THE TREE'S LOCK IS KEPT`, a worker's handle naming another process, a window that has
   not returned to the prompt, a lock file that cannot be read or looks incomplete, start lines missing or incomplete
   (so you cannot name every process of the run), or any doubt. This holds whatever the exit code, and whether or not
   the lock file holds a `KEPT:` line (its absence proves nothing: writing it can fail).
2. **Read the lock file,** from the tree's folder, checking where you are:

       cd /d G:\a_p_r_i_r_QA
       cd
       type records\TREE.lock

   (`cd` must print that tree's folder). Its first line says what took it, when, the process number of the command,
   and a key, for example `research job; started 2026-12-07 18:59; process 18684; key ...`. The command and its job
   are one process; for a job started by an installing command (`--under-lock`), the number is the installer's.
3. **Check that every process of that run has ended.** From the run's own lines take the command's process number
   (the `WORKERS:` line, `job process <number>`) and the workers' (the `APPLIED:` line, `processes ...`), with the
   lock file's number. In Task Manager's Details view, with the Command line column, none of those numbers may be
   there, and no `python.exe` whose command line names that tree's folder. An empty or missing `APPLIED:` list is
   not a proof: with any number you cannot account for, ask first. If one is still there, wait; never end a process
   to make this check pass (8.3 is the one exception).
4. **The trees locked:** every command of this edition locks only its own tree.
5. **Delete only that one file,** from the folder checked in step 2 (no wildcard, nothing else in `records\`, never
   the folder), then check:

       del records\TREE.lock
       if exist records\TREE.lock (echo LOCK PRESENT) else (echo NO LOCK)

6. **What next:** for `Run_Research.bat`, `Run_Reports.bat`, `Run_Results_Updater.bat` or `Backup.bat`, once the
   cause is put right, run the same command again (a job carries on from what was stored). For `Retire_Method.bat`
   or `Reinstate_Method.bat`: follow the words it printed and keep the backup it made; if they are missing or
   unclear, ask Claude first.

---

## 9. Messages, exit codes, and when the results updater stops

**Kinds of message.**

- **Information:** ordinary work, said plainly.
- **Warning (`WARNING Wn:`):** the command did its work, but something abnormal was found or repaired; said at once
  and again at the end; the run's last line says "clean" only if nothing is unsettled.
- **Recoverable failure:** part of the work was not done; the message says what, and a retry or a fix finishes it.
- **STOP or REFUSED:** the command stopped. Read the message before anything else; it names any backup made first.
  Nothing retries by itself.

### 9.1 The start of every command

In this order, before any work of its own; a refusal or STOP here ends the command with exit code 2 and changes
nothing:

1. **the settings file** (section 5): missing, unreadable, the earlier form, or the folder not ending in its role:
   `REFUSED`;
2. **the tree's own Python:** the command must run in the tree's `.venv`: otherwise `REFUSED`;
3. **the lock:** taken now and held to the end (`REFUSED: a process of this tree is running: ...`);
4. **in QA and PROD, the installed software against its record** `records\INSTALLED.json`: any difference, a
   missing record, or software that cannot be read: `STOP: THE INSTALLED SOFTWARE DIFFERS FROM ITS RECORD (...)`,
   naming what differs. Remedy: the release's installer again, a restore of the tree's own backup, or a fresh tree.
   `Backup.bat` still works. Your own notes in the tree's copy of this manual never stop it;
5. **the environment against the list:** each required package not installed a `WARNING W6`, never a refusal (no
   version is compared);
6. **the game definitions:** missing or faulty: `REFUSED: ...GAME_DEFINITIONS.json: ...`.

A backup makes steps 1 to 3 only, so a tree in trouble can always be backed up.

### 9.2 The numbered warnings

| Kind | What | Raised by | Run still clean? |
|---|---|---|---|
| W1 | official results repaired from the official history (9.4) | the updater | yes, once accepted |
| W2 | calculations made again because a list was changed outside a job, or could not be read or used | the job | yes, once made again |
| W3 | a method's start or retirement differs from the job's last record (a plain notice, no cause claimed, nothing put back: the files as they stand govern); a start file that could not be read or written (written afresh); a retirement file that cannot be read (the method passed over, its work kept) | the job | not with an unreadable retirement file |
| W4 | the reports' record or status file rebuilt; or no record and no earlier reports found (the commands that bring back the rest are named) | the reports | yes |
| W5 | work owed and not finished: a failed method, the updater not finished, the second OV-1 series stopped early, reports not made, the backup not made | the job, the reports | no |
| W6 | a package the list requires is not installed, or the settings name another PC | the start | yes |

A game's first run says "no earlier reports were found" as information, not W4: a first run is no loss.

### 9.3 Messages

| Message (start of it) | Kind | Meaning | Do |
|---|---|---|---|
| `The job finished.` | done | everything finished | nothing |
| `REBUILD: ...` | information | something is made again, and why | nothing; expect a longer job |
| `The job finished, but not cleanly: work is owed (W5: ...)` (exit 1) | warning | something unsettled | read the warnings said again above it |
| `A STOP is a STOP: at least one game did not finish ...` | STOP | a game could not be worked | read the lines above |
| `<GAME>: STOPPED: <GAME>: stored work cannot be reached ...` | STOP | a stored file is there but cannot be read; nothing of that game was changed | put the drive or permissions right; run again |
| `REFUSED: the whole tree's stored work is to be deleted ..., but ...` | REFUSED | an engine change or `--rebuild-all`, and a file to be deleted cannot be read: nothing deleted, the engine's marker left | put it right; run again |
| `<GAME>: STOPPED: ...<GAME>_results_master_ledger.csv: ... nothing is repaired for you ...` (exit 1; after `REFUSED` from `Run_Reports`) | STOP | the engine's reader refuses the results pair (its ledger's last line is not whole and valid); with `--no-update` the job stops that game, as the reports do | run the job without `--no-update` (the updater repairs it, 9.4), or section 9.4 |
| `[MASTER] ...` lines | updater | see 9.4 | 9.4 |
| `REFUSED: a process of this tree is running: ...TREE.lock exists` | REFUSED | another command holds the lock, or one was killed and left it | wait; section 8.4 |
| `STOP: THE INSTALLED SOFTWARE DIFFERS FROM ITS RECORD ...` (exit 2) | STOP | 9.1 step 4 | the installer again, a restore, or a fresh tree |
| `REFUSED: ...` (any other, exit 2) | REFUSED | the settings, the Python, a path, a typed option | read it; it says what to put right; nothing changed |
| `THE JOB STOPPED: its worker processes failed: ...` (exit 3) | STOP | a worker died, could not start, or failed the checks; no backup | run again; if it recurs, report the words after `failed:` |
| `REPORTS - END - ... THE RUN STOPPED: its worker processes failed ...` (exit 3) | STOP | the same for the reports | run again |
| `... - END - stopped by the owner (Ctrl+C) ...` (exit 4) | information | the ordinary ending of Ctrl+C | run again to continue; section 8.1 |
| `... THE TREE'S LOCK IS KEPT ...` (exit 5) | STOP | a worker not proved ended | section 8.2 |
| `<GAME>: ... calculation time ... (not the job's elapsed time)` | information | a phase's time on the workers | nothing |
| `REPORTS - END - ... every report asked for is made and current.` (exit 0) | done | | nothing |
| `WARNING W5: <GAME>: INCOMPLETE: ... not made: ...` (exit 1; said again at the end) | recoverable | each output named was not made; it is tried again next run | put it right; run again; if it fails again, report it |
| `... could not be replaced (...). Is it open in Excel? ...` | recoverable | Windows refused to replace a file (perhaps Excel holds it); marked `NOT CURRENT` | close Excel; run again; never delete a `~$` file |
| `<GAME>: REFUSED: ... Its existing reports cannot be certified current ...` | REFUSED | `REPORT_SETTINGS.ini` wrong, a `DRAW` not scored, the results unreadable, or no record of the science (never run `Run_Research.bat`) | read it; the other game's reports are still made |
| `<GAME>: THE REPORTS WERE NOT MADE (...)` (`Run_Reports`, exit 1) | recoverable | a fault in the reporting part; its traceback follows | report it with the traceback |
| `<GAME>: reports held are stale: ...` | information | reports made from something since changed; made again | nothing |
| `<GAME>: switched off in ...REPORT_SETTINGS.ini: ...` | information | which formats are off | nothing, if meant |
| `REFUSED: ...GAME_DEFINITIONS.json: ...` (exit 2) | REFUSED | the master file of game definitions missing or faulty | never edit it in a tree: in DEV restore it from Git; elsewhere install again |

**Exit codes** (`echo %ERRORLEVEL%` straight after a command):

| Command | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| `Run_Research.bat` | finished | not cleanly, or a game stopped | refused | workers failed | stopped by you | lock kept |
| `Run_Reports.bat` | all made and current | incomplete, or one game refused | refused | workers failed | stopped by you | lock kept |
| `Run_Results_Updater.bat` | done, or nothing new | a check failed, or a conflict | STOP | refused | - | - |
| `Backup.bat` | made | - | refused, or not made | - | - | - |
| `Retire_Method.bat`, `Reinstate_Method.bat` | done, or nothing to do | part done (named) | refused, nothing changed | - | - | - |
| `create_venv.bat` | made | refused (a `.venv` already there, among others) or failed (Appendix A) | - | - | - | - |
| `install_upgrade_dependencies_into_venv.bat` | every required package installed, `pip check` passed | not ready | refused | - | - | - |
| `compare_science_with_backup.py` | SAME | DIFFERENT | not compared | - | - | - |
| `Make_Installable.bat` | done | not everything flagged | refused | - | - | - |
| `Who_Uses.bat` | some method uses it | none does (not a failure) | refused | - | - | - |
| `Make_Release.bat` | made | - | refused, nothing written | - | - | - |
| `Install_Release.bat`, `Copy_From_Backup.bat` | done (a fresh tree: no job), or completed and the job clean | completed, the job not clean (or it refused at its start) | refused, nothing changed | completed, the job's workers failed | completed, the job stopped by you | completed, the job kept the lock |

The two receivers have two more: **6** not finished, paused for the environment (do the instructions it gives, then
the same command again); **7** failed after a change: the tree's lock is kept and the backup made before the change
is named (choose: the same command again, the lock first removed by section 8.4; a restore; or a fresh tree).

### 9.4 When the results updater stops (binding)

**The pair.** A game's accepted results are two files in `source_data`: `<GAME>_results_master.csv` and
`<GAME>_results_master_ledger.csv`, whose last line names the results file by its SHA-256. Everything that computes
from the results (the job, the reports) reads them through one reader, which makes the same check of the ledger's
last line as the updater.

**What the updater finds first,** for each game by itself (the other game is not touched); the first row that fits
decides:

| # | What the tree holds | What the updater does |
|---|---|---|
| 1 | a link, a junction, a hard link, a folder where a file should be, or a path it cannot read, at either file or its folders | **a true stop:** nothing fetched, written, repaired or deleted; `[MASTER] VERIFY FAIL: ...` names it (exit 1) |
| 2 | a results file and ledger that pass the whole verification together | **the ordinary update** |
| 3 | a **credible** results file (a valid series from the game's first draw), and a ledger that is missing, cut short, not a ledger, or names other bytes | **a repair, comparing the held file first** |
| 4 | no results file, or one not credible, and a **trace** of the game (an earlier accepted file kept, a ledger, any file of the game's research or reports) | **a repair, with nothing held to compare** |
| 5 | no results file, no ledger, no trace | **the first fill** (`FIRST FILL`) |

A download or a half-written file (`.part-`) is not a trace: an interrupted first fill is simply a first fill again
at the next run; nothing needs deleting by hand.

**The ordinary update:** fetches from the usual window or the last accepted draw's date; every fetched draw the tree
holds must equal the tree's: **a difference STOPS that game** (a conflict, below) and replaces nothing; new draws
must follow on; then one ledger line (`NO_CHANGE` or `UPDATE`), read back and checked.

**A repair (rows 3 and 4):**

1. The whole history is fetched again, from the game's first draw, and kept; the usual checks of what was fetched.
2. Row 3: every held draw must be among those fetched and equal: **a missing or differing held draw STOPS** (a
   conflict); nothing is replaced.
3. The results file is written and the ledger continued with one `REPAIR` line if its last line is sound, otherwise
   written afresh at version 1; nothing earlier is rewritten or made up. Read back and verified.
4. **`[MASTER] WARNING: <GAME>: RESULTS REPAIRED (W1). Found: ...`**, said at once and again at the end
   (`... said again: WARNING: ...` by the updater alone; `WARNING (said again): ...` in a job): what was found, that
   the whole history was fetched again and accepted as ledger version n, and what it was compared with (the held
   file; or the newest earlier accepted file kept, naming the draws that differ or could not be compared; or that
   none was left). Never compared with a download.
   - When the ledger is written afresh at version 1, the earlier ledger's history is no longer available, and a
     comparison may be impossible even though an earlier file that could not be used is still there.
   - A repair gives no assurance that the file now equals the one that was lost: only that it is the whole official
     history, fetched and verified now.
5. Nothing is made again because of the repair: the job checks its stored work against the accepted results at its
   next run, as always. The ledger's version number is a count of accepted lines, not science.

**A conflict** (an ordinary update or a repair): `VERIFY FAIL` (exit 1), naming each held draw that disagrees (held
value and fetched value). **It is not proof that the official results changed. Nothing was replaced; the download is
kept as evidence.** Your choices:

1. wait, and run again later;
2. if you decide the website is right: delete or move away the results file; the next run fetches the whole history
   and compares it with the earlier accepted files kept (W1);
3. for a PROD whose official results really changed: start a fresh tree (section 11.4).

**What it keeps and tidies** (only its own files, in `source_data\backups` and `source_data\grabs`, while it holds
the lock): the newest five earlier accepted results files of a game; the newest download; no half-written file. Older
ones are removed and named (`[MASTER] removed ...`); one that cannot be removed (open elsewhere) is left, said, and
tried again next time; it never fails a run. Nothing else there is touched; a backup ZIP is never opened or removed.

**Other updater messages:**

| Message (start of it) | Kind | Do |
|---|---|---|
| `[MASTER] STOP: ... block/challenge page ...` (exit 2) | STOP: the website refused the browser; nothing bypassed or written | do not retry for a while; report it |
| `[MASTER] STOP: ... did not return draw N ..., the last accepted draw`, `... accepted draw(s) dated in that range`, `... the weekly rule dates before ...` (exit 2) | STOP: what was returned does not cover what it must; no accepted file changed; the download kept | run again later (a draw may not be published yet); if it recurs, report it |
| `[MASTER] STOP: ... must begin at draw N ...` (exit 2) | STOP: a first fill or repair did not get the game's first draw: the website may no longer show the whole history; nothing accepted | report it |
| `[MASTER] VERIFY FAIL: ... appeared while the first fill (or the repair) was being made ...` (exit 1) | a ledger appeared during the run; nothing added to it | run again: the fill or repair is made again |
| `[MASTER] VERIFY FAIL: ...part-<number> is already there ...` (exit 1) | harmless: a leftover with this run's process number | delete it yourself; run again |
| `[MASTER] REFUSED: ... the last accepted draw, N, is dated ..., which is after this PC's date ...` (exit 3) | the PC's clock is behind the results; nothing fetched or changed | check the PC's date yourself (nothing here ever changes it) |
| `[MASTER] FILE ERROR: ... (is a file open in another program?)` | a results file could not be written | close the other program; run again: the next run checks the pair first and repairs it if needed |
| `[MASTER] REFUSED: ...` (any other, exit 3) | a wrong option, or the tree is not right | read it; correct the command |
| `RESULTS UPDATER - END - <time> - it did not finish (exit code N) ...` | the last line after any failure | read the `[MASTER]` line above; the next run checks each pair before anything else |

**If what you see fits none of this, or you are not sure:** make a backup (`Backup.bat`), change nothing in
`source_data`, and ask Claude first with the message and a listing of `source_data`. Never edit or delete a
method's `IN_PLACE_SINCE` to "start a game afresh": ask first.

---

## 10. The first install (binding; each step on its own GO)

The first install of the new release replaces today's trees. Its commands and the fresh-tree checklist are in
section 11.

1. **DEV, by the order for a change of the engine** (section 6.3):
   1. `Backup.bat` with today's software; note the name it prints.
   2. Take the new software from Git.
   3. Write `ENVIRONMENT.ini` afresh from the new example, with `workers` and `spread` (section 5).
   4. Rebuild `.venv` to the list (`create_venv.bat`, then the installer; section 5).
   5. `Make_Installable.bat INFRA`; commit the flag file.
   6. `Run_Research.bat --no-update` (both games calculated again once, about 15 to 30 minutes at 10 workers).
   7. **The proof:** `compare_science_with_backup.py` with step i's backup, passing every criterion of section 6.3.
      Anything else is a STOP: nothing released or installed; the whole output reported; no allowance widened.
   8. Then the ordinary run. DEV's data, status files and backups are kept.
2. **DEV:** `Make_Release.bat`; unpack the ZIP whole (section 11.1).
3. **The 3900X's QA:** a last `Backup.bat` with today's commands; its Scheduled Tasks off; rename its folder so its
   name no longer ends in `_QA` (today's launchers then refuse); make an empty `a_p_r_i_r_QA`; the fresh-tree
   checklist (section 11.4); its first ordinary run fetches both games and calculates everything; accepted by that
   job, both games.
4. **The 3900X's PROD:** the same.
5. **The i5's PROD:** Python and Chrome installed first; then the same, with `workers = 4` proposed in its
   settings, accepted by its first job.

Nothing is carried over from the old trees, and no old backup is converted; the old trees and their backups stay,
used only with their own old commands, until you choose to delete them. Each fresh tree's methods count from the draw
after its first history; its forecasts for past draws read as made after their results.

---

## 11. The release, the receiver and the checklists

### 11.1 A release

- **Made in DEV only:** `Make_Release.bat [folder]` (Appendix A). It refuses unless DEV's infrastructure is approved as
  it stands (`Make_Installable.bat INFRA`: the engine, the updater, the reporting part, every root file and the
  installer), DEV's `.venv` matches the list, and neither of the two `DB` lists has a fault (section 13). It writes one
  file, `RELEASE_<PC>_<date>_<time>.zip`, never over a name; nothing lies beside it. A method not approved as it stands
  is left out, its status still listed; so is the database software if it is not (`Make_Installable.bat DB`), and the
  release says so.
- **What it holds:** DEV's approved software and every method's status (active or retired, a retirement's reason in
  DEV's words); the database software, if approved; and the files your own `DB` list names, as they stand. Never DEV's
  data, settings, draw numbers, start or retirement files.
- **Normally use the latest approved release**, and keep release ZIPs in a transfer folder on each PC, for example
  `D:\DELETE_ME\a_p_r_i_r_transfer`, a folder you clear from time to time (advice; older
  releases stay usable for recovery, with `--older` where they are older than what a tree last applied).
- **Unpack it whole** into a new short folder outside every tree (for example `D:\DELETE_ME\RELEASE_...`): in that
  folder, `tar -xf "<the ZIP>"`. On any error: delete the partial folder and unpack again (or use another ZIP). Never
  unpack over an earlier release, or into a tree. Keep release folders outside every tree.
- **Its own check:** each start program checks the unpacked release whole (every file against `RELEASE.json` and
  DEV's approval) before anything of a tree is read or changed. A release that fails is refused whole: delete the
  folder and unpack again. It does not check the ZIP's own SHA-256, paths or CRCs, and says so
  (`Install_Release.bat --check`).

### 11.2 Install_Release

From the unpacked release, `Install_Release.bat <target> [--show] [--older]` (Appendix A). The target is an empty
folder whose name ends in `QA` or `PROD`, a fresh folder paused for its environment, or an established tree of that
role; anything else, a locked tree, or DEV is refused.

**It runs in two stages.** Stage 1 runs on this PC's own Python (the one the `.bat` finds), with nothing but
Python's standard library, so it works before the tree has a `.venv`. Stage 2 runs on the target's own `.venv`
Python, and only when that environment is ready; stage 1 starts it for you. You type one command either way.

1. **Stage 1** checks the release, the target and `--older`, and asks the target's `.venv` its versions.
   - **The environment's pause:** if the tree has no settings file or no `.venv`, or its `.venv` lacks a package
     the release's list requires, it shows a preliminary plan (the full plan cannot be shown until the
     environment is ready; `--show` stops here, writing nothing), takes the tree's lock, backs up an established
     tree, puts in only the five environment files (and, in a fresh folder, the example settings files),
     releases the lock and ends
     `NOT FINISHED` (exit 6) with exact instructions. Do them, then the same command again (the same window will do:
     `create_venv.bat` leaves nothing active). No program makes, fills or deletes a `.venv` by itself. The record the
     dependency script writes in the tree (`transitory_data\dependency_snapshots`) is expected there and does not upset
     the pause.
   - No Python or package version ever causes a pause, and packages beside the required ones are never mentioned
     (RAT-170). The receiver checks only that each required package is installed; it does not itself check that the
     packages' dependencies are consistent (the tree's `install_upgrade_dependencies_into_venv.bat` checks that,
     also with `VERIFY`).
   - Otherwise it hands over to stage 2.
2. **Stage 2** runs only on the target's own `.venv` Python (any other is refused). It makes every check again and
   shows its plan: what will be installed, held back (named, with why) or left alone; statuses changed; what the
   tree's job will calculate again. `--show` stops here. Stage 2 never pauses: if it finds the environment not
   ready (at the start, or again under the lock), it refuses, changing nothing.
3. It takes the tree's lock and works the plan out again. If anything differs from the plan shown (the tree changed
   meanwhile), it refuses, changing nothing: run the same command again. Otherwise it backs up an established tree
   before any change, a change of the installed record alone included.
4. It installs: DEV prevails within what the release brings; a method the release does not name is left alone; a
   retired method is never added to a tree that lacks it; a method whose new helper would change another method is
   held back; a method nobody can vouch for refuses the install (nothing deleted). Statuses follow the release: its
   retired method is retired here from this tree's next draw, with the release's reason; its active method retired
   here is reinstated; the same in both is left untouched, with its own reason.
   **In `DB`** it touches only files that a list names: each one that arrives is put in place, whatever lay there;
   one the project no longer supplies is removed (but left, and named, where it may be yours); one you no longer list
   stays. Your databases and unlisted files are never touched. The plan names every replacement and removal. If the
   release carries no database software and the tree has some, the plan says that what the tree keeps may not start with
   the new software: a release that carries it puts that right. If a file of yours takes the place of a project file
   and no database software came in the same release, a box says that `DB_BUILD.bat` will refuse in that tree until
   a release brings it.
5. It verifies the tree against the installed record it is to have, then writes that record (only if it changes),
   and (an established tree with results) runs the tree's own job
   without fetching, under its lock. A fresh tree gets no job: your first ordinary `Run_Research.bat`.

An older release than the tree last applied needs `--older`. The same release again does only what is left. A failure
after a change keeps the lock (exit 7), and so does a tree's job that cannot be started after the change. Do not
press Ctrl+C during an install: it is said, and the receiver goes on waiting for the tree's job. A refusal names the
fault, then numbered steps for the whole install with a complete example command (if Python or a start file is
missing, or Python is too old, the refusal names its remedy and points to this section instead).

### 11.3 Copy_From_Backup

From any unpacked release, `Copy_From_Backup.bat <backup.zip> <target> data|software|both [--show] [--older]`, or
`--check <backup.zip> [<tree>]` (Appendix A). It runs in the same two stages as `Install_Release` (11.2). Stage 1, on
this PC's own Python, checks the backup's paths and CRCs and unpacks it ONCE, into a new folder beside the release
folder (`STAGED_...`, made by this command for itself), which both stages use and which is normally removed when the
command ends, whatever its outcome; if it cannot be removed, the command says so and names it for you to delete. It
checks the backup's role and the scope, its software against the installed record it carries, the target, `--older` for
software, and the target's environment. Stage 2, on the target's own `.venv` Python, checks everything again but the
ZIP itself, the backup's results pairs and records among them, and works the plan out again under the lock. No code
from the backup is run. A refusal names the fault, then numbered steps for the whole copy with complete example
commands.

| From | Scope | Into | The backup must show |
|---|---|---|---|
| a PROD's or a QA's backup | `data` | DEV | both games' pairs accepted; each game's record agreeing with its work; the engine's marker |
| a PROD's backup | `data` | a QA | the same |
| a PROD's backup | `software` | a QA | an installed record its software matches; both games' pairs accepted |
| a PROD's backup | `both` | a QA, or a PROD (the old tree, or an empty `_PROD` folder, through the pause) | both |

- **Data** brings both games' accepted pairs, the lists, both OV-1 series, each game's record and the engine's
  marker; never software, settings, logs, `.venv`, the updater's kept files or the reports. **Software** brings
  `src\` (with start and retirement files), `infrastructure\shared\` and `infrastructure\backup\`, the root files and
  the installed record, one line naming the backup: a trusted snapshot; DEV's next release has the last word.
  **Software also brings the `DB` files that the backup's own record names:** the project's as one whole approved set
  or not at all, yours one by one as they stand in the backup; never a database or a file no list named. A box, in the
  plan and at the end, says so if the tree will not be a full clone of the backup's `DB` software. The tree keeps its
  settings, report settings, logs and reports. **A QA takes PROD's `BACKUP_EXCLUDE.ini` with the software,** an empty
  one too, since it is to be like PROD; the plan says so beforehand. If PROD's backup holds none, and in every other
  copy, the tree keeps its own.
- It shows both games' last draws on each side and any draw that differs. Older data or software needs `--older`.
  Then the tree's own job, without fetching; its notices about starts and retirements are expected.
- **A copy of software that stops part way** (exit 7, the lock kept): when nothing of the tree is running, remove the
  lock (section 8.4) and run the same command again. If it then refuses because the folder is no longer an established
  tree (it stopped after the old `src\` was taken away and before the new one was put there), start afresh in an empty
  folder as for a new tree, or restore the backup it made before the change (section 11.4). A backup does not hold what
  your `BACKUP_EXCLUDE.ini` left out, nor a database kept outside the tree.
- **Use the newest release's `Copy_From_Backup`.** One of a release before RAT-202 does not know `infrastructure\`: it
  refuses software from a newer backup, with `--older` too, and refuses to bring data into a newer tree. **A refusal
  that the software "differs from its record" can therefore mean two things:** the tool is too old, or the software
  really is damaged or changed. Run the same command again with the newest release's tool. If it still says so, the
  backup or the tree is not sound: use another backup, or install the newest release again. Never edit a record to get
  past it.
- **Two kinds of tree or backup cannot give their software to another,** though nothing is wrong with their results: one
  from before RAT-202 that holds files of its own in `infrastructure\shared\` or `infrastructure\backup\`; and one taken
  back with a release from before RAT-202 and `--older`, which leaves those two folders behind. For the first, move your
  files out of those two folders in the tree the backup was made of, and make a new backup: never change a backup. For
  the second, install the newest release again, then make a new backup. The way back from a release is the backup made
  before it.
- **`src\` and `infrastructure\`, and every folder in `src\`, `infrastructure\shared\` and `infrastructure\backup\`,
  must be real folders of the tree.** An install, and a copy of software, replaces what is in them. If one is a link or
  a junction to another place, or a file is where one of the four must be, both refuse before anything is changed or
  backed up, and name it. Remove the link itself, never what it points to.
- **The environment:** a copy of `software` or `both` pauses for the environment as an install does (11.2), the
  environment files taken from the checked backup. A copy of `data` alone never pauses: if the target's `.venv` is
  not at the tree's own list, it is refused with instructions (rebuild the `.venv` with the tree's own environment
  scripts, then the same command again).
- `--check <backup.zip>` says what a backup is, on this PC's own Python: its role and instance word, its release,
  each game's last draw as its results file gives it (read as text, not a check of the pair), the PC and the time
  from its name, the engine of its calculations, a lock inside; "unknown" where a fact cannot be read. It says that
  its results pairs were **not** checked. `--check <backup.zip> <tree>` also has each game's pair checked by that
  tree's own `.venv` Python (any tree you name whose `.venv` can run the reader; no data of the tree is read or
  changed), or says the pair check was not completed, and why; it still ends 0 then, because the backup's own check
  succeeded: put right the reason it gives and ask again. Neither normally changes anything or leaves anything behind.

### 11.4 The checklists

- **Maintenance:** before an install or a copy, unpack the release (11.1); switch the tree's Scheduled Tasks off and
  see that no job of it is running; switch them on when it has finished.
- **A fresh tree:** unpack the release; make an empty folder whose name ends in its role; `Install_Release.bat
  <folder>`; at its pause write `ENVIRONMENT.ini` from the example (role, backup folder, this PC, `workers` and
  `spread`: section 5), run `create_venv.bat` and `install_upgrade_dependencies_into_venv.bat` in the folder; the
  same `Install_Release.bat` again; then your first ordinary `Run_Research.bat` (it fetches both games' whole
  history). Its first reports are `LAST`: `Run_Reports.bat ALL` if you want every draw's.
- **A seed, if you choose it** (after that install, before the first run): `Copy_From_Backup.bat --check <backup.zip>
  <the fresh tree>` on a PROD's backup; go on only if it says that BOTH games' pairs are accepted; copy its two results
  files and two ledgers into the fresh tree's `source_data`. No calculations are copied. If the website stops that first
  run, it stays stopped: there is no fallback.
- **A restore:** tasks off, no job running; choose the backup (its role alone does not prove it is this tree's);
  `Copy_From_Backup.bat --check <backup.zip> <a tree whose .venv is ready>` it, from any unpacked release, and compare
  its role, release and pairs with what you expect; rename the tree aside; unpack the backup into an empty folder of the
  tree's name, never over a live tree; build `.venv` to the list in the restored dependency script; review the settings
  (another PC: adjust them); if the backup left the reports out (section 7), `Run_Reports.bat ALL`; then
  `Run_Research.bat --no-update`; then the ordinary run. A damaged backup: use another, or start fresh. DEV: your
  full-project backup or DEV's own backup, then Git.
- **A move:** tasks off, no job running; move the folder; delete and rebuild `.venv`; adjust the settings (the PC,
  the backup folder) and the tasks; run. Nothing is made again because of the move.
- **A left or kept lock:** section 8.4; then run again, restore, or start fresh, as you choose.

---

## 12. Standards

- **The science that never changes:** method-facing N-1 (a method sees only the draws before its target); games never
  pooled; TOP and WORST from one ranking; the draw number the only scientific time axis.
- **File form:** every text file is UTF-8 without a byte-order mark, lines ending CRLF, the `.jsonl` lists and the
  job log included (the UTF-8 amendment, RAT-142, replaced the earlier LF exception for them); text that is ASCII by
  definition (the lists' records, the results files) stays ASCII. A reader refuses a file that is not UTF-8, begins
  with a byte-order mark or holds a NUL, naming the file and the byte. Git converts nothing. Standards:
  `doc\FILE_FORM_STANDARD_v0_2.md` and `doc\FILE_FORM_STANDARD_Amendment_UTF8_v0_3.md`; DEV's checker
  `infrastructure\deploy\file_form.py`. The updater keeps its own reading and writing of its files (RAT-148); the
  engine's reader guards everything computed from them.
- **Opening the files:** Notepad++ or Notepad read them as UTF-8. Save as "UTF-8", never "UTF-8-BOM". Excel reads a
  double-clicked CSV in the old Windows encoding; every CSV here is ASCII today; if one ever is not, use Data, From
  Text/CSV, File Origin "65001: Unicode (UTF-8)".
- **Coding practices:** `doc\CODING_PRACTICES_v0_1.md`; every code commit says "coding practices met" or lists the
  exceptions.
- **The records:** `exchange\DECISIONS\DECISION_LOG.md` holds every decision.

---

## 13. The results databases (`DB`)

Each game can have a results database: one SQLite file, built from the tree's own stored science, that you question
with SQL and work in. **The guide is `DB\DB_README.md`,** beside the commands; what every field means and how the
tables join are in the two documents of each game there. In short, from the tree's `DB` folder:

    DB_BUILD.bat BOTH
    DB_QUERY.bat POWERBALL examples\01_missing_history.sql
    DB_OPEN.bat POWERBALL

- **It stands apart from the research.** A build reads the stored science and writes only in `DB`; it makes no
  forecast, score or report again. Only `DB_BUILD.bat` takes the tree's lock.
  What you find in a database is suggestive; results count from the reviewed programs.
- **After a clean job `Run_Research.bat` calls `DB\DB_BUILD_AND_RUN_AV.bat --if-needed`** (the owner, 28 December 2026):
  a new database of each game whose newest one no longer matches the tree, and nothing where all five comparisons say
  `matches`; then the study AV on the real draws, unless `DB` has a finished report of the same draws that holds as
  much. By hand, without the word, it makes both anew. The job's backup is made BEFORE these, so they are in the next
  one. In DEV one new draw of both games leaves about 1.5 GB: delete what you have finished with. While a game's
  report inventory is missing or cannot be read, its database never matches, so EVERY job builds that game's again;
  opening it then says `report inventory  not loaded`.
- **Each build makes a new file and leaves earlier databases alone,** your research in them included. Your own SQL can
  change one, and `DB_QUERY.bat` with `--memory --save` can replace the original; to keep both, use `--save-as` with a
  fresh name. **Keep every database's name ending in `.sqlite`:** Git, a release and an install know a database by it.
  You delete the ones you have finished with; until then each is in every backup of the tree, unless you leave them out
  (section 7).
- **A database holds the ranking reports its tree holds, where they are current and valid.** A tree that has only its
  latest draws' reports gives a much smaller database (a third of the size in December 2026), with the science whole,
  and `DB_BUILD.bat` and every opening then say so in a box of asterisks, with what to do. For every draw's reports:
  `Run_Reports.bat ALL` once in that tree (from then on every run keeps them all: Appendix A, `Run_Reports.bat`), then
  `DB_BUILD.bat`.
- **`DB_MOVIE.html` plays the draws as movies.** `DB_BUILD.bat` makes it again after each build, and `DB_MOVIE.bat`
  whenever you like, always under that name. Open it in a browser and choose the game. It is for looking only.
- **`DB\AV` holds the study AV, average vectors:** `AV_RUN.bat`, run by `Run_Research.bat` where it is needed, and by
  you at any time. It makes databases and a report of its own in `DB`, about 150 MB, which every backup of that tree
  carries until you delete them or leave them out (section 7). `DB\AV\AV_README.md` says how to run it and how to ask
  its databases questions.
- **Two lists in DEV's `DB` folder say what travels** (11.1 to 11.3): `DB_INSTALL_PROJECT.ini`, the database software,
  approved by `Make_Installable.bat DB`; and your own `DB_INSTALL_OWNER.ini`, which needs no approval and which no
  approval touches. In a file's name `*` and `?` stand for other characters; one that finds nothing is only a warning.
  A fault in either list stops `Make_Release.bat`, naming the line.
- **In a QA or a PROD, `DB_BUILD.bat` refuses** if the database software there is not the set that was installed.
  Remedy: install a release that carries it. Your databases stay usable meanwhile.

---

## Appendix A. Command reference

Every command works on the tree its file lies in, after the start checks of section 9.1. Run it from that tree's
folder (`cd /d <tree>`). `[ ]` optional; `{ a | b }` choose one; `...` may repeat. Every launcher is a BAT: it finds
the tree's own Python and starts the command's program (`src\research_command.py`, or in DEV
`infrastructure\deploy\dev_command.py`) with its word. The four environment scripts are plain BATs alone (RAT-171).

**Every command shows its times** (from 26 December 2026): when it started, first; when it ended and how long it took,
last. `Install_Release` and `Copy_From_Backup` do too; only the four environment scripts do not. These lines stay on
the screen when you send a command's print-out to a file, and are not in the file. For example:

```
Run_Reports - START
Started 2026-12-26 14:02:07.412.
...
Started 2026-12-26 14:02:07.412; ended 2026-12-26 14:06:19.873; elapsed 000 00:04:12.461.
Run_Reports - END
```

An elapsed time is days, hours, minutes, seconds. `Run_Research.bat` runs the studies and builds the databases, so
theirs lie inside its own. If you press Ctrl+C and answer Y to "Terminate batch job", the end is not shown. The times
come from `infrastructure\shared\command_times.py`; a tree without it runs its commands without them.

### Run_Research.bat (every tree)

```
Run_Research.bat [--game {POWERBALL | OZLOTTO | BOTH}] [--no-update]
                 [--rebuild family/variant ...] [--rebuild-all]

  The research job: fetches new results, makes again what is out of date, forecasts, scores, makes both
  OV-1 series and the reports (LAST), logs the job, makes a backup.

  --game G             Work one game only. Default: BOTH.
  --no-update          Leave the updater out; work on the results the tree holds.
  --rebuild F/V ...    Delete these methods' results and make them again.
  --rebuild-all        Delete every stored result OF BOTH GAMES; make again those of the games worked
                       (about 15 minutes for both at 10 workers). The game not worked is filled by the
                       next job that works it. Accepted results (source_data) are never deleted.
  --under-lock KEY     Given only by the receiver (section 11). Never type it.

  Then (RAT-188): after a job that ended with 0, unless help was asked for, it runs Run_Studies.bat
  (the studies, below); otherwise one line says why the studies were skipped. Its exit code is always
  the research job's own, whatever the studies did.
  Then, after the studies: DB\DB_BUILD_AND_RUN_AV.bat --if-needed, which builds a game's database only
  if its newest one no longer matches the tree, and then, if that ended well, runs the study AV, only
  if there is no finished report of the same draws that holds as much. A WARNING line says so if either
  did not end well.

  Exit: 0 finished, 1 not cleanly or a game stopped, 2 refused, 3 workers failed, 4 Ctrl+C, 5 lock kept.

  Examples:
    Run_Research.bat
    Run_Research.bat --no-update
    Run_Research.bat --game OZLOTTO --rebuild E_009/EXP_DECAY_5_6_V1
```

### Run_Studies.bat (every tree; RAT-188)

```
Run_Studies.bat

  Runs this tree's studies one after another, from the list inside it: today E_68 (the collective
  two-wave law on the ring; its README is src\reporting\studies\E_068\README_E68_STUDY.md). Each study
  takes the tree's lock, in a QA or a PROD then checks the installed software, then reads this tree's
  accepted results (both games, whatever game the job before it worked; nothing fetched), writes only
  under its own results\studies\<study>\ folder, and prints a few plain lines: for E_68 the forward
  test first, then the exploratory past reading, for example
    E_68 POWERBALL through 1596. Forward test, 3 draws: now -0.105 bits, peak 0.000 bits: the 10-bit
    threshold has not been reached.
  A study that does not end cleanly gets a WARNING line, and the next study still runs.
  Run_Research.bat calls it after every clean ordinary job (not the job an install or a copy runs, and
  not Run_Reports.bat); run it yourself at any time (about a minute).
  To switch a study off: in DEV, put rem in front of its one line in Run_Studies.bat, and release.
  Never edit the list in an installed tree.

  Exit: 0 every study switched on ended cleanly (or none is on), 1 any did not.

  Example:
    Run_Studies.bat
```

### Run_Results_Updater.bat (every tree; only you run it)

```
Run_Results_Updater.bat [--games {POWERBALL | OZLOTTO | POWERBALL,OZLOTTO}] [--months-back n]
                        [--browser {chrome | firefox}] [--pause seconds]

  Fetches official results from www.lotterywest.wa.gov.au only, checks them against the tree's, and
  updates, repairs or first-fills each game (section 9.4). Keeps the download in source_data\grabs and
  the file it replaces in source_data\backups. The job runs it for you; run it by itself only to retry.

  --games G        Which games. Default: both.
  --months-back n  The least number of months before this one to fetch and check, 0 to 60: more
                   overlap. Never needed to catch up, never limits one. Default: 5.
  --browser B      Which installed browser it drives, headless. Default: chrome.
  --pause s        The least seconds between two pages; may only lengthen it. Default: 2.

  Exit: 0 done or nothing new, 1 a check failed or a conflict, 2 STOP, 3 refused.

  Examples:
    Run_Results_Updater.bat
    Run_Results_Updater.bat --games OZLOTTO --months-back 11
```

### Run_Reports.bat (every tree)

```
Run_Reports.bat [{LAST | DRAW n | ALL [--workbooks]}] [--game {POWERBALL | OZLOTTO | BOTH}]

  Makes the reports from what the tree has stored: no forecast, score or OV-1 line; fetches nothing.
  Every run also remakes whatever is stale or missing, the next-draw and OV-1 print-outs and the README.

  LAST             Default. Every draw scored since the reports were last brought up to date, and
                   always the latest. What every job does.
  DRAW n           Draw n's reports, kept, with its workbook if that format is on. Needs one game.
  ALL              Every scored draw's reports; from then on all are kept current.
  ALL --workbooks  The same, with a workbook for every scored draw (slow and large).
  --game G         One game, or both. Default: BOTH.

  Exit: 0 all made and current, 1 incomplete or one game refused, 2 refused, 3 workers failed,
        4 Ctrl+C, 5 lock kept.

  Examples:
    Run_Reports.bat
    Run_Reports.bat DRAW 1593 --game POWERBALL
    Run_Reports.bat ALL --game OZLOTTO
```

### Backup.bat (every tree)

```
Backup.bat

  Makes a backup of this tree now: <ROLE>_<PC>[_<instance>]_<date>_<time>_on_demand.zip in the tree's
  backup_root, without what BACKUP_EXCLUDE.ini leaves out (section 7). Says how far it has come. Needs only
  the settings, the tree's Python and the lock. No options.

  Exit: 0 made, 2 refused or not made (the reason is printed).
```

### Retire_Method.bat, Reinstate_Method.bat (every tree)

```
Retire_Method.bat {family/variant | family} [reason in a few words] [--show]
Reinstate_Method.bat {family/variant | family} [--show]

  In this tree only (section 4): retires from this tree's next draw in each game, or reinstates. One
  backup first; no job is run; the next job acts on it.

  --show    Say what would change; change nothing.

  Exit: 0 done or nothing to do, 1 part done (what was changed is named; run it again),
        2 refused (nothing changed).

  Examples:
    Retire_Method.bat E_009/EXP_DECAY_5_6_V1 superseded by V2
    Retire_Method.bat E_009 --show
    Reinstate_Method.bat E_009/EXP_DECAY_5_6_V1
```

### The environment scripts (every tree; run by hand, from a window with no environment active)

```
create_venv.bat
install_upgrade_dependencies_into_venv.bat [{INSTALL_UPGRADE | INSTALL | UPGRADE | VERIFY}]

  create_venv.bat    Makes this tree's .venv with this PC's Python (whichever version; it says which),
                     and leaves it inactive. Never overwrites, deletes or repairs one. Exit 0 made;
                     1 refused (a word given, another environment active, a .venv already there, no
                     Python found: nothing made) or failed (a part-made .venv may be left: look,
                     delete it yourself, and run again).
  INSTALL_UPGRADE    Default; UPGRADE is the same. Upgrades pip, then installs the required packages
                     and upgrades them and everything they use, ready-made packages only, then checks.
                     No version is prescribed.
  INSTALL            Upgrades pip, then installs the required packages that are missing; upgrades none.
  VERIFY             Installs nothing; checks. Each word writes requirements.txt and the record.
                     Exit 0: every required package installed and pip check passed; 1 not ready;
                     2 refused (a wrong or second word, or no .venv: nothing done).

  activate_venv.bat and deactivate_venv.bat exist for working by hand; no command needs them.

  Example (rebuilding .venv):
    rmdir /s /q .venv
    create_venv.bat
    install_upgrade_dependencies_into_venv.bat
```

### Make_Installable.bat (DEV only)

```
Make_Installable.bat {family/variant ... | ALL} [INFRA] [DB]
Make_Installable.bat {INFRA | DB} ...

  Writes the flag I_AM_INSTALLABLE with the current fingerprint. Prints "flagged:", "already flagged,
  unchanged:" or "NOT FLAGGED:" with the reason, for each.

  family/variant   Those methods.
  ALL              Every method.
  INFRA            Everything but the methods and DB: the fingerprints of the engine, the updater, the
                   reporting part, the root files, infrastructure\shared with infrastructure\backup, and
                   the installer, in src\I_AM_INSTALLABLE. Not flagged if one of those two folders is empty.
  DB               The database software: every file DB\DB_INSTALL_PROJECT.ini names, in
                   DB\system\I_AM_INSTALLABLE. An approval of its own: it does not touch INFRA's, nor
                   INFRA's it. It also says, for information, what your own list would send now.

  Exit: 0 done, 1 not everything flagged, 2 refused.

  Example:
    Make_Installable.bat ALL INFRA
```

### Make_Release.bat (DEV only)

```
Make_Release.bat [folder]

  Writes one release ZIP, RELEASE_<PC>_<date>_<time>.zip, of DEV's approved software (section 11.1), in
  the folder named or, without one, in the settings' transfer_root; never over a name. Under DEV's lock.
  Refused, nothing written: the infrastructure not approved as it stands (Make_Installable.bat INFRA),
  a package DEV's list requires not installed in DEV's .venv, a fault in either DB list (section 13), or
  a folder that is not outside DEV. Left out and said: a method, or the database software, not approved.
  Exit: 0 made, 2 refused.

  Example:
    Make_Release.bat D:\DELETE_ME\a_p_r_i_r_transfer
```

### Install_Release.bat (from an unpacked release)

```
Install_Release.bat target_folder [--show] [--older]
Install_Release.bat --check

  Installs the release it lies in into a tree (section 11.2): an empty folder whose name ends in QA or
  PROD, a fresh folder paused for its environment, or an established tree of that role. Stage 1 runs on
  this PC's own Python; when the tree's environment is ready, it starts stage 2 on the tree's own .venv
  Python. No Python or package version is compared (RAT-170).
  --show     The plan only; nothing is written.
  --older    Accept a release older than the one the tree last applied (or of unknown order).
  --check    Checks the unpacked release and says what it holds; no target; changes nothing.
  Exit: 0 done (a fresh tree), or completed with the tree's job clean; 1, 3, 4, 5 completed, the job's
  own result; 2 refused, nothing changed; 6 not finished, paused for the environment; 7 failed after a
  change, the lock kept.

  Examples (in the unpacked release's folder):
    Install_Release.bat G:\a_p_r_i_r_QA --show
    Install_Release.bat G:\a_p_r_i_r_QA
```

### Copy_From_Backup.bat (from an unpacked release)

```
Copy_From_Backup.bat backup.zip target_folder data|software|both [--show] [--older]
Copy_From_Backup.bat --check backup.zip [tree_folder]

  Copies from a backup into a tree, as section 11.3's table allows, in two stages as Install_Release.bat;
  the backup is unpacked once, beside the release folder (STAGED_...), and normally removed when it ends
  (if it cannot be, it is named for you to delete).
  A copy of data alone never pauses: a tree whose .venv is not at its own list is refused with
  instructions.
  --show     The plan only; nothing of the tree is written.
  --older    Accept data or software older than the tree's.
  --check    Says what the backup is; its results pairs are NOT checked. With a tree named, each game's
             pair is checked by that tree's own .venv Python, or the check is said to be not completed,
             and why. Normally changes nothing.
             An exit code of 0 means only that the backup's own check passed: read both games'
             pair messages; if a check was not completed, put its reason right and ask again.
  Exit: as Install_Release.bat.

  Examples:
    Copy_From_Backup.bat --check T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_after_job.zip G:\a_p_r_i_r_QA
    Copy_From_Backup.bat T:\a_p_r_i_r_backups\PROD\PROD_3900X_20261215_203000_after_job.zip E:\...\a_p_r_i_r_DEV data
```

### DB\DB_BUILD.bat, DB_BUILD_AND_RUN_AV.bat, DB_QUERY.bat, DB_SAVE.bat, DB_OPEN.bat, DB_PYTHON.bat, DB_MOVIE.bat (every tree)

Section 13; their syntax, options and exit codes are in `DB\DB_README.md`, part 2. `DB\AV\AV_RUN.bat`, the study AV, is
in `DB\AV\AV_README.md`.

### Who_Uses.bat (DEV only)

```
Who_Uses.bat helper_file

  Lists every method that uses a helper file. Reads only; takes no lock.
  Exit: 0 some method uses it, 1 none does (not a failure), 2 refused.

  Example:
    Who_Uses.bat _shared\recurrence_gaps_v1.py
```

### compare_science_with_backup.py (DEV only)

```
.venv\Scripts\python.exe -I -B infrastructure\deploy\compare_science_with_backup.py backup_file.zip

  The proof that a change moved no science (section 6.3): DEV's methods and every forecast, score and
  OV-1 line against one of DEV's own backups (a name in its backup folder, or a full path). Reads only;
  takes no lock; refuses while a command runs.
  Exit: 0 SAME, 1 DIFFERENT, 2 not compared.
```

### method_template\diagnose.py (DEV only)

```
.venv\Scripts\python.exe -I -B method_template\diagnose.py template
.venv\Scripts\python.exe -I -B method_template\diagnose.py family/variant

  template         Proves the method template itself (13 cases, both games, the real engine on
                   invented draws).
  family/variant   The interface check of one of DEV's methods; ends "INTERFACE CHECK PASS (not a
                   proof of the science)".
  Reads only; works in a temporary folder it removes. Exit: 0 PASS, 1 FAILED, 2 REFUSED.
```

### The test suite (DEV only)

```
set PYTHONPATH=src;src\methods;tests
.venv\Scripts\python.exe -B -m unittest discover -s tests -p "test_research_*.py"

  Every test, on invented draws; no test lets the real updater run. About 23 minutes on the 3900X.
```

---

## Appendix B. Families and methods

**Implemented in DEV: 106 variants in 40 families.** A tree holds those installed in it. "Needs n" is the number of
earlier draws a variant needs before it forecasts (the same in both games). All but E_29, E_30 and E_31 use the draws
as unordered sets; **E_29, E_30 and E_31 read the main numbers in the order drawn** (the owner's standing assumption
that the published sequence is the drawn order). These are short reminders: each family's design note or
specification in `doc\` defines it exactly.

1. **E_1 Historical Appearance Frequency:** how often each number has been drawn in all earlier draws.
   1. `E_001/FULL_HISTORY_RAW_COUNTS_V1` - the raw counts. Needs 1.
2. **E_2 Expected Recurrence-Interval Alignment:** how close the gap since a number was last drawn is to its usual gap.
   1. `E_002/RECUR_MEAN_ALL_V1` - usual gap: the mean of all its earlier gaps. Needs 104.
   2. `E_002/RECUR_MEDIAN_ALL_V1` - the median of all its earlier gaps. Needs 104.
   3. `E_002/RECUR_MEAN_LAST8_V1` - the mean of its last 8 gaps. Needs 104.
3. **E_3 Occurrence-Curve Endpoint Forecast:** a curve fitted to each number's recent occurrences, scored by its value
   at the target draw.
   1. `E_003/POLY_LS_W52_D2_V1` - least squares, last 52 draws, degree 2. Needs 52.
   2. `E_003/POLY_LS_W52_D3_V1` - least squares, last 52 draws, degree 3. Needs 52.
   3. `E_003/POLY_LS_W104_D3_V1` - least squares, last 104 draws, degree 3. Needs 104.
   4. `E_003/POLY_INTERP_W52_D4_H4_V1` - interpolation through five smoothed points of the last 52, degree 4. Needs 52.
   5. `E_003/POLY_MINIMAX_W52_D2_H4_V1` - minimax fit to the smoothed last 52, degree 2. Needs 52.
   6. `E_003/POLY_MINIMAX_W52_D3_H4_V1` - minimax fit to the smoothed last 52, degree 3. Needs 52.
4. **E_4 Occurrence-Curve Gradient Forecast:** the same six fits as E_3, scored by the curve's slope at the target.
   1. `E_004/POLY_LS_W52_D2_V1` - as E_3's, slope. Needs 52.
   2. `E_004/POLY_LS_W52_D3_V1` - as E_3's, slope. Needs 52.
   3. `E_004/POLY_LS_W104_D3_V1` - as E_3's, slope. Needs 104.
   4. `E_004/POLY_INTERP_W52_D4_H4_V1` - as E_3's, slope. Needs 52.
   5. `E_004/POLY_MINIMAX_W52_D2_H4_V1` - as E_3's, slope. Needs 52.
   6. `E_004/POLY_MINIMAX_W52_D3_H4_V1` - as E_3's, slope. Needs 52.
5. **E_6 Per-Number Fitted Distribution Models:** a Beta-Bernoulli model of each number's chance of being drawn.
   1. `E_006/BETA_BERNOULLI_FULL_MEMORY_V1` - every earlier draw counts equally. Needs 1.
   2. `E_006/BETA_BERNOULLI_DECAY_74_75_V1` - older draws count less, by 74/75 a draw. Needs 1.
   3. `E_006/BETA_BERNOULLI_DECAY_149_150_V1` - older draws count less, by 149/150 a draw. Needs 1.
6. **E_7 Bayesian Frequency Shrinkage:** each number's frequency shrunk toward the overall rate (prior strength 52).
   1. `E_007/BETA_SHRINK_W52_C52_V1` - over the last 52 draws. Needs 52.
   2. `E_007/BETA_SHRINK_W104_C52_V1` - over the last 104 draws. Needs 104.
   3. `E_007/BETA_SHRINK_FULL_C52_V1` - over all earlier draws. Needs 1.
7. **E_8 Hierarchical Dirichlet-Multinomial Propensity:** propensities pooled across periods of fixed length.
   1. `E_008/HIER_PERIODS_P13_V1` - periods of 13 draws. Needs 26.
   2. `E_008/HIER_PERIODS_P26_V1` - periods of 26 draws. Needs 52.
   3. `E_008/HIER_PERIODS_P52_V1` - periods of 52 draws. Needs 104.
8. **E_9 Exponentially Decayed Occurrence Rates:** occurrence counts with older draws weighted down.
   1. `E_009/EXP_DECAY_5_6_V1` - decay 5/6 a draw (short memory). Needs 1.
   2. `E_009/EXP_DECAY_18_19_V1` - decay 18/19 a draw. Needs 1.
   3. `E_009/EXP_DECAY_37_38_V1` - decay 37/38 a draw (long memory). Needs 1.
9. **E_10 Multi-Horizon Frequency Contrasts:** a short-window frequency against a long-window one.
   1. `E_010/CONTRAST_S13_L104_V1` - 13 draws against 104. Needs 104.
   2. `E_010/CONTRAST_S26_L208_V1` - 26 draws against 208. Needs 208.
   3. `E_010/CONTRAST_S52_FULL_V1` - 52 draws against all earlier draws. Needs 104.
10. **E_11 Change-Point Segmented Propensities (Bayesian online change-point detection):** each number's chance is
    constant within segments that may begin afresh at any draw; the score is the exact posterior chance of being
    drawn next.
    1. `E_011/BOCPD_H52_V1` - a new segment expected about every 52 draws (hazard 1/52). Needs 52.
    2. `E_011/BOCPD_H208_V1` - about every 208 draws (hazard 1/208). Needs 52.
11. **E_12 Hidden Markov Propensity Regimes (the spectral form; regime-inspired, no fitted model):** the link between
    which numbers were above their own rate in the latest draws and which were above it in the next draw, learnt from
    earlier draws and sharpened toward its strongest shared directions ("see-saws"); a number scores by how far the
    present evidence points to its side.
    1. `E_012/REGIME_W1_P3_V1` - the present evidence: the last draw (it also sees alternating regimes). Needs 52.
    2. `E_012/REGIME_W8_P3_V1` - the present evidence: the last 8 draws (longer stretches). Needs 52.
12. **E_13 Latent State-Space Drift (local linear trend):** each number's chance as a level that drifts with a
    slowly changing slope, filtered draw by draw (Kalman); the score is the predicted level for the target (a ranking
    score, not a chance).
    1. `E_013/LLT_MEMORY52_V1` - quicker drift (variance ratios (1/52)^2 and (1/52)^4), every earlier draw. Needs 52.
    2. `E_013/LLT_MEMORY208_V1` - slower drift ((1/208)^2 and (1/208)^4), every earlier draw. Needs 52.
13. **E_17 Discrete Recurrence Hazard Curves:** the chance of reappearing, by how long a number has been absent.
    1. `E_017/HAZARD_BINS_C100_V1` - binned hazard over all earlier gaps (prior strength 100). Needs 52.
    2. `E_017/HAZARD_BINS_W208_C100_V1` - binned hazard over the last 208 draws (prior strength 100). Needs 208.
    3. `E_017/HAZARD_LOGAGE_SIGN_V1` - the sign of the hazard's trend in log absence (the owner's Method A). Needs 52.
14. **E_18 Mixtures of Recurrence Modes:** gaps modelled as a mixture of four recurrence modes (prior 10).
    1. `E_018/MIX4_ALL_C10_V1` - all earlier completed gaps. Needs 104.
    2. `E_018/MIX4_W104_C10_V1` - gaps within the last 104 draws. Needs 104.
    3. `E_018/MIX4_W208_C10_V1` - gaps within the last 208 draws. Needs 208.
15. **E_19 Periodic Recurrence-Hazard Peaks:** a hazard that peaks on a fixed cycle.
    1. `E_019/PERIODIC_T2_V1` - a cycle of 2 draws. Needs 104.
    2. `E_019/PERIODIC_T3_V1` - a cycle of 3 draws. Needs 104.
    3. `E_019/PERIODIC_T4_V1` - a cycle of 4 draws. Needs 104.
16. **E_22 Lagged Event-Trigger Matrices:** does one number tend to follow another? Each ordered pair's rate against
    the follower's own rate, shrunk where the first has been seen seldom.
    1. `E_022/TRIGGER_LAG1_C52_V1` - the latest draw's numbers as triggers (one draw back); prior 52 occasions.
       Needs 52.
    2. `E_022/TRIGGER_LAGS4_C52_V1` - the same with each of the latest four draws (one to four back), added. Needs 52.
17. **E_27 Nearest Neighbour of Historical Draw Sets:** the earlier draws sharing the most numbers with the latest draw
    (every boundary tie kept); a number scores its frequency in the draws that followed them, less its frequency in
    every known successor (exact). In the Powerball barrel, when too few earlier draws hold the latest ball, every
    score is 0 (no information).
    1. `E_027/NN_OVERLAP_K3_V1` - at least 3 neighbours. Needs 52.
    2. `E_027/NN_OVERLAP_K12_V1` - at least 12 neighbours. Needs 52.
18. **E_28 Markov Transitions of Draw Summaries:** each draw put in one of three bands of a summary (bands from the
    fair law); does one draw's band change the chances of the next draw's? Decoded exactly to numbers (its tickets
    are blocks, ends or one parity).
    1. `E_028/SUMMARY_SUM_B3_V1` - the summary: the total of the numbers. Needs 52.
    2. `E_028/SUMMARY_EDGE_B3_V1` - how far the numbers lie from the middle of the range. Needs 52.
    3. `E_028/SUMMARY_ODD_B3_V1` - how many numbers are odd. Needs 52.
19. **E_29 Physical Draw Position Preferences (the first-out contrast; RAT-191):** is any ball a favourite to leave the
    machine first? k times each ball's first-out count less its drawn count (each label's accumulated first-out excess).
    Under fair orders its expected score is nought for any fixed history of sets. Silent on the Powerball (one ball has
    no order).
    1. `E_029/FIRST_OUT_V1` - the first-out contrast over every earlier draw. Needs 52.
20. **E_30 Draw-Order Transition Signatures (the cross-number exit link; RAT-191):** does where one ball left the last
    draw change another ball's chance in the next? For each ordered pair, a slope learnt over the first ball's earlier
    appearances: how its exit weight 2p - (k + 1) (-6 for the first of seven out, +6 for the last) went with the second
    ball's being in the next draw. A ball's score: for each other ball of the last draw, its learnt slope times its exit
    weight there, added up. Both routes exact; silent on the Powerball.
    1. `E_030/EXIT_LINK_V1` - the linear exit weight, unshrunk slopes. Needs 52.
21. **E_31 Plackett-Luce Sequential Selection (the order carried forward):** does the position a ball came out in say
    anything about the next draw? Each exit position's rate of being drawn next, as its excess over all the classified
    balls together; silent on the Powerball.
    1. `E_031/ORDER_PREV_V1` - the previous draw's exit positions (other balls score nought). Needs 52.
    2. `E_031/ORDER_LAST_V1` - each ball's exit position at its latest appearance. Needs 52.
22. **E_33 Fourier and Harmonic Occurrence Forecasts (each number's own rhythm):** the step of E_58's fixed grid
    whose least-squares wave best fits each number's 0/1 history, read at the target.
    1. `E_033/HARMONIC_OWN_W52_V1` - the latest 52 draws. Needs 52.
    2. `E_033/HARMONIC_OWN_W104_V1` - the latest 104 draws. Needs 104.
    3. `E_033/HARMONIC_OWN_FULL_V1` - every earlier draw. Needs 104.
23. **E_35 Singular Spectrum Analysis:** each number's history over every earlier draw reduced to its three leading
    components and continued one draw by the recurrent forecast; the history's mean where three components are not
    well defined (which includes every simpler history, such as a strict alternation).
    1. `E_035/SSA_L52_R3_FULL_V1` - embedding 52, all earlier draws. Needs 104.
    2. `E_035/SSA_L26_R3_FULL_V1` - embedding 26, all earlier draws. Needs 104.
24. **E_37 Spline and Local-Polynomial Extrapolation:** a parametric spline of each number's recent path (its recent
    rate against its absence) extended one draw, or a penalised B-spline of its 0/1 history read one draw past the
    data.
    1. `E_037/PARAM_SPLINE_M26_V1` - the path over the latest 26 draws. Needs 38.
    2. `E_037/PARAM_SPLINE_M52_V1` - the path over the latest 52 draws. Needs 64.
    3. `E_037/PSPLINE_END_W104_V1` - the B-spline's value, the latest 104 draws. Needs 104.
    4. `E_037/PSPLINE_SLOPE_W104_V1` - its slope, the latest 104 draws. Needs 104.
    5. `E_037/PSPLINE_END_FULL_V1` - its value, every earlier draw. Needs 104.
    6. `E_037/PSPLINE_SLOPE_FULL_V1` - its slope, every earlier draw. Needs 104.
25. **E_40 Nonlinear Phase and Periodicity Maps (pulse-coupled clocks; RAT-178):** every number carries a clock on an
    exact dial of 2^20 whole steps that turns once round in a fixed period (1/2, 1 or 2 times n/k draws: one
    choice a forecast); a drawn clock is sent back toward the top, and in the coupled variants first tugs the
    undrawn clocks toward its phase (tug 1/8, 1/4 or 1/2); the score reads each clock's phase at the target by a
    two-number fit to the earlier draws.
    1. `E_040/PCO_OWN_CLOCK_V1` - each clock on its own (no tug); a drawn clock keeps half its distance from the
       top. Needs 104.
    2. `E_040/PCO_COUPLED_IDENTICAL_RESET_V1` - coupled clocks; a drawn clock goes right back to the top. Needs 104.
    3. `E_040/PCO_COUPLED_HALF_RESET_V1` - coupled clocks; a drawn clock keeps half its distance from the top.
       Needs 104.
26. **E_41 Context-Tree and Compression Prediction:** every pattern of a number's own recent drawn/not-drawn history,
    short against long weighed by how well each has predicted (context-tree weighting, one tree a barrel).
    1. `E_041/CTW_D8_V1` - each number's last 8 draws. Needs 52.
    2. `E_041/CTW_D12_V1` - each number's last 12 draws. Needs 52.
27. **E_45 Delay-Embedded Nearest-Analogue Forecast (the owner's Method B):** the numbers that followed the past
    situations most like the latest draws.
    1. `E_045/ANALOG_E2_K3_V1` - a situation: the last 2 draws; the 3 nearest (ties included) vote, a vote doubling
       for each further number shared. Needs 52.
    2. `E_045/ANALOG_E3_K4_V1` - the last 3 draws and the 4 nearest. Needs 52.
28. **E_46 Local S-Map Nonlinear State Forecast (S-map-inspired):** each number's "was in the next draw" fitted on how
    like the present each past situation of the last 2 draws was, read at "exactly like now".
    1. `E_046/SMAP_E2_GLOBAL_V1` - every past situation weighted equally. Needs 52.
    2. `E_046/SMAP_E2_LOCAL_V1` - each weighted (3/2) to the power of its likeness to the present. Needs 52.
29. **E_48 Cross-Mapping of Potentially Connected Processes (the internal form):** for every other number, the earlier
    times its own recent pattern was as it is now; a number scores its excess rate after those times, shrunk where
    few (prior 52), added over the other numbers.
    1. `E_048/XMAP_E2_C52_V1` - patterns over the last 2 draws. Needs 52.
    2. `E_048/XMAP_E3_C52_V1` - patterns over the last 3 draws. Needs 52.
30. **E_57 Fixed-Size Determinantal Seven-Set Model (fermion-style; pilot-wave inspired):** a law for the whole draw
    in which alike numbers avoid each other, restricted to one hidden attribute the draws keep steady; the Powerball
    barrel by frequency.
    1. `E_057/DPP_BALANCE_DYNAMIC_V1` - the law tilted against the latest draw's lean on the attribute; each number
       scored by its exact chance under it. Needs 104.
    2. `E_057/DPP_RIVALS_STATIC_V1` - each number's place on the attribute: the two ends are groups of rivals (a test
       of how evenly a ticket hits). Needs 104.
31. **E_58 Unconditioned Coupled Latent-Wave Field (pilot-wave inspired):** one shared rhythm, each number rising and
    falling on it with its own timing, both from all earlier draws.
    1. `E_058/DBB_PILOT_WAVE_ALL_V1` - timings from all earlier draws. Needs 104.
32. **E_59 Draw-Conditioned Coupled Latent-Wave Field (pilot-wave inspired):** as E_58, each number's timing
    re-estimated at every draw from the latest draws only.
    1. `E_059/DBB_PILOT_WAVE_W104_V1` - timings from the latest 104 draws. Needs 104.
    2. `E_059/DBB_PILOT_WAVE_W52_V1` - timings from the latest 52 draws. Needs 104.
33. **E_61 Guided-Particle Circulation on the ring of the numbers (pilot-wave inspired):** the numbers round a ring,
    the highest next to 1; a wave travelling round it either way favours a run of neighbours that moves each draw.
    1. `E_061/DBB_LABEL_RING_K1_V1` - one crest. Needs 104.
    2. `E_061/DBB_LABEL_RING_K3_V1` - the best of one, two or three crests. Needs 104.
34. **E_72 Gap-Sequence Spline (E_37's third idea, a family of its own):** a penalised spline of the gaps between a
    number's appearances predicts the gap now in progress; the score is how overdue the number is by that prediction,
    log((absence + 1) / predicted gap) (a ranking heuristic, not a chance).
    1. `E_072/GAP_SPLINE_FULL_V1` - every completed gap. Needs 52.
    2. `E_072/GAP_SPLINE_LAST26_V1` - the latest 26 completed gaps. Needs 52.
35. **E_73 Path-Memory Field on the ring of the numbers (pilot-wave inspired; RAT-177):** every earlier draw leaves
    a fading wave on the ring (the highest next to 1) that spreads round it; the memory and the number of waves that
    fit the past best (one fixed grid, one choice a forecast) give each number its share of the field at the target.
    A barrel whose history the field cannot fit is refused, not guessed.
    1. `E_073/DBB_PATH_MEMORY_STANDING_V1` - standing waves (no spreading). Needs 104.
    2. `E_073/DBB_PATH_MEMORY_WAVE_AMP_V1` - spreading waves, read by their height (the real part of the
       complex field). Needs 104.
    3. `E_073/DBB_PATH_MEMORY_WAVE_INT_V1` - spreading waves, read by their intensity (the squared modulus of the
       complex field, less its mean). Needs 104.

36. **E_74 Avalanche Susceptibility (a sandpile on the ring of the numbers; RAT-180):** the numbers round a ring (the
    highest next to 1); each earlier draw drops a grain on each drawn number; a place of three grains topples, one
    to each neighbour and one lost; a number's probe is the cascade one more grain there would cause (the run of
    full places that holds it), and its score that probe less the mean, times one strength fitted to the earlier
    draws (an exact ratio of whole numbers).
    1. `E_074/AVALANCHE_PROBE_V1` - the one variant. Needs 104.

37. **E_75 Time's Arrow (the circulation of appearances; RAT-181):** for every pair of numbers, the net count over
    the earlier pairs of consecutive draws of "i, then j" less "j, then i", with the part explained by levels alone
    taken out exactly (the circulation); before each draw a number's flow is the circulation out of the numbers
    just drawn, and its score that flow times one strength fitted to the earlier draws, of either sign.
    1. `E_075/ARROW_CIRCULATION_V1` - the whole circulation, the hand-on into the last earlier draw left out (an
       exact ratio of whole numbers). Needs 104.
    2. `E_075/ARROW_VORTEX_V1` - only the strongest plane (whirl) of that circulation, weighted by how clearly it
       stands clear of the next (floating point). Needs 104.
    3. `E_075/ARROW_CIRCULATION_LATEST_V1` - the whole circulation with the hand-on into the last earlier draw
       included (an exact ratio of whole numbers). Needs 104.

38. **E_56 The Fortunes of Simple Predictors (a concrete form of the catalogue's E_56; RAT-182):** three simple
    rules, each scaled to mean nought and variance one under fair draws: LAST (in the last earlier draw), RECENT
    (how often in the 12 draws before that) and LONG (how often in all the earlier draws before those); a rule's
    success at a draw is the sum of its scaled values over the numbers drawn. The catalogue's wider E_56 (Adaptive
    Temporal Method Mixtures: a time-varying mixture of the installed methods' stored forecasts) is kept as a lead
    for later; it would need the engine's help and a decision of its own (E_56 v0.4, sections 2.6 and 9).
    1. `E_056/FORTUNES_MEMORY1_V1` - each rule weighted by its success at the last earlier draw alone; the weighted
       sum times one strength fitted to the earlier draws, of either sign (floating point). Needs 104.
    2. `E_056/FORTUNES_MEMORY13_V1` - the same with fading fortunes (each earlier success counted down by 12/13 a
       draw). Needs 104.
    3. `E_056/FORTUNES_FULL_MEMORY_V1` - the same with every earlier success counted in full (a non-fading
       comparator, not a first-order reference). Needs 104.
    4. `E_056/FORTUNES_DIRECT_V1` - the first-order control: each rule weighted by its mean success over the
       earlier draws at which it spoke, the weighted sum ranked as it stands, with no strength fitted. Needs 104.

39. **E_76 Reflection Memory (RAT-184; idea 4 of the R-040 programme):** each earlier draw is a mirror (a
    reflection) in the space of the numbers; the mirrors applied in the order the draws came, less the same mirrors
    applied in the opposite order, read against the last earlier draw, give a field over the numbers (reversing
    the older draws turns it upside down); one strength of either sign, fitted to the earlier draws. Both routes
    exact (whole numbers, one correctly rounded division a score); verify requires the same floats.
    1. `E_076/REFLECT_LAST2_V1` - the product of the 2 draws before the last earlier draw (at most four different
       scores a draw). Needs 104.
    2. `E_076/REFLECT_LAST8_V1` - the product of the 8 draws before it (partly mixed). Needs 104.
    3. `E_076/REFLECT_WHOLE_V1` - the product of every draw before it (strongly mixed); the costliest method
       installed. Needs 104.

40. **E_77 Mobius Memory (RAT-185; idea 5 of the R-040 programme, from the owner's Smith chart question):** every
    number carries a point in a disk, starting at the centre, turned after each draw by one rotation (one turn for
    every average wait of a number) and then moved one way if drawn and the other if not; where it stands depends
    on the order of the number's appearances. Its two coordinates, read as the next draw meets them, are fitted to
    the earlier draws with two strengths (a strength and a phase of the rhythm). Both routes floating point,
    within max(1e-9 relative, 1e-12); a guard refuses a forecast whose state is not finite, or whose Mobius state
    leaves the disk by more than 1e-9.
    1. `E_077/MOBIUS_MEMORY26_V1` - the disk's own (Mobius) moves at a memory scale of 26 draws. Needs 104.
    2. `E_077/MOBIUS_MEMORY52_V1` - the same at a memory scale of 52 draws. Needs 104.
    3. `E_077/LINEAR_MEMORY52_V1` - the control: a fading linear wave of the same rhythm at 52 draws, with no
       interaction between events. Needs 104.
    4. `E_077/MOBIUS_BEYOND_LINEAR52_V1` - what Mobius 52 holds beyond the control: its readouts less the part a
       straight-line fit on the control's readouts gives over the earlier draws (refitted for every target). The
       comparison of the Mobius form with the control, made as a forecast. Needs 104.

**Catalogued, not built** (the R2 catalogue,
`doc\Predictive_Randomness_Experimental_Method_Specifications_R2_v0_5.md`, section 7, holds each profile; which come
next is for the discussion on method priorities, not this manual):

1. **The original six:** E_5 Shared Population/Draw Distribution Model.
2. **Frequency, Bayesian and regime:** E_12 as a fitted hidden Markov model; E_14 Calendar-Phase Conditional Patterns;
   E_15 Historical Epoch Hierarchies; E_16 Biased Without-Replacement Urn Model.
3. **Recurrence and event process:** E_20 Self-Exciting or Self-Inhibiting Occurrence; E_21 Cross-Number Recurrence
   Synchrony.
4. **Within-draw, set structure and drawn order:** E_23 Pair Co-Occurrence Propensities; E_24 Higher-Order Triplet
   Interactions; E_25 Graph-Based Number Association; E_26 Draw-Level Geometry and Summary States; E_29 beyond
   its built form (exit positions other than the first); E_30 beyond its built form (neighbour pairs, distances and
   reversals within one draw's order); E_31 with one constant strength a ball (not built: frequency in disguise);
   E_32 Permutation/Ordinal Structure of Draw Order.
5. **Spectral, curve fitting and long memory:** E_34 Wavelet-Localized Cycles; E_36 Gaussian-Process Next-Step Curves;
   E_38 Empirical Mode Decomposition; E_39 Detrended Fluctuation and Long-Memory Features.
6. **Information theory and nonlinear dynamics:** E_42 Conditional Mutual Information Features; E_43 Transfer-Entropy
   Directional Signals; E_44 Recurrence-Plot Analogue Prediction; E_47 Lyapunov-Style Instability Conditioning (not
   built: no way of ranking numbers by instability earned a place); E_48 with an outside series.
7. **Machine learning, external signals and ensembles:** E_49 Regularized Logistic Event Forecasts; E_50
   Random-Forest Conditional Patterns; E_51 Boosted-Tree Interaction Discovery; E_52 Reservoir Computing for Latent
   Dynamics; E_53 Evolutionary Symbolic Regression; E_54 External-Date Covariate Synchrony; E_55
   Complementarity-Aware Multi-Method Combination.
8. **Pilot-wave (de Broglie-Bohm) inspired:** E_60 Post-Change Non-Equilibrium Relaxation Analogue; E_61 with hidden
   places (deferred); E_62 Guided-Particle Circulation with Reinjection.

**Research leads, provisionally numbered** (temporary labels for discussion, not ratified additions to R2, not
permission to build, not an order; origins and detail in
`exchange\Research_Ideas_And_Origins_From_Manual_Edition_3.md`):

1. E_63 Constrained free-beta field (pilot-wave inspired; to specify).
2. E_64 Regularised wave-node motion (pilot-wave inspired; to specify).
3. E_65 Independently noisy positions (pilot-wave inspired; to specify).
4. E_66 Two-dimensional torus (pilot-wave inspired; to specify).
5. E_67 Cross-barrel field coupling (pilot-wave inspired; to specify).
6. E_68 Full configuration-space / entangled wave (pilot-wave inspired): built as a study, not a method (RAT-127;
   run in every tree after each clean job, RAT-188; `Run_Studies.bat`). First readings (19 December 2026): no band
   reached in either game, the expected null so far; its forward test is open.
7. E_69 Topological data analysis / persistent homology (historical GAIS lead; deferred).
8. E_70 Algorithmic information / normality in multiple bases (historical GAIS lead; related to E_41).
9. E_71 Pattern-spotting by non-local means (NL-means) (deferred, R-002; last, by the owner's direction).

**The R-040 programme** (RAT-179, amended by RAT-183, 16 December 2026; `exchange\OWNER_REMINDERS.md`, R-044):
ten new hypotheses from both AIs, worked through one at a time ahead of the earlier selections, each on its own
GO: 1 avalanche susceptibility (built: E_74); 2 time's arrow (built: E_75); 3 the fortunes of simple predictors
(built: E_56); 4 reflection memory (built: E_76); 5 Mobius memory (built: E_77; from the Smith chart, R-045).
**The programme closed on 17 December 2026:** ideas 6 record envelope, 7 growing surface, 8 barrel echo (realising
E_67), 9 ink and mass and 10 binary syndromes were parked by the owner as named leads (R-048 and the reminders).

The owner's Method A is E_17 (log-age variant), its wider recurrence-gap research retained; Method B is E_45,
including its proposed forbidden-ordinal-patterns investigation (R-001). Other variants of an existing family keep
its identity until a distinct hypothesis is specified.

END.
