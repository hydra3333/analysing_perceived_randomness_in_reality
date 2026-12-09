# Self-repair: what "it just works" covers - an inventory for both AIs to agree before any design (v0.1)

9 December 2026. Written by the Claude web chat on Fable 5.2, at the project owner's direction (20:35). **Not a
design and not for ratification.** It is a list for the reviewer to check, add to and challenge, so that the two
AIs agree what can and cannot be put right automatically, and show the owner, before anything is designed.

## 1. The owner's correction of scope (20:35), in his words

"'Only when a game's results file and ledger aren't a verified pair does the updater try a repair' does not align
with our intent. The principle is 'it just works'. Thus if something is detected as wrong or missing then we
attempt recalculate/report repair. From one perspective a walk-forward with new methods or even a catchup could be
considered as a repair of a sort. This business about relying on checksums and ledgers and anchors etc is fine in
principle if it helps but looking at it only from that perspective risks missing the aim of 'it just works' and
has potential for over-engineering. If something is detected as wrong then we fix it if we can - my initial
assumption is recalculate and re-report and fix ledgers etc for the 'broken' bit(s) would probably fix most
things. Not fussed about recalcs and re-reports when engine/infra changes, it is the accepted cost for such
changes."

**So `exchange/Claude_Self_Repair_Specification_v0_1_20261209.md` (entry 897) is on hold and is not for review.**
It treated one layer only (rows 3 to 9 below), and leaned on checksums more than the aim needs. What of it is
kept is decided after this inventory is agreed.

## 2. One idea that seems to cover most of it (for the reviewer's challenge)

Everything the system holds is derived, in a chain, and each link can be made again from the one before:

    the official source  ->  the accepted results (file + ledger)  ->  forecasts, scores, series  ->  reports

**"It just works" would then be one rule: whatever is found wrong or missing is set aside (never deleted) and made
again from the link before it, and the system says so with a numbered warning.** A catch-up, a walk-forward for a
new method and an engine rebuild are already that rule; the gaps are the places where today the system stops and
waits instead. A checksum that happens to survive is then only a way of adding "and it is proved the same as
before" to the warning; it is not a condition of the repair.

What the rule cannot reach is whatever has no link before it, is not the system's to change, or needs a judgement:
section 4.

## 3. The inventory

**ALREADY** = the system puts it right by itself today. **CAN** = today it stops or waits; it could put it right.
**CANNOT** = it should go on stopping, for the reason given. **?** = for the two AIs to settle.

### 3.1 The official source to the accepted results (the updater)

