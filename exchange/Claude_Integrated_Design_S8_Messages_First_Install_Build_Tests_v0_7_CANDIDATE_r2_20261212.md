# The one integrated design, section S8: messages, the first install, what changes, tests and the manual (v0.7 CANDIDATE r2)

10 December 2026, 23:04. Written by the Claude web chat on **Opus 5.5 (High)** (the owner's plan, entry 963; the
reviewer applies extra vigilance). The last of the eight sections of the agreed simple frame
(`exchange/Claude_Integrated_Design_Simple_Frame_v0_6_20261210.md`, section 7). It is not approved alone. No code is
written and nothing is authorised on any PC.
**v0.2, 10 December 2026, 23:10, on Fable 5.2: the corrections of the final cross-check made
(`exchange/Claude_Integrated_Design_Final_Cross_Check_v0_1_20261210.md`); nothing else changed.**
**v0.3, 10 December 2026, 23:37, on Fable 5.2: the corrections of the reviewer's whole-design review
made (WD-B05, WD-B06, WD-C03; `exchange/Claude_Whole_Design_Review_Response_v0_1_20261210.md`); nothing else changed.**
**v0.4, 11 December 2026, 00:09, on Fable 5.2: the reviewer's focused review and Claude's check of
every existing command (WD-B07 to WD-B10, X-01, X-04, X-10, X-11):
`exchange/Claude_Focused_Review_Response_And_Command_Check_v0_1_20261211.md`.**
**v0.5, 11 December 2026, 00:24, on Fable 5.2: the reviewer's confirmation review (WD-B11; its reading of X-01):
`exchange/Claude_Confirmation_Response_WD_B11_B12_v0_1_20261211.md`.**
**v0.6, 11 December 2026, 22:30, on Opus 5.5: RAT-164 (a release is one ZIP, unpacked whole by the owner; the separate
SHA-256 file goes), with the reviewer's CP1-B01 to CP1-B03 (decision log entry 1000) (sections 2, 3, 4); RAT-165, the
concise manual (entry 1019; section 5); RAT-166, one full DEV proof in place of a scratch proof followed by DEV's
(entry 1028; sections 2 and 3). Nothing else changed.**
**v0.7, 12 December 2026, CANDIDATE, by the Claude web chat on Opus 5.5 (Fable having run out; the reviewer is
told): the corrections the owner decided on 12 December (decision log entries 1034 to 1040; the list of
differences for his approval, `exchange/Claude_RAT167_List_Of_Differences_v0_1_20261212.md`):
section 3's installer row and section 4's tests of S7.
Each changed place says "(RAT-167)". Nothing else changed; v0.6 stays as the record.**
**v0.7 CANDIDATE r1, 12 December 2026, on Opus 5.5 (step 2e): the owner's decisions of 12 December on the BAT rule
and on how B1's correction is built and assured (decision log entry 1045: P1 to P4), with the reviewer's R167-B04:
section 0 (two rows), section 1 (W6), section 2 step 1, section 3 (its opening, four rows, the build stages),
section 4 (S1, S6 and S7 tests), section 7. Each changed place says "(RAT-167 r1)". The list of differences is
`exchange/Claude_RAT167_List_Of_Differences_v0_2_20261212.md`. The v0.7 candidate stays unchanged as the record.**
**v0.7 CANDIDATE r2, 12 December 2026, on Opus 5.5: the reviewer's R167-R1-03: B1's fix in section 3 ends with
the handovers updated before the next step, as the owner decided (P4, entry 1045) ("(RAT-167 r2)"). Nothing else
changed. The list of differences is `exchange/Claude_RAT167_List_Of_Differences_v0_3_20261212.md`.**

## 0. What this section implements, and from where

