# The one tree tidy: what is kept, what is removed, and how (candidate v0.3)

Date: 1 December 2026. From the Claude web chat, for the owner's ratification.
**Status: CANDIDATE FOR RATIFICATION. Nothing in it is done or authorised.** It replaces v0.2 (the same day,
`exchange/Claude_Tree_Tidy_Inventory_And_Procedure_v0_2_20261201.md`, entry 538), which replaced v0.1 (28 November
2026). It takes in the reviewer's consolidated agreement
(`exchange/ChatGPT_Tree_Tidy_Consolidated_Agreement_v0_1_20261128.md`, entry 396): its sections 2 to 7, the
corrections C01 to C04, and the owner's instruction that useful material in `exchange/`, the decision log above all,
is not lost; the reviewer's AGREED IN PRINCIPLE of v0.2 with its corrections T-C01 to T-C04 (entry 539); and the
owner's answers to Q1 (remove the old template) and Q2 (nothing else to keep). The exact list is a file beside this
one (P1, section 4). Roadmap stage 3 (`doc/ROADMAP.md`).

## 0. In short

- **The tidy is at the repository's top level, not in DEV.** It retires the first system (the top-level `src\`,
  `tests\`, `deploy\`, `archive\`, its launchers and scripts, its `source_data\` and `transitory_data\` stubs),
  `GAIS\`, `review\`, superseded documents in `doc\`, and **only the copies of code and data** in `exchange\`. Inside
  `a_p_r_i_r_DEV` one thing changes: the two tools that compared DEV with the frozen first system, and their 8 tests,
  go (section 5). **No file under `a_p_r_i_r_DEV\src` changes: no fingerprint moves, no tree rebuilds.**
- **Kept:** the living system; the first system's `results\` byte for byte; every record, message and written file
  in `exchange\`; the science, the method research, the standards, the reporting designs, the roadmap and the current
  handovers in `doc\`; the runner's folder.
- **By the rules, at `037e911`:** 2,613 of 5,238 tracked files and 101 MB leave the tree; 2,625 files and 92 MB stay
  (v0.1's rules would have kept 425). Everything removed stays in the history under an annotated tag.
- **The owner's PC gains far more than this:** most of the 1.5 GB of the working tree is untracked (the top-level
  `.venv`, the first system's data); he deletes those himself, from a list of full paths, after his backup (P6).
- **When:** after phase 3 of the reporting part is installed and stage 2's backups are verified. Then: the reviewer's
  reading, the owner's ratification of this paper and the list, and his separate operational GO.

## 1. What is agreed and stays (entries 394 to 398; the agreement, sections 2 to 7)

No Git history is rewritten, force-pushed or replaced; an ordinary `git gc` is the owner's choice. One tidy, once.
An annotated tag `before_tidy_<date>` is pushed on the last commit before it and checked on GitHub. The first
system's `results\` and every living source file stay byte for byte; QA and PROD are not targets. An exact, reviewed
list and the owner's ratification are required, then his separate GO. A failed check is a STOP: report, do not
proceed, do not undo anything. No generic `git clean`. All future development is in `a_p_r_i_r_DEV`. "A rebuild gives
the same" proves only a change meant to preserve behaviour; a scientific change is proved by its own mathematics and
tests. The tag keeps tracked files only; the owner's verified full-tree backup covers the rest.

## 2. What has changed

**Since v0.2** (the reviewer's T-C01 to T-C04; the owner's answers):

- **Q1, the owner: the old `doc\METHOD_TEMPLATE\` goes** (11 files, R5). Its successor is
  `a_p_r_i_r_DEV\method_template\` (RAT-102).
- **Q2, the owner: nothing else to keep** beyond the reviewer's T-C01.
- **T-C01: five files kept by name, at their present paths** (section 3.1): four scientific reference scripts and the
  README that explains one of them. The reviewer found no byte-identical copy among the kept files.
- **T-C02: a changed list needs the owner's approval.** At the operational GO the list is made again; any path not in
  the ratified list is removed only with his explicit approval (P1).
- **T-C03: the documents in force are checked.** The handovers in force are H-1 v29 (RAT-106) and H-2 v26 (RAT-104),
  with their blurbs, and the newest register is v0.33; none has a successor at `037e911`. The script now stops if a
  newer handover or register is tracked, so a successor written before the GO cannot be removed by accident; the
  names are refreshed then (P1).
- **T-C04: reading and restoring are told apart** in Appendix B: `git show` reads; `git checkout <tag> -- <path>`
  writes the file back into the working tree, which is a restoration, not a reading.
- The list is remade at `037e911` (2,613 paths: v0.2's 2,607, less the five kept by name, plus the old template's 11;
  nothing else differs).

**Since v0.1:**

- The tree has grown: 5,238 tracked files and 193 MB at `037e911` (5,024 and 178 MB at `59f7a31`).
- **`exchange\` is now kept except for copies of code and data** (the owner's instruction; the agreement's section 3;
  Claude's rule of entry 396, which the reviewer agreed in principle in entry 398, "keep when in doubt").
- **QA and PROD exist and agree** (entries 393 to 466 and since); phases 1 and 2 of the reporting part are installed
  in all three trees; phase 3 is accepted (RAT-107) and waits for the owner's install.
- **The method template is accepted** (RAT-102): the old `doc\METHOD_TEMPLATE\`, kept through the tidy by the owner's
  decision of entry 398, is now superseded by `a_p_r_i_r_DEV\method_template\` (and goes: Q1).
- DEV's suite has 706 tests (280 in v0.1); retiring the two tools takes it to **698**.
- The handovers in force are H-1 v29 (RAT-106) and H-2 v26 (RAT-104).
- **A correction of v0.1's list of helpers** (section 5): the updater tests also use the tool's `NEW_FILE`.

## 3. The inventory

### 3.1 Kept (2,625 files, 92 MB at `037e911`)

| What | Where |
|---|---|
| The living system | `a_p_r_i_r_DEV\` (all of it, less the two tools and 8 tests of section 5) |
| The first system's results | `results\` (52 files, 46 MB; not one byte changed; the sealed Mode H records among them) |
| The runner | `CLAUDE_CODE_WORKING_FOLDER_TREE\` (all 80 files, old task files and reports included), root `CLAUDE.md`, `.claude\settings.json` |
| Root files | `.gitattributes`, `.gitignore` and `LICENSE` unchanged; `README.md` rewritten (Appendix A); `ARCHIVE_INDEX.md` new (Appendix B); `.vscode\settings.json` with two paths changed (C02, section 4 P4) |
| The records, whole | `exchange\DECISIONS\` (the decision log and the owner's decision records), `CONTINUITY_NOW.md`, `OWNER_REMINDERS.md`, `OWNER_ROADMAP.md`, `README.md` |
| Everything written in `exchange\` | every `EX_nnn` message and every `.md`, `.txt`, `.json`, `.tsv` and `.log` file anywhere in it: the messages, reviews, papers, notes, reports, evidence and handover candidates (2,107 files with the records) |
| Scripts in `exchange\` that are not copies | every script outside a copy folder (396 standalone `.py`, the probes, independent mathematical checks, reference implementations, the MR1 prototype among them), and any file named as a probe, a check or a reference wherever it lies (three, listed in P1's header) |
| The science | `doc\`: the system specification v0.6, the research proposal v0.6, R1 v0.4, R2 v0.5 with its two erratum records, R3 v0.5, the ranking measures proposal v0.5, the method designs (Wave 1, Wave 2, E3/E4, E6), the future method priorities draft, the deferred performance proposal, the historical results sources, the tie encoding contract, the numerical integrity reference, the holdout exposure record v0.3, the game rules PDF, `GASI_thought_experiments\` (the owner's methods A and B, OUTLANDISH) |
| The Mode H design the sealed records were made under | `doc\Predictive_Randomness_ModeH_Update_Prospective_Design_v0_1r7.md` (its drafts r5 and r6 go) |
| Reporting | the governing design RAT-74 and its additions and amendments: RAT-80, RAT-92, RAT-95, RAT-105 |
| Working arrangements, stage 6 | the AI roles papers of 26 October 2026 (five) and the reviewer's proposed new-method workflow of 30 November 2026: they bear on the role-reversal trial still to be agreed (v0.1 removed the first five) |
| Standards, roadmap, handovers | `CODING_PRACTICES_v0_1`, `FILE_FORM_STANDARD_v0_2`, `doc\ROADMAP.md`, `doc\OPERATIONS_MANUAL.md` (the pointer), the newest register v0.33, the two handovers in force with their blurbs |
| The owner's own writing | `doc\owner_stocktake_v1_0.txt` |
| Kept by name (T-C01), at their present paths though a rule covers their folders | `review\W1_Install_v1\tools\reference_wave1_examples.py` and `review\W2_Install_v1\tools\reference_wave2.py` (exact-arithmetic references for the wave 1 and wave 2 methods; their design notes stay in `doc\`); `review\Claude_Review_Methods_Kit_v2\scripts\07_statistical_toys.py` (exhaustive counterexamples on calibration, selection and adaptive stopping) with the kit's `README_How_Claude_Checked_v2.md`, which explains it; `exchange\CLAUDE_WEB_TOOLS\mhupb\slice2\ov1_bruteforce_evidence.py` (the exhaustive check of OV-1's exact distribution; its run's output in `evidence\` and the slice's README are written files and stay). The last imports `evaluation.ov1_numeric` from a tree of that time; the same kernel, equal apart from line endings, is DEV's `src\research\ov1_numeric.py`. The files are kept as they are, not changed. |

### 3.2 Removed from the tree (2,613 files, 101 MB at `037e911`; kept in the history under the tag)

| Rule | What | Files | MB |
|---|---|---|---|
| R0 | the first system's root files: the six `Run_*.bat` (the root `Run_Research.bat` and `Run_Results_Updater.bat` are the first system's; DEV has its own), `Withdraw_Variant.bat`, the four environment scripts, `requirements.txt`, `ENVIRONMENT.example.ini`, `Claude_Safety_Review_POC_Coordinator_Termination_v2.md` | 14 | 0.05 |
| R1 | the first system's software: `src\`, `tests\`, `deploy\`, `archive\` | 682 | 3.65 |
| R2 | its tracked data stubs: `source_data\`, `transitory_data\` | 15 | 0.07 |
| R3 | `GAIS\` (the owner: "GAIS can go", entry 394) | 204 | 3.80 |
| R4 | `review\`: the first system's install packages, manifests and suite outputs, and reviews of packages long installed (R-003 asked for this tidy); less the four files kept by name | 374 | 19.25 |
| R5 | superseded documents in `doc\`: every handover but the two in force (194 files); registers v0.5 to v0.32; `superseded\`, `contracts\superseded\`, `how_things_work\`, `experiments\`, the old `METHOD_TEMPLATE\` (Q1); the designs of the first system and of the 22 November redesign (deployment v0.12, releases and WF1, WF1B, the Windows POC, MHUP-B, Mode H drafts r5 and r6, NAMES1, the multi-game P3 task, the architecture papers, CODE3/E1R2, E1 ALIGN, E2R, the E2 readiness contract, the direction papers and their diffs), R2 v0.3, file form v0.1, the review checkpoint of 21 November, the VS Code note, and the MR integration zip (copies of documents and their assembly scripts) | 289 | 18.00 |
| R6 | copies of code and data in `exchange\`: every `.zip` (204) and `.diff` (295), and every code or settings file (`.py`, `.bat`, `.ini`, `.cmd`, `.sh`, `.template`, or without an ending) inside a copy folder of a work package (`repo_overlay`, `overlay`, `package`, `src`, `tests`, `deploy`, `slice1` to `slice3`, `slice1_new` to `slice3_new`); less the one file kept by name | 1,035 | 56.51 |

**Why these are safe to remove.** R0 to R2: nothing in DEV, QA or PROD reads the first system (checked: only the two
tools of section 5 reach outside DEV). R4 to R6: what they hold is in the history byte for byte, and what they
concluded is in documents that stay (the decision log, R3 v0.5 for the ranking measures, the handovers). A file that
a kept document cites by path (an old handover, an old design, one zip) is cited as history: `ARCHIVE_INDEX.md` says
how to read it from the tag. The five files of T-C01 are taken out of R4 and R6 by name.

### 3.3 Untracked files on the owner's PC (his to delete, by hand, after checking his backup; P6)

The pull of P5 removes tracked files only. What remains in the removed folders is untracked: the top-level
`.venv\`, `__pycache__` folders, the top-level `source_data\` and `transitory_data\` contents, anything left under
`GAIS\`, `review\`, `src\`, `tests\`, `deploy\` or `archive\`, and inactive task clones under
`CLAUDE_CODE_WORKING_FOLDER_TREE\scratch\`. Claude gives a list of full paths at P6. **Never `a_p_r_i_r_DEV\`,
`results\`, the real QA and PROD trees or their backups; and `D:\DELETE_ME\` only folder by folder, never as a
whole** (C03).

## 4. The procedure

Each step ends with a check. A check that fails is a STOP: nothing further is done, and nothing is undone.

- **P0. Before anything.** Phase 3 installed in DEV, QA and PROD (stage 1), and roadmap stage 2 done: the owner's
  full-tree backup run again and its external copies verified, with the specific untracked material of 3.3 in it
  (C03; a representative file retrieved to a separate safe place, never over the live tree). No runner task, job or
  report run under way. The trees' agreement is judged as C01 says: forecasts and scores of identical methods,
  inputs and targets, and the all-draw OV-1 series, compared; the prevailing OV-1 series against each tree's own
  cohort, with no establishment date changed to make them equal.
- **P1. The exact list.** `exchange\Claude_Tree_Tidy_Removal_List_P1_v0_3_20261201.txt` (2,613 paths at `037e911`),
  made by `exchange\CLAUDE_WEB_TOOLS\tidy2\make_p1_v0_3.py` from the rules of 3.2. **The owner ratifies this paper
  and that list:** his specific authority for removing the frozen top level, which no standing rule gives, and for
  those paths only. At his operational GO, first the handovers, blurbs and register then in force are confirmed and
  the script's names refreshed if a successor exists (T-C03; the script stops otherwise); then the script is run
  again against the commit then current, and every difference from the ratified list is reported before P2. **A path
  not in the ratified list is removed only with the owner's explicit approval of that path** (T-C02); without it, the
  path stays and P4 removes the ratified paths that remain. No silent widening.
- **P2. The tag (Claude).** An annotated tag `before_tidy_<date>` on the last commit before the tidy, pushed. Check:
  `git ls-remote` shows it on GitHub, and the peeled tag is that commit.
- **P3. The living system's part (Claude; one commit in `a_p_r_i_r_DEV\`; section 5).** Checks: the suite passes
  (698); `git rev-parse <tag>:a_p_r_i_r_DEV/src` equals `HEAD:a_p_r_i_r_DEV/src` (the engine, the updater, the
  reporting part and every method byte for byte unchanged, so no fingerprint moves); no file in DEV names a retired
  file any more, but the one updater comment (section 5).
- **P4. The removal (Claude; one commit).** `git rm` of exactly the paths of the list; the root `README.md` (Appendix
  A); `ARCHIVE_INDEX.md` (Appendix B); in `.vscode\settings.json` the two paths alone (C02):
  `python.defaultInterpreterPath` becomes `${workspaceFolder}/a_p_r_i_r_DEV/.venv/Scripts/python.exe`, and the
  terminal profile's activation `${workspaceFolder}\\a_p_r_i_r_DEV\\.venv\\Scripts\\activate.bat`; nothing else of
  the owner's settings changes. Checks: the commit removes exactly the listed paths and adds or changes exactly
  those three files; the trees of `results` and `a_p_r_i_r_DEV/src` are the same objects as at the tag.
- **P4a. The runner's rulebook v0.9 (Claude; a candidate; reviewed; the owner ratifies before P6).** The first
  system's text out; **one real change:** the runner's Python becomes the real DEV tree's, as an interpreter only
  (full path, `-I -B`; no activation, `pip`, install or upgrade; nothing of DEV changed; scratch work keeps its
  working folder, `TMP`, `TEMP` and outputs in its scratch place); scratch trees keep their own environments. Every
  prohibition stays. `.claude\settings.json` is checked for rules that name the top-level `.venv` or its scripts;
  any change is named and reviewed, never made silently. The root `CLAUDE.md` is checked for the same.
- **P5. The owner pulls.** Before: `git status` clean. After: `git status` clean; then in DEV
  `Run_Research.bat --no-update` must show (C04) no `REBUILD` line, nothing new written (0 forecasts, 0 scores),
  the prevailing OV-1 values and establishment records unchanged, and a backup made. It fetches nothing. QA and PROD
  are not touched. If a check fails: STOP, before any untracked file is deleted.
- **P6. The owner deletes the untracked leftovers** of 3.3, from Claude's list of full paths, after checking that
  his backup holds them, and only once the rulebook v0.9 is ratified (the runner then needs no top-level `.venv`).
- **P7. Afterwards.** Both handovers refreshed; the continuity page cut down to what is current, keeping every live
  obligation and idea; the decision log and the continuity page converted to CRLF (the scheme's step 7).

**To undo it** (C03): before P6, the owner's authority to `git revert` P4, then P3 (and the rulebook's and any
settings' commits), in reverse order, brings every tracked file back byte for byte; if other work has intervened,
its conflicts are reviewed, never reverted with it. After P6 the untracked files come from his backup. No history
is rewritten.

## 5. The living system's part (P3)

- **Out:** `deploy\compare_with_frozen.py` with `tests\test_research_compare.py` (6 tests);
  `deploy\compare_updater_with_frozen.py` with the class `TheSameAsTheFrozenUpdater` of
  `tests\test_research_updater.py` (2 tests). Their purpose is served: the comparisons said SAME (the engine, entry
  348; the updater, entry 357; the two engines on the owner's PC, TASK_T031, entry 384).
- **Moved unchanged into a fixtures file, `tests\updater_fixtures.py`:** the helpers the other updater tests use,
  `make_tree`, `InventedPages`, `page_text`, `invented_draw`, `load`, `HELD`, `TODAY` and **`NEW_FILE`** (the path of
  DEV's own updater, used by four ordinary tests; v0.1 missed it). `FROZEN_FILE`, `compare_definitions` and
  `compare_behaviour` go with the two tests. The imports adjusted; nothing else of the tests changes.
- **Documents in DEV:** `README.md` names the tools in three places (its step 2 line, its updater section, and its
  section "The comparison with the frozen engine"): each shortened to say the comparison was made and passed, with
  the tag to read the tool from; `tests\test_research_forecasts.py`'s header comment naming the tool shortened. The
  operations manual does not name the tools (checked).
- **Not changed:** `src\updater\results_updater.py` keeps its comment naming the retired tool, so that the updater's
  fingerprint does not move; it is put right at the updater's next real change.
- **Checks:** 698 pass, including the updater's no-real-browser safeguard; no real updater runs; the tree of
  `a_p_r_i_r_DEV/src` equals the tag's. Method template impact: none (it names neither tool).

## 6. What it costs, and what it gives

The tracked tree falls from 193 MB to 92 MB, and from 5,238 files to 2,625; the repository's history is unchanged
(about 70 MB packed). On the owner's PC most of the gain is untracked (P6). What a reader gains is a top level that
shows only the living system and its records: `a_p_r_i_r_DEV\`, `results\`, `doc\`, `exchange\` and the runner.
The work is about an hour of Claude's (P1 again, P2 to P4, the rulebook) and the owner's backup, pull, check and
deletions.

## 7. The owner's questions (answered)

- **Q1. The old template, `doc\METHOD_TEMPLATE\`. Answered (1 December 2026): remove it** (R5; it stays under the tag).
- **Q2. Anything else to keep. Answered: nothing** beyond the reviewer's T-C01.

## 8. Not authorised

Nothing: no tag, commit of P3 or P4, rulebook change, pull, run or deletion. This candidate and its list are for the
owner's ratification; the tidy itself needs his separate operational GO after P0. The owner's temporary direction
(entry 537) lets the design and the list be ratified while he is away; it waives none of P0 (phase 3's install,
stage 2's verified backups, the clean-tree checks) or any other operational prerequisite.

## Appendix A. The root `README.md` after the tidy (draft)

    # Analysing perceived randomness in reality

    A speculative research project: do the published results of two Australian lotteries, Powerball and Oz Lotto,
    hold any structure a forecasting method could use better than chance? The working expectation is that none
    will be found; every method is measured against fair draws. Nothing here is betting advice.

    - The living system, and how to run it: a_p_r_i_r_DEV/README.md and a_p_r_i_r_DEV/OPERATIONS_MANUAL.md.
    - The first system's results, kept unchanged (the sealed Mode H records among them): results/.
    - The science, the designs and the roadmap: doc/ (doc/ROADMAP.md first).
    - The decision log and the project's correspondence: exchange/ (exchange/DECISIONS/DECISION_LOG.md).
    - What the tidy of <date> removed, and how to read it: ARCHIVE_INDEX.md.

## Appendix B. `ARCHIVE_INDEX.md` (draft)

    # What the tidy of <date> removed

    On <date> the repository's tree was tidied (decision log entry <n>; ratified as RAT-<n>). Nothing was deleted
    from the history. Every removed file is in the commit tagged before_tidy_<date> (<commit>).

    To read a removed file (this changes nothing; the preferred way):

        git show before_tidy_<date>:<path>                 print one file
        git show before_tidy_<date>:<path> > <elsewhere>   save a copy outside the repository's tree
        git log --all -- <path>                            its history

    To restore a removed file (this is not reading: it writes the file back into the working tree and stages it,
    a change to the repository that needs the owner's approval and is then committed like any other change):

        git checkout before_tidy_<date> -- <path>

    The exact list of what was removed, rule by rule, is exchange/Claude_Tree_Tidy_Removal_List_P1_v0_3_20261201.txt
    (as ratified, with any path the owner approved separately at the GO, as the decision log records). In short: the
    first system's software, launchers and data stubs (the top-level src/, tests/, deploy/, archive/, source_data/,
    transitory_data/); GAIS/; review/; superseded documents in doc/ (older handovers and registers, the first system's
    designs); and copies of code and data in exchange/ (archives, diffs and the code in work-package copy folders).
    Every message and written file in exchange/ is kept; so are results/, a_p_r_i_r_DEV/ and the runner's folder.

END.
