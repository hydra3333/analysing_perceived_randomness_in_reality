# The one integrated design: the final cross-check of the whole (v0.6 CANDIDATE r2)

10 December 2026, 23:10. Made by the Claude web chat **on Fable 5.2**, as the owner's plan set aside (entry 963).
The eight sections were written on Opus 5.5; this is the one reading of everything together before the reviewer's
whole-design review and the owner's ratification. It decides nothing new. No code, and nothing on any PC.
**v0.2, 10 December 2026, 23:37, on Fable 5.2, after the reviewer's whole-design review** (CONDITIONAL CONCURRENCE,
`exchange/ChatGPT_Integrated_Whole_Design_Review_v0_1_20261210.md`): section 1's versions; the walks it qualified
(section 3); the map and the count it corrected (sections 4 and 7); the limit put to the owner (section 6); section
8. Each finding's disposition is in `exchange/Claude_Whole_Design_Review_Response_v0_1_20261210.md`.
**v0.3, 11 December 2026, 00:09, on Fable 5.2, after the reviewer's focused review** (WD-B07 to WD-B10,
`exchange/ChatGPT_Whole_Design_Focused_Review_And_Command_Check_20261210.md`) **and Claude's own check of every
existing command** (X-01 to X-12, `exchange/Claude_Focused_Review_Response_And_Command_Check_v0_1_20261211.md`):
section 1's versions; walk 1 qualified and three walks added (section 3); the reports limit reworded (section 6);
section 9.
**v0.4, 11 December 2026, 00:24, on Fable 5.2, after the reviewer's confirmation review** (WD-B07 to WD-B10 pass;
X-01 to X-12 accepted; two wording corrections, WD-B11 and WD-B12;
`exchange/ChatGPT_Design_Confirmation_And_Proportionality_Check_20261211.md`): section 1's versions; X-03 in
section 9 reworded; section 10. Claude's answer: `exchange/Claude_Confirmation_Response_WD_B11_B12_v0_1_20261211.md`.
**v0.5, 11 December 2026, 22:30, on Opus 5.5, after the design's ratification (RAT-163): RAT-164 (a release is one
ZIP, unpacked whole by the owner; the separate SHA-256 file goes), with the reviewer's CP1-B01 to CP1-B03 (decision
log entry 1000); RAT-165, the concise manual; RAT-166, one full DEV proof: section 1's versions; section 7's count;
section 11. No walk changes its result.**
**v0.6 CANDIDATE, 12 December 2026, on Opus 5.5 (Fable having run out; the reviewer is told), after the owner found
that the design had the whole receiver run on the PC's own Python against his entry 934 (decision log entries 1034
to 1040; the list of differences for his approval, `exchange/Claude_RAT167_List_Of_Differences_v0_1_20261212.md`):
section 1's versions; row C-13; the walk of a pause; section 6's retire line (the reviewer's DP-D05); section 12.
Each changed place says "(RAT-167)". v0.5 stays as the record.**
**v0.6 CANDIDATE r1, 12 December 2026, on Opus 5.5 (step 2e), after the reviewer's review of the candidates
(R167-B04, C01) and the owner's decisions of 12 December on the BAT rule (decision log entries 1042 to 1045):
section 1's versions and readings; P8; section 6's retire line; section 7; section 12's walk of a pause; section
13, new. Each changed place says "(RAT-167 r1)". The list of differences is
`exchange/Claude_RAT167_List_Of_Differences_v0_2_20261212.md`. The v0.6 candidate stays unchanged as the record.**
**v0.6 CANDIDATE r2, 12 December 2026, on Opus 5.5: section 1's versions for S7, the frame and S8 (r2, the
reviewer's R167-R1-01 to R1-03; no walk changes). The list of differences in force is
`exchange/Claude_RAT167_List_Of_Differences_v0_3_20261212.md`; papers naming v0.2 are read with it.**

## 1. What was read together, and against what

The design is these documents, and nothing else:

| Part | Document (in `exchange/`) | Version after this check |
|---|---|---|
| The frame | `Claude_Integrated_Design_Simple_Frame_v0_9_CANDIDATE_r2_20261212.md` | v0.9 r2 (RAT-167 proposed) |
| S1 the start of every command; the installed record | `Claude_Integrated_Design_S1_Start_And_Installed_Record_v0_7_CANDIDATE_r1_20261212.md` | v0.7 r1 (RAT-167 proposed) |
| S2 the results updater | `Claude_Integrated_Design_S2_The_Results_Updater_v0_5_20261211.md` | v0.5 (unchanged) |
| S3 the research job | `Claude_Integrated_Design_S3_The_Research_Job_v0_5_20261211.md` | v0.5 |
| S4 the reports | `Claude_Integrated_Design_S4_The_Reports_v0_4_20261211.md` | v0.4 (unchanged) |
| S5 retire and reinstate | `Claude_Integrated_Design_S5_Retire_And_Reinstate_v0_4_20261211.md` | v0.4 |
| S6 settings, names, backups, the environment | `Claude_Integrated_Design_S6_Settings_Names_Backups_Environment_v0_5_CANDIDATE_r1_20261212.md` | v0.5 r1 (RAT-167 proposed) |
| S7 the release, the receiver, the checklists | `Claude_Integrated_Design_S7_Release_Receiver_Checklists_v0_7_r2_20261212.md` | v0.7 r2 (RAT-167 proposed) |
| S8 messages, the first install, what changes, tests | `Claude_Integrated_Design_S8_Messages_First_Install_Build_Tests_v0_7_CANDIDATE_r2_20261212.md` | v0.7 r2 (RAT-167 proposed) |

**Read against,** as the owner directed (the frame is not a complete description): the baseline v1.2 (v1.3 after
RAT-164; RAT-167 r1: the v1.4 candidate r1 proposed),
every requirement REQ-01 to REQ-37 with its accepted risks; the 26 joint proposals (v1.1); the ZIP
requirements v0.9 (Z01 to Z20 and its table of commands); the owner's decisions, 898 to 961, later ones winning (925,
928 to 934, 945, 946, 956 to 961 above all; RAT-167 r1: and 1034 to 1045, entry 946's rule superseded by 1043 and
1045); and the reviewer's reading notes SF-C01 to SF-C06 and its turns 1 to 8 of
the re-examination.

