# H-1 v23 - the Claude web chat's handover (short form)

Version v23, 29 November 2026, evening. Written by the Claude web chat (primary designer and coder) at the owner's
word ("Refresh H-1 after the proof tool passes, before my DEV operations. ChatGPT will similarly refresh H-2.",
decision log entry 452), for the next Claude chat, which may have to take over at any time and would then guide the
owner through his DEV steps (the proof and MEASURE), then QA and PROD. It replaces H-1 v22 (RAT-81), written before
slices S4 and S5 and the proof tool were written and passed.
**Status: RATIFIED by the owner, RAT-86 (decision log entry 456): "ratify H-1 v23".**

## 0. What this is, and what to read

This is the short handover of the simple scheme. **The decision log is the full record; this document is an index
to it, not a substitute.** H-1 v18 and every earlier handover stay in Git as history; read them only to answer a
question about the past. H-1 v22 differs from this one in sections 0, 1, 4, 5, 6, 7, 8 and 9.

Read, in this order, and check what you read against the repository:

1. This document.
2. **The operations manual,** `a_p_r_i_r_DEV/OPERATIONS_MANUAL.md` (edition 3, RAT-84, with its proof section
   ratified in advance and effective on the reviewer's final pass, entries 452 and 455): how the system is run,
   what every command and message means, and (Appendices C and D) every method and research lead. **Its section 3,
   "Proving that a change moved no science", gives the owner's DEV steps in their agreed order.** On the owner's
   PC every tree still holds edition 2 until his pull and installs.
3. **The design in force:** `exchange/Claude_The_Simple_Scheme_v0_2_20261126.md`
   (SHA-256 `15f52cabb54068860f439cb69a8480067a8e688b3c85107988743ecba38a1a77`; agreed by the owner, entry 344).
   Its work order was replaced by the owner's of entry 365, now done to its end (section 6).
4. **The owner's reframing**, which is why the scheme exists:
   `exchange/Claude_Comment_On_The_Owners_Reframing_Back_To_The_Research_v0_1_20261126.md` (it carries his words).
5. **The decision log from entry 330** (`exchange/DECISIONS/DECISION_LOG.md`, the pause) to the last entry.
   Entries 445 to 455 are the work since H-1 v22 (section 6 lists them); read them all.
6. The top block of `exchange/CONTINUITY_NOW.md` ("For the owner: NOW"), and its sections "If a chat ends" and
   "Installed handovers". The rest of the page is mostly history.
7. **The coding standards, binding on every line of code you write:** `doc/CODING_PRACTICES_v0_1.md` (RAT-40) and
   `doc/FILE_FORM_STANDARD_v0_2.md` (RAT-49) as the scheme changed it. Section 9 says how they apply now.
8. `a_p_r_i_r_DEV/README.md`, then the code in `a_p_r_i_r_DEV/src/research/` and `a_p_r_i_r_DEV/deploy/`.
9. **The roadmap,** `doc/ROADMAP.md` (RAT-77): the agreed order of all the remaining work, stages 0 to 8. It is
   the owner's, endorsed by both AIs. You keep its Status column up to date as milestones are completed.
10. **The work in hand, the end of stage 1 of the roadmap: the owner's DEV steps (section 8, item 1).** Read:
    - the governing document, RAT-74,
      `doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md`
      (Part A the design, Part B amendment A1); **its A12 says what the proof must show and what to do if it does
      not;** and its supplementary addition, RAT-80,
      `doc/Predictive_Randomness_Reporting_Numbers_Worksheets_Addition_v0_4.md`;
    - the code plan the reviewer passed, `exchange/Claude_Reporting_Code_Plan_v0_2_20261128.md` (sections 8 and 9:
      the proof tool and the owner's steps; the order of entry 428 binds where the plan differs);
    - **the five slices and the proof tool as committed, each with its corrections and each with the reviewer's
      FINAL PASS:** S1 `8da4330`, `875e6eb`; S2 `9413a82`, `a7c096b`; S3 `638f0df`, `28b0b26`; S4 `b007c88`,
      `45d40c0`; S5 `d434ef9`, `e5f92a4`; the proof tool `18f8495`, `0c0f959`. **Read each commit's message:** it
      says where each rule is in the code, which test proves it, and the readings the reviewer accepted. The code
      is `a_p_r_i_r_DEV/src/reporting/` with `deploy/compare_science_with_backup.py`, and their tests;
    - R3 v0.5 section 17 (`doc/Predictive_Randomness_Evaluation_and_Reporting_Specifications_R3_v0_5.md`), the
      source of every measure's definition, only if a question of definition arises.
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
- **The ChatGPT chat:** the independent reviewer. Its handover in force is **H-2 v19**
  (`doc/HANDOVER/ChatGPT_Reviewer_Handover_H2_v19_20261129.md` and its blurb beside it; RAT-85, entry 455). It
  commits its own files; never edit them unless the owner asks for that one change. It reads each commit from
  GitHub and runs nothing. Open reviewer findings: none.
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
design was agreed and ratified (RAT-74), a code plan of five slices passed, and **on 28 and 29 November all five
slices and the read-only proof tool were written, corrected and passed, and the manual's edition 3 was ratified
(RAT-84): in the repository only. No tree has run any of it.**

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
- **TWO STATES OF THE SOFTWARE, until the owner's pull and run in DEV, and his installs (section 8):**
  - **In the three trees on the owner's PC:** the engine of `8fce853` (fingerprint `75c7e6195c53...`), which makes
    the league and every report itself.
  - **In the repository's `a_p_r_i_r_DEV` since slices S1 to S5, run nowhere yet:** all printing is in the
    reporting part, `src/reporting/`. At the end of each game's work the job writes
    `results/research/<GAME>/SCIENCE_IDENTITY.json` (`src/research/science_identity.py`) and then starts the
    reporting part (LAST), which makes the ranking reports of each newly scored draw and always the latest (one
    text file a sort switched on, the CSV, and the workbook for the latest draw and each draw asked for), the
    next-draw and OV-1 print-outs, and keeps `REPORT_INVENTORY.json`; the league is gone. `Run_Reports.bat [LAST |
    DRAW <n> | ALL [--workbooks]] [--game ...]` makes reports without a job, from stored science whose identity
    still matches the files; `REPORT_SETTINGS.ini` (from `REPORT_SETTINGS.example.ini`) chooses formats and text
    sorts, never a computation. Engine fingerprint `7010d3cec419...` (unchanged since S1); updater
    `69f204cea1c2...`; reporting `55cce5249f1d...`. **The INFRA flag in Git is out of date on purpose** (it still
    names the engine `75c7e6195c53...`), so nothing can be installed from it by accident: the owner flags INFRA
    after his pull (section 8).
- **The two OV-1 series** are both exploratory; neither claims an error bound; 40 is a reference line. The second
  counts each method from the draw after its establishment draw in that tree: DEV from 1592 and 1709, QA and PROD
  from 1594 and 1711. The manual's section 2 has the agreed plain-English account (the reviewer's wording).
- **The updater** (`src/updater/results_updater.py`): the first system's reviewed updater with every Mode H state
  removed. Defaults: both games, this month and the five before (up to 60 with `--months-back`), Chrome.
- **Backups:** one plain ZIP at maximum compression per tree, without `.venv`, the lock and caches; after every job,
  before every replacement, and on demand. Never written over or deleted by the system.
- **DEV's commands:** `Make_Installable`, `Who_Uses`, `Create_Tree`, `Install [--show]`, `Retire`,
  `Copy_From_PROD`, `Restore`. Appendix B of the manual is the full reference.
- **The proof with the frozen engine (scheme section 9):** `deploy/compare_with_frozen.py`; shown on the owner's
  PC by TASK_T031 (SAME), accepted by him (entry 385). The tidy will retire it with the frozen top level.
- **The proof that a rebuild moved no science (permanent; DEV only; read-only):**
  `deploy/compare_science_with_backup.py <backup>`, run with DEV's own Python (`-I -B`). It compares DEV with one
  of DEV's backups: the methods (the roster, and each one's `IN_PLACE_SINCE` and `I_AM_RETIRED`, byte for byte),
  and for each game every forecast list, score list and both OV-1 series, header and line by line, every value
  by type as well as value. It names each thing missing, unexpected or changed; exit 0 SAME, 1 DIFFERENT, 2 not
  compared. **Five allowed differences, each one-directional and named in its table `ALLOWED_DIFFERENCES`:**
  TIME, COMPUTED_IN (to this tree only), RESULTS_FILE (from a version the ledger records to the version now),
  MADE_LATER (false to true, for a draw now on file), AUDIT_SPLIT (whole counts, same total, forward and home).
  It prints the Python and package versions the last job recorded in the backup and the tree (A12's record; no
  part of the result). It refuses unless the accepted results are the same file in both (so the rebuild runs
  with `--no-update`), while the lock exists, and for a list whose lines do not ascend by draw.

