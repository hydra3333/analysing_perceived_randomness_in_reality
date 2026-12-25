# R-052 stage 4: the build plan (how the ratified design is built; no rule of the design is decided here)

The Claude web chat, 24 December 2026, 00:55. Written on Opus 5.6. **The project owner's GO (00:52, 24 December; entry
1413): "i will be away, so go large code only and we compensate by doing robust reviewing and testing perhaps with
claude in vscode ... then we download the tools as you say ready for testing."** The design is the ratified pair
(RAT-193): `doc/Predictive_Randomness_R052_Model_And_Loader_Design_v0_8.md` (A) and
`doc/Predictive_Randomness_R052_Delivery_And_Working_Design_v0_8.md` (B). This page is the order of work, so that the
build can go on across chats without his approval between slices. **It authorises nothing that he has not: no install,
release or run in any tree.**

## 1. How "code only" is taken

- **Claude writes the whole of stage 4 without stopping for his approval between slices.** Each slice is committed to
  `main` when its own tests pass, with "coding practices met" or its exceptions, and recorded in the decision log.
- **The compensation he named:** the reviewer's code review of the whole; the test suite; and native Windows evidence
  from Claude Code on his PC, by task files, in scratch trees under `D:\DELETE_ME` only.
- **A design question that the build raises is not decided in code.** It is recorded, the simplest reading that
  changes no ratified rule is taken where there is one, and it is put to him; where there is none, that slice waits
  and the others go on.
- **This is many sessions' work, not one.** Each chat ends its part with the decision log,
  `exchange/CONTINUITY_NOW.md` and this page's table up to date.

## 2. Where the code lives (names are starting points, as ratified)

- **`a_p_r_i_r_DEV/DB/`:** the five BATs, `DB_README.md`, `DB_INSTALL_PROJECT.ini`, the field reports and diagrams;
  `DB/system/` (the Python programs, `definition_<GAME>.sql`, `check_<GAME>.sql`, `dictionary_<GAME>.txt`,
  `shell_start.sql`, `archive/`, `tools/`, the approval flag); `DB/examples/`.
- **`a_p_r_i_r_DEV/deploy/`:** `db_lists.py`, the one reader of the two lists, and the changes to `dev_tools.py`,
  `dev_command.py`, `release_tools.py`, `file_form.py`.
- **`a_p_r_i_r_DEV/installer/`:** `layout.py`, `release_check.py`, `planner.py`, `receiver.py`, `copying.py`.
- **`a_p_r_i_r_DEV/tests/`:** `test_research_db_*.py`, on invented draws and invented trees, each test named for its
  rule with a planted fault.
- **Nothing under `src/` changes.** A test holds the four kinds of fingerprint equal before and after (B 6.5).

## 3. The slices, in order

1. **The reader of the two lists** (`deploy/db_lists.py`) and its tests. Shared code touched: none (a new file).
2. **The definitions:** `definition_<GAME>.sql` and `check_<GAME>.sql` in full width, from the sketch v0.3 and the
   reporting part's own column lists; the dictionary's source; the test that holds them equal to the reporting part;
   `.sql` in `deploy/file_form.py`. Shared code touched: one line of `file_form.py`, which is no part of INFRA's
   approval.
3. **The loader, science:** results, variants, forecasts, tickets, scores, the method figures (M-1), both OV-1 series;
   the acceptance conditions; the `build` row; the validation report; `DB_BUILD.bat`. Shared code touched: none.
4. **The loader, reports:** the inventory, the endpoints, coverage, each CSV's seven checks, the wide tables. Shared
   code touched: none.
5. **Working in it:** the status lines; `DB_QUERY.bat` (one transaction, `--readonly`, `--csv`, `--memory` with the
   size check and the save); `DB_SAVE.bat`; `DB_OPEN.bat`; `DB_PYTHON.bat` and the helper; the examples. Shared code
   touched: none.
6. **Delivery, in one commit:** `Make_Installable.bat DB`; the release (a list at fault refuses; the two sets;
   `RELEASE.json`'s new form); its check; the install (one rule; one owner for each path; a takeover;
   `records\INSTALLED_DB.json`); the copy from a backup. **Shared code touched: the installer and the release tools.**
7. **The documents:** `DB_README.md`; the manual's lines; the rulebook's next version with the four lines; the
   file-form standard's amendment for `.sql`; DEV's ignore lines; the field reports and diagrams generated from the
   definitions as built. Shared code touched: the manual, a root file.

