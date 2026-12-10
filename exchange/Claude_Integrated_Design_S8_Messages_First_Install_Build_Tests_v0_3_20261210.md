# The one integrated design, section S8: messages, the first install, what changes, tests and the manual (v0.3)

10 December 2026, 23:04. Written by the Claude web chat on **Opus 5.5 (High)** (the owner's plan, entry 963; the
reviewer applies extra vigilance). The last of the eight sections of the agreed simple frame
(`exchange/Claude_Integrated_Design_Simple_Frame_v0_6_20261210.md`, section 7). It is not approved alone. No code is
written and nothing is authorised on any PC.
**v0.2, 10 December 2026, 23:10, on Fable 5.2: the corrections of the final cross-check made
(`exchange/Claude_Integrated_Design_Final_Cross_Check_v0_1_20261210.md`); nothing else changed.**
**v0.3, 10 December 2026, 23:37, on Fable 5.2: the corrections of the reviewer's whole-design review
made (WD-B05, WD-B06, WD-C03; `exchange/Claude_Whole_Design_Review_Response_v0_1_20261210.md`); nothing else changed.**

## 0. What this section implements, and from where

| Decided approach (in plain words) | Source |
|---|---|
| Ordinary work is plain information; an abnormal repair gets a short numbered warning by kind (about six kinds, not a quota) naming the game, the method or file, what was found, what was done, what is left and the remedy, repeated at the end; a run never ends clean over something unsettled; every install and copy shows its plan before acting and its result after; the updater's END line has a time | REQ-32; proposals 15, 21; Z18 |
| Plain words: one glossary; "make again", "put back" and "re-establish" kept distinct; codes only beside plain words | REQ-35; proposal 22 |
| The first install: the 3900X's QA, then its PROD, start fresh; the i5's PROD starts fresh; a last backup, the old tree renamed so its launchers refuse, its tasks off, nothing deleted, no conversion; each accepted by its own first job, both games; DEV not made afresh: new software from Git, its settings rewritten from the example, its `.venv` brought to the list, its data, status files and backups kept, one recalculation expected | REQ-24; Z09; entries 931, 937, 938 |
| Tests on invented data, both games, within the existing suites; rehearsals in the scratch folder of what the design ordinarily does (the planned pause and its rerun, one representative failed install or copy; not each moment a PC might stop); the owner's live exercises on OZLOTTO only, each on its own GO; no cross-PC campaign; today's trees the fallback | REQ-36 (RAT-162); Z19; proposal 26; SF-C06 |
| What is not required and what is postponed | REQ-37; Z20 |
| The plan's step 5: build and test in the stages the design sets, each with its review, tests, rehearsal and the owner's GO | joint v1.1, the plan |

## 1. Messages and exit codes

**The numbered kinds** (each a short line: the game, the method or file, what was found, what was done, what is
left, the remedy; said at once and again in the closing lines; the run's last line says "clean" only if nothing is
unsettled):

| Kind | Raised by | Makes the run not clean? |
|---|---|---|
| W1 official results repaired | the updater (S2) | no, once accepted |
| W2 calculations made again because they were changed outside a job or could not be read | the job (S3) | no, once made again |
| W3 a method's start or retirement: one that differs from the last record (a plain notice, no cause claimed); a start file that could not be read (written afresh); a retirement file that cannot be read (the method passed over until settled) | the job (S3) | only the unreadable retirement file |
| W4 the reports' record or status rebuilt; or no record and no evidence of earlier reports found (LAST made, the remedy named) | the reports (S4) | no |
| W5 work owed and not finished (a failed method, a held workbook, pending reports, a failed after-job backup, a game not worked) | the job, the reports | yes |
| W6 environment or settings (another PC than the settings name; a Python or package difference) | the start (S1) | no |

A STOP or a refusal is not a warning: it ends the command, says what was found and names the remedy.

