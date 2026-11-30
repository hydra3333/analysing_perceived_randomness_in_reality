# The one tree tidy: what is kept, what is removed, and how (candidate v0.2)

Date: 1 December 2026. From the Claude web chat, for the reviewer's reading and the owner's ratification.
**Status: CANDIDATE. Nothing in it is done or authorised.** It replaces v0.1 (28 November 2026,
`exchange/Claude_Tree_Tidy_Inventory_And_Procedure_v0_1_20261128.md`) and takes in the reviewer's consolidated
agreement (`exchange/ChatGPT_Tree_Tidy_Consolidated_Agreement_v0_1_20261128.md`, entry 396): its sections 2 to 7,
the corrections C01 to C04, and the owner's instruction that useful material in `exchange/`, the decision log above
all, is not lost. The exact list is a file beside this one (P1, section 4). Roadmap stage 3 (`doc/ROADMAP.md`).

## 0. In short

- **The tidy is at the repository's top level, not in DEV.** It retires the first system (the top-level `src\`,
  `tests\`, `deploy\`, `archive\`, its launchers and scripts, its `source_data\` and `transitory_data\` stubs),
  `GAIS\`, `review\`, superseded documents in `doc\`, and **only the copies of code and data** in `exchange\`. Inside
  `a_p_r_i_r_DEV` one thing changes: the two tools that compared DEV with the frozen first system, and their 8 tests,
  go (section 5). **No file under `a_p_r_i_r_DEV\src` changes: no fingerprint moves, no tree rebuilds.**
- **Kept:** the living system; the first system's `results\` byte for byte; every record, message and written file
  in `exchange\`; the science, the method research, the standards, the reporting designs, the roadmap and the current
  handovers in `doc\`; the runner's folder.
- **By the rules, at `1f10de8`:** 2,607 of 5,235 tracked files and 101 MB leave the tree; 2,628 files and 91 MB stay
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

## 2. What has changed since v0.1

- The tree has grown: 5,235 tracked files and 193 MB (5,024 and 178 MB at `59f7a31`).
- **`exchange\` is now kept except for copies of code and data** (the owner's instruction; the agreement's section 3;
  Claude's rule of entry 396, which the reviewer agreed in principle in entry 398, "keep when in doubt").
- **QA and PROD exist and agree** (entries 393 to 466 and since); phases 1 and 2 of the reporting part are installed
  in all three trees; phase 3 is accepted (RAT-107) and waits for the owner's install.
- **The method template is accepted** (RAT-102): the old `doc\METHOD_TEMPLATE\`, kept through the tidy by the owner's
  decision of entry 398, is now superseded by `a_p_r_i_r_DEV\method_template\` (question Q1, section 7).
- DEV's suite has 706 tests (280 in v0.1); retiring the two tools takes it to **698**.
- The handovers in force are H-1 v29 (RAT-106) and H-2 v26 (RAT-104).
- **A correction of v0.1's list of helpers** (section 5): the updater tests also use the tool's `NEW_FILE`.

## 3. The inventory

### 3.1 Kept (2,628 files, 91 MB at `1f10de8`)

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
| The old template, for now | `doc\METHOD_TEMPLATE\` (Q1) |

### 3.2 Removed from the tree (2,607 files, 101 MB at `1f10de8`; kept in the history under the tag)

| Rule | What | Files | MB |
|---|---|---|---|
| R0 | the first system's root files: the six `Run_*.bat` (the root `Run_Research.bat` and `Run_Results_Updater.bat` are the first system's; DEV has its own), `Withdraw_Variant.bat`, the four environment scripts, `requirements.txt`, `ENVIRONMENT.example.ini`, `Claude_Safety_Review_POC_Coordinator_Termination_v2.md` | 14 | 0.05 |
| R1 | the first system's software: `src\`, `tests\`, `deploy\`, `archive\` | 682 | 3.65 |
| R2 | its tracked data stubs: `source_data\`, `transitory_data\` | 15 | 0.07 |
| R3 | `GAIS\` (the owner: "GAIS can go", entry 394) | 204 | 3.80 |
| R4 | `review\`: the first system's install packages, manifests and suite outputs, and reviews of packages long installed (R-003 asked for this tidy) | 378 | 19.28 |
| R5 | superseded documents in `doc\`: every handover but the two in force (194 files); registers v0.5 to v0.32; `superseded\`, `contracts\superseded\`, `how_things_work\`, `experiments\`; the designs of the first system and of the 22 November redesign (deployment v0.12, releases and WF1, WF1B, the Windows POC, MHUP-B, Mode H drafts r5 and r6, NAMES1, the multi-game P3 task, the architecture papers, CODE3/E1R2, E1 ALIGN, E2R, the E2 readiness contract, the direction papers and their diffs), R2 v0.3, file form v0.1, the review checkpoint of 21 November, the VS Code note, and the MR integration zip (copies of documents and their assembly scripts) | 278 | 17.93 |
| R6 | copies of code and data in `exchange\`: every `.zip` (204) and `.diff` (295), and every code or settings file (`.py`, `.bat`, `.ini`, `.cmd`, `.sh`, `.template`, or without an ending) inside a copy folder of a work package (`repo_overlay`, `overlay`, `package`, `src`, `tests`, `deploy`, `slice1` to `slice3`, `slice1_new` to `slice3_new`) | 1,036 | 56.52 |

**Why these are safe to remove.** R0 to R2: nothing in DEV, QA or PROD reads the first system (checked: only the two
tools of section 5 reach outside DEV). R4 to R6: what they hold is in the history byte for byte, and what they
concluded is in documents that stay (the decision log, R3 v0.5 for the ranking measures, the handovers). A file that
a kept document cites by path (an old handover, an old design, one zip) is cited as history: `ARCHIVE_INDEX.md` says
how to read it from the tag. **For the reviewer:** name any file to move from one table to the other.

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
- **P1. The exact list.** `exchange\Claude_Tree_Tidy_Removal_List_P1_v0_2_20261201.txt` (2,607 paths at `1f10de8`),
  made by `exchange\CLAUDE_WEB_TOOLS\tidy2\make_p1.py` from the rules of 3.2. The reviewer reads both. **The owner
  ratifies this paper and that list:** his specific authority for removing the frozen top level, which no standing
  rule gives. At his operational GO the script is run again against the commit then current, and any difference
  from the ratified list is reported before P2 (files added since, of a kind the rules remove, are named).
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

The tracked tree falls from 193 MB to 91 MB, and from 5,235 files to 2,628; the repository's history is unchanged
(about 70 MB packed). On the owner's PC most of the gain is untracked (P6). What a reader gains is a top level that
shows only the living system and its records: `a_p_r_i_r_DEV\`, `results\`, `doc\`, `exchange\` and the runner.
The work is about an hour of Claude's (P1 again, P2 to P4, the rulebook) and the owner's backup, pull, check and
deletions.

## 7. Questions for the owner

- **Q1. The old template, `doc\METHOD_TEMPLATE\` (11 files, 0.06 MB).** You kept it through the tidy (entry 398) until
  the new template was agreed; it now is (RAT-102), and its useful parts (the specification outline, the N-1 and
  determinism lessons) are in `a_p_r_i_r_DEV\method_template\`. **Claude recommends removing it at the tidy** (it
  stays under the tag); the other choice is to keep it.
- **Q2. Anything else you want kept** in the current tree that the rules remove. Nothing is lost either way; the
  question is only what is to hand.

## 8. Not authorised

Nothing: no tag, commit of P3 or P4, rulebook change, pull, run or deletion. This candidate and its list are for the
reviewer's reading and the owner's ratification; the tidy itself needs his separate operational GO after P0.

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
    from the history. Every removed file is in the commit tagged before_tidy_<date> (<commit>):

        git show before_tidy_<date>:<path>                 one file
        git checkout before_tidy_<date> -- <path>          bring one back into the tree
        git log --all -- <path>                            its history

    The exact list of what was removed, rule by rule, is
    exchange/Claude_Tree_Tidy_Removal_List_P1_v0_2_20261201.txt (as ratified, or its re-made successor named in
    the decision log). In short: the first system's software, launchers and data stubs (the top-level src/,
    tests/, deploy/, archive/, source_data/, transitory_data/); GAIS/; review/; superseded documents in doc/
    (older handovers and registers, the first system's designs); and copies of code and data in exchange/
    (archives, diffs and the code in work-package copy folders). Every message and written file in exchange/ is
    kept; so are results/, a_p_r_i_r_DEV/ and the runner's folder.

END.
