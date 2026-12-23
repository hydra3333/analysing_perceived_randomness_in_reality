# R-052 stage 3: Claude's reconciliation of the papers v0.4 with the owner's decisions, leans and open options

The Claude web chat, 23 December 2026, 20:25. Written on Fable 5.2. **A review step, not a register:** it is done once
for v0.4 and kept as the record of that step. It goes with paper A and paper B at v0.4
(`exchange/Claude_R052_Stage_3_Model_And_Loader_Design_v0_4_20261223.md`,
`exchange/Claude_R052_Stage_3_Delivery_And_Working_Design_v0_4_20261223.md`).

**Why it was done.** Twice on 23 December the owner found something he had asked for missing from v0.3: the approval
of `DB`'s own, and the archive of earlier definitions. Neither AI's review of the other had found either. When he
asked about the first, Claude searched the record for the command's name and answered that there was no decision; his
words of the day before were in the notes. So this pass reads **his words**, in the notes and the record, one by one,
and marks each against the papers. The reviewer has done its side (`ae0a1842`, part C); this is Claude's, done
independently and then compared.

**What was read:** his objectives (a) to (g) and what he said with them; the notes' sections 0.4, 0.6, 0.8 to 0.12, 1,
3, 3A and 4; the reviewer's position v0.4, sections 1 to 13; the coverage list v0.5 and RAT-192's seven choices; the
decision log's entries 1381 to 1398; his two files of leans; the addendum.

**The five marks:** **Preserved** (in the papers as he had it). **Restored** (it had gone, or shrunk, and v0.4 puts it
back). **Superseded by his own later word** (with the entry). **Proposed departure** (the papers differ and say so,
for him to weigh). **Deferred, not rejected** (not in the first version, and said).

## 1. What this pass found

**The two he found himself, now restored:**
1. **The approval of `DB`'s own, apart from INFRA** (his words of 22 December, 16:58; the position's section 12 kept
   it open; v0.3 folded it into INFRA and did not list it). B 6.2.