**Exit codes.** Today's stay: the research job 0 finished, 1 a game stopped or failed, 2 refused, 3 workers failed,
4 stopped by the owner, 5 the lock kept; the updater 0 done, 1 a check failed or a conflict, 2 a website STOP, 3
refused; the reports and the backup as today. Every refusal or STOP at the start of a command (S1) is 2, as today's
refusals at the start; its words say which it is. New, for the receiver: 2 refused, nothing changed;
**6 not finished: paused for the environment (instructions given); 7 failed after a change: the lock kept;** and,
once the receiving is complete and its job has been started, the words "install (or copy) completed" and then the
job's own result and code (0 clean; 1 the job not clean, a job that refused at its start included; 3 workers failed;
4 stopped by the owner; 5 the lock kept by the job's workers); 0 where no job is due (a fresh tree). No further new
code is needed. Retire and reinstate: 0 done or nothing to do; 1 a file could not be written part-way (what was
changed is named; run it again); 2 refused, nothing changed.

**Every install and copy** says, before acting, its plan (S7 section 3 step 2) and, at its end, what was done, what was
held back or left alone, what is owed, and what the owner does next.

## 2. The first install (each step the owner's, each on its own GO)

1. **DEV:** take the new software from Git; write `ENVIRONMENT.ini` afresh from the new example; rebuild `.venv` to
   the list (`create_venv`, then the dependency script); `Run_Research --no-update` (the engine has changed, so both
   games are calculated again once, about fifteen minutes on the 3900X at 10 workers); then the ordinary run. DEV's
   data, status files and backups are kept.
