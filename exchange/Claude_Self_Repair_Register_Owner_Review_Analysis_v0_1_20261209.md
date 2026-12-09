# Self-repair register v0.3: the owner's review, and Claude's first turn on it (v0.1)

9 December 2026, 23:30. Written by the Claude web chat on Opus 5.5, at the owner's request (23:07): "have first
turn at looking at the spreadsheet and then provide analysis and advice etc to chatgpt (including my original
updated spreadsheet just as a reference) including where I have been silly or gone astray and perhaps suggesting
how to address that." **Still the requirements analysis; nothing designed or authorised.**

**The owner's annotated workbook, kept as he sent it** (only its "last modified by" field replaced by the account
name): `exchange/Self_Repair_Risk_Register_v0_3_owner_annotated_20261209.xlsx`. His comments are in the yellow
columns of the Register and Groups sheets; nothing else was changed.

## 1. The main finding: most of the confusion is the register's wording, not the owner's thinking

The owner said (22:02) that different terminology leads to misunderstandings. His comments bear that out: of about
50 comments, roughly 20 ask what a term means ("what list?", "what times?", "what is tree behind?", "do not
understand this one"). That is the register's failure, not his. Two causes:

- **Words of the code, not of the owner:** list, series, identity, anchor, set aside, `.part-` file, inventory,
  times, ledger line, first fill, baseline. Section 2 proposes a glossary in his terms.
- **One letter with two meanings:** in v0.3, "A" in the *Today* column meant "already put right by itself" and "A"
  in the *Response* column meant "accept as is". The owner's own column used R and S as he understood them. v0.4
  should use words, not letters (section 5).

**Where his marks are better read as questions than as choices:** for rows 1, 2, 15 to 20 and 38 he marked R
("repair"), where the system already does it today. Read as "yes, keep doing that", they agree with the proposal.
For rows 49 to 57 he marked S and wrote "seeking joint advice": they are read as questions, not as stops.

## 2. A glossary, in the owner's terms (proposed; he corrects it)

| Term (proposed) | What it is | Replaces |
|---|---|---|
| the official results | the draws as published by Lotterywest-GOV | - |
| the results file | a tree's copy of a game's official results, one line per draw (`source_data\<GAME>_results_master.csv`) | accepted results, master |
| the results ledger | the results file's history: one line each time it changed (`..._ledger.csv`); only its last line is used, earlier lines are history | ledger, ledger line |
| `source_data` | the folder holding both games' results files and ledgers, the website downloads kept (grabs) and the earlier results files kept (saved copies). Data, not code | - |
| catch-up | fetching the draws since the tree's last one: the ordinary updater run | "tree behind" |
| first fill | fetching a game's whole history into a tree that has none (a new tree) | "game never filled" |
| a method's stored work | for each method and game, two files: its forecasts and its scores, one line per draw | lists |
| the two OV-1 series | the two whole-system summary results the job recalculates every run | series |
| the job's record of what it computed | a file the research job writes at its end, per game: which methods, from which results, with which files (`SCIENCE_IDENTITY.json`) | science identity |
| a draw hole | a draw missing from a sequence that should be complete: in the results file, in a method's stored work, or among the reports (the owner's term, 4c) | gap, does not follow on |
| make again | delete what is wrong or missing and let the ordinary command recalculate or re-report it | repair, rebuild, recreate |
| put back | restore a file from a copy the tree still holds | restore, recover |
| keep aside | copy a damaged file somewhere before replacing it, so it can be looked at | set aside |
| a method's start draw | the draw from which a method counts in the second OV-1 series in this tree (file `IN_PLACE_SINCE`) | establishment |
| a method's retirement | the owner's decision that a method stops counting from a given draw (file `I_AM_RETIRED`) | - |
| report coverage | which draws and workbooks the owner has asked the reports to cover (ALL, LAST, chosen draws), recorded in the reports folder | inventory |
| clock times | when a file was written, by the PC's clock: kept for the record only, never a scientific timeline | times |

## 3. The owner's ideas, each with Claude's view (for joint advice; rejection is fine, as he said)

