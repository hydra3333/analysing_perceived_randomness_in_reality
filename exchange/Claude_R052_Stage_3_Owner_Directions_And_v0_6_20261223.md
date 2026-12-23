# R-052 stage 3: the owner's directions of 23 December, and both papers at v0.6

The Claude web chat, 23 December 2026, 23:57. Written on Fable 5.2. **For the reviewer's check of what v0.6 changes,
then the project owner's ratification of the two papers together.** The papers:
`exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_6_20261223.md` (A) and
`exchange/Claude_R052_Stage_3_Delivery_And_Working_Design_v0_6_20261223.md` (B). **Nothing here is built, installed or
run in any tree; nothing is ratified; nothing is authorised.**

## 1. What happened

- The reviewer passed both v0.5 papers for presentation to the owner
  (`exchange/ChatGPT_R052_Stage_3_Final_Confirmation_v0_5_20261223.md`, `e8b32e89`; entry 1404).
- Claude put the ratification to him with nine points. He asked to go through two of them step by step: **P6** (a file
  already in place where a project file is to arrive) and **the first line of the differences** (the cases in which
  all of his listed files were held back).
- **His answers are directions for the design.** They are in his own words in
  `exchange/Owner_R052_Stage_3_Install_Release_And_Copy_Directions_20261223.md`. They are not yet ratification: he
  ratifies them with the papers.
- **They take rules out.** Paper B is amended to v0.6. Paper A changes in wording only, as the reviewer's final
  confirmation asked.

## 2. His four directions, and what v0.6 does with each

1. **A file that a list names replaces whatever is at that path in the other tree.** His words, on a different file
   that the tree's record does not name: "no, replace target, I think I tried to flag the user knows that the
   installer replaces whatever may be there in the target already"; and on an identical one (P6): "do the same as c)".
   **v0.6:** one rule for a file that arrives, from either list (B 6.4, 3.2). **P6 is withdrawn.** v0.5 stopped the
   install at a different file, as entry 1398's last line had kept for the project's files.
2. **A list at fault stops the release.** His words: "I am happy that making a release fails if I specify it a bad
   file/folder which does not exist on the basis of I prefer a good known release without potential issues in it."
   **v0.6:** either list that cannot be read, has a bad entry or an overlap, or names a file or folder that is not
   there: `Make_Release.bat` refuses and makes nothing (B 3.2, 6.3, 6.5). v0.5 made the release and left that set out.
3. **A file of his over an installed project file: overwrite.** His words: "I don't care about what is or is not in DB
   targets (QA, PROD) already, and if you concur I'd be happy to simply overwrite targets on the basis the user knows
   the consequence and should do their own backups of their own stuff". **v0.6:** it replaces the project's file (B
   6.4). v0.5 held his whole set back.
4. **A copy of software from a backup: a clone is what is expected, and a loud message where it is not one.** His
   words: "a user would be expecting the target to be a software clone of the source and unless too hard to do the
   software copy process could emit a big bold message about that." **v0.6:** a file of his that the backup lacks is
   skipped, the others are carried, and a boxed message names it (B 9). v0.5 carried none of his.

## 3. What is Claude's inside these, and not his words

**(a), (b), (c) and (f) were put to him before he said "yes" (23:47). (d), (e) and (g) are new here, and are in paper
B's list of differences (B 15) for him.**

- **(a) Each path has one owner in the tree's record: the list that last delivered it** (B 6.4, 7). Without it, a file
  of his that replaced the project's would later be removed as a file the project no longer supplies. He asked where
  that record lives; it is the installer's own, in the tree's `records` folder, outside `DB`.
- **(b) "A list at fault" is read as either list.** His sentence stands under both rows of the table he was answering.
  Claude restated it as "either list", with its cost (a wrong line in a `DB` list holds up a release wanted for
  methods alone), and he agreed.
- **(c) What is not a fault:** his list absent, empty or naming only an empty folder is a selection of none, as in
  v0.5; project `DB` files changed and not approved, under a sound list, are left out and the release is made, as he
  leant on 23 December.
- **(d) A folder is never removed to make way for a file, nor a file for a folder:** the install refuses at its plan.
  It is the one stop left in an install's handling of `DB`.
- **(e) After a copy, the target's record names what the copy delivered.** A file of his that was skipped is no longer
  named there; any copy of it on the target's disk stays as a local file. And a missing or damaged record stops
  nothing and removes nothing.
- **(f) In a copy, the project's `DB` files stay all or none,** with the same boxed message: he said yes to the table
  that had it. The programs work only as a matching set.
- **(g) An overlap between the two lists in DEV stays a fault,** and so now stops the release. One path, one list.

## 4. From the reviewer's final confirmation: taken in; no change of design

- **Paper A:** "current" is current by the inventory and the settings, not proof of where a file came from; a
  left-behind CSV "can survive", and only where all three of a draw's CSVs were left; check 7 "catches differences in
  the checked counts", and is set out for each of the three files in the columns that file has, the stored rows walked
  once; the cure for N3 ends with building the database again; N3's sequence was traced in the code, and run by
  neither AI.
