# The one integrated design, section S4: the reports (v0.4)

10 December 2026, 22:50. Written by the Claude web chat on **Opus 5.5 (High)** (the owner's plan, entry 963; the
reviewer applies extra vigilance). The fourth of the eight sections of the agreed simple frame
(`exchange/Claude_Integrated_Design_Simple_Frame_v0_6_20261210.md`, point 5). It is not approved alone. No code is
written and nothing is authorised on any PC.
**v0.2, 10 December 2026, 23:10, on Fable 5.2: the corrections of the final cross-check made
(`exchange/Claude_Integrated_Design_Final_Cross_Check_v0_1_20261210.md`); nothing else changed.**
**v0.3, 10 December 2026, 23:37, on Fable 5.2: the corrections of the reviewer's whole-design review
made (WD-B06; `exchange/Claude_Whole_Design_Review_Response_v0_1_20261210.md`); nothing else changed.**
**v0.4, 11 December 2026, 00:09, on Fable 5.2: the reviewer's focused review and Claude's check of
every existing command (WD-B10):
`exchange/Claude_Focused_Review_Response_And_Command_Check_v0_1_20261211.md`.**

## 0. What this section implements, and from where

| Decided approach (in plain words) | Source |
|---|---|
| A missing report that was asked for is made again; old reports of affected draws may be deleted and made again; reports never asked for are not holes | REQ-08, REQ-12; proposals 4, 12 |
| If the record of which reports were asked for is lost: all ranking reports, the latest workbook if enabled, and any known requested historical workbooks; a fresh tree is not given every historical report | REQ-12; proposal 12; SF-C02 |
| The reports' status is rebuilt from valid evidence, not from the files' presence alone; a lost "written at" time is shown as unknown, never invented | REQ-12, REQ-33 |
| Missing optional settings mean the defaults; settings present but invalid stop the reports; a workbook held open in Excel stays owed until closed | REQ-12, REQ-28 |
| The reports command never fetches or calculates; it makes the reports it owes once the science is sound, and otherwise says what is owed and which command finishes it; it never certifies unsupported science as current | REQ-09 (RAT-162); proposal 5 |
| No report is newly made for every past draw merely because the results were repaired; held and asked-for reports are made again when what they were made from has changed | REQ-05 (RAT-162); entry 961 |
| Nothing is made again merely because a tree moved; a report keeps the origin it was made at | REQ-10, REQ-26; SK-07 of the reviewer's first skeleton review |
| A report damaged so that it still looks right under its own name may not be noticed; `Run_Reports ALL` makes the ranking reports and applicable workbooks again | REQ-12 (accepted risk) |

## 1. What stays exactly as today