2. **The archive of earlier definitions** (his words of 20 December, 21:35; the notes' sections 1 and 3; R6). B 10.1.

**Ten more that this pass found, most of them a sentence:**
3. **A check file beside the create file, each versioned** (the notes' section 3: "One file creates everything ... One
   file checks the result"). v0.3 said only "versioned SQL files". Restored: B 3.1, 10.1.
4. **"As at D": what a question through D may use** (R10 to R12; the notes' 0.6 and section 4). It had shrunk to one
   bullet about one view. Restored: A 6.
5. **Keeping an answer** (R17: the query file beside its output with the build's identity; no query log). Not said in
   either paper. Restored: A 8.
6. **The statement of purpose at the head** (his aim, in his words). Gone from both papers. Restored: A 1.
7. **M-1b, his own thought on choice 6** (a disposable CSV to look at before loading). The coverage list left it "kept
   open"; v0.3 chose M-1 and said nothing of M-1b. Now said: not built in the first version, why, and what gives him
   the same look (A 5.2). **Deferred, not rejected.**
8. **What stage 1 deferred** (the workbook-only summary lines; E_68's reports; the job log's other content; the
   ledger's operational fields). No longer listed as deferred, so readable as dropped. Restored as a list: A 5.2.
9. **An example with each table** (the position's R4 A1). Never promised. Restored as a supplied example that shows
   one row of every table and view from his own database: B 3.1.
10. **The diagrams among the delivered files** (R4 A1: "alongside the versioned definitions"). The field report was to
    be delivered and the diagrams were not. Restored: B 3.1.
11. **A graphical tool keeps its own settings** (the notes' 3A, on DB Browser and foreign keys). The warning had gone.
    Restored: B 11. **And his preference for the shell's box mode** (3A): B 4.
12. **A SHA-256 is lower-case hexadecimal, not only 64 long** (the notes' 3A). The sketch checks the length. The
    loader checks the rest, and A 4.5 says so.

**Two small ones in the test lists:** a test of choice 7 itself (A 12); the roadmap's rule that no installer code goes
out unreviewed by stage 4 (B 12).

**One thing this pass asks him to notice, because his own later word changes an earlier one:** on 22 December he
agreed in concept that the installer "never overwrites his unrelated work". Under his rule of 23 December (entry 1398)
a file he lists replaces whatever lies at that name in QA and PROD, a local file there included. That is his decision
to make and he has leant to it knowingly ("the user knows it is replaceable"); the papers keep the old protection in
full for the project's own files, and say the new rule plainly for his (B 2, 3.2, 6.4).

## 2. His objectives (a) to (g), 21 December

- **(a) Choosing the current "best" three; "only a current focus".** Preserved as the first application, not a
  condition of delivery: the supplied examples (B 3.1) and the "as at D" guidance (A 6). Both meanings of three and
  "none" stay open.
- **(b) A database handy for pre-development analysis, without parsing files.** Preserved: every number's score and
  place of every forecast; both tickets in order (A 4.2).
- **(c) Holes and inconsistencies visible so they can be rectified.** Preserved: a hole stops the build and is named
  with its remedy; `v_target_coverage` and `report_coverage` for what a built database lacks (A 6, 7.2, 7.3).
- **(d) Queryable by Python and by his own SQL.** Preserved: `DB_QUERY`, the shell, `DB_PYTHON` (B 4). The shell is
  shipped again (his lean, E3; v0.3 had left it to him).
- **(e) An up-to-date data model, diagram and brief documentation.** Preserved: generated from the SQL (A 4.1, 5.1);
  delivered (B 3.1).
- **(f) Fast queries; a cloned in-memory database.** Preserved: `--memory` and the helper; a required part of the
  trial (B 4, 12). The shell's own in-memory route is **tabled until after the trial** (his word, entry 1383):
  deferred, not rejected.
- **(g) Eventually, a loader specification mapping records and fields to files.** Preserved: every field's source in
  the dictionary; every report heading's disposition; A sections 5.2 and 7. The specification as built is a stage 4
  deliverable.
- **Mode H "not in the DB".** Preserved (C1).
- **Lifetime: "the next draw it all gets rebuilt".** Superseded by his own later word (entries 1381, 1382): each build
  a new file, never overwritten, kept as long as he likes; built at his command.

## 3. His answers and structure of 22 December (the notes, 0.4 and 0.6)

- **"As at": the present versions' history through D, surviving evidence labelled.** Preserved; restored in full (A
  6). The surviving evidence of the time is each line's own envelope (A 4.2).
- **Coverage listed as an informed choice before design.** Preserved (RAT-192).
- **R1: settings; names with each field's table acronym first; CHECK, NOT NULL, a foreign key for every reference;
  types chosen with care; one database a game.** Preserved (A 3, 4.3, 4.5). References that are real and not enforced
  are listed with the reason for each (the diagrams document, section 5).
- **R2: the shell by a launcher with its start-up file; DB Browser; Python; the route for an AI's question.**
  Preserved; the DB Browser warning restored (B 4, 11).
- **R3: examples, the first application and an "as at" question among them.** Preserved (B 3.1).
- **R4: every table and view, what one row means, and an example; NULL; the diagram kept current; the reports' column
  guides.** Preserved; the example restored (item 9).
- **R5: the loader specification; acceptance; expected keys both ways; a load report naming each finding's kind and
  stopping noisily with advice.** Preserved (A 7).
- **R6: built from nothing, from versioned files, old versions archived; a failed build never mistaken for a good
  one.** The archive restored. "One source backup ZIP" superseded by his direction (the prevailing tree). "Rebuilt at
  the next draw" superseded (entries 1381, 1382).
- **R7: speed measured on disk first; memory by measurement.** Preserved (B 12).
- **R8, R9: number-by-number comparison; each variant's identity, description, version, games, minimum and view.**
  Preserved (A 4.2).
- **R10 to R12.** Restored (A 6).
- **R13 to R15: every outcome; the reviewed figures where held, with coverage; a comparison can show its common draws,
  the draws left out and why.** Preserved; the examples now say the third (B 3.1).
- **R16, R17: the build's identity; every fact traceable.** Preserved (A 4.2, 5.2); "the source ZIP and its SHA-256"
  superseded with the ZIP.
- **C1 to C6.** Preserved. C4 ("nothing is ever written into a tree") superseded in part by his direction that the
  working area is in the tree: the facility writes only inside `DB`, and nothing flows back.

## 4. The working concept he agreed on 22 December (the notes, 0.8)

- **A self-contained `DB` folder; `cd DB` once; `DB` itself his free work area; no compulsory personal folder; an
  optional `archived` that is his.** Preserved (B 3.1).
- **Supplied files directly in `DB` carry `DB_`; `system` and `examples` use ordinary names.** Preserved; the files in
  `system` now have plain names (B 3.1).
- **"Installed" means supplied and kept up by the project's installer; everything portable.** Preserved (B 6, 11).
- **The installer manages explicitly named files; never replaces `DB` wholesale; never takes `DB_*` as proof of
  ownership.** Preserved (B 3.1, 6.4).
- **"Never overwrites his unrelated work."** Preserved for the project's files. **For a file he lists: superseded by
  his own later word** (entry 1398), as section 1 above says.
- **No administrative controls, housekeeping or registration of his analyses.** Preserved. One judgement to name:
  `DB`'s installed record gains a section for his listed files. It is the installer's record of what a release put
  there, written by the installer and never by him, and it decides no replacement. It is used for one thing, a copy of
  software from a backup (P2). If he declines P2 it is information only.
- **Claude's three reminders of that day:** a copy of software would not carry `DB` (now it does, his lean E5); Git
  must hold the supplied files and ignore everything else (superseded by his lean: everything but the databases); C7's
  test (preserved, B 13).

## 5. The roadmap (the notes, 0.9) and R-052-DMD (0.10)

- **Stage 3 as two linked papers, ratified together; a scratch experiment needs its own authority.** Preserved; none
  is proposed.
- **Stage 4's tests** (O2 to O5's questions; C7; a failed build; report-only changes; old records and backups; his
  files surviving an upgrade); **nothing checks his analyses.** Preserved (A 12, B 13).
- **Stage 5: DEV's real evidence; and the in-memory clone "on each machine"; research tables made in memory, saved,
  reopened; what a rebuild does to them; whether memory becomes routine decided after.** Preserved for DEV. **"On each
  machine" is a proposed departure, by his own lean (E7):** the i5 is measured at stage 6, installed as any PROD. What
  that forgoes is said (B 12). Two roadmap lines change, for joint agreement.
- **Stage 6: QA first, then each PROD; shown on both PCs; no unreviewed installer code.** Preserved; the last restored
  (B 12).
- **Stage 7: first investigations; "none" possible; a study that is to count is specified and reviewed as a study.**
  Preserved; outside this design.
- **R-052-DMD in full** (predominantly 3NF with each departure's authority; Crow's Foot with every key part, both
  ends' minimum and maximum, identifying or not, views apart, logical joins apart; the compact field report with its
  listed contents; generated or reconciled; scope the supplied structures only). Preserved, and completed in v0.4
  where the reviewer found gaps: one-row tables; all seventeen views with keys, sources and how rows are made; a type
  for every view field; rules across fields (A 4.1, 5.1).
- **The ranking values:** one row for each draw, method and type; a tall view; a draw's own values and the running
  result in separate tables. Preserved (A 4.2, 6).

## 6. His rule of inclusion (0.11) and his draft model (0.12)

- **Only active, unretired variants; the rest named in the validation report only; reported ranks kept with their
  gaps; a separate database a game; both OV-1 series whole.** Preserved (A 7.1, 4.4). The caution that figures over
  active variants are figures over survivors: A 6.
- **His draft model, point by point.** Preserved (A 9), with his D3 lean applied to point 5.

## 7. His words on the schema files and settings (the notes, 1, 3 and 3A)

- **"A file of table/view/constraint/etc ... to recreate the db and check it ... versioned perhaps internally and move
  the predecessors to an archive subfolder with the old version number in the filename."** Restored in full (B 10.1).
- **The version inside each file and as `user_version`; no change in place; no migration.** Preserved (A 4.5; B 10.1).
- **STRICT; foreign keys and recursive triggers on each connection; journal and synchronous off while loading only;
  optimise at the end; no WAL, no cache tuning.** Preserved, and the two loading settings shown to end with the
  loading connection (A 4.5).
- **Types.** Preserved; item 12 above.
- **The start-up file by `-init`, from a launcher beside the database.** Preserved (B 4).
- **"Where things would live":** scratch under `D:\DELETE_ME`. Superseded by his direction of 22 December (in each
  tree's `DB`).

## 8. The reviewer's position v0.4 (R1 to R19, C1 to C7, I1 to I9, F1 to F8, section 12)

- **R1 to R5, R7 to R19.** Preserved, with the restorations of section 1. R6 superseded as above.
- **C2's "raw Oz supplementary numbers remain evaluator-only".** Superseded by his decision (RAT-192, choice 4): in,
  for inspection, prize checks and exploratory research; never in forecasting. A 6 has RAT-192's words.
- **C7 and its test.** Preserved (B 3.1, 13).
- **Section 8's preservation rule and "a normal copy does not transfer personal work".** Preserved for unlisted files.
  For a file he lists, a release carries it (his lean) and a copy of software would too (**P2, a proposed
  departure**).
- **I1 to I9.** Preserved. I8 (the runner): four lines for his ratification (B 10.3).
- **F1 to F8.** Preserved. F3's four comparisons are five (the reporting part's added at stage 1). F8's "confirm
  origin, dependencies, distribution and updating before supplying the executable": B 11.
- **Section 12's open items:** whether `DB` needs its own approval (now yes, his lean); how the managed files are
  packaged (the two lists); how supplied commands find the tree (the folder above `DB`); no approval for personal
  analyses (kept).

## 9. RAT-192's seven choices

1. **The list as the coverage to design for.** Preserved (A 5.2), with one field beyond it, `fct_rerun_name`, listed
   as a difference.
2. **H1: every column of every valid, current ranking CSV, one column never imported.** Preserved; each heading's
   disposition is now listed (A 3). **Two proposed departures in how "valid" and "current" are judged: N1 and N2** (A
   2).
3. **His rule of inclusion.** Preserved.
4. **The supplementary numbers.** Preserved in his decision's words.
5. **The workbook is not read.** Preserved; the workbook-only summary lines stay deferred.
6. **The method figures by M-1, with three fair variances.** Preserved. M-1b: item 7 of section 1.
7. **A report-only failure does not stop a game's science.** Preserved; a test added.

## 10. His decisions and leans of 23 December (entries 1381 to 1398)

- **Entries 1381 to 1388** (one database a game with his research in it; a new file each build, named with
  milliseconds; the shell's memory route tabled; the 75% check; a header in every project SQL file; four SQL
  practices). Preserved (A 8; B 4, 10.1).
- **D1 to D9, F1; E1 to E9, F2, F3.** Each taken as he leant (the two tables in A 2 and B 2).
- **Unapproved `DB` software does not block a release; no approved folder; the archive.** Taken (B 6.2, 6.3, 10.1).
- **His first thought on what is installable ("all bat sql py in the DB tree").** Superseded by his own later lean
  (the addendum, point 4): explicit selection, so that experiments are not sent.
- **Two lists; his files as they stand; replaced always; left alone when taken off the list.** Taken (B 3.2).
- **Git: everything in DEV's `DB` but the databases.** Taken; **P5 proposes two more ignore lines** for the build's
  own reports.
- **Where the papers propose something other than, or beyond, a lean:** N1, N2 (A 2); P1 to P5 (B 2). Each is marked
  there with its recommendation, its reason and its alternative.

## 11. Compared with the reviewer's side (`ae0a1842`, part C)

- **Agreed, each found by both:** `DB`'s independence; the free work area; the archive and the check files; "as at D";
  evidence and kept answers; stage 5's memory work; the supplementary numbers' restored purpose; the notes' stale
  lines.
- **Found by the reviewer and not by this pass:** nothing further; its eight points are all covered above.
- **Found by this pass and not in the reviewer's list:** M-1b; the list of what stage 1 deferred; an example with each
  table; the diagrams among the delivered files; the graphical tool's settings; the lower-case check of a digest; the
  change to "never overwrites his unrelated work".
- **Where the two AIs differ, for him:** N2, P1, and a project file found in place with the release's bytes (the
  response, section 1.7).

## 12. What this pass cannot show

It shows that each of his words has a place in the papers, or a stated reason for its absence. It cannot show that the
place is right, or that nothing he said outside the record is missing. He found the two largest gaps from memory; the
reviewer's focused check and his own reading remain the test.

END.