## 2. What the check found, and the corrections made

Sixteen findings. None changes the architecture, adds a mechanism, or needs a decision from the owner. Each was
corrected in the version of the section issued with v0.1 of this document; the reviewer's six later corrections
are in the versions section 1 now names.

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
| C-13 | How the receiver learns a target's Python and package versions without running the tree's code was not said (the reviewer's note 2). | S7: it asks the target's `.venv` Python for its versions; none of the tree's code is run. **(RAT-167)** Stage 1 (the PC's own Python) asks; stage 2 then runs on that `.venv` |
| C-14 | An install could change software and only then meet S5's refusal to retire (a game whose results cannot be read), leaving a failed install where a refusal before any change was possible. | S7: every planned change of status is checked in step 1 |
| C-15 | S7's readiness check for a copy of data spoke of an installed record, which DEV does not have. Smaller: the unpacked release folder's fate; the kept lock's line naming the operation (Z05). | S7 |
| C-16 | S8 put a garbled retirement file under "software, environment or settings"; it belongs with starts and retirements. Tests the baseline lists were missing from S8's gathering: a restore and a move, the PC kept through a copy, two trees of one role. The i5's proposed 4 workers were not mentioned. | S8 |

## 3. The walks across sections

Each sequence was followed through every section it touches. "Holds" means the sections agree and the result is what
the baseline asks. Four rows are qualified in v0.2, as the reviewer asked: a walk shows that the sections agree, not
that every partial failure is detected.

