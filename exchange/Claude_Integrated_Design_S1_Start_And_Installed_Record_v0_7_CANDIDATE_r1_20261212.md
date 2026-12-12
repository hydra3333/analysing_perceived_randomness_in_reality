# The one integrated design, section S1: the start of every command, and the installed record (v0.7 CANDIDATE r1)

10 December 2026, 22:31. Written by the Claude web chat on **Opus 5.5 (High)** (the owner's plan, entry 963; the
reviewer applies extra vigilance). The first of the eight sections of the agreed simple frame
(`exchange/Claude_Integrated_Design_Simple_Frame_v0_6_20261210.md`, points 1 and 2 and the installed record). It
replaces the withdrawn S1 v0.1 (entry 952). It is not approved alone. No code is written and nothing is authorised
on any PC.
**v0.3, 10 December 2026, 23:10, on Fable 5.2: the corrections of the final cross-check made
(`exchange/Claude_Integrated_Design_Final_Cross_Check_v0_1_20261210.md`); nothing else changed.**
**v0.4, 11 December 2026, 00:09, on Fable 5.2: the reviewer's focused review and Claude's check of
every existing command (X-06, X-09):
`exchange/Claude_Focused_Review_Response_And_Command_Check_v0_1_20261211.md`.**
**v0.5, 11 December 2026, 00:24, on Fable 5.2: the reviewer's confirmation review (WD-B12):
`exchange/Claude_Confirmation_Response_WD_B11_B12_v0_1_20261211.md`.**
**v0.6, 11 December 2026, 22:30, on Opus 5.5: RAT-164 (a release is one ZIP, unpacked whole by the owner; the separate
SHA-256 file goes), with the reviewer's CP1-B01 to CP1-B03 (decision log entry 1000): section 4's first line only
(what the record says of the release). Nothing else changed.**
**v0.7, 12 December 2026, CANDIDATE, by the Claude web chat on Opus 5.5 (Fable having run out; the reviewer is
told): the corrections the owner decided on 12 December (decision log entries 1034 to 1040; the list of
differences for his approval, `exchange/Claude_RAT167_List_Of_Differences_v0_1_20261212.md`):
section 4, one sentence (the remedy, given which Python runs the receiver).
Each changed place says "(RAT-167)". Nothing else changed; v0.6 stays as the record.**
**v0.7 CANDIDATE r1, 12 December 2026, on Opus 5.5 (step 2e): the owner's decisions of 12 December on the BAT rule
(decision log entries 1042 to 1045) and the reviewer's R167-B04 (an ordinary command's remedy for its environment):
section 0 (the BAT row), section 1 (the entry points and the launcher), section 2 step 5, section 4 (the parts),
sections 6 and 7. Each changed place says "(RAT-167 r1)". The list of differences is
`exchange/Claude_RAT167_List_Of_Differences_v0_2_20261212.md`. The v0.7 candidate stays unchanged as the record.**

## 0. What this section implements, and from where

| Decided approach (in plain words) | Source |
|---|---|
| (RAT-167 r1) A simple BAT stands alone; where real logic is needed, a thin BAT starts a Python program that does it, which need not share the BAT's name or lie beside it; no placeholder or pass-through Python program; logic that is more than simple goes into Python, not into long BAT lines | the owner, entry 945; 12 December 2026 (entries 1043, 1045), superseding the rule recorded in entry 946 |
| The safeguards stand: the lock, kept when a job cannot prove its own workers gone, removed only by the owner by the manual's procedure; no automatic retry; each tree its own folder, settings and `.venv`; workers and spread as configured; the text-file standard | REQ-04; proposal 17; SF-C01 |
| Ordinary runs notice installed software that is missing or altered, before trusting or discarding any affected work, and name the owner's remedy; they never install or approve; DEV's ordinary development is not damage, but a missing file or an approval that no longer matches still counts there | REQ-22; proposal 13 |
| The tree records what software it was authorised to hold; it never records whatever bytes are on the disk; if that record is lost, nothing is approved by guessing | REQ-20; Z05 |
| Deleting is a supported fix for derived files, but not for software, settings, approval marks, the lock, or a method's start and retirement files; a deleted `.venv` is rebuilt by the owner; a lost installed record is put right by the installer again | REQ-11; proposal 7 |
| The true stops stay, each in its own scope; nothing of the owner's is deleted automatically | REQ-28; proposal 14 |
| A job on another PC than its settings name warns; a package difference outside an install warns; the job log records versions and the PC | REQ-21, REQ-29, REQ-30 |

## 1. The entry points of a tree

Each of these is a BAT (RAT-167 r1: with a Python program of its own name only where the table says so):

