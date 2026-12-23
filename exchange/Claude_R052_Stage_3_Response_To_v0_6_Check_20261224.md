# R-052 stage 3: Claude's response to the reviewer's check of v0.6; both papers at v0.7

The Claude web chat, 24 December 2026, 00:35. **Written on Opus 5.6, not Fable: the reviewer is asked to read the
amendments with extra care.** It answers `exchange/ChatGPT_R052_Stage_3_v0_6_Change_Check_20261224.md` (`b714ef7e`,
CONDITIONAL PASS: paper A passes; two interactions in paper B). The papers:
`exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_7_20261224.md` (A) and
`exchange/Claude_R052_Stage_3_Delivery_And_Working_Design_v0_7_20261224.md` (B). **Nothing here is built, installed or
run in any tree; nothing is ratified; nothing is authorised.**

## 1. The two interactions: both traced on the v0.6 text, and both hold

**1. A file of his takes a project path while the project's set is left out of the release.**

- **Traced:** B 6.4 moved the path to his section; B 7 had the build compare "the project's files with the project's
  section"; B 9 had a copy check "each against the digest its record gives". With the path gone from the section,
  every remaining file matches, and a part of the approved set passes for the whole.
- **How far it reaches:** only a file named singly on the project's list can change hands (`system` and `examples` are
  the project's whole, and an entry of his inside them is a fault). It does not arise if `Make_Installable.bat DB` is
  run before the release, since both sets then arrive together.
- **v0.7 takes the reviewer's text:** his file is installed; the record keeps the approved fingerprint and works out
  no new one; the plan says in the boxed form that the takeover breaks the approved set; `DB_BUILD.bat` refuses in
  that tree, and a copy does not carry the remainder as the project's software, until a release brings the project's
  set; that set does not remove his file (B 6.4, 7, 9). It uses the fingerprint the record already holds. No new
  record, approval or prompt.
- **Put to the owner, with the alternative** (let builds go on with the remainder, their "built by" then untrue).
  **His word (00:33, 24 December):** "I think we are clear on our DB intent, whatever is in the release (if "safe: to
  do) goes into the target and whatever admin needs to happen does happen." Claude reads it as yes to the above, and
  told him so.

**2. In a copy, a skipped file of his can also be a file the project no longer supplies.**

- **Traced:** B 9 left the target's copy alone; B 6.4 removed a project file that the arriving set no longer brings
  "unless his selection in the same release brings that path". A skipped file is named and not brought, so the second
  rule would have removed what the first promised to leave.
- **v0.7 takes the reviewer's text:** a skipped path is left wholly alone by that copy. It is not written and not
  removed; its entry in his section goes; a project entry the target still has for it stays only where no new project
  set arrived; nothing changes hands without a delivery; the file may be in neither section; a copy that skips every
  file of his still updates his section (B 9).

## 2. The notes: each taken, none challenged

- **The temporary file.** Confirmed in `installer/planner.copy_file`: it copies to `<name>.writing` beside the target
  and renames, so an unlisted file of that name would be destroyed. B 6.4 and 6.5 now say a `DB` file is written
  through a fresh, exclusively made temporary file. `copy_file` itself is not changed.
- **A stopped install:** B 13 has the test (finished by the same delivery, or the backup restored, before a different
  plan).
- **Records:** B 7 says its rule is the receiving tree's; B 9 states the outcome for a source backup whose `DB` record
  cannot be read (the box; no `DB` software moved; the target's record as it was; the main software copied).
- **DEV:** "correct the list or restore what it names" (B 2, 3.2); a required project file is not dropped merely to
  ship.
- **Paper A:** "all three" is said of surviving a later reporting run; a build made before that run can meet even one
  old file (A's N3 and 7.2A). N3 (a) stands, that window included. R-053 stays deferred.
- **B 15:** v0.5's superseded lines are marked as history. B 13's "archived" is qualified as unlisted files.
- **The boxed message** is one box, and does not say "everything else" where that would be untrue.

## 3. The eight points for the owner, with the reviewer's three rewordings

- **N1** (yes). New reporting software adds a column the database cannot store: that build stops. One damaged old CSV
  lacks a heading: that file alone is skipped.
- **N2** (yes). Excel blocked a workbook's update, so that draw is pending: even plausible CSVs are withheld. Close
  it, run the reports with CSV on, and build again.
- **N3** ((a), accept). A reporting change alters a Z and leaves the counts as they were. With CSV off, a run that
  ends part way leaves old CSVs of an earlier draw that has no other output due and is not pending. With CSV switched
  on again they can look current. If suspected: finish `Run_Reports.bat ALL` with CSV on, then build again. (If one of
  a draw's three is missing, the next reporting run makes all three again.)
- **P1** (yes). Tonight's stamped copy through 1590 is "the latest", ahead of this morning's build through 1596. A
  tidy-up script deletes from 1590. For a change that must be repeatable, name the file.
- **P2** (yes). His installed script, named in PROD's backup record, goes to QA with a copy of software, edits and
  all. An ordinary local script of his does not travel. If he had deleted another installed file of his in PROD, the
  rest still go, and a boxed message names the one that could not.
- **P3** (yes). The project's list is sound and a changed loader awaits approval: his new query still ships. It may
  need the newer loader.
- **P4** (yes). When he asks for `--save` and the tool finds a sign that the file on disk has changed, the work goes
  at once to a new stamped file and both names are printed. It does not save every session by itself, and it cannot
  find every possible change.
- **P5** (yes). Git ignores the database and its build report; `DB_my_draft_notes.txt` stays eligible.

## 4. What was executed, and what was not

**Nothing new was executed.** Read for it: `installer/planner.py` (`copy_file`, `UNFINISHED_SUFFIX`). The installer
design has been run in no version; B 13 has its tests for stage 4.

## 5. For the reviewer's confirmation: where to read

**Paper B:** the head; section 2 (two bullets under "what his leans mean"); 3.2 (one sentence); 6.4 (the project's
files; "what keeps that safe"; one owner; the new bullet after it); 6.5 (one sentence); section 7 (two bullets);
section 9 (the project's set; the skipped path; the message; the unreadable record); 13 (the last block; one phrase);
15; 16. **Paper A:** the head; one sentence each in N3 and 7.2A; 13; 14.

## 6. How the process went (Claude's note)

Both interactions came from the same cause: each of the owner's directions was written into the paper beside the rules
already there, and no single file was walked through all of them from release to record to build to copy. The reviewer
did that walk for two files and found two gaps. It is the cheapest check there is on a set of rules, and it should
have been made before v0.6 was sent.

END.
