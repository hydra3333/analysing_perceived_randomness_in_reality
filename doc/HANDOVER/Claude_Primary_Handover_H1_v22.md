# H-1 v22 - the Claude web chat's handover (short form)

Version v22, 29 November 2026, afternoon. Written by the Claude web chat (primary designer and coder) at the
owner's word ("go handover, i ratify it in advance after you ensure related docs are also up to date eg decisions,
continuity etc etc.", decision log entry 444), for the next Claude chat, which may have to take over at any time
(this chat is long) and would then write slice S4 of the reporting work. It replaces H-1 v21r1 (RAT-78), written
before slices S2 and S3 were written and passed and before RAT-80 added the numbers worksheets to slice S4.
**Status: RATIFIED by the owner in advance, RAT-81 (decision log entry 444).**

## 0. What this is, and what to read

This is the short handover of the simple scheme. **The decision log is the full record; this document is an index
to it, not a substitute.** H-1 v18 and every earlier handover stay in Git as history; read them only to answer a
question about the past. H-1 v21r1 differs from this one in sections 0, 4, 5, 6, 7, 8 and 9.

Read, in this order, and check what you read against the repository:

1. This document.
2. **The operations manual,** `a_p_r_i_r_DEV/OPERATIONS_MANUAL.md` (edition 2, RAT-71): how the system is run, what
   every command and message means, and (Appendices C and D) every method and research lead. It is the quickest
   way to understand the system as it now stands.
3. **The design in force:** `exchange/Claude_The_Simple_Scheme_v0_2_20261126.md`
   (SHA-256 `15f52cabb54068860f439cb69a8480067a8e688b3c85107988743ecba38a1a77`; agreed by the owner, entry 344).
   Its work order was replaced by the owner's of entry 365, now done to its end (section 6).
4. **The owner's reframing**, which is why the scheme exists:
   `exchange/Claude_Comment_On_The_Owners_Reframing_Back_To_The_Research_v0_1_20261126.md` (it carries his words).
5. **The decision log from entry 330** (`exchange/DECISIONS/DECISION_LOG.md`, the pause) to the last entry.
   Entries 434 to 444 are the work since H-1 v21r1 (section 6 lists them); read them all.
6. The top block of `exchange/CONTINUITY_NOW.md` ("For the owner: NOW"), and its sections "If a chat ends" and
   "Installed handovers". The rest of the page is mostly history.
7. **The coding standards, binding on every line of code you write:** `doc/CODING_PRACTICES_v0_1.md` (RAT-40) and
   `doc/FILE_FORM_STANDARD_v0_2.md` (RAT-49) as the scheme changed it. Section 9 says how they apply now.
8. `a_p_r_i_r_DEV/README.md`, then the code in `a_p_r_i_r_DEV/src/research/` and `a_p_r_i_r_DEV/deploy/`.
9. **The roadmap,** `doc/ROADMAP.md` (RAT-77): the agreed order of all the remaining work, stages 0 to 8. It is
   the owner's, endorsed by both AIs. You keep its Status column up to date as milestones are completed.
10. **The work in hand, stage 1 of the roadmap: the reporting part and the rankings (section 8, item 1).** Read:
    - the governing document, RAT-74,
      `doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md`
      (Part A the design, Part B amendment A1 with what becomes of every R3 section 17 measure);
    - **its supplementary addition, RAT-80,**
      `doc/Predictive_Randomness_Reporting_Numbers_Worksheets_Addition_v0_4.md`: the owner's Excel numbers
      worksheets for slice S4, with the ten readings the reviewer accepted and its clarification of reading 7;
    - the code plan the reviewer passed, `exchange/Claude_Reporting_Code_Plan_v0_2_20261128.md`, with its
      qualifications in decision log entries 426, 428 and 430;
    - **slices S1 to S3 as committed, each with its corrections and each with the reviewer's FINAL PASS:** S1
      `8da4330`, `875e6eb`; S2 `9413a82`, `a7c096b`; S3 `638f0df`, `28b0b26`. **Read each commit's message:** it
      says where each rule is in the code, which test proves it, and the readings the reviewer accepted. The code
      is `a_p_r_i_r_DEV/src/reporting/` and the five `tests/test_research_reporting_*.py`;
    - R3 v0.5 section 17 (`doc/Predictive_Randomness_Evaluation_and_Reporting_Specifications_R3_v0_5.md`), the
      source of every measure's definition; and the discussion papers
      `exchange/*_Reporting_And_Rankings_Discussion_v0_1` to `_v0_4` only if a question of why arises.
11. **The tidy, stage 3, which waits:** `exchange/Claude_Tree_Tidy_Inventory_And_Procedure_v0_1_20261128.md` and
    the reviewer's `exchange/ChatGPT_Tree_Tidy_Consolidated_Agreement_v0_1_20261128.md`, with entries 394 to 398
    (section 8, item 2).
12. `exchange/OWNER_REMINDERS.md`: the four deferred discussions, R-001 and R-002, and what you have promised.

## 1. The project and the roles

The question: do Australian Powerball and Oz Lotto results hold patterns that conventional statistics missed? The
expected outcome is a carefully measured null. It is speculative research, and the owner wants it run as research:
**the science must be right; the administration small** (his reframing of 26 November 2026, entry 330).

- **The project owner** (GitHub `hydra3333`): sole decider and authoriser. **Never write his personal name in
  anything committed.** He relays between the two AI chats.