| Entry point | Kind |
|---|---|
| `Run_Research`, `Run_Reports`, `Run_Results_Updater` | ordinary commands, as today; the BAT starts `src\research_command.py` with its word |
| retire and reinstate (names fixed in S5) | ordinary commands, new; the same |
| `Backup` | must work when the tree is in trouble; the same |
| `create_venv`, `install_upgrade_dependencies_into_venv` | the owner's environment actions (S6); each BAT starts the Python program of its name beside it, which does the work |
| `activate_venv`, `deactivate_venv` | act in the calling window; BATs alone (RAT-167 r1: no Python program) |
| `Make_Installable`, `Who_Uses`, `Make_Release` (DEV only; S7) | DEV's own commands; each BAT starts `deploy\dev_command.py` with its word (RAT-167 r1); their options as today |

**An ordinary launcher BAT** does only what is simple and easy: it finds the tree's own Python
(`.venv\Scripts\python.exe` beside it), says plainly and stops if that or the command's program is missing,
otherwise starts the one launcher program (`src\research_command.py`, as before B1) in isolated mode with no
cache, with the command's word and what the owner typed, and passes the exit code on. That program takes the tree
as the folder above its own `src` folder (never the current folder), and does section 2. (RAT-167 r1) No Python
program stands between the BAT and it: some faults of a damaged command program then show Python's own error and
exit code instead of one plain refusal.

## 2. The start of every ordinary command

In this order, in Python, before any work of the command's own:

