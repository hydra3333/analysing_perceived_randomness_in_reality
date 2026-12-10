# The one integrated design: the final cross-check of the whole (v0.1)

10 December 2026, 23:10. Made by the Claude web chat **on Fable 5.2**, as the owner's plan set aside (entry 963).
The eight sections were written on Opus 5.5; this is the one reading of everything together before the reviewer's
whole-design review and the owner's ratification. It decides nothing new. No code, and nothing on any PC.

## 1. What was read together, and against what

The design is these documents, and nothing else:

| Part | Document (in `exchange/`) | Version after this check |
|---|---|---|
| The frame | `Claude_Integrated_Design_Simple_Frame_v0_6_20261210.md` | v0.6 (unchanged) |
| S1 the start of every command; the installed record | `Claude_Integrated_Design_S1_Start_And_Installed_Record_v0_3_20261210.md` | v0.3 |
| S2 the results updater | `Claude_Integrated_Design_S2_The_Results_Updater_v0_3_20261210.md` | v0.3 |
| S3 the research job | `Claude_Integrated_Design_S3_The_Research_Job_v0_2_20261210.md` | v0.2 |
| S4 the reports | `Claude_Integrated_Design_S4_The_Reports_v0_2_20261210.md` | v0.2 |
| S5 retire and reinstate | `Claude_Integrated_Design_S5_Retire_And_Reinstate_v0_1_20261210.md` | v0.1 (unchanged) |
| S6 settings, names, backups, the environment | `Claude_Integrated_Design_S6_Settings_Names_Backups_Environment_v0_2_20261210.md` | v0.2 |
| S7 the release, the receiver, the checklists | `Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_2_20261210.md` | v0.2 |
| S8 messages, the first install, what changes, tests | `Claude_Integrated_Design_S8_Messages_First_Install_Build_Tests_v0_2_20261210.md` | v0.2 |

**Read against,** as the owner directed (the frame is not a complete description): the baseline v1.2, every
requirement REQ-01 to REQ-37 with its accepted risks; the 26 joint proposals (v1.1); the ZIP requirements v0.9 (Z01 to
Z20 and its table of commands); the owner's decisions, 898 to 961, later ones winning (925, 928 to 934, 945, 946, 956
to 961 above all); and the reviewer's reading notes SF-C01 to SF-C06 and its turns 1 to 8 of the re-examination.

## 2. What the check found, and the corrections made

Sixteen findings. None changes the architecture, adds a mechanism, or needs a decision from the owner. Each is
corrected in the new version of the section named.