## 6. Where things stand (29 November 2026, evening)

- **In production, unchanged.** DEV, QA and PROD each hold 40 methods a game and results through Powerball 1593 and
  Oz Lotto 1710: Powerball 15,198 forecasts and 15,158 scores, Oz Lotto 6,678 and 6,638, in every tree. **The
  routine: `Run_Research.bat` in PROD after each draw**; the first is after Tuesday's Oz Lotto draw. One transient
  fetch failure so far (QA's first job, entries 399 and 400); if it recurs, investigate first. PROD's routine is not
  affected by the reporting work until it is installed there: PROD is not a Git clone.
- **The reporting work (roadmap stage 1): all five slices and the proof tool have the reviewer's FINAL PASS**
  (entries 431, 439, 443, 448, 451 and 455). The manual's edition 3 is ratified (RAT-84), its proof section too
  (entry 455). **No tree has run any of it.**
- **THE DEV HOLD STAYS until the owner gives his separate go** for his DEV steps (entry 452). Do not ask him for it
  as though it were due; say what is next and let him choose when.
- **His accidental pull of 29 November (entry 437):** he ran nothing; DEV's software on his PC is somewhere between
  S2 and S3, its results those of 28 November. His backup before the next pull holds them; the reviewer and Claude
  agree no corrective action is needed, and the manual's section 3 step 1 says so.
- **Measured in the cloud on invented Powerball tracks (80 tracks, 449 draws); the owner's MEASURE in DEV is the
  real figure:** one endpoint about 25 seconds, nearly all of it the exact laws; every endpoint about 90 seconds
  and **about 451 MB of report text for one game**; one workbook 0.3 seconds and 0.25 MB. The manual says "Times on
  this PC: not yet measured" in section 2: fill it in from his MEASURE.
- **The tests:** 526 in `a_p_r_i_r_DEV`, all passing in the cloud in about four minutes; pyflakes clean; the
  file-form check finds no fault in 292 tracked files. Planted faults caught, one at a time: S4 and its corrections
  7 of 7; the proof tool 40 of 40.
- **XlsxWriter** is in the trees' dependency script and installed in all three trees by the owner (`d16fa7b`).
- **The owner's review of the results is unfinished** and is stage 1.5 of the roadmap: he reviews the new reports
  and workbooks once they are installed.
- **Handovers in force:** this one (RAT-86); H-2 v19 (RAT-85), the reviewer's own.
- **Authorised on the owner's PC:** nothing beyond what he runs himself.

| Entry | What |
|---|---|
| 445 | the owner's GO for S4; RAT-82: H-2 v17 |
| 446 | slice S4 committed (`b007c88`): the workbook (Rankings, Legends, Fair reference, the numbers worksheet) |
| 447 | the reviewer's S4-C01 to S4-C03 (precision and sorting words; the game's rules; an ordinary write failure); the corrections (`45d40c0`) |
| 448 | S4 FINAL PASS; RAT-83: H-2 v18; the owner's GO for S5 |
| 449 | slice S5 committed (`d434ef9`): the manual's edition 3 (section 2 rewritten; Oz Lotto 49/47), the READMEs |
| 450 | the reviewer's S5-C01 to S5-C04 (what "exact" means; provenance; the numbers worksheet; operational words); the corrections (`e5f92a4`) |
| 451 | S5 FINAL PASS: all five slices passed |
| 452 | RAT-84: the manual's edition 3, its proof section ratified in advance; the owner's GO for the proof tool |
| 453 | the proof tool committed (`18f8495`) |
| 454 | the reviewer's PROOF-C01 to PROOF-C04 (the methods' establishment and retirement; order and types; MADE_LATER and the audit; the manual); the corrections (`0c0f959`) |
| 455 | the proof tool's FINAL PASS; the manual's proof section ratified; RAT-85: H-2 v19; this handover as a candidate |
| 456 | RAT-86: this handover ratified and installed |

