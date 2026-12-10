# The focused review answered, and Claude's check of every existing command (v0.1)

11 December 2026, 00:10. By the Claude web chat, **on Fable 5.2**. It answers
`exchange/ChatGPT_Whole_Design_Focused_Review_And_Command_Check_20261210.md` (CONDITIONAL CONCURRENCE; WD-B07 to
WD-B10) and reports the further check the owner asked for. No code, and nothing on any PC.

## 1. Why this check, and what it was

The owner asked what one sentence about workbooks meant. The answer showed that both AIs had missed a command the
system already has (`Run_Reports ALL --workbooks`). He then asked for a re-review "in any way you choose (but not
over the top silly cost-wise) to ensure we get a reliable system which hopefully just works". The reviewer asked for
the same: an independent check of the ordinary existing commands against the design and the earlier decisions.

**The method chosen,** because it is the one that would have caught the workbooks command: take what the system
does today, as the owner sees it, and ask of each thing "what does the design say happens to this?". Read for it:

- today's operations manual, sections 0, 1 and 3 to 10 and Appendices A and B in full (what each command does, every
  option, every message, every procedure it tells the owner to follow);
- the code behind each point in doubt: the launchers, `research_job.py` (the engine change), `code_identity.py` (the
  engine's marker), `method_flags.py` (the retirement file), `report_job.py` (the report modes), `tree_parts.py` and
  `tree_tools.py` (today's install and backup checks), `compare_science_with_backup.py`, the dependency script, and a
  scan of every package the code imports;
- the baseline's requirements and the decision log entries each point rests on.

**What it was not:** nothing was run; the manual's section 2 (reading the reports) was searched, not read line by
line; the tests were not read. It is a second net, not a proof that nothing else was missed.

## 2. The reviewer's four findings: all accepted, each checked against the code

| Finding | Checked | Verdict and correction |
|---|---|---|
| **WD-B07** an engine change deletes both games' work and advances one marker for both; my WD-B01 correction let one game stop while the other went on | True: `settle_infrastructure` deletes both games' lists and series, then stores the new marker. Stopping one game there would have left old-engine work under a new engine's marker: a fault my own correction introduced | Accept. An engine-wide deletion is all or nothing: if either game's stored work cannot be reached, the job refuses before deleting anything or working any game and leaves the marker. One sentence; no new state. **S3 v0.4** |
| **WD-B08** a copy of data left out the engine's marker | True: today's data copy brings the whole of `results\research`, the marker included; my narrower list dropped it. Copied work could then have passed as made by the target's engine | Accept. The marker goes with the data, never with the software; the next job applies the ordinary engine rule; the plan says beforehand. **S7 v0.4, S3 v0.4** |
| **WD-B09** "nothing to add: nothing is changed" left a method active when retired in a tree with no results | True: today a retirement file with no draw is valid (even an empty one made by hand), and the job gives each game its draw later. My wording lost that | Accept. The retirement itself is the change: the file is written even when no game has results. A file that cannot be reached stops the command; a garbled one is settled. **S5 v0.3, S7 v0.4** |
| **WD-B10** the reports warning must name `ALL --workbooks`, say what is really being made, honour what was asked | True (the owner's own finding). Also found: today's manual already tells the owner to delete both reports folders and run `Run_Reports ALL` in order to clear a full set of workbooks, so the "limit" is today's behaviour, used on purpose | Accept, with the reviewer's wording. **S4 v0.4, S8 v0.4, cross-check v0.3** |

The reviewer's smaller points are made too: the updater's "usual start" is the months asked for (S2 v0.5); walk 1
qualified; the engine marker and the deferred retirement added to the walks (cross-check v0.3); the remedy after a
job that was not clean names `--no-update` (S7 v0.4).

## 3. Every existing command against the design

| Today | Its options and what it does | In the design | Result |
|---|---|---|---|
| `Run_Research.bat` | `--game`, `--no-update`, `--rebuild`, `--rebuild-all`, the internal `--under-lock`; `--game` with an engine change still deletes both games' work | all kept; the receiver's job uses `--no-update` and the lock's key | kept; said plainly in S3 v0.4 |
| `Run_Results_Updater.bat` | `--games`, `--months-back`, `--browser`, `--pause`; run alone by the owner after a transient failure | kept as an ordinary command; the repair added | options now named (X-08) |
| `Run_Reports.bat` | `LAST`, `DRAW n` (one game), `ALL`, `ALL --workbooks`, `--game` | kept | `ALL --workbooks` was missing from the warning (WD-B10); words now named in S4 |
| `Backup.bat` | no options; the name says the role, the time and why | kept; the PC added to the name; never written over | no finding |
| `Make_Installable.bat` | methods, `ALL`, `INFRA` | kept | DEV's commands are BAT and Python pairs too (X-09) |
| `Who_Uses.bat` | a helper file; reads only | kept | no finding |
| `Create_Tree.bat`, `Install.bat` (`--show`), `Copy_From_PROD.bat`, `Retire.bat`, `Restore.bat` | DEV reaching into other trees | replaced, as decided: `Make_Release`; `Install_Release` and `Copy_From_Backup` (`--show`, `--older`, `--check`); retire and reinstate in each tree; restore by checklist | four things these did were not carried: X-03, X-04, X-05, and the marker (WD-B08) |
| `create_venv.bat`; the dependency script | `INSTALL_UPGRADE`, `INSTALL`, `UPGRADE`, `VERIFY`; a list of 39; it writes a record of what is installed | kept as pairs; an exact list | X-02, X-07 |
| `activate_venv.bat`, `deactivate_venv.bat` | by hand only | kept | no finding |
| `deploy\compare_science_with_backup.py` | DEV's proof that a change moved no science | **not mentioned anywhere** | **X-01** |
| `method_template\diagnose.py`, the test suite, the processor probe | DEV only | not mentioned | X-10 |
| The manual itself | sections the design does not touch; Appendices C and D | S8 listed only what is new | X-11 |
| By hand: an empty `I_AM_RETIRED` retires a method; deleting it brings the method back; deleting the reports folders clears the workbooks | documented today | still work | said plainly (X-12) |

## 4. What the check found (X-01 to X-12)

| # | Found | Why it matters | Correction |
|---|---|---|---|
| **X-01** | The comparison tool, and the manual's standing order for a change of the engine (back up DEV, take the new engine, calculate everything again, compare every record: `RESULT: SAME`), appear in no requirement and no section. Yet this design is the largest engine change the project has made; it adds the PC to every line, which the tool would report as a difference; it changes the settings form, which the tool reads inside a backup; and it removes the file the tool takes its backup checks from | This proof is how the project knows that new software has not changed a single forecast or score. Without it the new system would have gone into DEV on trust | The tool is kept and adapted (a line made again may gain this PC; a backup's role is read from either form of settings; it keeps its own backup checks). The proof is step 1 of the first install and the acceptance of build stage B1, first in a scratch copy by the local runner. **S3 v0.4, S7 v0.4, S8 v0.4** |
| **X-02** | S6 said the first package list is "DEV's environment as it stands". DEV's environment is the old general list of 39 packages, one of which has no ready-made package for this Python (so the script ended INCOMPLETE on the i5, entry 646). The owner decided a short list (entry 836): `numpy`, `scipy`, `selenium`, `xlsxwriter` and what they bring in | As worded, the very first `.venv` rebuild could have failed on every PC. A decided point lost by my own correction C-11 | The first list is the short list, at the versions DEV holds. A scan of the code confirms those four (and `threadpoolctl` for the kept probe). **S6 v0.3** |
| **X-03** | Today `Retire.bat` writes the same reason into every tree, and the reports print it. A release carried a method's status but not its reason, so QA's and PROD's reports would have said "no reason was written" | A small loss in the reports, silently | The reason (words only, never a draw) travels with the status. **S5 v0.3, S7 v0.4** |
| **X-04** | Today the owner writes `workers = 10` (3900X) or `4` (i5) and `spread = auto` into every tree by hand (entry 768). The fresh-tree checklist did not say so; the default is 2 | Each fresh tree's first job calculates everything: at two workers, several times longer than need be | Said in the settings section, the checklist and the first install. **S6 v0.3, S7 v0.4, S8 v0.4** |
| **X-05** | Today's install waits for the tree's job however long and never ends it; Ctrl+C is said and it goes on waiting. S7 did not say what the receiver does | A hard rule of the project (no program ends another process), already built and qualified | Said. **S7 v0.4** |
| **X-06** | Today's launchers' fingerprint covers the manual and an example settings file. Checked at the start of every command, a note the owner wrote in PROD's copy of the manual would have stopped PROD until an install | Not "it just works" | Documents are put in place by installs but are outside the check at the start. **S1 v0.4** |
| **X-07** | The dependency script's `VERIFY` (check, change nothing) and its record of what is installed were not mentioned | Existing habits silently dropped | Kept. **S6 v0.3** |
| **X-08** | The updater's options were not named; "the five months before" is the default of `--months-back`, not a constant | An implementer could have dropped an option | Named. **S2 v0.5** |
| **X-09** | DEV's own commands were missing from the list of BAT and Python pairs | The owner's BAT rule applies to them too | Added. **S1 v0.4** |
| **X-10** | The tests, the method template's check and the probe write settings files or read lines | They must follow the new forms; no method's mathematics changes | A row in the table of what changes. **S8 v0.4** |
| **X-11** | S8 listed the new manual's contents as if it were written anew | The sections the design does not touch (reading the reports, methods, workers, Ctrl+C, the lock procedure, standards, the methods list, the research ideas) could have been lost in a rewrite | "Revised, not written anew", with what stays. **S8 v0.4** |
| **X-12** | Things the owner can do by hand today were not said to survive | They do, and it is now said | **S3 v0.4, S4 v0.4, S5 v0.3** |

**Checked and found sound, no change:** the Scheduled Tasks (the launchers keep their names, places and exit codes);
the owner's own two backup scripts (DEV's lock is where it was; each tree's backup folder is his choice); the
procedure for a left lock; the standalone updater followed by `Run_Research --no-update`; the "stated limit" of the
first-fill guard (entry 845); catching up after a long absence; the file-form standard; changing Python versions
(the manual's procedure stays, and needs the comparison tool that X-01 keeps).

## 5. Proportion

Sixteen corrections, each a sentence or a table row. **None adds a record, a state, a mechanism or a command.** One
text value is added to `RELEASE.json` (a retired method's reason). Most of them do not change the design at all:
they say that something which works today goes on working, so that the build cannot drop it by silence. Five were
real faults: WD-B07 and WD-B08 (science), WD-B09 (a retirement not made), X-01 (the proof of the science) and X-02
(the first install would have failed).

## 6. The design as it now stands

The frame v0.6; S1 v0.4; S2 v0.5; S3 v0.4; S4 v0.4; S5 v0.3; S6 v0.3; S7 v0.4; S8 v0.4 (each dated 11 December); the
cross-check v0.3. Earlier versions are history.

## 7. For the owner, with the ratification (RAT-163)

**One acceptance** (both AIs recommend YES): after a whole reports folder is deleted, the next run makes LAST (or
what he asked for) and names the commands that bring back the rest: `Run_Reports ALL`, `Run_Reports ALL --workbooks`,
`Run_Reports DRAW n`. Nothing is lost that cannot be made again; only his former selection of historical workbooks
is not known. This is how the system behaves today.

**Two readings of ratified words, for his awareness, no question:** (1) REQ-17 says a release carries each method's
status and never DEV's retirement files: it is read as carrying, with "retired", the reason in DEV's words, never a
draw (X-03). (2) REQ-22's "changed software" is read as what runs: the manual and the example settings files are
not checked at the start of a command (X-06).

## 8. How the process went (Claude's short note)

The owner's plain question did what two reviews had not: it showed that both AIs were checking the design against
the requirements and against each other, and not against the working system. Reading today's manual as the list of
things to account for took under an hour and found two more real faults (X-01, X-02). The lesson for the
build: each stage's review should begin from what the affected commands do today.

END.