- **The Claude web chat (you):** the primary designer and coder.
- **The ChatGPT chat:** the independent reviewer. Its handover in force is **H-2 v16**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v16_20261128.md` and its blurb beside it; RAT-79, entry 432). It
  commits its own files; never edit them unless the owner asks for that one change. It reads each slice's commit
  from GitHub and runs nothing. Open reviewer findings: none; its qualifications still to be met are listed in
  section 8, item 1.
- **Claude Code on the owner's PC:** a local runner only, under its rulebook v0.8 (RAT-66) and the permission
  settings r2. It never works in a real tree, never touches the `T:` or `G:` drives, and never runs the results
  updater, anywhere. It has not been used since TASK_T031; the tidy will need a short rulebook v0.9 (section 8).

## 2. The hard rules (binding)

- The one production results source is Lotterywest-GOV (`www.lotterywest.wa.gov.au`, HTTPS), reached only by the
  owner's approved tools. You never contact any lottery website, and you never search for lottery results.
- **Only the owner runs the results updater,** in any tree. Neither AI nor the runner ever runs it or lets it reach
  the site. Every test and tool uses invented pages, and replaces the real-browser class with one that refuses.
  It has fetched from the real site in all three trees (entries 386, 387, 399, 400, 402).
- You may read draw values, `source_data/` and `results/`. You never write there. Anything you work out in the chat
  from draw values is labelled "suggestive"; results count only from the reviewed programs. Keep draw values out of
  the decision log and the other records.
- Method-facing N-1 isolation is never weakened (a method sees only the draws before its target). Games are never
  pooled. TOP and WORST come from one ranking. The sealed Mode H records of the first system are never altered.
- **The game's draw number is the only scientific time axis** (MRD-12; R3 17.3.1). Every order, window, gap,
  endpoint, grouping and chart axis is by draw number, never by date; the two games' draws are never aligned. Clock
  times record only when something was made. On 28 November both AIs wrote "dates" for report endpoints and the
  owner caught it (entry 413): write "draw" and "draw-number endpoint".
- No program ends another process. In the frozen top level, three safety switches of the first system stay False,
  its allowlist stays empty, and its orphan marker blocks launches; nothing clears or bypasses it. **In the new
  trees the orphan-marker check is dropped** (entry 353).
- Nothing runs on the owner's PC without his go. No install, run, backup, restore, migration or deletion without his
  separate approval. Nothing ever changes his PC's date, time or time zone. A STOP is a STOP.
- **Commits.** You commit and push documents and records yourself (named paths only; fetch and look at
  `git status -sb` and `git log HEAD..origin/main` first; nothing deleted or overwritten): under `exchange/` and
  `CLAUDE_CODE_WORKING_FOLDER_TREE/` freely, into `doc/` only once ratified. **Code: you commit the living system's
  code directly into `a_p_r_i_r_DEV/` on `main`** (entry 342), named paths only; the reviewer reads the commit; the
  owner pulls. The top level (`src/`, `tests/`, `.claude/` and the rest) is frozen: never change it unless the owner
  asks for that one change. You never write under `transitory_data/` or `GAIS/`.
- A PASS or an agreed design authorises no install or run.

## 3. How the owner works

- Plain step-by-step English. Decisions as: the question, why it matters, your recommendation, the options.
- Verify, don't assert: compute hashes, counts and comparisons with a tool. Show your reasoning, alternatives and
  uncertainties; he sometimes spots something important from them.
- **At every point, say what you think he should do next** (entry 335; he asks the reviewer the same).
- End anything to be relayed with a short paste-ready block for the reviewer chat.
- Discuss his queries with him first; issue an EX message only when he asks. When he relays the reviewer's
  recommendations without words of his own, they are not yet his decision: ask him. When he relays decisions he
  made in the reviewer's chat, record them as relayed.
- **Do not over-engineer.** Tell him the simplest safe route first. Admin that does not serve the science or
  recoverability is not wanted. This is not a request for shorter reporting.
- A short "how the process went" note at milestones.
- **He prefers one governing document to several** (entry 416), and he reads each paper before he relays it.
- **The roadmap is the order of work, not an approval process** (RAT-77): each stage still needs only the go the
  work itself needs.
- **A design question for all three is settled by a ledger** (entries 412 to 414): each item one row with a status
  word (AGREED, AGREED+, PARTLY, OWNER, MEASURE); the next paper answers only the rows not agreed; an agreed row is
  not reopened without a stated reason; the file name's version number rises with each paper, whoever writes it.
- **Tell him before any run or wait longer than a few minutes** what is running and about how long; when he runs
  something long himself, tell him when to expect its end.
- **He reads output himself and spots what is odd** (the progress line of entry 387). Read the code before you
  answer such a finding. When he stops a step of yours, stop and wait for his word.
- **Model rule:** before designing a new subsystem or a major change, a statistical validity question, the root
  cause of an unexplained STOP, or a cold read of a design, say "Suggest switching to Fable (High) for this" and wait
  for his go. Tell him when a Fable task is finished. Save Fable for the hard parts; everything else runs on Opus.
- Watch the chat's length: say when a handover update is due, before the chat runs out.

## 4. How we got here (one paragraph)

The first system (the coordinator, method contracts, Mode H's sealed holdout) was replaced by a redesign ratified on
22 November 2026 (RAT-40). On 26 November 2026 the owner found that design had outgrown the research and paused
everything (entry 330); owner, reviewer and Claude agreed **the simple scheme v0.2** the same day (entry 344). On 26
and 27 November its steps 1 to 4 were built in `a_p_r_i_r_DEV/`, each read once by the reviewer and corrected; on
the evening of 27 November the runner rehearsed it on the owner's PC. **On 28 November the owner filled DEV, the
comparison with the frozen engine was repeated on his PC (SAME), he made the first real fetch, a misleading
progress line was corrected, and QA and PROD were made: all three trees give the same results. The system is in
production.** The operations manual was written and ratified the same day, and now travels with the software.
Reviewing PROD's league tables that day, the owner found his ranking decisions had never been built; the reporting
design was agreed and ratified (RAT-74), a code plan of five slices passed, and **on 28 and 29 November slices S1,
S2 and S3 were written, corrected and passed, in the repository only: no tree has run them.**

## 5. The design in force, in brief

The operations manual says how it is used; the scheme and the README say how it works. Its spine, as built:

- **Kept from specification v0.6, unchanged:** N-1; TOP and WORST from the same model for a target; games never
  pooled; the methods, readout and tie order; scoring and divisions; the league measures; the OV-1 arithmetic.
- **Principles:** what a tree does follows from the software in it, not its name; everything a tree computes can be
  made again, so nothing is sealed or chained. **A difference in what was computed never refuses**: a changed
  method or engine fingerprint, or a corrected result, means "make that again". What still refuses is what cannot
  be made again or would be wrong to use: a settings file that is invalid or not this tree's, a working folder that
  is not the tree's own, accepted results the reader cannot use, a lock already held.
- **Three trees, one shape, the role as the end of the folder name:** DEV =
  `E:\SOFTWARE-Win11\powerball\analysing_perceived_randomness_in_reality\a_p_r_i_r_DEV`; QA = `T:\a_p_r_i_r_QA`;
  PROD = `G:\a_p_r_i_r_PROD`; backups in `T:\a_p_r_i_r_backups\DEV`, `\QA` and `\PROD`. **All three exist and hold
  the same software and results.**
- **The settings file** (`ENVIRONMENT.ini`, the same form in every tree) and **the four identity rules**
  (`src/research/settings.py`). A tree's `.venv` is `<tree>\.venv`, built from a plain window with no environment
  active. DEV's settings, `.venv`, `source_data`, `results` and `records` are not in Git.
- **One lock per tree,** `records\TREE.lock` (`src/research/tree_lock.py`); `Who_Uses` and the environment scripts
  take none. A command of DEV that runs another tree's job starts it with `--under-lock <key>`.
- **Three small files beside each method,** all in Git in DEV: `I_AM_INSTALLABLE` (all 41 flags committed,
  `5498e5a`; the infrastructure's last refreshed in `16d2071`), `I_AM_RETIRED` (none yet), `IN_PLACE_SINCE` (DEV's
  40 say Powerball 1591 and Oz Lotto 1708; QA's and PROD's say 1593 and 1710, written by their first fills). None
  is copied by `Create_Tree` or `Install`.
- **Fingerprints.** The engine's covers every file under `src\` outside the method families, `src\updater` and,
  since slice S1, `src\reporting`; **any change to an engine file, a message included, makes every tree that holds
  results rebuild everything** at its next job (about 49 minutes a tree), and deletes both games' stored results
  even in a one-game job (but, since S1, never the reports folder). A method's covers its own files and the
  helpers its `VARIANT.json` names. The updater's, the reporting part's and the root files' decide only what may be
  installed; a changed reporting part makes reports again and nothing else.
- **The research job** (`Run_Research.bat`): lock; check the tree; the updater per game unless `--no-update`; delete
  what is out of date; catch up, the next draw included; both OV-1 series; one job-log line; a backup. Its progress
  line reads "processed target draw N (results on file through M)" (`8fce853`).
- **TWO STATES OF THE SOFTWARE, until the owner's pull and run (section 8):**
  - **In the three trees on the owner's PC:** the engine of `8fce853` (fingerprint `75c7e6195c53...`), which makes
    the league and every report itself.
  - **In the repository's `a_p_r_i_r_DEV` since slices S1 to S3, run nowhere yet:** all printing is in the
    reporting part, `src/reporting/`. At the end of each game's work the job writes
    `results/research/<GAME>/SCIENCE_IDENTITY.json` (`src/research/science_identity.py`) and then starts the
    reporting part, which makes the ranking reports (text and CSV, LAST), the next-draw and OV-1 print-outs and
    keeps `REPORT_INVENTORY.json`; the league is gone. `Run_Reports.bat [LAST | DRAW <n> | ALL [--workbooks]]
    [--game ...]` makes reports without a job, from stored science whose identity still matches the files.
    Engine fingerprint `7010d3cec419...` (unchanged since S1); updater `69f204cea1c2...`; reporting
    `4dbbdd1403a4...`. **The INFRA flag in Git is out of date on purpose,** so nothing can be installed from it
    by accident.
- **The two OV-1 series** are both exploratory; neither claims an error bound; 40 is a reference line. The second
  counts each method from the draw after its establishment draw in that tree: DEV from 1592 and 1709, QA and PROD
  from 1594 and 1711. The manual's section 2 has the agreed plain-English account (the reviewer's wording).
- **The updater** (`src/updater/results_updater.py`): the first system's reviewed updater with every Mode H state
  removed. Defaults: both games, this month and the five before (up to 60 with `--months-back`), Chrome.
- **Backups:** one plain ZIP at maximum compression per tree, without `.venv`, the lock and caches; after every job,
  before every replacement, and on demand. Never written over or deleted by the system.
- **DEV's commands:** `Make_Installable`, `Who_Uses`, `Create_Tree`, `Install [--show]`, `Retire`,
  `Copy_From_PROD`, `Restore`. Appendix B of the manual is the full reference.
- **The proof (scheme section 9):** `deploy/compare_with_frozen.py`; shown on the owner's PC by TASK_T031 (SAME),
  accepted by him (entry 385). The tidy will retire it with the frozen top level (section 8).

## 6. Where things stand (29 November 2026, 15:00)

- **In production, unchanged.** DEV, QA and PROD each hold 40 methods a game and results through Powerball 1593 and
  Oz Lotto 1710: Powerball 15,198 forecasts and 15,158 scores, Oz Lotto 6,678 and 6,638, in every tree. **The
  routine: `Run_Research.bat` in PROD after each draw**; the first is after Tuesday's Oz Lotto draw. One transient
  fetch failure so far (QA's first job, entries 399 and 400); if it recurs, investigate first.
- **THE OWNER MUST NOT RUN `a_p_r_i_r_DEV` YET.** The repository holds slices S1 to S3, whose engine differs from
  the trees': a job in DEV would make everything again (about 49 minutes). His run comes once, after all five
  slices have passed review (section 8). PROD's routine is not affected: PROD is not a Git clone.
  **He pulled by accident on 29 November (entry 437) and ran nothing:** DEV's software on his PC is therefore
  somewhere between S2 and S3; its settings, environment, results and accepted results were not touched. The
  reviewer and Claude agree no corrective action is needed; his pull after S5 brings the rest. **Nothing is to be
  started in DEV until then.**
- **The reporting work (roadmap stage 1): S1, S2 and S3 of five have the reviewer's FINAL PASS** (entries 431, 439
  and 443). **Next: slice S4, on the owner's explicit go** (Opus is enough): the workbook, with RAT-80's numbers
  worksheets. Then S5 (the manual's section 2, the READMEs), then the proof tool, then the owner's steps.
- **RAT-80 (entry 438):** the owner's Excel numbers worksheets, one a game in the workbook: for each method and
  readout the actual numbers of draw T, the stored forecast for T, the stored division, and the stored forecast
  for T+1, with match highlighting. Presentation only. Its T+1 currency rule is already in S3's inventory.
- **The owner's two additions to S3, both built and passed:** `REPORT_SETTINGS.example.ini` explains every setting
  in plain English above it (his requirement of 29 November); `rank_<GAME>_csv_columns.txt` explains every column
  of the CSV, one file a game (the reviewer's S3-C02; kept by the owner, entry 442).
- **The tests:** 442 in `a_p_r_i_r_DEV` (298 at H-1 v21r1; S2 added 88, S3 56), all passing in the cloud in about
  three minutes; pyflakes clean; the file-form check finds no fault in 287 tracked files. Planted faults caught, one
  at a time: S2 55 of 55; S3 32 of 32 and 15 of 15 for its corrections.
- **Measured in the cloud on invented Powerball tracks (80 tracks, 449 draws); the owner's MEASURE in DEV is the
  real figure:** one endpoint about 25 seconds, nearly all of it the exact laws; every endpoint about 90 seconds
  and **about 451 MB of report text for one game**. The owner accepts several minutes of reporting computation; the
  reviewer defers optimisation and storage decisions to MEASURE (entries 439 and 441).
- **XlsxWriter** is in the trees' dependency script and installed in all three trees by the owner (`d16fa7b`,
  entry 413); nothing of the reporting part uses it until S4.
- **The owner's review of the results is unfinished** and is stage 1.5 of the roadmap: he will review the new
  reports and workbook once they are installed.
- **The manual is out of date in its section 2** (it describes the league; and its Oz Lotto chance figure "49/45 =
  1.089" is wrong: 49/47 = 1.043). It is rewritten in slice S5, with the tree's `README.md`.
- **Handovers in force:** this one (RAT-81); H-2 v16 (RAT-79), which is the reviewer's own to refresh: it was
  written before S2, S3 and RAT-80.
- **Authorised on the owner's PC:** nothing beyond what he runs himself.

| Entry | What |
|---|---|
| 433 | RAT-78: H-1 v21r1 installed |
| 434 | this chat's takeover accepted; the owner's GO for S2 (on Fable) |
| 435 | slice S2 committed (`9413a82`): the exact laws and tails, the registry of measures and sorts, the track table |
| 436 | the reviewer's S2-C01 to S2-C04 (reproducibility; true ties; too little history; the numerical limit); the corrections (`a7c096b`) |
| 437 | the owner's Excel numbers worksheets proposed for S4; his accidental pull |
| 438 | RAT-80: the numbers worksheets, v0.4, with the reviewer's clarification of reading 7 |
| 439 | the reviewer's FINAL PASS for S2; the owner's GO for S3 |
| 440 | slice S3 committed (`638f0df`): ranking reports in text and CSV, `REPORT_SETTINGS.ini`, LAST, DRAW n, ALL, the inventory |
| 441 | the reviewer's S3-C01 to S3-C04 (very small tails; CSV completeness; settings; diagnostics); the corrections (`28b0b26`) |
| 442 | the owner keeps the CSV's companion text |
| 443 | the reviewer's FINAL PASS for S3 |
| 444 | RAT-81: this handover, ratified in advance; the records brought up to date |

## 7. Where everything is

| What | Where |
|---|---|
| The living system (DEV tree) | `a_p_r_i_r_DEV/` (`src/research/` engine; `src/updater/`; `src/methods/` 40 methods in 12 families; `deploy/`; `tests/`; the launchers and `OPERATIONS_MANUAL.md` at its root) |
| The operations manual | `a_p_r_i_r_DEV/OPERATIONS_MANUAL.md` (the master, edition 2); a pointer in `doc/OPERATIONS_MANUAL.md`; its candidates and reviews in `exchange/` |
| The comparison tools | `a_p_r_i_r_DEV/deploy/compare_with_frozen.py`, `compare_updater_with_frozen.py` (to be retired at the tidy) |
| The file-form checker | `a_p_r_i_r_DEV/deploy/file_form.py`: `faults_of_files(root, relative_paths)` |
| The frozen reference | the top level: `src/`, `tests/`, `Run_Research.bat`, the updater `src/results_master_v0_2.py` |
| The runner | `CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md` (v0.8), `.claude/settings.json` (r2), `inbox/` (last T031), `outbox/` |
| Decisions | `exchange/DECISIONS/DECISION_LOG.md` (LF; appended as bytes) |
| The continuity page | `exchange/CONTINUITY_NOW.md` (LF; its top block and its two handover sections are current) |
| Standing reminders | `exchange/OWNER_REMINDERS.md` (CRLF) |
| Handovers | in force in `doc/HANDOVER/`; Claude's candidates in `exchange/HANDOVER_2026_11_28/` |
| The tidy | `exchange/Claude_Tree_Tidy_Inventory_And_Procedure_v0_1_20261128.md`; `exchange/ChatGPT_Tree_Tidy_Consolidated_Agreement_v0_1_20261128.md` |
| The reporting and rankings work | the governing document `doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md` (RAT-74); its candidates v0.3 to v0.5 in `exchange/`; its two sources `exchange/Claude_Reporting_Part_And_Rankings_Proposal_v0_2_20261128.md` and `exchange/Claude_Specification_Amendment_A1_Reporting_CANDIDATE_v0_1_20261128.md`; the discussion `exchange/*_Reporting_And_Rankings_Discussion_v0_1` to `_v0_4`; the first proposal `exchange/Claude_Reporting_Part_And_Rankings_Proposal_v0_1_20261128.md` |
| The numbers worksheets (RAT-80), for S4 | `doc/Predictive_Randomness_Reporting_Numbers_Worksheets_Addition_v0_4.md`; the owner's v0.2 with Claude's readings as first agreed, `exchange/Claude_Reporting_Numbers_Worksheets_Addition_v0_3_20261129.md` |
| The roadmap | `doc/ROADMAP.md` (RAT-77); you keep its Status column |
| The reporting code plan | `exchange/Claude_Reporting_Code_Plan_v0_2_20261128.md` (v0.1 beside it); the reviewer's qualifications in entries 426, 428, 430 |
| The reporting part as built so far (S1 to S3) | `a_p_r_i_r_DEV/src/reporting/`: `report_job.py` (a run for one game; `Run_Reports.bat`'s command line), `report_inputs.py` (read-only loading and checks), `report_settings.py`, `inventory.py`, `ranking_reports.py` (text, CSV, the CSV's companion text, the shared column definitions), `fair_laws.py`, `measures.py`, `track_table.py`, `printouts.py` (next-draw and OV-1 print-outs, the writer, `made_times.csv`); `src/research/science_identity.py`; `Run_Reports.bat`; `REPORT_SETTINGS.example.ini` (a root file; made by `report_settings.example_text()`, and a test holds them together) |
| The reporting tests | `tests/test_research_reporting_laws.py` (40), `_measures.py` (48), `_reports.py` (28), `_job.py` (44); S4 adds `_workbook.py` |
| The MR1 prototype (history; S2 was checked against it) | `exchange/Claude_MR1_Bracket_Prototype_v0_1_20261128.py` |
| The exact fair-draw chances | `a_p_r_i_r_DEV/src/evaluation/divisions.py` (an engine file; read it, do not change it) |
| The owner's ranking decisions | R3 v0.5 section 17 in `doc/Predictive_Randomness_Evaluation_and_Reporting_Specifications_R3_v0_5.md`; the one past implementation, the frozen `src/evaluation/Method_Rankings_Report.py` |
| Science kept | `doc/Predictive_Randomness_System_Specification_v0_6.md` (its science sections); R1, R2, R3 and the method designs in `doc/` |
| Coding standards (binding) | `doc/CODING_PRACTICES_v0_1.md`; `doc/FILE_FORM_STANDARD_v0_2.md` as the scheme changed it |

**Running the tests** (in `a_p_r_i_r_DEV`): `PYTHONPATH=src:src/methods:tests python -B -m unittest discover -s
tests -p "test_research_*.py"` (on Windows `set PYTHONPATH=src;src\methods;tests`). About three minutes in the
cloud (442 tests); all on invented draws; no test lets the real updater run. Tell the owner before you run it.

**The cloud workspace does not carry over between chats.** Clone `main`; use Python 3.15 with the packages of
`requirements.txt`, pyflakes and `XlsxWriter` (this chat used Python 3.15.0b4 in a virtual environment, NumPy
2.5.5, SciPy 1.18.1, pandas 3.1.1, XlsxWriter 3.3.4). Give the test command a timeout well above three minutes, or
run it in the background and wait for it.
The top-level `source_data` holds the results the first system accepted (through 1591 and
1708); the trees' newer results are on the owner's PC only. To repeat the frozen comparison, H-1 v18 section 7
gives the recipe; after the tidy it will no longer exist.

**The updater file** was made by scripted exact removals from the frozen updater; edit
`src/updater/results_updater.py` directly, and keep `compare_updater_with_frozen.py`'s declared lists up to date
while that tool exists.

**What the rehearsal taught, for the next task file** (if the runner is used again): a backslash before `*` breaks a
permission rule, and `:*` at a rule's end means "a space, then anything", so use forms like `*T:*a_p_r_i_r*`; the
guard refuses any shell command whose text holds the updater's file name; the runner's shell may have a virtual
environment active (start environment scripts inside `( unset VIRTUAL_ENV; ... )`); a test fixture that appends in
text mode writes CRLF on Windows, so write bytes.

## 8. What comes next

**The order of all remaining work is `doc/ROADMAP.md` (RAT-77):** 1 reporting (in hand); 1.5 the owner's review of
reporting; 2 backups; 3 the tidy; 4 backups; 5 the methods template; 6 future methods' priorities and working
arrangements; 7 the research; 8 performance engineering, deferred.

**1. The reporting part and the rankings (roadmap stage 1; the owner, entry 410).** Reviewing PROD's league tables
on 28 November the owner found that his ranking decisions of 26 October (MRD-01 to MRD-24; R3 v0.5 section 17) were
never built in the living system: the league is ordered by the TOP ticket's main-barrel hits alone. The three of us
agreed a design the same day, by a ledger of positions; it is ratified.

- **The governing document, RAT-74:**
  `doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md`.
  Part A is the design, Part B the amendment of specification v0.6 section 9 and of the simple scheme. The
  decisions most easily forgotten: draw numbers are the only time axis; each method's TOP and WORST ticket is a
  track of its own and all tracks are ranked together, both ends read; every measure is always computed and the
  settings switch only sort files and formats; yardsticks are reference lines, never error bounds; the first
  migration makes LAST only, the owner measures in DEV and then runs ALL once in each tree, and the end state is
  reports for every scored draw kept current; a report is stale only when something it shows would now differ,
  read by its own draw endpoint; the engine never deletes the reports folder.
- **The code plan, passed by the reviewer:** `exchange/Claude_Reporting_Code_Plan_v0_2_20261128.md`.
  Five slices, one commit each for the reviewer's reading; only S1 touches the engine; **the owner pulls and runs
  in DEV only after all five have passed: one rebuild a tree.**

| Slice | What | State |
|---|---|---|
| S1 | The move: all printing out of the engine with the same bytes; `SCIENCE_IDENTITY.json`; `Run_Reports.bat`; deploy carries the reporting part | DONE: `8da4330`, `875e6eb`; the reviewer's FINAL PASS (entry 431) |
| S2 | The exact laws and tails, the registry of measures and sorts, the track table through a draw; a library with tests | DONE: `9413a82`, `a7c096b`; the reviewer's FINAL PASS (entry 439) |
| S3 | The ranking reports in text and CSV replace the league; introductions, legends, yardsticks; `REPORT_SETTINGS.ini`; LAST, DRAW n, ALL; the inventory, staleness, failures; timings printed; the CSV's companion text | DONE: `638f0df`, `28b0b26`; the reviewer's FINAL PASS (entry 443) |
| S4 | The workbook (Rankings, Legends, Fair reference, and RAT-80's numbers worksheet); workbook currency; the file Excel holds open | NEXT, on the owner's explicit go (Opus) |
| S5 | The manual's section 2 rewritten (the Oz Lotto figure corrected); the READMEs | |

- **What S2 and S3 settled, that S4 and later work must keep** (each is in the commit messages and tests):
  - **The same request gives the same answer to the last bit,** asked alone, with the latest draws or with every
    draw (S2-C01): the MR1 tails are worked directly in `fair_laws.RarityTails`; no figure depends on what else
    was asked.
  - **A shared rank only for a true tie,** decided on exact figures (fractional win rates; exact signed squares
    for MR17.EQ's E), never by a tolerance and never on a rounded display value; distinct tracks with equal keys
    stand in list order; a bracket with neither end finite has no rank (S2-C02).
  - **"Too little history" answered inside the declared grid is missing and sets "selection unverified"**
    (S2-C03). The living methods answer it only below their declared minimum, so real reports should not show it.
  - **A tail below 1e-290 is a bound:** kept as 1e-290 and one part in a million more, shown in text as
    "<1e-290", held in the CSV as the kept bound with its logarithm; its signed Z is ">= +x" for an extreme excess
    and "<= -x" for an extreme deficit (S2-C04, S3-C01).
  - **The reviewer's seven accepted readings of S3** (the message of `638f0df`): a refused game is said and writes
    nothing; LAST always makes the latest scored draw; DRAW n asks for that draw's workbook; any earlier byte of
    the accepted results changed makes everything stale; the OV-1 series are not in the ranking inventory; the
    workbook's bookkeeping is kept for S4; two updater tests run with the ranking formats off.
  - **An accepted limit (entry 443):** inside a research job the run's informational notes (a format off; why
    reports were stale) are not printed, because the engine's one call passes no way to say them. Failures are
    said in both paths. **Do not change the engine for this.**
  - **Extreme invented histories are slow, and that is test overhead:** on the updater's invented pages a toy
    method wins Division 1 sixteen times in 227 draws; the exact MR1 walk of about 1,200 bits takes five minutes.
    Those two tests run with the ranking formats off. No accuracy was reduced; a real track so extreme would be
    slow but correct. Optimisation waits for MEASURE.
- **Slice S4, what the next chat needs to know.** New: `src/reporting/workbook.py` and
  `tests/test_research_reporting_workbook.py`. Changed: `report_job.py`, `printouts.py` (the README's words). No
  engine file; the engine's fingerprint must stay `7010d3cec419...`. Read A8.3 and A10 of RAT-74, the code plan's
  section 7, all of RAT-80, and the reviewer's list for S4 in entry 443.
  - **Sheets:** Rankings (the same rows and columns as the CSV, as an Excel table: numbers as numbers, headings and
    identity columns frozen, filters on); Legends (every column, measure, sort, tag and rule, with worked
    examples, and the warning never to average sigmas, ranks or chances); Fair reference (the game's rules and
    division odds, luck's expectations, what the tails and Z mean, the yardsticks with their scopes); and the
    game's numbers worksheet (RAT-80). **No formula recomputes a figure.**
  - **One set of definitions for the CSV and the workbook** (the reviewer's words: "common CSV/Excel table
    definitions and Legends"). `ranking_reports.fixed_columns`, `TAIL_PARTS`, `RANK_PARTS` and `csv_header` already
    make the CSV's header and its companion text. `csv_report` still builds each row's cells as text; for S4 make
    the row's values once, typed, and let the CSV and the Rankings sheet each write them, so the two cannot differ.
  - **The numbers worksheet (RAT-80 section 10):** the actual numbers come from the accepted results file as it
    holds them (`records.results.raw`: `Drawn_1` to `Drawn_7`, then `Powerball` or `Supp_1` to `Supp_3`), never
    from `scoring.read_outcome`, which sorts and drops the supplementaries; forecasts from
    `state.targets[draw].sets[barrel]['top' or 'worst']` in stored order; the division from
    `state.score_contents[draw]['divisions']`; "before" or "after" from `facts.result_on_file`; highlighting as
    fixed cell formats, never conditional formatting; no date; rows are the Rankings tracks and any method whose
    first target is T+1.
  - **Which workbooks:** one for the latest scored draw of each game and one for every draw in the inventory's
    `workbooks_asked` (DRAW n; ALL --workbooks); the earlier latest draw's workbook is removed unless asked for.
    Staleness is already answered: `Staleness.is_stale(inventory.WORKBOOKS, draw)`, with RAT-80's T+1 limit.
    `report_job.expected_files` and `RankingPlan` gain the workbook kind; `format_notes` has one line that says
    workbooks are not made yet, to be completed.
  - **A workbook Excel holds open** can be neither replaced nor removed: it stays, `made_times.csv` lists it NOT
    CURRENT with the reason (`ReportWriter.tidy_times(not_current={name: why})` is ready for it), the run names
    it and ends incomplete, the other reports of that draw are still made, and the next run puts it right. If
    XlsxWriter is not in the tree's Python while `workbook = on`: one plain line, and the run ends incomplete.
  - **Tests:** XlsxWriter only writes; read the sheets back with `zipfile` and the XML, never assuming Excel; test
    cell contents and types, not container bytes (give the workbook a fixed creation time so that contents repeat);
    every item of RAT-80 section 8 and its reading 10 (with the worksheet added, the text reports, the CSV and the
    Rankings sheet are unchanged); A15's workbook cases.
  - **One thing found while writing this handover, to put to the reviewer with S4:** in the CSV a chance column
    holds `exp(logarithm)`, which is `0.0` for an exact tail smaller than a float can hold (below about 1e-308;
    only a binomial tail can be, and only for an extreme invented history). The logarithm beside it is right and
    the text reports are right. A3 says an undefined value is never shown as nought: when the row's values are
    made once for both formats, write such a chance as undefined ("-") and say so in its definition.
- **Acceptance requirements carried forward:**
  - **S4:** NOT CURRENT handling for a workbook that cannot be written or is held open; the workbook-specific
    words of `format_notes`; RAT-80 in full; the Legends from the shared definitions.
  - **S5:** the manual's section 2 rewritten for the ranking reports, the settings file, `Run_Reports.bat`, the
    CSV's companion text and the workbook with its numbers worksheet (RAT-80 section 9); the Oz Lotto figure
    corrected; the tree's `README.md`, which still speaks of the league.
  - **Before the owner's proof:** the read-only tool `deploy/compare_science_with_backup.py` (the reviewer
    supports it; it reports missing, unexpected and changed records apart; exit 0, 1 or 2).
- **After the five slices, the owner's steps, each on his separate go. EVERYTHING IN DEV FIRST** (entry 428; the
  roadmap's stage 1; the plan's "In short"):
  1. In DEV: `Backup.bat`; pull; `Make_Installable.bat INFRA`; `Run_Research.bat --no-update` (everything is made
     again once; the reports migrate to LAST).
  2. In DEV: the proof tool against that backup. Any difference is a STOP.
  3. In DEV: **the MEASURE item** (three timings: LAST, ALL, ALL with workbooks), and your recommendation on ALL.
  4. **Only then QA and PROD:** route A (DEV, QA, PROD) or B (DEV, PROD, then `Copy_From_PROD.bat both QA`).
  5. His ALL in QA and PROD, as the measurements allow; the manual and the handovers.

  The plan's section 9 lists steps 3 and 4 the other way round; the order here is the one that binds (the
  reviewer's correction, entry 432). The plan, already passed, is not rewritten for it.
- **Owed after phase 1, immediately (the roadmap; `exchange/OWNER_REMINDERS.md`):** phase 2 (MR16 and MR5 first;
  then MR10, MR10.BOTTOM, MR11; the workbook's draw-detail sheet, "observations worth inspecting" and charts) and
  phase 3 (MR2, MR3, MR8, MR9, MR12, MR13, MR15; MR6 and MR14 for methods with their own probabilities). Both
  change the reporting part alone. The in-sample mode and the other uses of N1 stay in R3, not scheduled.
- **Known and accepted:** `GameRecords.cutoff` is always None under the simple scheme; do not revive it. A rebuild
  marks every earlier forecast as made after its result (kept for a later discussion, before the engine is next
  changed after stage 1).

**2. The one tree tidy (the scheme's step 7): agreed, and waiting for the reporting work.** Agreed in principle by
the reviewer and the owner (entries 394 to 398; the reviewer's consolidated agreement v0.1 with its corrections C01
to C04):

- **No Git history is rewritten.** Retain every commit.
- **Claude writes the revised candidate and the exact list (P1)** against the tree as it is, then the reviewer reads
  both and the owner ratifies (a later RAT). What the revision must take in:
  - C01 to C04 of the agreement (local OV-1 cohorts; the two VS Code paths in `.vscode/settings.json` changed to
    DEV's `.venv`; full-path untracked deletion only, with rollback; the owner's no-update check after his pull).
  - **The `exchange/` rule** (Claude's of entry 396, the reviewer's concurrence of 398): keep every EX message and
    every written file (`.md`, `.txt`, `.json`); remove only the code and data copies (`.py`, `.diff`, `.zip`,
    `.bat`, `.ini`, `.cmd`) in the EX folders and `CLAUDE_WEB_TOOLS/`, **except where a code file or attachment
    embodies a unique scientific idea**: look for these by name (method sketches, prototypes); keep when in doubt.
  - **Keep** `doc/METHOD_TEMPLATE/` (entry 398),
    `exchange/ChatGPT_to_Claude_Operations_Manual_Discussion_v0_1_20261125.md`, the manual's candidates and reviews,
    every source of the manual's Appendix D (R1, the Methods A and B proposal, `doc/GASI_thought_experiments/`), the
    first system's `results/`, the runner's whole folder, the records.
  - **Retire** the first system's software, tests, launchers, `source_data`, `transitory_data` and `.venv`; the two
    comparison tools and their 8 tests (282 to 274), the helpers the other updater tests use moved unchanged into a
    fixtures file; no `src/` file changes (so no fingerprint and no rebuild); one comment line in the updater that
    names the retired tool is left as it is.
  - **The runner's rulebook v0.9:** the runner's Python becomes real DEV's, as an interpreter only (`-I -B`, no
    `pip`); the first system's text removed. Ratified separately before the top-level `.venv` goes.
  - An annotated tag `before_tidy_<date>` pushed first; `ARCHIVE_INDEX.md` saying how to read what was removed; a
    fresh verified full-project backup first; the owner deletes untracked leftovers only from a list of full paths.
- The tidy's list names the frozen `src/evaluation/Method_Rankings_Report.py` as the one past implementation of
  R3 section 17 (entry 410). The widening of the install message "only the updater or the launchers differ" is now
  part of the reporting work.

**3. The rest of step 7:** the decision log and the continuity page converted to CRLF, and the continuity page cut
down to what is current; both handovers refreshed after the tidy.

**4. Step 8, the research.** First, together, **the four deferred discussions** (`exchange/OWNER_REMINDERS.md`):
future method priorities (entry 289; the draft is not read until then); the roles of the two AIs and a possible
reversal trial (292); minimal coding-practice improvements (299); **the method template, proven boilerplate, a
dummy method and the template's relation to the manual (398).** The agreed sequence: (a) the four discussions; (b)
the simplified template, boilerplate and dummy method, outside the living `src/`; (c) the dummy method proved with
the real engine in an isolated temporary tree on invented draws (a trivial history-dependent calculation, equal
scores for the tie rule, both games, compute/verify agreement, short history, legal outputs, TOP and WORST from one
ranking, never entering real results), kept as a permanent regression test; (d) the first new scientific method from
that boilerplate. No generator script. **The research catalogue:** R2's E_1 to E_62; provisional E_63 to E_71
(entry 405; temporary labels, R2 not amended, no order decided) with **NL-means (E_71) last** by the owner's
direction.

## 9. Working practices

- **The coding practices** (`doc/CODING_PRACTICES_v0_1.md`, RAT-40) apply to all code: a plain-English header on every
  `.py` file; constants at the top with a comment; a comment on every function saying what it does, each
  parameter, what it returns with an example, and what makes it refuse; names that say what a thing is; messages
  that say what happened, where, why and what to do; nothing swallowed; one shared piece of code per shared task;
  each test named for the rule it proves, with a planted fault. **Every code commit says "coding practices met" or
  lists the exceptions with reasons.** Under the scheme, read three items this way until the owner ratifies a
  revision: a header names the scheme's section where the part is administrative; "held or not current" becomes
  "rebuilt"; and "a variant's files can never change once installed" no longer holds. Lines of code at most 120
  characters (tests 140; a file that came from the frozen top level keeps its own long lines).
- **Proving a change:** plant each fault the change guards against and show the tests catch it. Run pyflakes, the
  file-form checker over every tracked file of `a_p_r_i_r_DEV`, and the whole suite before each code commit. Before
  a change to an engine file, say what its fingerprint change costs. A behaviour-preserving change is checked by
  equal totals and OV-1 values, and detailed results where it matters; a scientific change by its own mathematics
  and tests.
- **The file form:** every text file of the living system is CRLF and ASCII, the `.jsonl` records and the manual
  included. The frozen top level is not changed.
- **An edit of the manual** makes the INFRA flag out of date: the owner then runs `Make_Installable.bat INFRA`,
  commits the flag, and installs; each install runs the tree's ordinary job, which finds nothing to make again.
  Batch editorial edits with the next ordinary install.
- **Editing code and records by script:** make each change as an exact replacement that must match once, check
  line widths before writing, and look at the result. **Never put a writing step and the commit that depends on it
  in one command or one batch of commands:** on 28 November a record or a file stopped on a check six times while
  the commit beside it went ahead. Write; look; then commit as a separate step.
- **The decision log:** record every owner decision at once, in his words. **Write each record in a command of its
  own, with its checks (the time read from `TZ=Australia/Adelaide date`, line widths, the expected last line), and
  commit only after it has succeeded.** Four times on 28 November a record's line-length check stopped it after the
  commit beside it had already gone out; a shell's stop-on-error does not cover a command inside an `&&` chain
  followed by more lines, so give the writing command `|| exit 1` and commit in a separate step. Each entry ends
  "Next numbers: ...".
- **The continuity page:** a new bullet at the top of "For the owner: NOW" and the "Last updated" line, at each
  milestone; its "If a chat ends" and "Installed handovers" sections at each ratification of a handover. **When a
  script replaces a bullet there, have it check the order of the two places it cuts between and count the
  bullets afterwards:** on 29 November a cut made in the wrong order listed one bullet twice (entry 440's record;
  put right in `b505b2a`).
- **Planted faults, as done for S2 and S3:** a small script holds a list of (name, file, tests, old text, new
  text); for each it plants the fault, runs the tests that should catch it, says "caught" or "NOT CAUGHT", and puts
  the file's bytes back (the files are CRLF: read and write bytes). A fault that is not caught means a test passes
  for the wrong reason: strengthen the test, then plant it again. It takes ten to twenty-five minutes: tell the
  owner first.
- **The owner's model rule in practice:** S2 and its corrections were done on Fable (statistics); S3, its records
  and this handover need only Opus. Say which you recommend at each go, and say when a Fable task is finished.
- **Git:** fetch, then look at `git status -sb` and `git log HEAD..origin/main` before each commit (the reviewer and
  the owner commit too; take their commits in first). Look at `git diff --cached --stat` before committing. Never
  type a hash: compute it.
- **Documents:** every new text file CRLF and ASCII; the decision log and the continuity page are LF until the
  tidying. Lines of documents at most 120 characters.
- **Commit trailer:** the attribution lines the session gives you.
- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 445; this document is
  RAT-81; the next free is RAT-82. The decision log's last line is the authority.

## 10. Taking over

1. Add the repository (push access) and read section 0's list. Check this document's statements against the
   repository; do not take summaries on trust.
2. Give the owner your first reply: what you understand the state to be, what is and is not authorised, the next
   deliverable, and anything unclear or inconsistent. Build and commit nothing yet.
3. The owner decides whether to accept the takeover. He may ask the reviewer to put a few questions to you first.

END.