The reports and what they show; the command's words as today: LAST (the default), DRAW n (one game, named with
`--game`), ALL, and ALL `--workbooks` (a workbook for every scored draw), each with `--game`; the workbooks kept
(the latest draw's, and every draw asked for); the inventory (`REPORT_INVENTORY.json`) with what the reports were
made from,
the lists' identities, the draws held, whether ALL has given complete coverage (kept once given), the workbooks
asked for and the draws pending after a failure; the rule that a report held is made again when what it was made
from has changed (a list changed before its end, or an earlier accepted draw changed, makes every held report
stale; lines added make the later draws' reports stale); a file of a draw held that is missing is made again;
reports of draws the results no longer support are removed; a failure leaves that draw pending and the run
incomplete; the status file (`made_times.csv`) with NOT CURRENT and its reason for a workbook Excel holds open; the
refusal of a game that has no current record of its stored science, naming `Run_Research.bat`; the report
settings' rules; the exit codes.

## 2. What changes

1. **A moved tree.** The tree's folder path no longer makes a report stale: the test compares the role, and every
   other thing the reports were made from, as before. The folder path is still recorded in the inventory, as the
   place the reports were made; a report's contents keep showing the origin they were made at, and are not
   rewritten because the tree moved. Inventories written before this change are still read.
2. **A lost record of what was asked for** (the inventory missing, or unreadable). What the run does depends on
   whether anything on disk shows that the game was reported before in this tree: a ranking report, a workbook, or
   the status file (`made_times.csv`). A workbook alone is such evidence.
   - **Evidence found:** the run makes all ranking reports (ALL), the latest workbook if workbooks are enabled, and
     a workbook again for every draw that has one on disk (the only evidence left of which were asked for).
     Whatever more the command itself asked for (DRAW n; `--workbooks`) is made too. A
     warning says that the record was lost and what was done. Today's code starts again with LAST; this is the
     change REQ-12 asks for.
   - **No evidence at all:** a game never reported and a reports folder deleted whole look the same, and nothing is
     built to tell them apart (no marker, no search of backups). The run makes what the command asked for (LAST
     from a research job or a plain `Run_Reports`; ALL or DRAW n if the owner typed that, `--workbooks` honoured),
     and says, without claiming that anything was lost: "[GAME] No earlier report record and no earlier reports
     were found; [what is being made] is being made. If earlier reports were deleted: Run_Reports.bat ALL --game
     [GAME] makes every ranking report again; Run_Reports.bat ALL --workbooks --game [GAME] makes a workbook for
     every scored draw as well (with the workbook format switched on); Run_Reports.bat DRAW n --game [GAME] makes
     one draw's." The latest draw's workbook is made at every run in any case, while the workbook format is on.
   - **Nothing is lost that cannot be made again.** Every ranking report and every workbook is made from the stored
     forecasts and scores, which deleting reports does not touch. What goes with the record is only the note of
     which earlier draws the owner had picked for a workbook: `ALL --workbooks` makes them all, not that
     selection, and takes longer and more disk. This is how the system behaves today, and today's manual uses it
     on purpose: deleting both reports folders and running `Run_Reports ALL` is its way to clear a full set of
     workbooks (section 3 of the manual, step 6).
   - **Put to the owner for acceptance with the design** (REQ-11, REQ-12): after a whole reports folder is deleted,
     the next run makes LAST (or what he asked for) and names the commands above; his former selection of
     historical workbooks is not known. The manual says so.
3. **A lost or unreadable status file** (`made_times.csv`) is written afresh by the run: the files it makes are
   listed with their times; files it keeps are listed with the time "unknown"; whether a kept file is current is
   decided by the inventory's test, never by its being there. A warning says so.
4. **After a repair of the results** (S2) nothing is forced. The job's one check (S3) makes again whatever the
   repaired results no longer support; after that the reports' own existing test decides, on what they were
   actually made from: if a list or any other input of theirs changed, the reports it covers go stale and are made
   again; if nothing they were made from changed, nothing is made again. Nothing is engineered to avoid a cautious
   remake. No report is created for a draw that had none merely because a repair happened; new, latest and
   asked-for reports follow as at any run.

## 3. Work the reports owe, and the reports-only run

What the reports owe is what their inventory shows: draws pending after a failure, reports stale, files of draws held
that are missing, and the draws a LAST, DRAW or ALL asks for. The research job starts the reports at the end of
each game's work, as today. A reports-only run (`Run_Reports`) makes them if the game's stored science is current
(its record agrees with the files, as today's check requires); if it is not, the run refuses that game, says what is
owed, and names `Run_Research.bat`. It never fetches and never calculates. A run with anything still owed ends
incomplete.

## 4. Lines with and without a PC

Where a report shows where lines were computed (the summary series' audit counts lines by role), it does so as
today; lines with no PC recorded are read as before. No report is made again because lines now carry a PC.

## 5. What the other sections rely on from here

| Section | Relies on |
|---|---|
| S3 the research job | it starts the reports after a game's record is written; a changed list makes held reports stale |
| S7 the receiver, and the manual | a copy never brings the source's reports or inventory; the receiving tree's own inventory decides what is made again; after a move nothing is remade |
| S8 messages and tests | the warnings of section 2; tests on invented data, both games: a moved tree's reports not remade; a lost inventory with reports on disk (ALL and the workbooks found) and without (LAST); a lost status file; a repair with unchanged and with changed draws; a reports-only run refusing without current science |

## 6. Checked against the prior decisions

- Proposals 4 and 12, REQ-08 and REQ-12: sections 1 and 2; holes among reports asked for are made; the lost-record
  rule with the fresh-tree exception; the status from evidence; unknown times never invented; settings rules;
  Excel's open workbook owed.
- Proposal 5, REQ-09 as amended: section 3; never fetches or calculates; refuses without current science and names
  the command; incomplete while anything is owed.
- REQ-05 as amended (RAT-162), entry 961: section 2 point 4; no forced ALL.
- REQ-10, REQ-26, the reviewer's SK-07: section 2 point 1; the path out of the test, the origin kept.
- REQ-29: section 4.
- The accepted risk of a report damaged under its own name: unchanged; `Run_Reports ALL` remains the owner's remedy.

## 7. Points for the final cross-check

- **P7.** The evidence for "known requested historical workbooks" after a lost inventory is the workbook files on
  disk; a workbook that was asked for and then deleted by hand is not known, and is not remade (accepted, REQ-33).

END.