| Decided approach (in plain words) | Source |
|---|---|
| Ordinary work is plain information; an abnormal repair gets a short numbered warning by kind (about six kinds, not a quota) naming the game, the method or file, what was found, what was done, what is left and the remedy, repeated at the end; a run never ends clean over something unsettled; every install and copy shows its plan before acting and its result after; the updater's END line has a time | REQ-32; proposals 15, 21; Z18 |
| Plain words: one glossary; "make again", "put back" and "re-establish" kept distinct; codes only beside plain words | REQ-35; proposal 22 |
| The first install: the 3900X's QA, then its PROD, start fresh; the i5's PROD starts fresh; a last backup, the old tree renamed so its launchers refuse, its tasks off, nothing deleted, no conversion; each accepted by its own first job, both games; DEV not made afresh: new software from Git, its settings rewritten from the example, its `.venv` brought to the list, its data, status files and backups kept, one recalculation expected | REQ-24; Z09; entries 931, 937, 938 |
| Tests on invented data, both games, within the existing suites; rehearsals in the scratch folder of what the design ordinarily does (the planned pause and its rerun, one representative failed install or copy; not each moment a PC might stop); the owner's live exercises on OZLOTTO only, each on its own GO; no cross-PC campaign; today's trees the fallback | REQ-36 (RAT-162); Z19; proposal 26; SF-C06 |
| What is not required and what is postponed | REQ-37; Z20 |
| The plan's step 5: build and test in the stages the design sets, each with its review, tests, rehearsal and the owner's GO | joint v1.1, the plan |
| (RAT-167 r1) B1's fix is built, reviewed and accepted as a stage of its own, before B2 is reworked | the owner, entry 1045 (P4) |
| (RAT-167 r1) For B1's fix only, a cold read of the complete engine difference by both AIs stands in for a second DEV proof; if either sees a possible effect on a calculation, the proof is reconsidered | the owner, entry 1045 (P3); a one-off exception to the manual's section 6.3, which is otherwise unchanged |

## 1. Messages and exit codes

**The numbered kinds** (each a short line: the game, the method or file, what was found, what was done, what is
left, the remedy; said at once and again in the closing lines; the run's last line says "clean" only if nothing is
unsettled):