## 7. Where everything is

| What | Where |
|---|---|
| The living system (DEV tree) | `a_p_r_i_r_DEV/` (`src/research/` engine; `src/updater/`; `src/methods/` 40 methods in 12 families; `deploy/`; `tests/`; the launchers and `OPERATIONS_MANUAL.md` at its root) |
| The operations manual | `a_p_r_i_r_DEV/OPERATIONS_MANUAL.md` (the master, edition 3, RAT-84); a pointer in `doc/OPERATIONS_MANUAL.md`; its candidates and reviews in `exchange/` |
| The proof tool (permanent) | `a_p_r_i_r_DEV/deploy/compare_science_with_backup.py`; its tests `tests/test_research_compare_science.py` (57); the planted faults of its review `/tmp/tools/plant_proof.py` in the last chat's workspace (gone; its list is in the commit messages) |
| The comparison tools | `a_p_r_i_r_DEV/deploy/compare_with_frozen.py`, `compare_updater_with_frozen.py` (to be retired at the tidy) |
| The file-form checker | `a_p_r_i_r_DEV/deploy/file_form.py`: `faults_of_files(root, relative_paths)` |
| The frozen reference | the top level: `src/`, `tests/`, `Run_Research.bat`, the updater `src/results_master_v0_2.py` |
| The runner | `CLAUDE_CODE_WORKING_FOLDER_TREE/CLAUDE.md` (v0.8), `.claude/settings.json` (r2), `inbox/` (last T031), `outbox/` |
| Decisions | `exchange/DECISIONS/DECISION_LOG.md` (LF; appended as bytes) |
| The continuity page | `exchange/CONTINUITY_NOW.md` (LF; its top block and its two handover sections are current) |
| Standing reminders | `exchange/OWNER_REMINDERS.md` (CRLF) |
| Handovers | in force in `doc/HANDOVER/`; Claude's candidates in `exchange/HANDOVER_2026_11_28/` and `exchange/HANDOVER_2026_11_29/` |
| The tidy | `exchange/Claude_Tree_Tidy_Inventory_And_Procedure_v0_1_20261128.md`; `exchange/ChatGPT_Tree_Tidy_Consolidated_Agreement_v0_1_20261128.md` |
| The reporting and rankings work | the governing document `doc/Predictive_Randomness_Reporting_Design_And_Specification_Amendment_A1_v0_5.md` (RAT-74); its candidates v0.3 to v0.5 in `exchange/`; its two sources `exchange/Claude_Reporting_Part_And_Rankings_Proposal_v0_2_20261128.md` and `exchange/Claude_Specification_Amendment_A1_Reporting_CANDIDATE_v0_1_20261128.md`; the discussion `exchange/*_Reporting_And_Rankings_Discussion_v0_1` to `_v0_4`; the first proposal `exchange/Claude_Reporting_Part_And_Rankings_Proposal_v0_1_20261128.md` |
| The numbers worksheets (RAT-80), built in S4 | `doc/Predictive_Randomness_Reporting_Numbers_Worksheets_Addition_v0_4.md`; the owner's v0.2 with Claude's readings as first agreed, `exchange/Claude_Reporting_Numbers_Worksheets_Addition_v0_3_20261129.md` |
| The roadmap | `doc/ROADMAP.md` (RAT-77); you keep its Status column |
| The reporting code plan | `exchange/Claude_Reporting_Code_Plan_v0_2_20261128.md` (v0.1 beside it); the reviewer's qualifications in entries 426, 428, 430 |
| The reporting part as built (S1 to S5) | `a_p_r_i_r_DEV/src/reporting/`: `report_job.py` (a run for one game; `Run_Reports.bat`'s command line), `report_inputs.py` (read-only loading and checks), `report_settings.py`, `inventory.py`, `ranking_reports.py` (text, CSV, the CSV's companion text, the shared column definitions and the typed row `table_values`), `workbook.py` (the four sheets, XlsxWriter in memory, no formula), `fair_laws.py`, `measures.py`, `track_table.py`, `printouts.py` (next-draw and OV-1 print-outs, the writer, `made_times.csv`, the README); `src/research/science_identity.py`; `Run_Reports.bat`; `REPORT_SETTINGS.example.ini` (a root file; made by `report_settings.example_text()`, and a test holds them together) |
| The reporting tests | `tests/test_research_reporting_laws.py` (40), `_measures.py` (48), `_reports.py` (29), `_job.py` (44), `_workbook.py` (26); `tests/xlsx_read.py` reads a workbook with zipfile and the XML |
| The MR1 prototype (history; S2 was checked against it) | `exchange/Claude_MR1_Bracket_Prototype_v0_1_20261128.py` |
| The exact fair-draw chances | `a_p_r_i_r_DEV/src/evaluation/divisions.py` (an engine file; read it, do not change it) |
| The owner's ranking decisions | R3 v0.5 section 17 in `doc/Predictive_Randomness_Evaluation_and_Reporting_Specifications_R3_v0_5.md`; the one past implementation, the frozen `src/evaluation/Method_Rankings_Report.py` |
| Science kept | `doc/Predictive_Randomness_System_Specification_v0_6.md` (its science sections); R1, R2, R3 and the method designs in `doc/` |
| Coding standards (binding) | `doc/CODING_PRACTICES_v0_1.md`; `doc/FILE_FORM_STANDARD_v0_2.md` as the scheme changed it |