1. **Settings.** `ENVIRONMENT.ini` is read (its form is S6's). Missing or invalid: refused. The folder's name must
   end in the role the file gives: refused otherwise. The working folders must be real folders of this tree
   (today's check). If the file names another PC than this one: a warning (check workers, the backup folder and
   `.venv`), never a refusal.
2. **Own Python.** The Python running must be this tree's `.venv` (today's check): refused otherwise.
3. **The lock** (section 3), taken as today; or, for a job started by the receiver, borrowed by the receiver's key
   (as today's `--under-lock`). The updater and the reports, when a job runs them, run inside that job and its lock.
4. **The installed software** (section 4), in a QA or a PROD: a STOP if it differs from the installed record. In
   DEV, today's checks.
5. **The environment:** Python and every package against the list in this tree's own dependency script (S6); each
   difference is a warning (RAT-167 r1: naming as the remedy this tree's own environment scripts; no ordinary
   command puts in, replaces or runs a script); the job log records the versions, as today.
6. **The game definitions** (today's check). Then the command's own work.

- A refusal or STOP at any step ends the command before it has done any work of its own, with exit code 2 (as
  today's refusals at the start). The warnings of steps 1 and 5 are said at once and again at the end of the run.
- **A backup** makes steps 1 to 3 only, so that a fault in the software, the environment or the definitions never
  prevents one.
- Step 4 comes before any method's code is loaded and before anything stored is read for use, so nothing is trusted
  or discarded on the say of software that cannot be vouched for (REQ-22).

## 3. The lock: unchanged

`records\TREE.lock`, exactly as ratified (REQ-04) and as today's code has it: made by the command that takes it and
removed by that command; kept on purpose when a job cannot prove its own workers have ended; borrowed by a child
job through a key; left behind if a command is killed. Only the owner removes a kept or left lock, by the manual's
procedure (check that no process of the tree is running, then delete it). A receiver that fails after changing
something keeps it (REQ-20); its planned pause releases it (REQ-21). A command that finds the lock refuses with
today's message.

## 4. The installed record: `records\INSTALLED.json` (a QA or a PROD only)

**What it holds:** the last release applied (its name and time, from its `RELEASE.json`; the receiver works from the
unpacked release, so the original ZIP's SHA-256 is not known to it and is not recorded: RAT-164, CP1-B01); the
fingerprint of each part
(the engine, the updater, the reporting part, and the root launchers with the environment scripts: RAT-167 r1,
twelve files, the six launcher BATs, the four environment BATs and the two Python programs of `create_venv` and the
dependency script); and, for every method the tree is authorised to hold, its fingerprint. Those methods are the
ones the verified plan installed, those held back at an earlier approved version, and those left alone because the
release did not name them (REQ-20). The fingerprints are those that exist today (`code_identity.py`; the
launchers' fingerprint; a method's fingerprint, which already covers its declaration, its files and every helper
it lists). If the software came by a copy from a PROD's backup (S7), the record also names that backup, beside the
last DEV release that snapshot held (REQ-20); the next install clears that line.

**Two scopes, one fingerprint code.** DEV's approval of the infrastructure (`Make_Installable INFRA`) covers every
root file a release ships, the operations manual and the example settings files included, as today (entry 402); a
release is checked against that approval, byte for byte, before anything of it is applied (S7), so nothing
unapproved is ever shipped or installed. **The check at the start of a command is narrower: what runs** (the engine,
the updater, the reporting part, the methods, and the root files that run (RAT-167 r1), with what they need).
The receiver works those fingerprints out from the approved release's own bytes, with the same fingerprint code.
There is no
second approval mark, no list of document hashes and no further record. So a note the owner writes in a tree's copy
of the manual never stops a command; the next install replaces that copy with DEV's; and a change to a document
alone makes nothing again.

**Who writes it:** only the receiver (S7), when it has verified its work, after an install or a copy of software. No
ordinary command writes it. It is written whole (beside itself, then put in place), in the project's text form, as
the job's record is.

**The check** (step 4 of section 2) computes the same fingerprints from the tree, finding every method folder by
reading its declaration, without loading any method's code. **It is a STOP if:**
- the record is missing or cannot be read;
- a part's fingerprint differs;
- a listed method is missing, or its fingerprint differs;
- a method folder is present that the record does not list.

The message names what differs, says that nothing has been changed, and names the remedy: the release's installer
again; or a restore of the tree's own backup; or a fresh tree. A backup still works. The receiver needs nothing of
the tree's code, so the remedy can always be run: **(RAT-167)** its first stage runs on the PC's own Python and, if
the tree's `.venv` is missing or not at the list, pauses for the owner to rebuild it; the rest runs on the tree's
own `.venv` Python with the release's code (S7 section 3). Nothing is approved, deleted or put back by the check.

**What it does not do:** it is not a promise that every change is detected (a file outside the fingerprints, such
as a report, is not software; accepted, REQ-22). It never records what happens to be on the disk.

**DEV** has no installed record. Its software is Git's, and ordinary development is not damage. Today's checks stay
there: a missing required file, and an approval mark that no longer matches what it approves.

## 5. The true stops, and what is never deleted

Kept as today, each in its own scope (REQ-28): a website conflict or a website STOP (that game's update; a
website STOP ends fetching for both games in that job); a file that cannot be written; a full disk; a failed worker
(the run is not clean; the lock kept if the workers are not proved gone); a left-behind lock; missing or invalid
settings; a missing Python; and, new, installed software that differs from its record. A method whose calculation
fails: a warning, the run not clean, the job goes on. Invalid report settings stop the reports. A workbook open in
Excel stays owed. A failed after-job backup is warned of and the science stands.

Nothing of the owner's is ever deleted automatically: his originals, unrelated files, settings, approval and status
files, backup ZIPs. What the system may remove is only derived files it makes again, what an install or a copy
replaces within its scope, and its own tidied files (REQ-07).

## 6. What the other sections rely on from here

| Section | Relies on |
|---|---|
| S2 the updater, S3 the job, S4 the reports, S5 retire and reinstate | section 2 has run and passed before their own work |
| S6 settings and environment | steps 1 and 5 read what S6 defines; the environment scripts (RAT-167 r1: six files) are in the launchers' fingerprint |
| S7 the receiver | it writes the installed record as section 4 says; it takes the same lock in the same form, with its own copy of the code; its job borrows the lock by key |
| S8 messages and tests | each refusal, STOP and warning named here; tests: a launcher with no `.venv`; each STOP of section 4; a backup on a tree whose software differs |

## 7. Checked against the prior decisions

- The owner's BAT rule (945; RAT-167 r1: his clarification of 12 December 2026, entries 1043 and 1045, superseding
  the rule recorded in entry 946): section 1. A simple BAT alone; a thin BAT starting the program that does the work;
  no placeholder or pass-through Python program.
- Proposal 13 and REQ-22: section 4; the check comes before anything is trusted or discarded; it never installs or
  approves; DEV is different, with today's checks kept.
- REQ-20 and Z05: the record lists what was authorised (installed, held back, left alone) and never the disk; lost
  means the installer again, never a guess.
- REQ-11 and proposal 7: deleting the record is not a fix; its remedy is named.
- REQ-04 and SF-C01: the lock, worker proof and the owner-only removal unchanged; the text-file standard unchanged;
  the cross-game website STOP kept (section 5).
- REQ-28: section 5.
- RAT-162: nothing here keeps a note, a marker or a pending state; no interruption is engineered for.

## 8. Points for the final cross-check

- **P1.** Whether a method held back on purpose runs with its held version: as ratified (REQ-20), it does; the check
  passes because the record lists the version actually installed.
- **P2.** Exit code 2 for every refusal or STOP at the start follows today's launcher; S8 confirms the table of exit
  codes against the updater's own code 2 (a website STOP).

END.
