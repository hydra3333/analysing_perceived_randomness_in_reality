# Proportionality review of the design frame and sections S1 and S2 (v0.1, for the owner and the reviewer)

10 December 2026, 20:14. Written by the Claude web chat on Fable 5.2 (High), on the owner's direction (decision
log entry 956, and his note of 20:11) and the reviewer's advice. It reviews the agreed frame (skeleton v0.3) and
sections S1 and S2 for what can be dispensed with. **It proposes; it decides nothing.** If the owner and the
reviewer agree, a much shorter frame replaces skeleton v0.3, S1 and S2 are rewritten to it, and the baseline is
reissued with the changed words. No code, and nothing on any PC.

## 1. What went wrong

- **The owner's rule was "simplicity first, complexity only where warranted", and a fresh tree or a restore as an
  ordinary remedy.** The frame instead took "work that is owed is never forgotten ... through a power cut"
  (REQ-09) as something to engineer for at every step of every command. Three new files, six rules, hand-over
  rules, tables of what holds at each interruption, and a test for each row followed from that one sentence.
- **Power cuts are in the risk register** (rows 3, 25, 32, 35 and 57), and its own treatments were modest: "the
  next run continues" and "stops: you act". The excess came afterwards: in the wording of REQ-09 and REQ-21,
  which the owner approved unread while unwell; in Claude's skeleton; and in two rounds of review that each added
  interruption cases. Each addition looked reasonable alone. Nobody asked what the whole had become.
- **It is not the owner's oversight.** Both AIs had his direction and did not let it limit the engineering.

## 2. The test applied here

The reviewer's priorities, adopted as the design's criterion:

| Kind of thing | How much design it gets |
|---|---|
| Scientific correctness | rigorous, as always |
| Ordinary operations | reliable, simple, convenient |
| Common recoverable faults (a deleted file, a draw hole, a method changed) | automatic self-repair, mostly as the job already does today |
| Unusual failures | a safe refusal and clear instructions |
| Extremely unlikely failures (a power cut at a particular moment) | accepted: run it again; if that does not work, restore or start afresh |

**One question decides each mechanism:** would its absence let the system produce wrong science without saying
so? If not, and a rerun, a restore or a fresh tree puts things right, it goes.

## 3. What can be dispensed with

| # | In the frame, S1 or S2 | Proposal | What does the job instead | What is accepted |
|---|---|---|---|---|
| 1 | **The note file** `TREE_NOTE.json`: `remake_owed` in two parts, the hand-over rules, six operations, the rules for a note that cannot be read | **Cut** | At a repair the updater deletes that game's stored calculations itself, just before it accepts the repaired history. The next job finds them missing and recalculates, as it does today. | A repair costs a recalculation even when not strictly needed (already agreed). |
| 2 | **The register of deliberate changes** (`on_purpose`: exact change, before and after, record digests, when written and cleared) | **Cut** | A start or retirement that differs from the job's last record is always reported as a plain notice saying what differs and what to do if it was not intended. Nothing is ever put back (option A, as agreed). | After a retire, reinstate, install or copy, the next job prints a notice about a change the owner made himself. |
| 3 | **The marker file** `UNDER_WAY.txt`: its keys, two phases, four-step life, the test in every launcher BAT, the second test under the lock | **Cut** | The tree's one lock, as today. An install or copy that pauses or fails leaves the lock in place, and its text says why and what to do. | After a failed install or copy the owner clears the lock by hand (as for any left lock) and runs it again, restores, or starts afresh. |
| 4 | **Tables of what holds at each interruption** (S1 sections 4 and 5; S2 section 3), and a test for each row | **Cut** | One rule for everything: if a command is interrupted, run it again; if that does not put it right, restore or start afresh. Files are still written whole, as today. | An interruption at an unlucky moment may need a restore or a fresh tree. |
| 5 | **After a repair, reports newly made for every past draw** (forced "ALL") | **Cut** | The reports the tree already holds or has asked for go stale by the reports' own existing test and are made again. | Reports the tree never had are not created; `Run_Reports ALL` makes them if wanted. |
| 6 | **Copy of software, or of both, from a PROD's backup;** the snapshot's own package list; the pause for it; its entry in the installed record | **Cut** | A copy brings data only. Software comes only from a release. To make a QA match a PROD, install the release the PROD has. A replacement PROD is a fresh tree, an install, then a copy of data from the old PROD's backup. | Reproducing a PROD's exact older software needs its release folder to have been kept. |
| 7 | **The results-only seed** into a fresh tree | **Postponed until needed** | A fresh tree fetches its whole history, as agreed. | If the official source ever stops serving the whole history, this is built then. |
| 8 | **Take-over of an unfinished install by another release;** the resume binding of a backup (size and SHA-256) | **Cut** | Run the same thing again, or restore, or start afresh. | A faulty installer met half way means a restore or a fresh tree, then the mended release. |
| 9 | **The check-only use** of the start program; the start program compared with copies inside the ZIP | **Cut** | The restore checklist uses Python's own ZIP test and its own unpacking into an empty folder. A backup is the tree's own product, not a foreign archive. | A backup is not given the full path check before a restore by hand. |
| 10 | **A facts file inside each backup** | **Cut** | What a copy needs to know is already in the backup: its settings file (role, PC), its installed record (release), its results files (last draws). | None. |
| 11 | **A new way of never writing over a ZIP** (unique temporary name, a rename that fails) | **Cut** | Today's way: names carry the time to the second, and a name already taken gets a number. | None. |
| 12 | **The rule keeping a "conflict download" beside the newest one** (S2 section 5) | **Cut** | Per game: the newest download is kept; older ones go when a newer one is written. | The download from an earlier failed run is not kept once a later run has fetched again. |
| 13 | **How a method "came"** (release, held back, left alone, snapshot) in the installed record; the special path for a tree with no record and unknown extra methods | **Cut** | The installed record is a plain list: the release applied, and the fingerprint of each part and each method the installer left in the tree. A method folder not on the list stops the tree, like any other difference; the owner deletes it or restores. | None. |
| 14 | **Six rules and thirteen mechanisms (M0 to M12),** with a wide table of every command against every mechanism | **Shrunk** | Three plain rules (section 5), and a short list of what each command reads and writes. | None. |
| 15 | **Sections S1 and S2 as written** | **Rewritten** to the simpler frame, at roughly a third of their length | - | - |