| Kind | Raised by | Makes the run not clean? |
|---|---|---|
| W1 official results repaired | the updater (S2) | no, once accepted |
| W2 calculations made again because they were changed outside a job or could not be read | the job (S3) | no, once made again |
| W3 a method's start or retirement: one that differs from the last record (a plain notice, no cause claimed); a start file that could not be read (written afresh); a retirement file that cannot be read (the method passed over until settled) | the job (S3) | only the unreadable retirement file |
| W4 the reports' record or status rebuilt; or no record and no evidence of earlier reports found (what was asked for is made; the commands that bring back the rest are named: `ALL`, `ALL --workbooks`, `DRAW n`) | the reports (S4) | no |
| W5 work owed and not finished (a failed method, a held workbook, pending reports, a failed after-job backup, a game not worked) | the job, the reports | yes |
| W6 environment or settings (another PC than the settings name; a Python or package difference, RAT-167 r1: naming the tree's own environment scripts) | the start (S1) | no |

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

1. **DEV, by the project's standing order for a change of the engine** (today's manual, section 3; entries 428,
   432 and 451): first `Backup.bat` with today's software, noting the name it prints; take the new software from
   Git; write `ENVIRONMENT.ini` afresh from the new example, with `workers` and `spread`; rebuild `.venv` to the
   list (`create_venv`, then the dependency script); `Make_Installable INFRA`; `Run_Research --no-update` (the
   engine has changed, so both games are calculated again once, about fifteen minutes on the 3900X at 10 workers);
   **then the proof that the new engine moved no science:** `deploy\compare_science_with_backup.py` with that
   backup's name, which must pass by the manual's criteria in full: `RESULT: SAME`; the two engine fingerprints
   different; nothing missing, unexpected or changed; and `TIME` used on every forecast and score line, which
   shows that everything really was calculated again. Anything else is a STOP: nothing is released or installed,
   the whole output is reported, and no allowance is ever widened to obtain SAME. Then MEASURE (the reporting part
   changed; the manual's proof section) and the ordinary run. DEV's data, status files and backups are kept.
   **As it happened** (entry 1028): DEV had already taken the new software for its tests, with nothing run in it
   since. Its baseline is then a backup of its still-old stored research, made by the new `Backup.bat` once its
   settings are written afresh; it does not claim to hold the old software, which is in Git.
   **(RAT-167 r1)** Done for build B1 (entry 1032: `RESULT: SAME`). B1's fix changes the engine once more, by its
   list of launcher files alone: DEV takes the fix from Git, and its next ordinary job makes everything again by the
   ordinary fingerprint rule, with no separate proof (the owner, entry 1045, P3, for this change only). Both AIs
   cold-read the complete engine difference against the accepted B1 engine (`f4be2260`, `c02ca880...`) at the fix's
   review; if either sees a possible effect on a calculation, the proof is reconsidered.
2. **DEV:** `Make_Release` (one ZIP); the owner unpacks it whole outside every tree (S7 section 2).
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

The engine changes once, in this release (DEV recalculates once; every QA and PROD is fresh anyway). (RAT-167 r1) For
QA and PROD that stays so; DEV recalculated for build B1 and recalculates once more after B1's fix (section 2).

| Where | Change | Section |
|---|---|---|
| tree root | (RAT-167 r1) each launcher a BAT that starts its command's program with its word; `Retire_Method`, `Reinstate_Method` new; the environment scripts (two BAT and Python pairs, two BATs alone); `ENVIRONMENT.example.ini` in the new form; the manual | S1, S5, S6 |
| `src\research_command.py` | the start of every command (S1's six steps) | S1 |
| `src\research\settings.py` | the new settings form; the role suffix; the PC | S6 |
| `src\research` (a small new module) | the installed record's check | S1 |
| `src\research\code_identity.py` | (RAT-167 r1, B1's fix) the list of launcher files: twelve names, not twenty | S1 |
| `src\research\backup.py` | the new names; no ZIP written over | S6 |
| `src\research\research_job.py` | the look-before-change step; the notices; the PC on each line; retire and reinstate through `method_flags.py` | S3, S5 |
| `src\updater\results_updater.py` | the five states; the repair; the comparison; the keeping and tidying | S2 |
| `src\reporting\inventory.py`, `report_job.py` | the folder path out of the test; a lost record of what was asked for; a lost status file | S4 |
| `install_upgrade_dependencies_into_venv.py`, `create_venv.py` | the one exact list; ready-made only; the check after install (RAT-167 r1, B1's fix: an extra package a warning) | S6 |
| `installer\` (new, outside `src`) | the receiver, today's planner moved here, the release's own check, and the one path-and-CRC check (for backups); the two start programs lie at the release's top; **(RAT-167)** the receiver in two stages, the first on the PC's own Python, the rest on the target's `.venv` | S7 |
| `deploy\` (DEV only) | `Make_Release` new (RAT-167 r1: its BAT starts `deploy\dev_command.py`); `Make_Installable`, `Who_Uses` and the file-form checker kept; the cross-tree commands removed | S7 |
| `deploy\compare_science_with_backup.py` (DEV only) | kept: the proof that an engine change moved no science. It lets a line made again gain this PC, as it lets it take this tree's role and folder; it reads a backup's role from either form of the settings file inside it, so that the backup made before this change can be compared; it keeps its own finding and checking of a backup | S3, S7 |
| `tests\`, `method_template\`, `cpu_topology_tester\` (DEV only) | whatever writes a settings file or reads a line follows the new forms; the tests of the removed commands give way to the receiver's; the method template's interface and every method's mathematics unchanged | S6, S7 |
| the manual | concise, edition 4 (RAT-165; section 5) | all |

**Build in three stages,** (RAT-167 r1: with B1's fix as a stage of its own between B1 and B2, the owner's P4) each
with its review, the test suite run on the owner's PC by the local runner, and the owner's GO:
- **B1, in each tree:** S1 to S6 (the start, the updater, the job, the reports, retire and reinstate, settings,
  backups, the environment scripts), with their tests; and **one full proof that the new engine moved no science,
  in DEV, backed up first** (section 2, step 1), with MEASURE. RAT-166 (entry 1028): this one proof replaces a
  proof in a scratch copy of DEV followed by DEV's own; every criterion and every allowance is unchanged.
- **(RAT-167 r1) B1's fix, before B2's rework** (the owner, entry 1045, P4): the eleven Python programs removed (two
  placeholders, nine pass-through programs) and each launcher BAT starting its command's program; the engine's list
  of launcher files from twenty names to twelve; an extra package a warning in the dependency script; and B2's
  reader change (`a67db2a2`) reversed, so that the engine is B1's but for that list. B2's unreviewed commits being
  already on main, it changes B2's files only where they name what it removes (`Make_Release.py` removed; the
  environment list in `installer\layout.py`; B2's tests). Its own review, in which both AIs cold-read the complete
  engine difference (P3); its suite on the owner's PC; his acceptance; (RAT-167 r2) the handovers updated before
  the next step.
- **B2, between trees:** S7 (the release, the start programs, the receiver, the checklists), with its tests and the
  scratch-folder rehearsals (RAT-167 r1: reworked once B1's fix is accepted, on its own go).
- **B3, the owner's own live exercise:** OZLOTTO only, in throwaway trees, on his GO. Then step 6 of the plan (the
  first install, section 2).

## 4. Tests and rehearsals

On invented data, both games, within the existing suites; nothing already qualified (the workers' safeguards) is
repeated; no interruption campaign. The cases are those listed in each section's "relied on" table, gathered here:

- **S1:** a launcher with no `.venv`; each STOP of the installed record; a backup of a tree whose software differs;
  (RAT-167 r1) each launcher BAT starting its command's program with its word, isolated and writing no cache, and
  passing the exit code on; `activate_venv` and `deactivate_venv` BATs alone.
- **S2:** each state of a game's pair; a conflict, with and without a ledger; both kinds of comparison, and none
  possible; the ledger continued and replaced, one with an unsound last line among them; the keeping and tidying;
  the other game untouched.
- **S3:** a list changed outside a job; a list deleted; a scores list missing; each start and retirement case; a
  repair with unchanged and with changed draws; a reinstated method; an engine change compared first and not reported
  as damage; old lines without a PC read; a forecast made again taking its score with it; a missing score keeping
  its forecast; a failed calculation leaving no line and no complete record; a file that cannot be reached stopping
  its game before anything is deleted; an engine change refused whole, the marker left, when one game's stored
  work cannot be reached; the comparison tool with lines that gained a PC and with a backup whose settings are in
  the old form.
- **S4:** a moved tree's reports not remade; a lost inventory with reports on disk, with a workbook alone, and with
  nothing (the warning and its remedy); a lost status file; a repair with unchanged and with changed draws; a
  reports-only run refusing without current science.
- **S5:** retire with both games, with a game without results, refused with unreadable results; a repeat; a garbled
  file settled; reinstate; a family (refused whole; one backup); a deferred game given its draw without moving the
  other game's boundary; a retirement with both games empty (a file with no draw, settled later by the job);
  `--show`.
- **S6:** each refusal of the settings; another PC warned; two backups in one second not written over; a backup's
  facts, unknown where unreadable; two trees of one role sharing a backup folder, told apart by the instance word;
  the list read without running the script; a package difference warned; a package install that does not match
  reported as a failure; (RAT-167 r1) an extra package a warning, the script ending 0 when all else matches.
- **S7, in the scratch folder:** one ordinary release made and unpacked by Windows' `tar` in a short path; a
  release with a missing, changed or unlisted file refused (a start program, the installer and the manual among
  them); an invalid `RELEASE.json`; a release folder and a target that contain each other; a damaged or unsafe
  backup ZIP refused; `--check`; a fresh tree through its
  pause (RAT-167 r1: exactly the six environment files and, in a fresh folder, the two example files put in);
  **(RAT-167)** the first stage with numpy made unimportable; the hand-over to the target's `.venv` and its
  exit code passed on; `--show` with an unready environment writing nothing; an older release refused before the
  pause; both forms of a backup's `--check`, each saying truthfully whether the pairs were checked (RAT-167 r1: a
  named tree whose `.venv` cannot run it said as not completed); a copy of data alone with a `.venv` not at its list
  refused with instructions (RAT-167 r1); a package not on
  the list a warning only (the dependency script and `VERIFY` included); a copy of software that pauses and refuses a
  bad backup afterwards;
  an update, a repeat, an older release refused and accepted with `--older`; a method held back with its
  helper; an unlisted method with no approval refused; statuses by release; one failed install keeping the lock; each
  copy scope and its refusals, an older-data refusal, and each line's origin and PC kept through a copy of data; a
  restore and a move by their checklists; no command reaching another tree; on Windows, launchers replaced and the
  job after an install using the new code; `--check` saying which checks it made (for a release, that the original
  ZIP's SHA-256, paths and CRCs were not checked) and each pair's state; a software
  copy refused for a source pair that is not accepted; an install completed whose job is not clean; a copy of
  data made by another engine (the marker arrives, and everything is made again); a retirement's reason carried
  by a release when the install makes the retirement, and a method already validly retired left untouched with
  its own reason.
- **The owner's live exercises** (B3): OZLOTTO only, throwaway trees, each on its own GO. The first real trees are
  accepted by their own first ordinary jobs, both games. No cross-PC comparison campaign. Today's trees stay as the
  fallback.

## 5. The manual

**The manual is concise (RAT-165, entry 1019; edition 4, written in B1):** brief sections in points; each binding
procedure whole in its own section (the proof that a change moved no science, with its criteria; Ctrl+C, a kept lock
and removing a left lock; when the results updater stops; the first install's steps); a command reference in the
manner of Microsoft's command-line help (syntax, options, exit codes, examples); the families and methods in full,
last, as numbered points. Nothing the owner relies on is lost: reading the results and the reports, the methods and
the method template, the worker processes, changing Python versions, the standards, and every existing option of
every command that is kept. The reasons behind the rules stay in the specifications, the decision log and Git;
edition 3's research ideas are kept whole in `exchange/Research_Ideas_And_Origins_From_Manual_Edition_3.md`. B2 adds
its sections in the same concise form.
The owner's own two backup scripts need no change: DEV's lock is where it was, and each tree's backup folder is his
to choose. What is new or changed in it:

`OPERATIONS_MANUAL.md`, in plain words, one glossary (the baseline's): the commands and what each does; the start of
every command and what its refusals mean; the settings file; the environment scripts and the package list; backups
and their names; releases and unpacking one;
`Install_Release`, `Copy_From_Backup` and `--check`; the checklists of S7 section 6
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
- The plan's step 5: section 3's three build stages (RAT-167 r1: with B1's fix, entry 1045).
- (RAT-167 r1) The owner, 12 December 2026 (entries 1043, 1045): the BAT rule (sections 3 and 4); P3 (sections 0
  and 2); P4 (section 3).
- RAT-164 (CP1-B01 to CP1-B03): sections 2, 3 and 4. RAT-165: section 5. RAT-166: sections 2 and 3.

## 8. Points for the final cross-check

- **P12.** The exit code 2 means both "refused at the start" and, for the updater, "a website STOP"; the words differ
  and a scheduled task treats both as "look at it" (S1's P2).
- **P13.** The receiver's new codes 6 and 7 are the only new exit codes in the design.

END.