- **Paper B:** `--csv` writes to a temporary file and names it after the commit, and also refuses the database and the
  SQL file it was given, under any name; the saver "neither replaces the original nor touches its companion files"; a
  listed file of his travels wherever it lies, under `archived\` too; the ending `.build_report.txt` directly in `DB`
  is the build's, whoever made the file.
- **Its stage 4 notes** are in A 12 and B 13.
- **Its "reverse combination" under P6** (a path that was his, taken as the project's while his selection had failed)
  cannot now arise: there is no failed selection in a release, and one owner for each path is the rule.
- **One correction to a committed paper of Claude's, which is a record and is not edited:** in
  `exchange/Claude_R052_Stage_3_Response_To_Focused_Check_20261223.md`, section 9, "tested Claude's rule" is to be
  read as "traced it in the code".

## 5. What his directions set aside

- **Entry 1398's last line** ("the project's own files keep their rule (B7): a file found at a project name that the
  record does not name stops the install"): set aside by direction 1.
- **The reviewer's finding 2 of `6f7f44dd`, in two of its parts:** "keep the two sets disjoint at destination" and "do
  not silently transfer ownership" become: his file replaces the project's, openly, named in the plan and recorded
  (directions 1 and 3); and "keep the main release independent" of a list at fault becomes: no release (direction 2).
  **These are his to decide.** The reviewer is asked whether the amended text has a hole, not whether the earlier
  rules should stay.
- **P6,** and the all-or-nothing treatment of his set in an install and in a copy, which was the two AIs' and never
  his.

## 6. The eight points for him at ratification, each with an example

The reviewer's plain versions, less P6, with P2's brought up to date. The examples are invented.

- **N1** (yes). New reporting software adds a column the database cannot store: that build stops. One damaged old CSV
  lacks a heading: that file alone is skipped.
- **N2** (yes). Excel blocked a workbook's update, so that draw is pending: even plausible CSVs are withheld. Close
  it, run the reports with CSV on, and build again.
- **N3** ((a), accept). A reporting change alters a Z and leaves the counts as they were. With CSV off, a run that
  ends part way leaves all three old CSVs of an earlier draw. CSV switched on again makes them look current. If
  suspected: complete `Run_Reports.bat ALL` with CSV on, then build again.
- **P1** (yes). Tonight's stamped copy through 1590 is "the latest", ahead of this morning's build through 1596. A
  tidy-up script deletes from 1590. For a change that must be repeatable, name the file.
- **P2** (yes). His script in PROD's backup goes to QA with a copy of software, edits and all. If he had deleted
  another of his files in PROD, the rest still go, and a boxed message names the one that could not.
- **P3** (yes). The project's list is sound and a changed loader awaits approval: his new query still ships. It may
  need the newer loader.
- **P4** (yes). The file on disk changes while he works in memory: the work is saved at once to a new stamped file,
  and both names are printed.
- **P5** (yes). Git ignores the database and its build report; `DB_my_draft_notes.txt` stays eligible.

## 7. What was executed, and what was not

- **Nothing new was executed for v0.6.** The amended rules are rules of the installer design, which has not been run
  in any version; section 13 of paper B has their tests for stage 4.
- **Read for it:** `installer/receiver.carry_out` (files copied and verified, the record written last, so a stopped
  install leaves files that no record names); `installer/copying.copy_from_staged` (a backup whose main software does
  not match its record is refused as a source); `reporting/report_job.RankingPlan` (a kind of report is made again
  when any of its files is missing).

## 8. For the reviewer: where to read, and what to test

**Paper B:** the head; section 1 (two bullets); section 2 (the five points; two bullets under "what his leans mean");
3.1 (one sentence); 3.2 (one table row; the block on a list at fault); section 4 (`--csv`; the CSV sentences of "all
or nothing"; one sentence of `--save`); 6.3; 6.4; 6.5 (two phrases); section 7 (two bullets); section 9 (the checks in
the staged backup; the message; what "clone" does not reach); 10.2 (one bullet); 13 to 16.

**Paper A (wording only):** the head; N3; 7.2A ("current"; the format switched off; the limit; check 7); 7.3's
example; 11 to 14.

**Asked:**

1. With "replaces whatever is at that path" and "one owner for each path", is there any sequence in which a file that
   no list names is written or removed, or a path ends in both sections or in neither while the file is installed?
2. With a list at fault refusing the release, is there a state of DEV that he cannot get out of by mending a line?
3. After a copy that skipped a file, is the target's record consistent with its disk?
4. Is anything lost or narrowed between v0.5 and v0.6 that is not in A 13 or B 15?

## 9. How the process went (Claude's note)

The reviewer's PASS was for a design with three different rules for a file that arrives and four ways of holding his
files back. Two questions from the owner, asked because a table of Claude's was ambiguous, replaced them with one rule
and one message. He had said most of it a day earlier, for his own files; both AIs kept a stop for the project's files
that he had not asked for. Writing a rule out as a table of cases for the person it protects is a cheap test of
whether he wants it.

END.