| Sequence | Through | Result |
|---|---|---|
| A results file is lost; the updater repairs it; a job follows | S2 rows 3 to 5, S3's one check, S4 | Holds. Unchanged draws, the ordinary checks passing: no calculation is made again; the reports go by their own test of what they were made from, and are made again only if one of those inputs changed. Changed draws: what depended on them is made again, each score with its forecast; the reports that covered them are made again |
| A repair cannot be accepted (website STOP, or a conflict) and a job runs without fetching | S2, S3 step 4, S8 | Holds, in two cases. The game's pair is not accepted (the repair itself was needed): that game is not worked, the run is not clean, the other game is worked. The game's pair is still accepted (a conflict or a website STOP during an ordinary update): the held history is kept and worked, the run not clean; a website STOP ends fetching for both games in that job |
| The owner retires a method locally; later a release carries it as active | S5, S7 section 4, S3 | Holds. The plan shows the reinstatement; the status is changed by S5's code; the job fills the missed draws as made after; a plain notice |
| An install pauses for `.venv`; a job is started meanwhile by mistake | S7 step 4, S1 step 4 | Holds. If the environment scripts changed, the software no longer matches its record and the job stops, naming the installer. If they did not, nothing in the tree changed. The owner's tasks-off procedure is the guard (REQ-21) |
| An install fails after changing software; the owner clears the lock and runs a job instead of the installer | S7 step 6, S1 step 4 | Holds where software was changed: the installed record is written only after verification, so the software differs from it and the job STOPS. It is no guarantee for an operation that changes no software (statuses only, or data only): after such a failure the owner is responsible, as RAT-162 says, for running it again or restoring, and he clears a lock only after making sure that no process of the tree is running. No guard is built |
| A copy of data fails half way; the owner clears the lock and runs a job | S7, S3 | Nothing is built for it and nothing is promised. The job's ordinary checks catch a pair that is not accepted and lines the results do not support; they cannot tell every partial copy from a whole one. The remedy is the owner's: the copy again, or the backup. Guessed work is never certified |
| PROD's data is copied into a QA whose methods have other start and retirement files | S7 section 5, S3 section 3 | Holds. Notices, no cause claimed; the QA's own files govern; the job fills or drops accordingly |
| PROD's software is copied into a QA; later DEV's next release is installed | S7, S1 | Holds. The record came with the snapshot and names the backup; the install plans against it and clears that line |
| A fresh tree: install, pause, rebuild, install again, first run | S7 sections 3 and 6, S1, S2 row 5, S3 | Holds. No launcher until complete; no automatic job; the first run is a first fill of both games; starts are set then. (A replacement PROD made by a copy of both into an empty folder is another thing, P10: it brings history, and its job runs without fetching) |
| A tree is restored from its own backup, or moved | S7 section 6, S1, S3, S4 | Holds. A coherent snapshot is checked in the ordinary way; nothing is made again because of a move |
| DEV at the changeover | S8 section 2, S6 section 1, S3 | Holds. Old-form settings are refused with the remedy; the engine change is compared first and not reported as damage; one recalculation |
| The engine changes (or `--rebuild-all`) and one game's stored work cannot be reached | S3 section 2 steps 2 and 3 | Holds. The deletion is all or nothing: the job refuses before deleting anything or working any game, and leaves the engine's marker, so old-engine work is never left under a new engine's marker (WD-B07) |
| Data made by another engine is copied in | S7 section 5, S3 section 3 | Holds. The engine's marker arrives with the calculations it describes; the next job finds it is not this tree's engine and makes everything again, as after any engine change; the plan said so beforehand (WD-B08) |
| A method is retired in a fresh tree that holds no results yet | S5 section 1, S3 | Holds. The retirement file is written with no draw; the job gives each game its draw when it first has accepted results, as today (WD-B09) |
| DEV takes this design's new engine (the first install, step 1) | S8 section 2, S3 section 5 | Holds, by the project's standing proof: a backup before, everything calculated again, then the comparison tool must say `RESULT: SAME` (X-01) |
| Both games, the lock, the true stops, the science rules | S1 section 5, S2 section 7, S3 section 1 | Holds. Nothing in any section weakens a safeguard or a science rule; no section pools games or orders anything by date |

## 4. Every requirement, and where the design meets it