**Running the tests** (in `a_p_r_i_r_DEV`): `PYTHONPATH=src:src/methods:tests python -B -m unittest discover -s
tests -p "test_research_*.py"` (on Windows `set PYTHONPATH=src;src\methods;tests`). About four minutes in the
cloud (526 tests); all on invented draws; no test lets the real updater run. Tell the owner before you run it.

**The cloud workspace does not carry over between chats.** Clone `main`; use Python 3.15 with the packages of
`requirements.txt`, pyflakes and `XlsxWriter` (this chat used Python 3.15.0b4 in a virtual environment, NumPy
2.5.5, SciPy 1.18.1, pandas 3.1.1, XlsxWriter 3.3.4). Give the test command a timeout well above four minutes, or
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
  in DEV only after all five have passed: one rebuild a tree.** All five, and the proof tool, have passed:

| Slice | What | State |
|---|---|---|
| S1 | The move: all printing out of the engine with the same bytes; `SCIENCE_IDENTITY.json`; `Run_Reports.bat`; deploy carries the reporting part | `8da4330`, `875e6eb`; FINAL PASS (entry 431) |
| S2 | The exact laws and tails, the registry of measures and sorts, the track table through a draw | `9413a82`, `a7c096b`; FINAL PASS (entry 439) |
| S3 | The ranking reports in text and CSV; `REPORT_SETTINGS.ini`; LAST, DRAW n, ALL; the inventory, staleness, failures; timings; the CSV's companion text | `638f0df`, `28b0b26`; FINAL PASS (entry 443) |
| S4 | The workbook (Rankings, Legends, Fair reference, RAT-80's numbers worksheet); workbook currency; the file Excel holds open | `b007c88`, `45d40c0`; FINAL PASS (entry 448) |
| S5 | The manual's edition 3 (section 2 rewritten; the Oz Lotto figure corrected) and the READMEs | `d434ef9`, `e5f92a4`; FINAL PASS (entry 451); RAT-84 |
| Proof tool | `deploy/compare_science_with_backup.py`, read-only, with its manual section | `18f8495`, `0c0f959`; FINAL PASS (entry 455) |

- **What the slices settled, that later work must keep** (each is in the commit messages and tests):
  - **The same request gives the same answer to the last bit,** whatever else was asked (S2-C01).
  - **A shared rank only for a true tie,** decided on exact figures, never by a tolerance (S2-C02).
  - **"Too little history" inside the declared grid is missing and sets "selection unverified"** (S2-C03).
  - **A tail below 1e-290 is a bound** ("<1e-290" in text; the kept bound and its logarithm in the CSV); a
    positive chance below a float's normal range is "-" in a chance column, its logarithm kept (S2-C04, S3-C01, S4).
  - **One typed row** (`ranking_reports.table_values`) is written by the CSV and by the Rankings sheet, so the two
    cannot differ; the Legends come from the same definitions. No formula anywhere; XlsxWriter writes 16
    significant digits, said in the Legends with why sorting a column by hand is not the rank (S4-C01).
  - **The Fair reference's rules are derived from `evaluation/divisions.py`**, never written by hand (S4-C02).
  - **Any ordinary failure to write a workbook** goes through the failure return; one Excel holds open stays,
    listed NOT CURRENT, and the next run puts it right (S4-C03).
  - **An accepted limit (entry 443):** inside a research job the informational notes are not printed. Failures are
    said in both paths. **Do not change the engine for this.**
  - **Extreme invented histories are slow, and that is test overhead** (two updater tests run with the ranking
    formats off). No accuracy was reduced. Optimisation waits for MEASURE.
  - **After ALL, any change that makes everything stale remakes every held draw's reports** (A10; the manual's
    section 2 says so, and how to give the complete set up).