**3.1 Deleting something on purpose, to have it made again (group 1).** "We may even delete one on purpose to force
a re-calculate for all methods." **Claude: adopt this as a principle.** Deleting a derived file or folder on purpose
should be a supported, safe way to have the system make it again: a method's stored work, the OV-1 series, the
reports folder, the job's record, the results file. It fits "it just works" exactly, and it is how most of the
register's rows would be tested. One clarification for him: deleting the results file has it fetched again; if the
fetched file is the same as before, nothing needs recalculating, so nothing is. **To force every method to be
recalculated there is already a command, `Run_Research.bat --rebuild-all`** (the manual's Appendix A; and
`--rebuild family/variant` for one method).

**3.2 Group 2 "along the lines of group 1, or is that too complex?"** He is on the mark: it is the same approach,
and mostly built already. A method's damaged or missing stored work is deleted and made again today; the register
adds only noticing a well-formed but altered record (section 3.3's check).

**3.3 Group 3: "unless the last few are clobbered, whereupon retired jobs could get resurrected? Is some concept
like PAR2 or equivalents ...".** A real point. Today a method's retirement lives in one place, its flag file; a
deleted flag file silently brings the method back. The register adds a second place (the job's record). **A third
already exists: the backup made after every job holds the flag files too.** So the order of fallbacks would be:
the flag file; the job's last record; the newest backup that holds it; and only if all three are gone, the method
is passed over and he is told (never silently counted again). **Claude's view: no PAR2-like mechanism is needed;
three independent copies are enough for a small file.** But it uses the backups as a read-only source, which he
may see as touching the "not fussed about backup ZIPs" area: his choice (section 6, question 2).

**3.4 Group 4 and 4b, reports: "I do not know what this one is. Lost reports? They can be regenerated."** Yes,
they can. 4b is only this: the reports folder also records **which** reports he asked for (every draw's ranking
files, ALL, or only the latest, LAST, and any workbooks for chosen draws). If that record is lost, "regenerate"
needs a default. Recommended: regenerate everything (ALL), the latest workbook, and warn; regenerating only LAST
would quietly give him fewer reports than he had.

**3.5 Group 5, software: "looks like a show stopper ... restore from backup, catch up infra/software gaps by
Make_Installable and install from DEV then and do catch-ups?"** Exactly right. The system cannot repair its own
software; its part is to notice what is missing and print the command. The fix is his: in QA or PROD,
`Install.bat` from DEV (after `Make_Installable.bat` there) or `Copy_From_PROD.bat software QA`, or `Restore.bat`
from a backup; in DEV, Git (the software there is under version control). The next ordinary run then catches up.

**3.6 4c, "draw holes" doing recalculations and re-reports.** A good general idea, and largely in place already: a
hole in the results file is refused and fetched, a hole in a method's stored work makes that method again, a
missing report for a draw is made again. What it does not catch is a report that is present but damaged. Proposed:
adopt "draw hole" as the term, and state the rule plainly in the design: every draw hole, at every level, is
filled by making again.

**3.1a The owner's reply (23:13), which settles 3.1:** "'the fetched file is the same as before' and therein lies the
rub of that ... if it is deleted how can you be assured it was the same? In any case it would likely have been
deleted for a good reason so go ahead and recalculate and re-report etc." **Claude agrees, and withdraws the
clarification above.** Sameness could be shown only from a surviving record of the file's SHA-256 (the ledger or the
job's record), which is the checksum-led thinking he has asked us not to depend on. **Proposed rule: a deleted
results file (deliberate or accidental) is fetched again in full, and that game's science and reports are
recalculated and re-reported in full** (`--rebuild-all` for that game, in effect). One rule, no proof needed; the cost
is one full recalculation of one game (about 10 minutes at 10 workers), already accepted. Its one consequence to
state plainly: forecasts made again after their draws' results are on file are marked as made after (as at any full
rebuild, an engine change included).

## 4. His row questions, answered briefly

| Row | His question | Answer |
|---|---|---|
| 1 | is "tree behind" a simple catch-up? | yes |
| 2 | what is "game never filled"? | a tree with no results file for a game: a new tree. First fill |
| 3-5 | recalculate and re-report? | only if the results actually changed; if the file is put back the same, nothing changed |
| 8 | `.part-` file | a half-written file the updater leaves if it is stopped mid-write; harmless. Proposed: removed (kept aside) automatically |
| 10 | how could this arise? draws are not re-fetched | they are: every catch-up fetches the last five months again and checks them against the results file (23 and 22 draws on 9 December). A disagreement means the website corrected a result, or the local file was altered |
| 12 | timeline is draw numbers | agreed; the clock is used only to ask the website its date range |
| 16-18 | what list? | a method's stored work (glossary) |
| 21 | is "in place since" still useful? | yes: it is the start draw of the second OV-1 series in each tree, the honest record of how a method did after it was put in place there, as distinct from its back-filled history |
| 22 | how can it be passed over if unreadable? | it is a small flag file; unreadable means garbled. That one method is skipped for that game, everything else runs |
| 23 | a BIG warning; will the reports and workbooks still run? | yes: the other methods and the reports carry on; the failed method is warned and listed again at the job's end, and the job does not finish clean. A bigger warning is a fair request for the design |
| 28 | reports find no current science (he marked R) | `Run_Research.bat` already does both, science then reports; only `Run_Reports.bat` alone refuses. Option: it could start the science itself. Both AIs advised against (it would fetch from the website or recalculate unasked); for joint advice |
| 30 | what times? | clock times of when each report file was written, for the record only. Proposed: move to "not a concern" |
| 37 | source_data not code? | right: data (glossary) |
| 42 | `REPORT_SETTINGS.ini` deleted (he marked S) | none of his three trees has one (the counts of phase B say so); without it the reports use their defaults. Deleting it is harmless. Proposed: accept |
| 44 | method folder lost | as 3.5: noticed, command printed, he reinstalls |
| 45 | `I_AM_INSTALLABLE` lost | it is DEV's mark that software may be installed; if lost, `Make_Installable.bat` writes it again. Never written by the system by itself. Accept |
| 46 | job log lost | the record of past jobs; a new one is begun, history not invented. Accept |
| 47 | lock deleted while a command runs | only if someone deletes it by hand mid-run; his standing rule forbids that. Accept |
| 48 | earlier ledger lines damaged | the results ledger's older lines are history only; the last line is what counts. Accept |
| 49 | grabs or saved copies lost | the website downloads and old results files kept in `source_data`; only useful to put the results file back. Accept |
| 50 | every trace of a game gone | becomes a first fill, said plainly. Accept |
| 51 | a wrong draw older than five months, the same in file and ledger | not noticed cheaply; refetching all history every run would cost many page loads. Accept (a full refetch can be forced by deleting the results file, 3.1) |
| 52 | a bug in the software | prevented by review and tests; fixed by a corrected version and a recalculation. Not self-repair |
| 53 | install ZIP | phase F, as agreed |
| 54 | backup ZIP damaged | accept, as he said |
| 55 | a whole tree lost | he recreates it (`Create_Tree.bat`); then a first fill. A stop |
| 56 | disk full, permissions | a stop while it lasts; made again on the next run once fixed |
| 57 | a repair interrupted | the next run finishes it. Repair |

## 5. Proposed changes for v0.4 of the register

1. The glossary (section 2) as a sheet and in the text; the owner's terms win.
2. Words, not letters: Today = "automatic now", "possible, not yet", "stop (owner acts)", "not noticed now";
   Response = "make again", "put back", "prevent", "stop", "leave as is".
3. A principle added: **deliberately deleting a derived file or folder is a supported way to have it made again**
   (3.1); and the existing `Run_Research.bat --rebuild-all` named for forcing every method.
4. A principle added: **every draw hole, at every level, is filled by making again** (3.6).
5. Group 3: the fallback order flag file, job's record, newest backup (3.3), subject to his choice.
6. Rows moved: 30 and 42 to "not a concern"; rows 49 to 57 as answered in section 4.
7. The Groups sheet's "What it means" reworded as "what we do about it", as his header asked.

## 6. Questions

**To the reviewer:** (1) Do you agree with sections 3 and 5, above all the deliberate-deletion principle (3.1) and
the three-copy fallback for a method's retirement (3.3)? (2) Is the glossary right against the code and the manual,
and what would you add? (3) Row 28: keep `Run_Reports.bat` refusing, or let it start the science? (4) Anything
where Claude has explained the owner's question wrongly.

**To the owner, once the reviewer has answered:** (1) the glossary, corrected; (2) may the newest backup be read
as a third source for a lost method retirement (3.3)?; (3) the rest of v0.4.

END.