| # | What is wrong or missing | Today | Class | "It just works" would |
|---|---|---|---|---|
| 1 | the tree is behind, by any amount | catch-up | ALREADY | - |
| 2 | the tree holds nothing of a game | first fill | ALREADY | - |
| 3 | an update was interrupted: the new results file is in place, its ledger line is not | VERIFY FAIL; waits | CAN | put the pair right, fetch again |
| 4 | a ledger line was cut short | VERIFY FAIL; the job STOPs that game | CAN | write the ledger clean, go on |
| 5 | the results file or the ledger is lost or damaged, the other is there | VERIFY FAIL; waits | CAN | fetch the history again, write both |
| 6 | both are lost, research is still there | REFUSED; waits | CAN | the same (the owner's case G, entry 848) |
| 7 | a first fill was interrupted | VERIFY FAIL; waits | CAN | begin it again |
| 8 | a leftover `.part-` file beside a good pair | WARNING every run; the owner deletes it | CAN | set it aside, once |
| 9 | a results file could not be written (`FILE ERROR`, a file held open) | "check first" | CAN | the next run finds row 3 or 5 and repairs it; the cause (a program holding the file) is the owner's |
| 10 | a fetched draw disagrees with an accepted draw | VERIFY FAIL | CANNOT | the owner's own rule: never silently replaced; a discrepancy is looked into |
| 11 | the website blocks, does not answer in time, or does not return what it must | STOP; the next run asks again | CANNOT | the manners rule: no retry, no evasion, no other source |
| 12 | the newest accepted draw is dated after the PC's date | REFUSED | CANNOT | nothing ever changes the PC's date |
| 13 | a link, a junction, a hard link, an unreadable path | VERIFY FAIL | CANNOT | not the system's to guess what such a path is |

### 3.2 The accepted results to the science (the research job)

| # | What is wrong or missing | Today | Class | "It just works" would |
|---|---|---|---|---|
| 14 | new draws; a new method; a changed method; a changed engine | filled, made again | ALREADY | - |
| 15 | the results changed under stored forecasts or scores | the lines that no longer follow are dropped and made again, marked as made after | ALREADY | - |
| 16 | a list's last line was cut short | cut, and the job goes on | ALREADY | - |
| 17 | a list is damaged elsewhere (an unreadable record, a gap, a repeat, a score without its forecast) | the game STOPs by a fault; waits | CAN | set that method's lists aside and make that one method again from its first draw, as a changed method is |
| 18 | one of a method's two lists is missing | to be checked in the code | ? | the same as 17 |
| 19 | a series file is missing or damaged | both series are made again by every job | ALREADY | - |
| 20 | the science identity or the stored engine fingerprint is missing or unreadable | written again by the job; an unknown engine means a rebuild | ALREADY | - |
| 21 | a method's `IN_PLACE_SINCE` cannot be read | written afresh and warned: the method counts from now | ALREADY | (the true earlier date cannot be recovered: it is a record of an event, not derived) |
| 22 | a method's `I_AM_RETIRED` cannot be read | the method is reported and passed over | CANNOT | whether it is retired must be known; it is the owner's decision on file |
| 23 | a method's calculation fails | warned; tried again by the next job | ALREADY | (a method that always fails needs its code corrected) |
| 24 | a worker process fails | the job stops; the same command continues | ? | run on by itself? Claude leans no: one command, and "nothing retries by itself" has protected the PC |
| 25 | the PC stops in the middle of a job | the same command continues | ALREADY | - |

### 3.3 The science to the reports

| # | What is wrong or missing | Today | Class | "It just works" would |
|---|---|---|---|---|
| 26 | reports are stale or missing | made again | ALREADY | - |
| 27 | a report could not be replaced (open in Excel) | left, marked NOT CURRENT, made at the next run | ALREADY | (closing Excel is the owner's) |
| 28 | `Run_Reports` finds no science identity, or one that does not agree | REFUSED: run the job | CANNOT, by design | the reporting part never computes science; the job does, and then reports |
| 29 | `REPORT_SETTINGS.ini` is wrong | REFUSED for that game | ? | make the default reports and warn? They are not science; but they are the owner's own settings |
| 30 | the reports' own inventory or times file is damaged | to be checked in the code | ? | treat every report as stale and make them again |

### 3.4 The tree, the software and the PC

| # | What is wrong or missing | Today | Class | "It just works" would |
|---|---|---|---|---|
| 31 | the backup after a job was not made | warned; the next job makes one | ALREADY | - |
| 32 | a lock left by a command that was stopped | REFUSED until the owner deletes it by hand | ? | remove a lock whose process is shown gone? Claude leans no: a lock kept by exit code 5 must never be removed, and a process number can be given to another program |
| 33 | a file of the installed software is missing or changed in QA or PROD; the game definitions file is faulty | REFUSED: install again from DEV | CANNOT | a tree holds no second copy of its software; software changes only through DEV |
| 34 | `ENVIRONMENT.ini` wrong or missing; the tree is not where its settings say; its Python is missing | REFUSED | CANNOT | the owner's settings and PC |
| 35 | an install, a copy between trees or a restore failed part way | STOP; it names the backup it made first | CANNOT | which state to go back to is the owner's decision |
| 36 | the disk, the PC's date, another program holding a file | - | CANNOT | outside the system |

## 4. What cannot be made again, in one place

1. **What has no link before it:** the owner's own decisions on file (settings, a method's retirement), the
   installed software, and the time at which something was first done (a forecast made again is truthfully marked
   as made after its result; an establishment date written afresh counts from now).
2. **What is not the system's to change:** the website's behaviour, the PC's date, links and junctions, locks that
   may belong to a running process, files held by another program.
3. **What needs a judgement:** the official source disagreeing with a draw the tree has accepted (row 10).

## 5. What Claude asks of the reviewer

1. Is section 2's one rule the right reading of the owner's words? Where does it fail?
2. Check the inventory against the code and the manual's section 9: what is missing, and which class is wrong?
3. Your view on each `?` (rows 18, 24, 29, 30, 32).
4. For the CAN rows of 3.1: is "set aside, fetch the history again, write both, warn; add 'proved the same' only
   where a checksum happens to survive" enough, with rows 10 and 11 as its only stops? Or is the local putting
   back of v0.1 (no website needed) worth keeping for rows 3 and 4?
5. Anything the owner should hear before the two AIs put an agreed list to him.

END.