- **NEXT: the owner's DEV steps, each on his separate go** (the manual's section 3, "The order for a change of the
  engine"; entries 428, 432 and 451). **EVERYTHING IN DEV FIRST:**
  1. `Backup.bat` (note the name it prints); 2. `git pull`; 3. `Make_Installable.bat INFRA`, and commit the flag;
  4. `Run_Research.bat --no-update` (about 49 minutes; a `REBUILD:` line; it ends with LAST); 5. the proof tool
  against step 1's backup; 6. MEASURE: `Run_Reports.bat`, `Run_Reports.bat ALL`, `Run_Reports.bat ALL --workbooks`,
  each run's duration, each game's `seconds:` line and each `reports` folder's size; then, unless he wants every
  workbook kept, delete both games' `reports` folders and run `Run_Reports.bat ALL`; 7. only then QA and PROD, by
  **route A** (`Install.bat QA`, then `Install.bat PROD`) or **route B** (`Install.bat PROD`, then
  `Copy_From_PROD.bat both QA`), his choice after the proof; each tree rebuilds once (about 49 minutes).
- **What to do with what he sends back:**
  - **The proof says SAME (exit 0):** check the output yourself: both engine fingerprints shown and different
    (backup `75c7e6195c53...`, tree `7010d3cec419...`), the METHODS line `missing 0, unexpected 0, changed 0`,
    every forecast and score line using TIME, and the Python and package versions; record it in the decision log
    with those facts; then MEASURE.
  - **DIFFERENT (exit 1) or NOT COMPARED (exit 2): a STOP** (A12). Ask for the whole output; do not explain away an
    unexplained scientific difference; distinguish a dependency effect (the versions printed) from the move; if
    needed, propose to the owner, for his separate approval, a controlled rebuild with the old code in the present
    environment. Nothing is installed in QA or PROD until it is resolved. This is the tool's first run on real
    history: a refusal on real data is possible, and is a question for the reviewer and Fable before any change.
  - **MEASURE:** put the measured times and sizes into the manual's section 2 (where it says "not yet measured")
    and section 3's change table, and give him your recommendation on keeping every draw's reports (ALL) in QA
    and PROD; a manual edit then needs `Make_Installable.bat INFRA` and an install to reach them.
  - Then the routes, then **stage 1.5, his review of the reporting**, with real reports in front of him.