| # | Finding | Corrected in |
|---|---|---|
| C-01 | S7 said a copied installed record notes the backup it came from; S1's record had no place for it. REQ-20 asks that software which came by a copy from a PROD be recorded. | S1: the record names that backup, beside the last DEV release; the next install clears it. S7 says the same |
| C-02 | The installed record's text form was not stated. | S1: the project's text form, as the job's record |
| C-03 | S2 kept numbering a replaced ledger on from whatever version could still be read from the old one: a small salvage nobody asked for. | S2: a replaced ledger starts at version 1 |
| C-04 | S3's table listed an unreadable start or retirement file both as a plain notice and as a warning. | S3: the notice is for a file that is missing or holds another draw; unreadable files have their own rows |
| C-05 | The notice's remedies did not say that a retirement made now is a new boundary (the old one does not come back), nor what to do in DEV (REQ-15). | S3 |
| C-06 | After a copy of software the arriving start and retirement files are the source's, so notices are expected then too; S3 and S7 said so only for data. | S3, S7 |
| C-07 | S3 treated every list it could not read as damage to be made again. A list that cannot be reached because of the disk or permissions is a true stop, not a reason to delete (the reviewer's SF-C02; REQ-28). | S3 |
| C-08 | S4: a reports folder deleted whole, inventory and all, leaves no evidence that the game was ever reported, so it comes back as LAST, not ALL. REQ-11 says deleted reports are made again. | S4 states it, with the remedy (`Run_Reports ALL`); section 6 below lists it as a small accepted limit |
| C-09 | The optional transfer folder in the settings (REQ-30) had no stated use. | S6: in DEV, where `Make_Release` writes when no folder is named; nothing else uses it |
| C-10 | S6 read a backup's instance word from its name, which cannot be told apart from a PC's name. | S6: the instance word from the settings inside it; the PC and time from the name |
| C-11 | Where the first package list comes from, and which Python runs the dependency script, were not said. | S6: the first list is DEV's environment as it stands; the script runs in the tree's `.venv` |
| C-12 | S7's start program demanded the release's exact Python even to copy data or check a ZIP, against the frame (FS-02): the tool needs only a Python it supports. | S7 |
| C-13 | How the receiver learns a target's Python and package versions without running the tree's code was not said (the reviewer's note 2). | S7: it asks the target's `.venv` Python for its versions; none of the tree's code is run |
| C-14 | An install could change software and only then meet S5's refusal to retire (a game whose results cannot be read), leaving a failed install where a refusal before any change was possible. | S7: every planned change of status is checked in step 1 |
| C-15 | S7's readiness check for a copy of data spoke of an installed record, which DEV does not have. Smaller: the unpacked release folder's fate; the kept lock's line naming the operation (Z05). | S7 |
| C-16 | S8 put a garbled retirement file under "software, environment or settings"; it belongs with starts and retirements. Tests the baseline lists were missing from S8's gathering: a restore and a move, the PC kept through a copy, two trees of one role. The i5's proposed 4 workers were not mentioned. | S8 |

## 3. The walks across sections

Each sequence was followed through every section it touches. "Holds" means the sections agree and the result is what
the baseline asks.

| Sequence | Through | Result |
|---|---|---|
| A results file is lost; the updater repairs it; a job follows | S2 rows 3 to 5, S3's one check, S4 | Holds. Unchanged draws: nothing is made again, no report goes stale. Changed draws: what depended on them is made again; every held report goes stale and is made again |
| A repair cannot be accepted (website STOP, or a conflict) and a job runs without fetching | S2, S3 step 4, S8 | Holds. That game is not worked and its record is left; the run is not clean; the other game is worked |
| The owner retires a method locally; later a release carries it as active | S5, S7 section 4, S3 | Holds. The plan shows the reinstatement; the status is changed by S5's code; the job fills the missed draws as made after; a plain notice |
| An install pauses for `.venv`; a job is started meanwhile by mistake | S7 step 4, S1 step 4 | Holds. If the environment scripts changed, the software no longer matches its record and the job stops, naming the installer. If they did not, nothing in the tree changed. The owner's tasks-off procedure is the guard (REQ-21) |
| An install fails after changing software; the owner clears the lock and runs a job instead of the installer | S7 step 6, S1 step 4 | Holds. The installed record is written only after verification, so the software differs from it: STOP |
| A copy of data fails half way; the owner clears the lock and runs a job | S7, S3 | Holds without anything built for it. Every stored line is checked against the accepted results by its own digest; work that does not follow is made again; a pair that is not accepted is not worked. The clean remedy is the copy again or the backup |
| PROD's data is copied into a QA whose methods have other start and retirement files | S7 section 5, S3 section 3 | Holds. Notices, no cause claimed; the QA's own files govern; the job fills or drops accordingly |
| PROD's software is copied into a QA; later DEV's next release is installed | S7, S1 | Holds. The record came with the snapshot and names the backup; the install plans against it and clears that line |
| A fresh tree: install, pause, rebuild, install again, first run | S7 sections 3 and 6, S1, S2 row 5, S3 | Holds. No launcher until complete; no automatic job; the first run is a first fill of both games; starts are set then |
| A tree is restored from its own backup, or moved | S7 section 6, S1, S3, S4 | Holds. A coherent snapshot is checked in the ordinary way; nothing is made again because of a move |
| DEV at the changeover | S8 section 2, S6 section 1, S3 | Holds. Old-form settings are refused with the remedy; the engine change is compared first and not reported as damage; one recalculation |
| Both games, the lock, the true stops, the science rules | S1 section 5, S2 section 7, S3 section 1 | Holds. Nothing in any section weakens a safeguard or a science rule; no section pools games or orders anything by date |

## 4. Every requirement, and where the design meets it

| Requirement | Sections | Requirement | Sections |
|---|---|---|---|
| REQ-01 it just works, in proportion | all | REQ-20 what an install does | S1, S7 |
| REQ-02 one DEV, ZIPs only | S7 | REQ-21 Python and packages | S6, S7 |
| REQ-03 the science rules | S3 | REQ-22 changed software noticed | S1 |
| REQ-04 the safeguards | S1, S2, S3 | REQ-23 a fresh tree | S7, S8 |
| REQ-05 a lost results file or ledger | S2, S3 | REQ-24 the first install | S8 |
| REQ-06 the website disagrees | S2 | REQ-25 which ZIP may go where | S7 |
| REQ-07 what the updater keeps | S2 | REQ-26 moving a tree | S4, S7 |
| REQ-08 every draw hole | S3, S4 | REQ-27 recovering a tree | S7 |
| REQ-09 owed work | S3, S4, S8 | REQ-28 the true stops | S1, S2, S8 |
| REQ-10 the check against the last record | S3 | REQ-29 names; the PC on each line | S3, S6 |
| REQ-11 deleting is a supported fix | S1, S2, S3, S4 | REQ-30 the settings file | S6 |
| REQ-12 reports made again | S4 | REQ-31 the game definitions | unchanged; in every release (S7) |
| REQ-13 retire and reinstate | S5 | REQ-32 telling the owner | S2, S7, S8 |
| REQ-14 what reinstating means | S3, S5 | REQ-33 look before overwriting | S2, S4 |
| REQ-15 a start or retirement that differs | S3 | REQ-34 running unattended | S7, S8 |
| REQ-16, REQ-17 the two ZIPs; a release | S6, S7 | REQ-35 plain words | S8 |
| REQ-18 checking a ZIP | S6, S7 | REQ-36 tests and acceptance | S8 |
| REQ-19 the installer | S7 | REQ-37 not required; postponed | S8 |

Each section's own "checked against the prior decisions" list names the proposals, ZIP requirements, entries and
reading notes behind it. Read against the sources, no decided approach was found missing; the three places where a
decision was only partly carried are C-01, C-05 and C-16 above.

## 5. The points the sections left for this check

| Point | Settled as |
|---|---|
| P1 a method held back on purpose runs at its held version | as ratified (REQ-20); the record lists the version installed |
| P2, P12 exit code 2 means "refused at the start" and, for the updater, "a website STOP" | kept; the words differ, and both mean "look at it" |
| P3 a ledger that cannot be continued is replaced | kept; simplified (C-03) |
| P4 the newest download only | as RAT-162 decided |
| P5 a count of lines by PC in the summary series' audit | not added; REQ-29 does not ask for it |
| P6 a list changed outside a job: the whole method made again | kept: the simple sound remedy |
| P7 the evidence of workbooks asked for, after a lost inventory | the workbook files on disk; see also C-08 |
| P8 retire refused when a game's results cannot be read | kept; an install checks it before any change (C-14) |
| P9 odd characters in a PC's name | refused plainly; the instance word is read from the settings (C-10) |
| P10 a replacement PROD by a copy of both into an empty folder | goes through the fresh folder's pause, then the copy, then the job without fetching |
| P11 "older" judged by the times in release names | kept, with `--older` (accepted, REQ-20) |
| P13 the receiver's exit codes 6 and 7 | the only new exit codes in the design |

## 6. Limits that this reading made visible (all small; none needs a decision)

- A reports folder deleted whole comes back as the ordinary LAST; `Run_Reports ALL` restores the rest (C-08).
- A retire, by the command or by a release, waits until every game's results can be read (P8, C-14).
- The installed record's check covers software; it does not notice a changed report or settings file (REQ-22's
  accepted limit).
- A copy or an install that fails is put right by the owner: the same thing again, a restore, or a fresh tree
  (RAT-162).

## 7. The simplicity check

What the whole design adds to today's system, counted once:

- **One new file per tree:** `records\INSTALLED.json` (a QA or a PROD).
- **Two new commands in a tree:** retire and reinstate. **One in DEV:** make a release. **Two in a release folder:**
  install, and copy from a backup (one receiver behind both, with `--show` and `--check`).
- **In the updater:** one repair branch, its comparison, and one tidying rule.
- **In the job:** one look-before-change step and its notices; the PC on each line.
- **In the reports:** three small rules (the path; a lost record of what was asked for; a lost status file).
- **In the environment:** one exact list; the settings file in its new form; a backup that cannot write over another.
- **Every BAT thin, with its Python program.**
- **Removed:** five cross-tree DEV commands.

Nothing is designed or tested for a moment at which a PC might stop. No note, marker, register or second fingerprint
scheme exists. The reviewer is asked to say if anything here is still more than the decided approaches need.

## 8. For the reviewer's whole-design review

Please review the design as a whole (section 1's nine documents) against the baseline v1.2 and the prior decisions
and agreed approaches, not against the frame alone; with extra vigilance for the sections written on Opus. Then the
owner is asked to ratify before any build.

END.