2. **DEV:** `Make_Release`.
3. **The 3900X's QA:** a last `Backup.bat` with today's commands; its Scheduled Tasks off; rename its folder so that
   the name no longer ends in `_QA` (today's launchers then refuse); make an empty `a_p_r_i_r_QA`; the fresh-tree
   checklist (S7 section 6); its first ordinary run fetches both games and calculates everything; accepted by that
   job, both games.
4. **The 3900X's PROD:** the same.
5. **The i5's PROD:** the listed Python and Chrome installed first; then the same, with 4 workers proposed in its
   settings, to be accepted there by its first job (REQ-04).

Nothing is carried from the old trees and nothing of today's backups is converted; the old trees and their backups
stay, used only with their own old commands, until the owner chooses to delete them. Each fresh tree's methods count
from the draw after its first history, and its forecasts for past draws read as made after their results (accepted,
REQ-24).

## 3. What changes, and in which files

The engine changes once, in this release (DEV recalculates once; every QA and PROD is fresh anyway).

| Where | Change | Section |
|---|---|---|
| tree root | every entry point a BAT with its Python program; `Retire_Method`, `Reinstate_Method` new; the four environment pairs; `ENVIRONMENT.example.ini` in the new form; the manual | S1, S5, S6 |
| `src\research_command.py` | the start of every command (S1's six steps) | S1 |
| `src\research\settings.py` | the new settings form; the role suffix; the PC | S6 |
| `src\research` (a small new module) | the installed record's check | S1 |
| `src\research\backup.py` | the new names; no ZIP written over | S6 |
| `src\research\research_job.py` | the look-before-change step; the notices; the PC on each line; retire and reinstate through `method_flags.py` | S3, S5 |
| `src\updater\results_updater.py` | the five states; the repair; the comparison; the keeping and tidying | S2 |
| `src\reporting\inventory.py`, `report_job.py` | the folder path out of the test; a lost record of what was asked for; a lost status file | S4 |
| `install_upgrade_dependencies_into_venv.py`, `create_venv.py` | the one exact list; ready-made only; the check after install | S6 |
| `installer\` (new, outside `src`) | the start programs, the one path-and-CRC check, the receiver, today's planner moved here | S7 |
| `deploy\` (DEV only) | `Make_Release` new; `Make_Installable`, `Who_Uses` kept; the cross-tree commands removed | S7 |

**Build in three stages,** each with its review, the test suite run on the owner's PC by the local runner, and the
owner's GO:
- **B1, in each tree:** S1 to S6 (the start, the updater, the job, the reports, retire and reinstate, settings,
  backups, the environment scripts), with their tests.
- **B2, between trees:** S7 (the release, the start programs, the receiver, the checklists), with its tests and the
  scratch-folder rehearsals.
- **B3, the owner's own live exercise:** OZLOTTO only, in throwaway trees, on his GO. Then step 6 of the plan (the
  first install, section 2).

## 4. Tests and rehearsals

On invented data, both games, within the existing suites; nothing already qualified (the workers' safeguards) is
repeated; no interruption campaign. The cases are those listed in each section's "relied on" table, gathered here:

- **S1:** a launcher with no `.venv`; each STOP of the installed record; a backup of a tree whose software differs.
- **S2:** each state of a game's pair; a conflict, with and without a ledger; both kinds of comparison, and none
  possible; the ledger continued and replaced, one with an unsound last line among them; the keeping and tidying;
  the other game untouched.
- **S3:** a list changed outside a job; a list deleted; a scores list missing; each start and retirement case; a
  repair with unchanged and with changed draws; a reinstated method; an engine change compared first and not reported
  as damage; old lines without a PC read; a forecast made again taking its score with it; a missing score keeping
  its forecast; a failed calculation leaving no line and no complete record; a file that cannot be reached stopping
  its game before anything is deleted.
- **S4:** a moved tree's reports not remade; a lost inventory with reports on disk, with a workbook alone, and with
  nothing (the warning and its remedy); a lost status file; a repair with unchanged and with changed draws; a
  reports-only run refusing without current science.
- **S5:** retire with both games, with a game without results, refused with unreadable results; a repeat; a garbled
  file settled; reinstate; a family (refused whole; one backup); a deferred game given its draw without moving the
  other game's boundary; `--show`.
- **S6:** each refusal of the settings; another PC warned; two backups in one second not written over; a backup's
  facts, unknown where unreadable; two trees of one role sharing a backup folder, told apart by the instance word;
  the list read without running the script; a package difference warned; a package install that does not match
  reported as a failure.
- **S7, in the scratch folder:** a damaged, a wrong and an unsafe ZIP refused; `--check`; a fresh tree through its
  pause; an update, a repeat, an older release refused and accepted with `--older`; a method held back with its
  helper; an unlisted method with no approval refused; statuses by release; one failed install keeping the lock; each
  copy scope and its refusals, an older-data refusal, and each line's origin and PC kept through a copy of data; a
  restore and a move by their checklists; no command reaching another tree; on Windows, launchers replaced and the
  job after an install using the new code; `--check` saying which checks it made and each pair's state; a software
  copy refused for a source pair that is not accepted; an install completed whose job is not clean.
- **The owner's live exercises** (B3): OZLOTTO only, throwaway trees, each on its own GO. The first real trees are
  accepted by their own first ordinary jobs, both games. No cross-PC comparison campaign. Today's trees stay as the
  fallback.

## 5. The manual

`OPERATIONS_MANUAL.md`, in plain words, one glossary (the baseline's): the commands and what each does; the start of
every command and what its refusals mean; the settings file; the environment scripts and the package list; backups
and their names; releases, `Install_Release`, `Copy_From_Backup` and `--check`; the checklists of S7 section 6
(maintenance, a fresh tree, a seed, a restore, a move, a left lock); the first install (section 2); the messages and
exit codes (section 1); what the owner accepts (the baseline's accepted risks, in a short list); and, after an
interruption, the owner's choice: run it again, restore, or start afresh.

## 6. Not required, and postponed (unchanged by this design)

**Not required:** any tree identity; PAR2 or blockchain; an integrity scheme for backup ZIPs; reading backups
automatically; a registry of unresolved faults, of deliberate changes, or of owed work; a history of a method's "on"
and "off" periods; carrying today's trees or backups into the new system; a persistent STOP marker; recovery from an
interruption beyond "run it again". **Postponed until a real need:** a separate scientific fingerprint; a restore,
move or seeding helper; a newer installer installing an older release.

## 7. Checked against the prior decisions

- Proposals 15, 21, 22, Z18, REQ-32, REQ-35: sections 1 and 5.
- Z09, entries 931, 937, 938, REQ-24: section 2; fresh QA then PROD on the 3900X, fresh PROD on the i5, DEV from Git.
- Proposal 26, Z19, REQ-36 as amended, SF-C06: section 4.
- Z20, REQ-37: section 6.
- The plan's step 5: section 3's three build stages.

## 8. Points for the final cross-check

- **P12.** The exit code 2 means both "refused at the start" and, for the updater, "a website STOP"; the words differ
  and a scheduled task treats both as "look at it" (S1's P2).
- **P13.** The receiver's new codes 6 and 7 are the only new exit codes in the design.

END.