- **Owed after phase 1, immediately (the roadmap; `exchange/OWNER_REMINDERS.md`):** phase 2 (MR16 and MR5 first;
  then MR10, MR10.BOTTOM, MR11; the workbook's draw-detail sheet, "observations worth inspecting" and charts) and
  phase 3 (MR2, MR3, MR8, MR9, MR12, MR13, MR15; MR6 and MR14 for methods with their own probabilities). Both
  change the reporting part alone. The in-sample mode and the other uses of N1 stay in R3, not scheduled.
- **Known and accepted:** `GameRecords.cutoff` is always None under the simple scheme; do not revive it. A rebuild
  marks every earlier forecast as made after its result (kept for a later discussion, before the engine is next
  changed after stage 1). The owner and the reviewer agree that the proof tool is fit for purpose and needs no
  further work: "Our objective is scientific research, not perfecting supporting software" (entry 455).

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
    comparison tools and their 8 tests, the helpers the other updater tests use moved unchanged into a
    fixtures file; no `src/` file changes (so no fingerprint and no rebuild); one comment line in the updater that
    names the retired tool is left as it is.
  - **The runner's rulebook v0.9:** the runner's Python becomes real DEV's, as an interpreter only (`-I -B`, no
    `pip`); the first system's text removed. Ratified separately before the top-level `.venv` goes.
  - An annotated tag `before_tidy_<date>` pushed first; `ARCHIVE_INDEX.md` saying how to read what was removed; a
    fresh verified full-project backup first; the owner deletes untracked leftovers only from a list of full paths.