| Requirement | Sections | Requirement | Sections |
|---|---|---|---|
| REQ-01 it just works, in proportion | all | REQ-20 what an install does | S1, S7 |
| REQ-02 one DEV, ZIPs only | S7 | REQ-21 Python and packages | S6, S7 |
| REQ-03 the science rules | S3 | REQ-22 changed software noticed | S1 |
| REQ-04 the safeguards | S1, S2, S3, S7 | REQ-23 a fresh tree | S7, S8 |
| REQ-05 a lost results file or ledger | S2, S3 | REQ-24 the first install | S8 |
| REQ-06 the website disagrees | S2 | REQ-25 which ZIP may go where | S7 |
| REQ-07 what the updater keeps | S2 | REQ-26 moving a tree | S4, S7 |
| REQ-08 every draw hole | S3, S4 | REQ-27 recovering a tree | S7 |
| REQ-09 owed work | S2, S3, S4, S7, S8 | REQ-28 the true stops | S1, S2, S8 |
| REQ-10 the check against the last record | S3, S7 | REQ-29 names; the PC on each line | S3, S6 |
| REQ-11 deleting is a supported fix | S1, S2, S3, S4 | REQ-30 the settings file | S6 |
| REQ-12 reports made again | S4 | REQ-31 the game definitions | unchanged; in every release (S7) |
| REQ-13 retire and reinstate | S5 | REQ-32 telling the owner | S1 to S8 |
| REQ-14 what reinstating means | S3, S5 | REQ-33 look before overwriting | S2, S3, S4, S7 |
| REQ-15 a start or retirement that differs | S3 | REQ-34 running unattended | S7, S8 |
| REQ-16, REQ-17 the two ZIPs; a release | S6, S7 | REQ-35 plain words | S8 |
| REQ-18 checking a ZIP | S6, S7 | REQ-36 tests and acceptance | S8 |
| REQ-19 the installer | S7 | REQ-37 not required; postponed | S8 |

**The table is an index of where each requirement is dealt with, not a proof that it is met** (the reviewer's
point, accepted). Each section's own "checked against the prior decisions" list names the proposals, ZIP
requirements, entries and reading notes behind it. In the cross-check no decided approach was found missing, and
three were found only partly carried (C-01, C-05, C-16); the reviewer then found six more places to tighten
(section 8).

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
| P8 retire refused when a game's results cannot be read | kept, as S5 has it (RAT-167 r1): refused only where a new boundary is needed in a game whose results are there but cannot be read; an existing valid boundary is kept without reading them; a game with neither results file nor ledger gets its boundary later; a game with an unusable pair is not such a game; a reinstate needs no results; an install checks it before any change (C-14) |
| P9 odd characters in a PC's name | refused plainly; the instance word is read from the settings (C-10) |
| P10 a replacement PROD by a copy of both into an empty folder | goes through the fresh folder's pause, then the copy, then the job without fetching |
| P11 "older" judged by the times in release names | kept, with `--older` (accepted, REQ-20) |
| P13 the receiver's exit codes 6 and 7 | the only new exit codes in the design |

## 6. Limits that this reading made visible (all small; none needs a decision)

- **For the owner's acceptance with the design (both AIs recommend YES; WD-B06, WD-B10):** after a reports folder
  is deleted whole, its record with it, the next run makes LAST (or what he asked for) and names the commands that
  bring back the rest: `Run_Reports ALL` (every ranking report), `Run_Reports ALL --workbooks` (a workbook for every
  scored draw as well), `Run_Reports DRAW n` (one draw's). Nothing is lost that cannot be made again; only his
  former selection of historical workbooks is not known. This is today's behaviour, which today's manual uses on
  purpose. Nothing is built to tell a deleted folder from a game never reported (C-08).
- **(RAT-167, the reviewer's DP-D05, as S5 has it)** A retire, by the command or by a release, refuses only for a
  game that needs a new boundary and whose results are there but cannot be read (RAT-167 r1: an existing valid
  boundary is kept without reading them; a game whose pair is there but unusable is not a game with none); a game
  with neither results file nor ledger is given its draw later by the job; a reinstate needs no results (P8, C-14).
- The installed record's check covers software; it does not notice a changed report or settings file (REQ-22's
  accepted limit).
- A copy or an install that fails is put right by the owner: the same thing again, a restore, or a fresh tree
  (RAT-162).

## 7. The simplicity check

What the whole design adds to today's system, counted once:

- **One new kept record in each QA or PROD tree:** `records\INSTALLED.json`; none in DEV. That is the count of
  new state, not of new files. New software is more, and is counted honestly: (RAT-167 r1) the two environment
  pairs whose Python programs do the work, and no other root Python program; a
  small module for the installed record; the receiver with its two start programs; and each release: one ZIP
  holding them with the software and `RELEASE.json` (RAT-164). The installer keeps its own fingerprint, as already
  agreed.
- **Two new commands in a tree:** retire and reinstate. **One in DEV:** make a release. **Two in a release:**
  install, and copy from a backup (one receiver behind both, with `--show` and `--check`).
- **In the updater:** one repair branch, its comparison, and one tidying rule.
- **In the job:** one look-before-change step and its notices; the PC on each line.
- **In the reports:** three small rules (the path; a lost record of what was asked for; a lost status file).
- **In the environment:** one exact list; the settings file in its new form; a backup that cannot write over another.
- **(RAT-167 r1) A simple BAT alone; a thin BAT starting the program that does the work; no placeholder or
  pass-through Python program** (the owner, entries 1043, 1045).
- **Removed:** five cross-tree DEV commands.

Nothing is designed or tested for a moment at which a PC might stop. No note, marker, register or second fingerprint
scheme exists. The reviewer is asked to say if anything here is still more than the decided approaches need.

## 8. After the reviewer's whole-design review

The reviewer accepted the architecture and asked for six bounded corrections (WD-B01 to WD-B06) and gave three
reading notes (WD-C01 to WD-C03). All six are accepted and made, by a few sentences each in S2, S3, S4, S5, S7 and
S8: none adds a record, a state, a mechanism or a new command. The reading notes bind the build, as SF-C01 to
SF-C06 do. The reviewer is asked for a focused review of the changed versions; then the owner is asked to ratify
the design, with the one limit of section 6, before any build.

## 9. After the focused review, and the check of every existing command (11 December 2026)

The owner found that both AIs had missed an existing command (`Run_Reports ALL --workbooks`) and asked for a further
check, by any sensible means. The reviewer's focused review passed the six earlier corrections and found four more
(WD-B07 to WD-B10). Claude then compared every command the system has today, each of its options, and what today's
manual tells the owner to do, with what the design says happens to it. That found twelve more points (X-01 to
X-12), the chief of them these:

- **X-01. The project's own proof that a change of the engine moved no science** (the comparison tool and the manual's
  standing order) was nowhere in the requirements or the design, though this design is the largest engine change
  yet and adds a field to every line. It is kept, adapted, and made the acceptance of the new engine in DEV.