## 4. What stays, and why

| Kept | Why it earns its place |
|---|---|
| The updater repairs a lost or damaged results file or ledger instead of refusing; a credible held file is compared first and a difference STOPS; the warning names the draws that changed | The owner's own decisions (deleting a file is the fix); and it protects the official results. |
| The job compares what is on the disk with its last record; a method whose stored lists differ is recalculated | One comparison, using a function that already exists. It catches a list edited so that it still looks valid, which is wrong science without a sign. |
| Retire and reinstate as two small commands in every tree | The owner's decision. Each writes or removes one small file. |
| A release as one folder (the ZIP, its checksum, a thin BAT with its Python program); the checksum and a simple path check before unpacking; the installer running with the PC's Python | The owner's decisions (ZIPs only; two PCs; thin BATs). The checks are a few lines and stop a damaged ZIP being installed. |
| One installed record per tree, and a STOP when the software no longer matches it | Without it a damaged method file silently becomes "a new version", its good results are deleted, and results are made with damaged code. The remedy is one command. |
| The installer stops when Python or the packages differ, puts in the four environment scripts, and the owner rebuilds `.venv` | The owner's own instruction (entry 934). |
| Exact package versions; the PC on each computed line; the settings file naming only its own tree | The owner's decisions for two PCs. |
| The lock; files written whole; backups before an install or copy | They exist today and cost nothing new. |

## 5. The design that results, in one page

**Three rules.** (1) Every BAT is thin and has a Python program beside it. (2) Nothing is approved, and no true
stop is passed, on a guess. (3) If a command is interrupted: run it again; if that does not put it right, restore
or start afresh.

**One new file per tree:** `records\INSTALLED.json` (QA and PROD).

1. **Ordinary runs** work as today. The job already fills draw holes, recalculates what is missing or changed,
   and remakes everything after an engine change.
2. **The updater.** An accepted results file and ledger: the ordinary update, unchanged. Nothing at all: the first
   fill, unchanged. Anything else (one of the two lost, damaged or not agreeing): a repair. It fetches the whole
   history; if a valid results file is held it compares every held draw and STOPS on a difference; otherwise it
   deletes that game's stored calculations, accepts the history, and warns, naming the draws that differ from the
   newest earlier file it kept.
3. **The job** compares each game with its last record before it starts: a list that differs means that method
   is recalculated; a start or a retirement that differs is reported as a notice. It records the PC on each line.
4. **Retire and reinstate** write or remove one small file in the tree they are run in.
5. **A release** is a folder made in DEV. Its installer checks the ZIP, shows its plan, takes the lock, backs up,
   copies what differs, makes each method's status agree with the release, writes the installed record, and runs
   the tree's job. If Python or the packages differ it puts in the four environment scripts and stops, leaving
   the lock with instructions; run again after the rebuild, it carries on.
6. **A copy of data** from a backup is the same program: check, show, lock, back up, replace the data, run the
   tree's job.
7. **Every ordinary command starts** with: the settings, the tree's own Python, the lock, the software against
   the installed record (a STOP if it differs), a warning if package versions differ, the game definitions.

## 6. The ratified words this would change (baseline v1.2, on the owner's word)

| Requirement | Now says | Would say |
|---|---|---|
| REQ-05 | all the game's ranking reports and workbooks are made again; the work owed is noted before anything is accepted | the game's stored calculations are deleted before the repaired history is accepted; the reports the tree holds or has asked for are made again |
| REQ-09 | a note of what is owed is kept until the work is truly finished, through a power cut, a closed window or a STOP | owed work is what the disk shows; any run finishes what it finds; after an interruption, run it again, and failing that restore or start afresh |
| REQ-10, REQ-15 | deliberate changes are told from losses; an inference is withheld after a copy; a warning for a loss | any start or retirement that differs from the last record is reported as a notice with the remedy; nothing is put back; no record of deliberate changes is kept |
| REQ-18 | a backup carries facts about itself; no ZIP is written over, by a new mechanism | a backup's facts are read from its contents; ZIPs are named and numbered as today |
| REQ-20, REQ-21 | a pause releases the lock and notes that an install is pending | a pause or a failure leaves the lock, which says what to do |
| REQ-23 | the two results files may be taken from a PROD's backup into a fresh tree | postponed until needed |
| REQ-25 | data, software or both from a PROD's backup | data only: from a PROD's backup into DEV, a QA or a replacement PROD; from a QA's backup into DEV |
| REQ-27 | a backup is checked with the path rule before a restore by hand | Python's own ZIP test, then unpacked into an empty folder |
| REQ-36 | rehearsals of an interrupted install and copy, the pause and its resumption, and more | rehearsals of what the design does: a repair, a comparison notice, an install run twice, a paused install, a copy of data, a stop on changed software |

## 7. What the reviewer is asked

1. Do you agree each cut of section 3, or which would you keep, and why (by the one question of section 2)?
2. What else in the frame, S1 or S2 would you cut that this review has kept?
3. Does any cut let the system produce wrong science without saying so?
4. Are the changed words of section 6 right, and is anything else in the baseline now out of step?

END.