- The tidy's list names the frozen `src/evaluation/Method_Rankings_Report.py` as the one past implementation of
  R3 section 17 (entry 410). The widening of the install message "only the updater or the launchers differ" is now
  part of the reporting work (done in S1).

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
- **The owner's model rule in practice:** S2 and the proof tool's corrections were done on Fable; S3, S4, S5,
  the first proof tool, the records and this handover on Opus. Reading the owner's proof output needs only Opus;
  an unexplained DIFFERENT is a root-cause question: suggest Fable. Say when a Fable task is finished.
- **Git:** fetch, then look at `git status -sb` and `git log HEAD..origin/main` before each commit (the reviewer and
  the owner commit too; take their commits in first). Look at `git diff --cached --stat` before committing. Never
  type a hash: compute it.
- **Documents:** every new text file CRLF and ASCII; the decision log and the continuity page are LF until the
  tidying. Lines of documents at most 120 characters.
- **Commit trailer:** the attribution lines the session gives you.
- **Numbers at this writing:** next EX is EX_334 (Claude's); next decision log entry 457; this document is
  RAT-86; the next free is RAT-87. The decision log's last line is the authority.

## 10. Taking over

1. Add the repository (push access) and read section 0's list. Check this document's statements against the
   repository; do not take summaries on trust.
2. Give the owner your first reply: what you understand the state to be, what is and is not authorised, the next
   deliverable, and anything unclear or inconsistent. Build and commit nothing yet.
3. The owner decides whether to accept the takeover. He may ask the reviewer to put a few questions to you first.

END.