**Where each slice stands is in the decision log and `exchange/CONTINUITY_NOW.md`.**

- **Why delivery is one commit, and late:** the installer's fingerprint is one of the five that DEV's approval of
  INFRA vouches for (`installer/layout.approval_fingerprints`). From the moment an installer file changes on `main`
  and he pulls, `Make_Release.bat` refuses until `Make_Installable.bat INFRA` is run again. So nothing in `installer/`
  or the release tools changes until slice 6 is whole and tested, and he is told before that commit. Slices 1 to 5 and
  the `deploy/` files outside the release path leave his releases working.
- **The manual is a root file,** inside the same approval: slice 7's manual lines go with slice 6's commit or straight
  after it, for the same reason.
- **The runner's rulebook comes before the first task file,** since its four lines are what let a task run the `DB`
  commands in a scratch tree.

## 4. Testing and review

- **In the cloud, on Linux:** each slice's own tests on invented data, pyflakes, and the file-form checker over the
  files it adds. The whole suite is run before slice 6's commit and at the end; not for a slice that adds files and
  changes nothing shared (his direction on proportion).
- **On his PC, by Claude Code:** the tests of A 12 and B 13 that need Windows (paths and locks, the SQLite shell and
  `sqldiff.exe`, the size check's reading of RAM, WAL companions, a CSV held open, the BATs), in scratch trees. He
  downloads the SQLite tools ZIP once into DEV first (B section 11); Claude gives the steps then.
- **Added to the Windows tests by the reviewer's reading of slice 7** (`06778fe9`, its section 3; accepted, entry 1440):
  1. A tree whose path has spaces, with an owner's file several folders deep: one file listed in two spellings that
     differ only in case; the file taken off the list and listed again. No duplicate in the record; the local copy
     stays when it is taken off. A junction on the path to an obsolete file, with a sentinel file outside `DB` that
     must be there afterwards.
  2. A CSV held open by another program, with a change in memory, `--save-as` and one statement that returns rows: the
     CSV cannot be given its name. CMD sees exit code 4; the new database holds the insertion once, the source not at
     all; the earlier CSV is as it was; the screen names the finished answer. The insertion is not run again.
  3. In the WAL test, the `ALL` copy is opened by itself and holds a committed row that still lies in the source's
     `-wal`. The first DB approval from a clean scratch copy without its flag; then again after an edit of the guide
     alone, INFRA unchanged by it.
  **All of this is in TASK_T053** (entry 1441), with a release, an install and a copy by the real BATs, and DEV's whole
  suite. Left for the owner's own hand, in the trial: Ctrl+C in a long query.
- **The reviewer** reads the code after slices 2, 4, 5 and 6, on his "blurb now", and the whole before any trial. Its
  stage 4 notes in its four reviews of 23 and 24 December are checked as each is taken in.
- **Stage 5, the trial in DEV, is his command and needs his separate word.** Nothing here runs anything in a tree of
  his.

## 5. Where each slice stands (kept up to date by each chat; added at entry 1417)

| Slice | State | Entry | Code commit |
|---|---|---|---|
| 1 the reader of the two lists | BUILT: 20 tests OK, 16 planted faults caught; cloud only | 1414 | `9e06e23e` |
| 2 the definitions | BUILT: both definitions (version 4), 25 check queries, the dictionary source, the rule, the readers, DEV's tool; 38 tests OK, 72 planted faults caught; cloud only. For the reviewer: `exchange/Claude_R052_Stage_4_Slice_2_For_Review_20261224.md` | 1418, 1419 | `31c6b224`, `7994ebd6` |
| 3 the loader, science | BUILT (cloud only). The roster and the acceptance of a game; 17 tests OK, 16 planted faults caught; cloud only. ALSO BUILT (entry 1421): the stored science read whole into rows; 16 tests OK, 20 planted faults caught; the rows of a tree worked by the real job trip none of the 25 checks. ALSO BUILT (entry 1422): the game's own rows (its definition, the fair reference, the registry); 6 tests OK, 11 planted faults caught. ALSO BUILT (entry 1423): the writer and DB_BUILD (the software of a tree and its fingerprint, the fit, the new file, the checks, the finish, the validation report, the report of a failure); 32 tests OK, 47 planted faults caught; a build of 1.4 million rows on invented data. The report tables are empty until slice 4. Reading notes: `exchange/Claude_R052_Stage_4_Slice_3_Reading_Notes_20261224.md` | 1420 to 1423 | `f0f780f8`, `4a939b91`, `390d68c7`, `c639ca24` |
| 4 the loader, reports | BUILT (cloud only). Entry 1425: which CSVs may be loaded (the inventory, the settings, every draw as an endpoint, present and current, the reasons; the head of the validation report); 11 tests OK, 24 planted faults caught; cloud only. ALSO BUILT (entry 1426): each CSV read whole with its seven checks, the owner's rule, the wide tables, five report checks (30 in all), the guide's words; 13 tests OK, 46 planted faults caught; every view returns rows on a built database of each game. A note for the reviewer: `exchange/Claude_R052_Stage_4_Slices_3_And_4_For_Review_20261224.md` | 1425, 1426 | `7fae31d6`, `53bbc6a7` |
| 5 working in it | BUILT (cloud only), entry 1429: which database is meant, the status lines at every opening, the connection on the file or in memory, saving back; `DB_QUERY`, `DB_SAVE`, `DB_OPEN`, `DB_PYTHON`; twelve worked examples; 71 tests OK (two run only on Windows), 112 planted faults caught. A note for the reviewer: `exchange/Claude_R052_Stage_4_Slice_5_For_Review_20261224.md` | 1428, 1429 | `05012bbd`, `3ffc0059` |
| 6 delivery (the owner was told first) | BUILT (cloud only), entry 1433: `Make_Installable.bat DB`, the release's two sets, the install and its record, the copy from a backup with its boxed message; 34 tests OK, 71 planted faults caught; the whole DEV suite 2,006 tests OK. A note for the reviewer: `exchange/Claude_R052_Stage_4_Slice_6_For_Review_20261224.md` | 1433 | `08fe817a` |
| 7 the documents | BUILT (cloud only), entry 1436: the guide; the field report and the diagrams of each game, made by DEV's `deploy/db_documents.py`; the manual's section 13 and its changed lines; DEV's ignore lines; 17 tests OK, 34 planted faults caught; the whole DEV suite 2,033 tests OK, 9 skipped. A note for the reviewer: `exchange/Claude_R052_Stage_4_Slice_7_For_Review_20261224.md`. Corrected after its reading (entry 1440): 18 tests, 37 planted faults | 1436, 1440 | `3bb05681`, `884097ca` |

- **Read by the reviewer:** slices 2 to 5, CONDITIONAL PASS with ten findings (`d77939ac`). All ten are corrected
  (entry 1431, code commit `4308b644`) and answered one by one in
  `exchange/Claude_R052_Stage_4_Response_To_Slices_2_to_5_Review_20261224.md`, whose section 4 holds what slice 6 owed
  the review. Its recheck (`e6826075`) is answered too (entry 1432, `3c4f55a3`). The check queries are now 31. Slice 6: CONDITIONAL
  PASS with four findings (`6a56a995`), all corrected (entry 1435, `a2656578`) and passed by the reviewer
  (`06778fe9`: **delivery PASS**). Slice 7: CONDITIONAL PASS with four findings in the words (`06778fe9`), all corrected
  (entry 1440, `884097ca`); its focused recheck is awaited. **Run on Windows:** TASK_T053, every case
  and 2036 tests without a failure (entry 1442), and TASK_T054, PASS, the one test it skipped
  (entry 1443): the native Windows tests are complete. **The reviewer's final PASS is given and stage 4 is
  closed (entry 1444)**; the runner's rulebook v0.11 is ratified (RAT-195). **Design questions raised by the build:** none yet; four questions for the reviewer are in the
  note on slice 2, and none holds the build.
- **The reading that goes with each slice** (the reviewer's adjustment of H-1 section 0, approved by the owner, entry
  1417): before slice 3, S1, S2, S3, S5 and the relevant parts of S6 of the integrated design, beside their code;
  before slice 4, S4 again beside the reporting code (the inventory, what is current, pending and failed); before
  slice 5, the settings, command, lock, backup and operating provisions that apply; before slice 6, the rest of the
  integrated design (S7 and S8, the amendments, the requirements baseline) and the manual's sections 10 and 11;
  entries 956 to 1114 as their subjects arise (159 headings and six entries read so far); the research papers of H-1
  section 0 item 8 when research resumes; any other source before work that rests on it.

END.