- **X-02.** The package list is the owner's short list (entry 836), not DEV's whole environment, as C-11 had worded
  it.
- **X-03.** A retirement's reason, which the reports print, travels with the status in a release, for a retirement
  the install itself makes; a method already validly retired in a tree keeps its own reason and boundaries (entry
  913; WD-B11).
- **X-04.** `workers` and `spread` are written in every tree's settings (the owner's practice, entry 768), so that a
  fresh tree's first job is not run at the default of two workers.

All sixteen corrections of this round are a sentence or a table row each. **None adds a record, a state, a
mechanism or a command; the count of section 7 is unchanged** (one more text value in `RELEASE.json`: a retired
method's reason). What this check was, and what it was not, is said in the response document: a reading of the
manual and of the code named there, not an execution and not a guarantee that nothing else was missed.

## 10. After the reviewer's confirmation review (11 December 2026)

WD-B07 to WD-B10 pass; X-01 to X-12 are accepted. Two wording corrections were asked for and are made: **WD-B11** a
status that already agrees is left untouched, its own reason kept, and no install changes a reason alone (S5 v0.4,
S7 v0.5); **WD-B12** DEV's approval covers every shipped root file, the manual and example files included, while
the check at the start of a command covers what runs (S1 v0.5, S7 v0.5). Three of the reviewer's readings are
written into the sections so that the build cannot misread them: the engine-wide refusal is a check beforehand, not
a transaction (S3 v0.5); the comparison tool's five allowances stay exactly as they are, the PC only widening the
one for where a line was computed (S3 v0.5); and the proof passes only by the manual's criteria in full (S8 v0.5).
Nothing is added to the count of section 7.

## 11. After RAT-164, RAT-165 and RAT-166 (11 December 2026, after the design's ratification)

- **RAT-164 (entry 1000), with CP1-B01 to CP1-B03:** a release is one ZIP and nothing beside it; the owner unpacks it
  whole into a new folder outside every tree; its start program checks the unpacked release whole against its own
  list (`RELEASE.json`) and DEV's approval before anything of a tree is read or changed, and refuses a release folder
  and a target that contain each other. Gone: the release folder, the separate SHA-256 file and its comparison, the
  start program's unpacking and its path-and-CRC check of a release. Stays: the path-and-CRC check of backups, every
  other check, the seven steps, the pause, the statuses, the record, the checklists. What is lost is said plainly in
  S7 section 2 (the original ZIP's own bytes are not checked; the check is not independent of the release): a changed
  risk choice, accepted by the owner, not a stronger check. The installed record names the release by its name and
  time, not by the ZIP's SHA-256, which the receiver cannot know (S1 v0.6). The reviewer's WD-B04 is superseded only
  as to a release's separate SHA-256 file and the check of a raw release ZIP.
- **RAT-165 (entry 1019):** the manual is concise (S8 v0.6 section 5); edition 4 was written in B1.
- **RAT-166 (entry 1028):** B1's acceptance is one full proof in DEV, backed up first, in place of a scratch proof
  followed by DEV's; every criterion and allowance unchanged; MEASURE kept (S8 v0.6 sections 2 and 3).
- **The walks** of section 3 that touch a release were read again: the fresh tree (now unpacked first, then the same
  install, pause, rebuild, install again, first run), an install pausing for `.venv`, an install failing after a
  change, and a release retiring or reinstating a method. Each holds as before: the release's check comes first and
  changes nothing; nothing after it changed. "DEV takes this design's new engine" holds by the one DEV proof.
- **The count of section 7:** one release ZIP in place of a release folder (ZIP, SHA-256 file, two start programs);
  one check of membership (an unlisted file refused) and one comparison of two folders added; nothing else. No
  record, state, mechanism or command is added.

## 12. After the owner's correction of 12 December 2026 (RAT-167 proposed)

- **The walk "an install pauses for `.venv`", read again with two stages:** stage 1 (the PC's own Python) makes every
  check that needs no `.venv`, `--older` included; shows the preliminary plan; locks; backs up an established tree;
  puts in only the environment scripts; releases the lock; stops. The tree still holds its old software. (RAT-167
  r1) If the scripts it put in differ from the tree's, its installed record now differs (they are among the
  launchers) and an ordinary command stops, naming the installer; if they were the same (only the `.venv` missing
  or not at the list), the installed record does not stop it (a missing `.venv` stops every launcher anyway), and
  the owner's maintenance procedure (tasks off, no ordinary run) is the guard, as section 3's walk has it.
  **Holds, as before.**
- **A copy of software or of both that pauses:** stage 1 checks the backup's role, scope and software against its
  installed record before anything is written; after the rebuild, stage 2 checks the accepted pairs (and each game's
  record) before replacing anything; a backup that fails then is refused, the tree keeping its old software and data
  with the new environment scripts. **Holds; put to the owner (list line 6).**
- **A copy of data alone:** never pauses; judged against the target's own list; checked whole first. **Holds.**
- **Check-only of a backup without a tree:** the path-and-CRC check and the facts; the pairs reported as not checked.
  **Holds; nothing claims more than was checked.**
- **No other walk changes.** S2 to S5 and the accepted engine are untouched.

## 13. After the reviewer's review of the candidates and the owner's decisions on the BAT rule (RAT-167 r1)

- **The launchers:** each launcher BAT starts its command's program with its word; the start of every command (S1's
  six steps) is unchanged, and so is every walk through it. Some faults of a damaged command program show Python's
  own error and exit code instead of one plain refusal (list line 18). **Holds.**
- **Stage 2 finds the environment not ready** (at step 1, or under the lock at step 3): it refuses, changes nothing,
  makes no backup, releases a lock it took, and never pauses. **Holds.**
- **A copy of data alone into a tree whose `.venv` is not at its list:** refused with instructions, touching
  nothing; no pause. **Holds.**
- **An install into an established tree whose settings file is missing:** refused as S6 says; the pause never
  writes an established tree's settings. **Holds.**
- **A named tree whose `.venv` cannot run a backup's pair check:** said as not completed; the backup's own check
  still reported. **Holds; nothing claims more than was checked.**
- **The engine:** B1's fix takes eight names off the engine's list of launcher files (`code_identity.py`) and
  reverses B2's reader change, so the engine is B1's accepted one but for that list; DEV recalculates once more by
  the ordinary fingerprint rule. No calculation reads the list. In place of a second proof, both AIs cold-read the
  complete engine difference against `f4be2260` at the fix's review (the owner, entry 1045, P3). **Holds; put to
  the owner (list line 19).**
- **The count of section 7:** eleven files fewer; no new state, mechanism or command.

END.
